"""
Analyze which categories contribute most to false signals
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
    print("ANALYZING CATEGORY CONTRIBUTION TO WIN RATE")
    print("=" * 60)

    # Load test data
    df = pd.read_csv('VN30F1M_5m.csv')
    df['datetime'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('datetime').reset_index(drop=True)

    # Use test set (2025-2026)
    split_date = '2025-01-01'
    test_df = df[df['datetime'] >= split_date].copy()

    print(f"Test set: {len(test_df)} bars")

    # Compute signals
    engine = QuantSignalEngine()
    signals_df = engine.compute_all_signals(test_df)

    # Calculate actual forward returns
    test_df['returns'] = test_df['close'].pct_change()
    test_df['forward_return'] = test_df['returns'].shift(-1)
    test_df = test_df.dropna(subset=['forward_return'])

    # Align signals with forward returns
    min_len = min(len(signals_df), len(test_df))
    signals_df = signals_df.iloc[:min_len]
    test_df_aligned = test_df.iloc[:min_len]

    # For each equation, calculate correlation with forward return
    print("\nEquation correlation with forward return:")
    correlations = {}
    for col in signals_df.columns:
        corr = signals_df[col].corr(test_df_aligned['forward_return'])
        correlations[col] = corr

    # Sort by absolute correlation
    sorted_corr = sorted(correlations.items(), key=lambda x: abs(x[1]), reverse=True)

    print("\nTop 20 equations by correlation:")
    for col, corr in sorted_corr[:20]:
        print(f"  {col}: {corr:.4f}")

    print("\nBottom 20 equations (worst predictive power):")
    for col, corr in sorted_corr[-20:]:
        print(f"  {col}: {corr:.4f}")

    # Identify which categories have most negative correlations
    print("\n" + "=" * 60)
    print("Categories with most negative correlations (harmful):")
    print("=" * 60)

    category_neg_corr = {}
    for col, corr in correlations.items():
        if corr < -0.01:  # Weak negative correlation
            # Extract category name from equation name
            parts = col.split('_')
            if len(parts) >= 2:
                cat = '_'.join(parts[:2])
                if cat not in category_neg_corr:
                    category_neg_corr[cat] = []
                category_neg_corr[cat].append(corr)

    # Also check which categories have lowest positive correlations
    print("\nCategories with lowest positive correlations (weak predictive):")
    category_pos_corr = {}
    for col, corr in correlations.items():
        if 0 < corr < 0.02:  # Weak positive correlation
            parts = col.split('_')
            if len(parts) >= 2:
                cat = '_'.join(parts[:2])
                if cat not in category_pos_corr:
                    category_pos_corr[cat] = []
                category_pos_corr[cat].append(corr)

    # Sort categories by average negative correlation
    cat_avg_neg = {cat: np.mean(corrs) for cat, corrs in category_neg_corr.items()}
    sorted_cats = sorted(cat_avg_neg.items(), key=lambda x: x[1])

    for cat, avg_corr in sorted_cats[:10]:
        print(f"  {cat}: avg correlation {avg_corr:.4f} ({len(category_neg_corr[cat])} equations)")

    cat_avg_pos = {cat: np.mean(corrs) for cat, corrs in category_pos_corr.items()}
    sorted_pos_cats = sorted(cat_avg_pos.items(), key=lambda x: x[1])

    for cat, avg_corr in sorted_pos_cats[:10]:
        print(f"  {cat}: avg correlation {avg_corr:.4f} ({len(category_pos_corr[cat])} equations)")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
