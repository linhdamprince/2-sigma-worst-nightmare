"""
Simple correlation test for 5-minute prediction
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
    print("5-MINUTE PREDICTION - CORRELATION TEST")
    print("=" * 60)

    # Load data
    df = pd.read_csv('VN30F1M_5m.csv')
    df['datetime'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('datetime').reset_index(drop=True)

    # Use test set
    split_date = '2025-01-01'
    test_df = df[df['datetime'] >= split_date].copy()

    # Calculate 5-minute ahead return
    test_df['next_return'] = test_df['close'].pct_change().shift(-1)
    test_df['next_up'] = test_df['next_return'] > 0
    test_df = test_df.dropna(subset=['next_return'])

    print(f"Test set: {len(test_df)} bars")
    print(f"Market up next bar: {(test_df['next_up']).mean()*100:.1f}%")

    # Compute signals
    engine = QuantSignalEngine()
    signals_df = engine.compute_all_signals(test_df)

    # Align
    signals_df = signals_df.iloc[:len(test_df)].copy()

    # Calculate buy_ratio
    buy_votes = []
    for i in range(len(signals_df)):
        row = signals_df.iloc[i]
        positive = (row > 0).sum()
        buy_votes.append(positive)

    test_df['buy_votes'] = buy_votes
    test_df['total_votes'] = 1616  # Total equations
    test_df['buy_ratio'] = test_df['buy_votes'] / test_df['total_votes']

    # Correlation
    corr = test_df['buy_ratio'].corr(test_df['next_return'])
    print(f"\nCorrelation (buy_ratio vs next_return): {corr:.4f}")

    # Win rate by buy_ratio buckets
    print("\nWin Rate by Buy Ratio Bucket:")
    for threshold in [0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90]:
        bucket = test_df[test_df['buy_ratio'] > threshold]
        if len(bucket) > 0:
            win_rate = bucket['next_up'].mean()
            print(f"  buy_ratio > {threshold:.2f}: {win_rate*100:.1f}% ({len(bucket)} bars)")

    print("\n" + "=" * 60)
    print("CONCLUSION")
    print("=" * 60)
    if abs(corr) < 0.05:
        print("Correlation near zero - NO predictive power for 5-minute prediction")
        print("Equations are designed for swing trading, not 5-minute scalping")
        print("Market noise at 5-minute timeframe is too high")
    else:
        print(f"Correlation {corr:.4f} - some predictive power")

if __name__ == "__main__":
    main()
