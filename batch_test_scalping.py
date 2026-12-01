"""
Batch test all scalping equations
"""
import pandas as pd
import numpy as np
import sys
from pathlib import Path
import importlib
import os

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

# Load 1-minute data
df = pd.read_csv('VN30F1M_1m.csv')
df['datetime'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('datetime').reset_index(drop=True)

# Use test set
split_date = '2025-01-01'
test_df = df[df['datetime'] >= split_date].copy()

# Calculate 5-minute ahead target
test_df['future_close'] = test_df['close'].shift(-5)
test_df['next_return_5m'] = (test_df['future_close'] - test_df['close']) / test_df['close']
test_df['next_up_5m'] = test_df['next_return_5m'] > 0
test_df = test_df.dropna(subset=['next_return_5m'])

print(f"Test set: {len(test_df)} bars")
print(f"Market up 5m later: {(test_df['next_up_5m']).mean()*100:.1f}%")

# Load all scalping categories
cats_dir = ROOT / 'cats'
results = []

for cat_file in cats_dir.glob('cat_sm_*.py'):
    cat_name = cat_file.stem

    try:
        spec = importlib.util.spec_from_file_location(cat_name, cat_file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # Find build function
        func_name = f'build_{cat_name}'
        if hasattr(module, func_name):
            cat_func = getattr(module, func_name)

            # Compute equations
            eq_values = cat_func(test_df)

            # Test each equation
            for eq_name, values in eq_values.items():
                corr = pd.Series(values).corr(test_df['next_return_5m'])

                # Find best threshold
                best_win_rate = 0
                best_threshold = 0
                for threshold in np.linspace(-1, 1, 41):
                    if threshold >= 0:
                        mask = values > threshold
                    else:
                        mask = values < threshold

                    if mask.sum() > 100:
                        win_rate = test_df.loc[mask, 'next_up_5m'].mean()
                        if win_rate > best_win_rate:
                            best_win_rate = win_rate
                            best_threshold = threshold

                results.append({
                    'category': cat_name,
                    'equation': eq_name,
                    'correlation': corr,
                    'best_win_rate': best_win_rate,
                    'best_threshold': best_threshold
                })

    except Exception as e:
        print(f"Error loading {cat_name}: {e}")

# Print results
results_df = pd.DataFrame(results)
results_df = results_df.sort_values('best_win_rate', ascending=False)

print("\n" + "=" * 60)
print("EQUATION RANKING BY WIN RATE")
print("=" * 60)

for _, row in results_df.iterrows():
    print(f"{row['category']}.{row['equation']}: {row['best_win_rate']*100:.1f}% (corr: {row['correlation']:.4f})")

# Summary
high_win = results_df[results_df['best_win_rate'] > 0.52]
good_win = results_df[results_df['best_win_rate'] > 0.55]
excellent_win = results_df[results_df['best_win_rate'] > 0.58]

print(f"\nEquations with win rate > 52%: {len(high_win)}")
print(f"Equations with win rate > 55%: {len(good_win)}")
print(f"Equations with win rate > 58%: {len(excellent_win)}")

if len(high_win) > 0:
    print("\nTop equations (>52%):")
    for _, row in high_win.head(10).iterrows():
        print(f"  {row['category']}.{row['equation']}: {row['best_win_rate']*100:.1f}%")

results_df.to_csv('scalping_equation_results.csv', index=False)
print("\nResults saved to scalping_equation_results.csv")
