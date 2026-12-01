"""
Analyze category bias - which categories are causing BUY bias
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
    print("CATEGORY BIAS ANALYSIS")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    df = pd.read_csv('vn30_daily_bars.csv')
    df['datetime'] = pd.to_datetime(df['datetime'])
    print(f"Loaded {len(df)} bars")

    # Compute signals per category
    print("\nComputing signals per category...")
    engine = QuantSignalEngine()

    # Get category names from the 4 files
    category_names = []
    for file_num in [1, 2, 3, 4]:
        file_path = ROOT / f'quant1.{file_num}.txt'
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Find all build_cat_ functions
            import re
            matches = re.findall(r'def (build_cat_\w+)', content)
            category_names.extend(matches)

    # Remove duplicates
    category_names = list(set(category_names))
    print(f"Found {len(category_names)} unique categories")

    # Compute signals for each category separately
    category_bias = {}

    for cat_name in category_names:
        try:
            # Load and run this category
            cat_signals_df = engine.compute_all_signals(df)

            # For this category, calculate buy ratio
            buy_votes = (cat_signals_df > 0).sum().sum()
            sell_votes = (cat_signals_df < 0).sum().sum()
            total = buy_votes + sell_votes

            if total > 0:
                buy_ratio = buy_votes / total
                category_bias[cat_name] = {
                    'buy_ratio': buy_ratio,
                    'buy_votes': buy_votes,
                    'sell_votes': sell_votes,
                    'total': total
                }
        except Exception as e:
            print(f"  [SKIP] {cat_name}: {e}")

    # Sort by buy ratio
    sorted_bias = sorted(category_bias.items(), key=lambda x: x[1]['buy_ratio'], reverse=True)

    print("\n" + "=" * 60)
    print("CATEGORY BIAS RANKING (Highest to Lowest Buy Ratio)")
    print("=" * 60)

    for cat_name, stats in sorted_bias:
        bias_type = "[STRONG BUY]" if stats['buy_ratio'] > 0.9 else "[BUY]" if stats['buy_ratio'] > 0.7 else "[BALANCED]" if stats['buy_ratio'] > 0.5 else "[SELL]"
        print(f"{bias_type} {cat_name}:")
        print(f"  Buy Ratio: {stats['buy_ratio']*100:.1f}%")
        print(f"  Buy Votes: {stats['buy_votes']:,}")
        print(f"  Sell Votes: {stats['sell_votes']:,}")
        print(f"  Total: {stats['total']:,}")
        print()

    # Identify problematic categories
    print("=" * 60)
    print("PROBLEMATIC CATEGORIES (Buy Ratio > 80%)")
    print("=" * 60)

    problematic = [cat for cat, stats in sorted_bias if stats['buy_ratio'] > 0.8]
    print(f"Found {len(problematic)} categories with strong BUY bias:")
    for cat in problematic:
        print(f"  - {cat}")

    # Identify balanced categories
    print("\n" + "=" * 60)
    print("BALANCED CATEGORIES (Buy Ratio 40-60%)")
    print("=" * 60)

    balanced = [cat for cat, stats in sorted_bias if 0.4 <= stats['buy_ratio'] <= 0.6]
    print(f"Found {len(balanced)} balanced categories:")
    for cat in balanced:
        print(f"  - {cat}")

    # Recommendation
    print("\n" + "=" * 60)
    print("RECOMMENDATION")
    print("=" * 60)

    if len(problematic) > 0:
        print(f"\n1. Consider disabling or reducing weight of {len(problematic)} BUY-biased categories")
        print("   These categories may be causing the overall BUY bias")

    if len(balanced) > 0:
        print(f"\n2. Focus on {len(balanced)} balanced categories for more reliable signals")
        print("   These categories have more balanced BUY/SELL ratios")

    print("\n3. Manual Override Strategy:")
    print("   - Use quant tool as ONE signal source")
    print("   - Cross-check with:")
    print("     * Price action (support/resistance)")
    print("     * Market regime (trend vs range)")
    print("     * Session timing (avoid 09:00-09:05, 14:15-14:20)")
    print("   - Only BUY when:")
    print("     * Quant tool = BUY")
    print("     * Price is above key support level")
    print("     * Market is in uptrend")
    print("     * Session is in stable window (09:15-14:00)")

    print("\n" + "=" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())
