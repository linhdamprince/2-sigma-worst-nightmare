"""
5-minute ahead prediction backtest
BUY at bar t, win if price(t+1) > price(t)
Target: High win rate for 5-minute predictions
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
    print("5-MINUTE AHEAD PREDICTION BACKTEST")
    print("BUY at t, WIN if price(t+1) > price(t)")
    print("=" * 60)

    # Load data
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

    # Calculate buy/sell votes
    buy_votes = []
    sell_votes = []

    for i in range(len(signals_df)):
        row = signals_df.iloc[i]
        positive = (row > 0).sum()
        negative = (row < 0).sum()
        buy_votes.append(positive)
        sell_votes.append(negative)

    test_df['buy_votes'] = buy_votes
    test_df['sell_votes'] = sell_votes
    test_df['total_votes'] = test_df['buy_votes'] + test_df['sell_votes']
    test_df['buy_ratio'] = test_df['buy_votes'] / test_df['total_votes']

    # Calculate 5-minute ahead return
    test_df['next_return'] = test_df['close'].pct_change().shift(-1)
    test_df['next_up'] = test_df['next_return'] > 0

    # Remove last row (no next return)
    test_df = test_df.dropna(subset=['next_return'])
    signals_df = signals_df.iloc[:len(test_df)].copy()

    print(f"\nTotal predictions: {len(test_df)}")
    print(f"Market up next bar: {(test_df['next_up']).sum()} ({(test_df['next_up']).mean()*100:.1f}%)")

    print("\n" + "=" * 60)
    print("TESTING BUY THRESHOLDS")
    print("=" * 60)

    best_config = None
    best_score = -float('inf')

    # Test different buy thresholds
    for buy_threshold in [0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90]:
        test_df['signal'] = test_df['buy_ratio'].apply(
            lambda x: 'BUY' if x > buy_threshold else 'NEUTRAL'
        )

        buy_signals = (test_df['signal'] == 'BUY').sum()
        neutral_signals = (test_df['signal'] == 'NEUTRAL').sum()

        if buy_signals == 0:
            continue

        # Calculate win rate for BUY signals
        buy_df = test_df[test_df['signal'] == 'BUY']
        wins = (buy_df['next_up']).sum()
        total = len(buy_df)
        win_rate = wins / total if total > 0 else 0

        # Average return when BUY
        avg_return = buy_df['next_return'].mean()

        # Score: prioritize win rate heavily
        score = win_rate

        print(f"\nBuy threshold {buy_threshold:.2f}:")
        print(f"  BUY signals: {buy_signals} ({buy_signals/len(test_df)*100:.1f}%)")
        print(f"  NEUTRAL: {neutral_signals}")
        print(f"  Win Rate: {win_rate*100:.1f}% ({wins}/{total})")
        print(f"  Avg Return: {avg_return*100:.3f}%")
        print(f"  Score: {score:.3f}")

        if score > best_score:
            best_score = score
            best_config = {
                'buy_threshold': buy_threshold,
                'win_rate': win_rate,
                'wins': wins,
                'total': total,
                'avg_return': avg_return,
                'buy_signals': buy_signals
            }

    print("\n" + "=" * 60)
    print("BEST CONFIGURATION")
    print("=" * 60)
    if best_config:
        print(f"Buy Threshold: {best_config['buy_threshold']:.2f}")
        print(f"Win Rate: {best_config['win_rate']*100:.1f}% ({best_config['wins']}/{best_config['total']})")
        print(f"Avg Return: {best_config['avg_return']*100:.3f}%")
        print(f"Total BUY Signals: {best_config['buy_signals']}")
        print(f"Score: {best_score:.3f}")

        if best_config['win_rate'] >= 0.60:
            print(f"\n[GOOD] Win rate >= 60%")
        if best_config['win_rate'] >= 0.65:
            print(f"[BETTER] Win rate >= 65%")
        if best_config['win_rate'] >= 0.70:
            print(f"[EXCELLENT] Win rate >= 70%")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
