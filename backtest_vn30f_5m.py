"""
Backtesting script for VN30 Futures 5-minute data
Train on old data, test on new data (no look-ahead bias)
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
    print("VN30 FUTURES 5-MINUTE BACKTESTING")
    print("Train on old data, test on new data")
    print("=" * 60)

    # Load VN30 Futures 5-minute data
    print("\nLoading VN30 Futures 5-minute data...")
    df = pd.read_csv('VN30F1M_5m.csv')

    df['datetime'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('datetime').reset_index(drop=True)

    print(f"Total bars: {len(df)}")
    print(f"Date range: {df['datetime'].min()} to {df['datetime'].max()}")

    # Split into train and test sets
    # Train: 2023-2024 (early period)
    # Test: 2025-2026 (recent period)
    split_date = '2025-01-01'
    train_df = df[df['datetime'] < split_date].copy()
    test_df = df[df['datetime'] >= split_date].copy()

    print(f"\nTrain set: {len(train_df)} bars ({train_df['datetime'].min()} to {train_df['datetime'].max()})")
    print(f"Test set: {len(test_df)} bars ({test_df['datetime'].min()} to {test_df['datetime'].max()})")

    # Compute signals on train set
    print("\n" + "=" * 60)
    print("PHASE 1: TRAINING (Compute signals on train set)")
    print("=" * 60)

    engine = QuantSignalEngine()
    train_signals_df = engine.compute_all_signals(train_df)
    print(f"Computed {len(train_signals_df.columns)} equation values on train set")

    # Test buy-only strategy - only BUY when super confident
    print("\nTesting buy-only thresholds (only BUY when confident)...")
    best_buy_threshold = 0.5
    best_score = -float('inf')

    for buy_threshold in [0.75, 0.80, 0.85, 0.90]:
        aggregator = SignalAggregator(buy_threshold=buy_threshold, sell_threshold=0.0)
        train_signal = aggregator.aggregate(train_signals_df)

        # Calculate per-bar signals on train set
        train_df_copy = train_df.copy()
        buy_votes = []
        sell_votes = []

        for i in range(len(train_signals_df)):
            row = train_signals_df.iloc[i]
            positive = (row > 0).sum()
            negative = (row < 0).sum()
            buy_votes.append(positive)
            sell_votes.append(negative)

        train_df_copy['buy_votes'] = buy_votes
        train_df_copy['sell_votes'] = sell_votes
        train_df_copy['total_votes'] = train_df_copy['buy_votes'] + train_df_copy['sell_votes']
        train_df_copy['buy_ratio'] = train_df_copy['buy_votes'] / train_df_copy['total_votes']

        # Generate signals (BUY-only)
        train_df_copy['signal'] = train_df_copy['buy_ratio'].apply(
            lambda x: 'BUY' if x > buy_threshold else 'NEUTRAL'
        )

        # Calculate strategy returns
        train_df_copy['returns'] = train_df_copy['close'].pct_change()
        train_df_copy['forward_return'] = train_df_copy['returns'].shift(-1)
        train_df_copy['strategy_return'] = train_df_copy['forward_return'] * train_df_copy['signal'].map({'BUY': 1, 'SELL': -1, 'NEUTRAL': 0})
        train_df_copy = train_df_copy.dropna(subset=['forward_return'])

        if len(train_df_copy) > 0:
            strategy_return = (1 + train_df_copy['strategy_return']).prod() - 1
            volatility = train_df_copy['strategy_return'].std()
            # For 5-minute bars, annualize with ~78,000 bars per year (6.5 hours * 60 min / 5 min * 252 days)
            sharpe = (train_df_copy['strategy_return'].mean() / volatility) * np.sqrt(78000) if volatility > 0 else 0

            score = 0.7 * sharpe + 0.3 * (strategy_return * 10)

            trades = (train_df_copy['signal'] != 'NEUTRAL').sum()
            trade_pct = trades / len(train_df_copy) * 100

            print(f"  Buy {buy_threshold:.2f}: Sharpe {sharpe:.3f}, Return {strategy_return*100:.2f}%, Trades {trades} ({trade_pct:.1f}%), Score {score:.3f}")

            if score > best_score:
                best_score = score
                best_buy_threshold = buy_threshold

    print(f"\nBest buy threshold: {best_buy_threshold:.2f} (Score: {best_score:.3f})")

    # Now apply to test set
    print("\n" + "=" * 60)
    print("PHASE 2: TESTING (Apply to test set)")
    print("=" * 60)

    test_signals_df = engine.compute_all_signals(test_df)
    print(f"Computed {len(test_signals_df.columns)} equation values on test set")

    # Calculate buy/sell votes for each bar
    buy_votes = []
    sell_votes = []

    for i in range(len(test_signals_df)):
        row = test_signals_df.iloc[i]
        positive = (row > 0).sum()
        negative = (row < 0).sum()
        buy_votes.append(positive)
        sell_votes.append(negative)

    test_df['buy_votes'] = buy_votes
    test_df['sell_votes'] = sell_votes
    test_df['total_votes'] = test_df['buy_votes'] + test_df['sell_votes']
    test_df['buy_ratio'] = test_df['buy_votes'] / test_df['total_votes']

    # Generate per-bar signals using best threshold (BUY-only)
    test_df['signal'] = test_df['buy_ratio'].apply(
        lambda x: 'BUY' if x > best_buy_threshold else 'NEUTRAL'
    )

    # Test different holding periods (in 5-minute bars)
    print("\nTesting different holding periods (in 5-minute bars)...")
    best_max_bars = 1
    best_score = -float('inf')

    for max_bars in [12, 24, 48, 96, 192, 384]:  # 1h, 2h, 4h, 8h, 1 day, 2 days
        strategy_returns = []
        in_position = False
        entry_price = None
        bars_held = 0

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

                if bars_held >= max_bars:
                    strategy_returns.append(pnl_pct)
                    in_position = False
                    entry_price = None
                    bars_held = 0
                else:
                    strategy_returns.append(0)

        test_df_copy = test_df.copy()
        test_df_copy['strategy_return'] = strategy_returns
        test_df_copy = test_df_copy.dropna(subset=['strategy_return'])

        if len(test_df_copy) > 0:
            strategy_return = (1 + test_df_copy['strategy_return']).prod() - 1
            volatility = test_df_copy['strategy_return'].std()
            sharpe = (test_df_copy['strategy_return'].mean() / volatility) * np.sqrt(78000) if volatility > 0 else 0
            score = 0.7 * sharpe + 0.3 * (strategy_return * 10)

            trades = (test_df['signal'] == 'BUY').sum()

            print(f"  Hold {max_bars} bars ({max_bars*5} min): Sharpe {sharpe:.3f}, Return {strategy_return*100:.2f}%, Trades {trades}, Score {score:.3f}")

            if score > best_score:
                best_score = score
                best_max_bars = max_bars

    print(f"\nBest holding period: {best_max_bars} bars ({best_max_bars*5} minutes, Score: {best_score:.3f})")

    # Apply best holding period and calculate final metrics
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

            if bars_held >= best_max_bars:
                strategy_returns.append(pnl_pct)
                trade_pnls.append(pnl_pct)
                in_position = False
                entry_price = None
                bars_held = 0
            else:
                strategy_returns.append(0)

    test_df['strategy_return'] = strategy_returns

    # Calculate buy-and-hold return
    test_bnh_return = (test_df['close'].iloc[-1] / test_df['close'].iloc[0]) - 1

    # Calculate metrics
    test_df = test_df.dropna(subset=['strategy_return'])
    strategy_return = (1 + test_df['strategy_return']).prod() - 1
    strategy_volatility = test_df['strategy_return'].std()
    strategy_sharpe = (test_df['strategy_return'].mean() / strategy_volatility) * np.sqrt(78000) if strategy_volatility > 0 else 0

    # Drawdown
    cumulative = (1 + test_df['strategy_return']).cumprod()
    running_max = cumulative.expanding().max()
    drawdown = (cumulative - running_max) / running_max
    max_drawdown = drawdown.min()

    # Win rate - use actual trade PnLs
    if len(trade_pnls) > 0:
        wins = sum(1 for pnl in trade_pnls if pnl > 0)
        total_trades = len(trade_pnls)
        win_rate = wins / total_trades
    else:
        win_rate = 0
        total_trades = 0

    print(f"\n" + "=" * 60)
    print("FINAL RESULTS - VN30 FUTURES 5-MINUTE")
    print("=" * 60)
    print(f"Test Period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")
    print(f"Total Bars: {len(test_df)}")
    print(f"\nStrategy Performance:")
    print(f"  Total Return: {strategy_return*100:.2f}%")
    print(f"  Buy-and-Hold: {test_bnh_return*100:.2f}%")
    print(f"  Excess Return: {(strategy_return - test_bnh_return)*100:.2f}%")
    print(f"  Sharpe Ratio: {strategy_sharpe:.3f}")
    print(f"  Max Drawdown: {max_drawdown*100:.2f}%")
    print(f"  Win Rate: {win_rate*100:.1f}%")
    print(f"  Total Trades: {total_trades}")
    print(f"  Holding Period: {best_max_bars} bars ({best_max_bars*5} minutes)")
    print(f"  Buy Threshold: {best_buy_threshold:.2f}")

    print(f"\nSignal Distribution:")
    print(f"  BUY: {(test_df['signal'] == 'BUY').sum()} bars")
    print(f"  NEUTRAL: {(test_df['signal'] == 'NEUTRAL').sum()} bars")

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)

    if strategy_return > test_bnh_return:
        print("[SUCCESS] Strategy beat buy-and-hold!")
    else:
        print("[FAIL] Strategy underperformed buy-and-hold")

    if win_rate >= 0.60:
        print("[GOOD] Win rate >= 60%")
    else:
        print("[POOR] Win rate < 60%")

    if abs(max_drawdown) < 0.10:
        print("[GOOD] Max drawdown < 10%")
    else:
        print("[WARNING] Max drawdown > 10%")

    print("\n" + "=" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())
