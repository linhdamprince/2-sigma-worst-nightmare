"""
Filter categories by predictive power to maximize win rate
"""
import pandas as pd
import numpy as np
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quant_signal_tool import QuantSignalEngine

def main():
    print("=" * 60)
    print("CATEGORY PREDICTIVE POWER ANALYSIS")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    df = pd.read_csv('vn30_daily_bars.csv')
    df['datetime'] = pd.to_datetime(df['datetime'])
    print(f"Loaded {len(df)} bars")

    # Compute forward returns
    df['forward_return'] = df['close'].pct_change().shift(-1)
    df = df.dropna(subset=['forward_return'])

    # Split train/test
    train_df = df[df['datetime'] < '2024-01-01'].copy()
    test_df = df[df['datetime'] >= '2024-01-01'].copy()

    print(f"Train: {len(train_df)} bars")
    print(f"Test: {len(test_df)} bars")

    # Compute all signals
    print("\nComputing signals...")
    engine = QuantSignalEngine()
    train_signals_df = engine.compute_all_signals(train_df)
    print(f"Computed {len(train_signals_df.columns)} equation values")

    # For each category, calculate predictive power
    category_performance = {}

    # Group equations by category prefix
    for col in train_signals_df.columns:
        eq_values = train_signals_df[col].iloc[:len(train_df)].squeeze()
        forward_returns = train_df['forward_return'].iloc[:len(eq_values)].squeeze()

        # Simple predictive power: correlation with forward return
        corr = eq_values.corr(forward_returns)

        # Win rate if we BUY when equation > 0
        buy_signals = eq_values > 0
        buy_returns = forward_returns[buy_signals]
        win_rate = (buy_returns > 0).sum() / len(buy_returns) if len(buy_returns) > 0 else 0

        category_performance[col] = {
            'correlation': corr,
            'win_rate': win_rate,
            'buy_count': buy_signals.sum()
        }

    # Sort by win rate
    sorted_performance = sorted(category_performance.items(), key=lambda x: x[1]['win_rate'], reverse=True)

    print("\n" + "=" * 60)
    print("TOP 20 EQUATIONS BY WIN RATE")
    print("=" * 60)

    for i, (col, stats) in enumerate(sorted_performance[:20]):
        print(f"{i+1:2d}. {col}: Win Rate {stats['win_rate']*100:.1f}%, Corr {stats['correlation']:.3f}, Buy {stats['buy_count']}")

    # Select top equations (win rate > 70%)
    top_equations = [col for col, stats in sorted_performance if stats['win_rate'] > 0.70]

    print(f"\nSelected {len(top_equations)} equations with win rate > 70%")

    # Save list of top equations
    with open('top_equations.txt', 'w') as f:
        for eq in top_equations:
            f.write(f"{eq}\n")

    print(f"Saved to top_equations.txt")

    return 0

if __name__ == "__main__":
    sys.exit(main())
