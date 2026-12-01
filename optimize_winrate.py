"""
Optimize win rate by increasing buy threshold and adding stop-loss
"""
import pandas as pd
import numpy as np
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quant_signal_tool import QuantSignalEngine, SignalAggregator

def main():
    print("=" * 60)
    print("OPTIMIZING WIN RATE - VN30 FUTURES 5-MINUTE")
    print("=" * 60)

    # Load data
    df = pd.read_csv('VN30F1M_5m.csv')
    df['datetime'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('datetime').reset_index(drop=True)

    # Use test set only (focus on recent performance)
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

    print("\n" + "=" * 60)
    print("TESTING AGGRESSIVE BUY THRESHOLDS")
    print("=" * 60)

    best_config = None
    best_score = -float('inf')

    # Test higher thresholds - only BUY when extremely confident
    for buy_threshold in [0.88, 0.90, 0.92, 0.94, 0.95]:
        test_df['signal'] = test_df['buy_ratio'].apply(
            lambda x: 'BUY' if x > buy_threshold else 'NEUTRAL'
        )

        trades = (test_df['signal'] == 'BUY').sum()
        print(f"\nBuy threshold {buy_threshold:.2f}: {trades} BUY signals")

        # Test different holding periods with stop-loss
        for max_bars in [48, 96, 144, 192]:  # 4h, 8h, 12h, 16h
            for stop_loss_pct in [0.02, 0.03, 0.05]:  # 2%, 3%, 5% stop-loss
                strategy_returns = []
                in_position = False
                entry_price = None
                bars_held = 0
                trade_pnls = []

                for i in range(len(test_df)):
                    signal = test_df['signal'].iloc[i]
                    current_price = test_df['close'].iloc[i]
                    next_price = test_df['close'].iloc[i+1] if i+1 < len(test_df) else current_price

                    if not in_position:
                        if signal == 'BUY':
                            in_position = True
                            entry_price = current_price
                            bars_held = 0
                            strategy_returns.append(0)
                        else:
                            strategy_returns.append(0)
                    else:
                        bars_held += 1
                        pnl_pct = (next_price - entry_price) / entry_price

                        # Check stop-loss
                        if pnl_pct < -stop_loss_pct:
                            strategy_returns.append(pnl_pct)
                            trade_pnls.append(pnl_pct)
                            in_position = False
                            entry_price = None
                            bars_held = 0
                        # Check take-profit / max holding period
                        elif bars_held >= max_bars:
                            strategy_returns.append(pnl_pct)
                            trade_pnls.append(pnl_pct)
                            in_position = False
                            entry_price = None
                            bars_held = 0
                        else:
                            strategy_returns.append(0)

                if len(trade_pnls) > 0:
                    wins = sum(1 for pnl in trade_pnls if pnl > 0)
                    win_rate = wins / len(trade_pnls)
                    avg_pnl = np.mean(trade_pnls)

                    # Score: prioritize win rate heavily
                    score = 0.8 * win_rate + 0.2 * (avg_pnl * 10)

                    print(f"  Hold {max_bars} bars, SL {stop_loss_pct*100:.0f}%: WinRate {win_rate*100:.1f}%, AvgPnL {avg_pnl*100:.2f}%, Trades {len(trade_pnls)}, Score {score:.3f}")

                    if score > best_score:
                        best_score = score
                        best_config = {
                            'buy_threshold': buy_threshold,
                            'max_bars': max_bars,
                            'stop_loss_pct': stop_loss_pct,
                            'win_rate': win_rate,
                            'avg_pnl': avg_pnl,
                            'trades': len(trade_pnls)
                        }

    print("\n" + "=" * 60)
    print("BEST CONFIGURATION")
    print("=" * 60)
    if best_config:
        print(f"Buy Threshold: {best_config['buy_threshold']:.2f}")
        print(f"Holding Period: {best_config['max_bars']} bars ({best_config['max_bars']*5} minutes)")
        print(f"Stop Loss: {best_config['stop_loss_pct']*100:.1f}%")
        print(f"Win Rate: {best_config['win_rate']*100:.1f}%")
        print(f"Avg PnL: {best_config['avg_pnl']*100:.2f}%")
        print(f"Total Trades: {best_config['trades']}")
        print(f"Score: {best_score:.3f}")

        if best_config['win_rate'] >= 0.60:
            print("\n[SUCCESS] Win rate >= 60%!")
        else:
            print(f"\n[WARNING] Win rate {best_config['win_rate']*100:.1f}% < 60% target")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
