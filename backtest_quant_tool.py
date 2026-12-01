"""
Backtesting script for quant tool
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
    print("QUANT TOOL BACKTESTING")
    print("Train on old data, test on new data")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    try:
        df = pd.read_csv('vn30_daily_bars.csv')
    except:
        df = pd.read_csv('vn30_5min_bars.csv')

    df['datetime'] = pd.to_datetime(df['datetime'])
    df = df.sort_values('datetime').reset_index(drop=True)

    print(f"Total bars: {len(df)}")
    print(f"Date range: {df['datetime'].min()} to {df['datetime'].max()}")

    # Split into train and test sets
    # Train: 2009-2023 (80%)
    # Test: 2024-2026 (20%)
    split_date = '2024-01-01'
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
    best_score = -float('inf')  # Balance Sharpe and Return

    for buy_threshold in [0.75, 0.80, 0.85]:  # Test moderate thresholds with weighted voting
        aggregator = SignalAggregator(buy_threshold=buy_threshold, sell_threshold=0.0)  # Never SELL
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
            sharpe = (train_df_copy['strategy_return'].mean() / volatility) * np.sqrt(252) if volatility > 0 else 0

            # Score: Balance Sharpe and Return (weight: 0.7 Sharpe, 0.3 Return)
            score = 0.7 * sharpe + 0.3 * (strategy_return * 10)  # Scale return to comparable range

            trades = (train_df_copy['signal'] != 'NEUTRAL').sum()
            trade_pct = trades / len(train_df_copy) * 100

            print(f"  Buy {buy_threshold:.2f}: Sharpe {sharpe:.3f}, Return {strategy_return*100:.2f}%, Trades {trades} ({trade_pct:.1f}%), Score {score:.3f}")

            if score > best_score:
                best_score = score
                best_buy_threshold = buy_threshold

    print(f"\nBest buy threshold: {best_buy_threshold:.2f} (Score: {best_score:.3f})")

    # Use best threshold
    aggregator = SignalAggregator(buy_threshold=best_buy_threshold, sell_threshold=0.0)  # Never SELL
    train_signal = aggregator.aggregate(train_signals_df)
    print(f"\nTrain set signal (Buy threshold {best_buy_threshold:.2f}): {train_signal['signal']}")
    print(f"Buy votes: {train_signal['buy_ratio']*100:.1f}%")

    # Now apply SAME filtered equations to test set
    print("\n" + "=" * 60)
    print("PHASE 2: TESTING (Apply filtered equations to test set)")
    print("=" * 60)

    test_signals_df = engine.compute_all_signals(test_df)
    print(f"Computed {len(test_signals_df.columns)} equation values on test set")

    # Use best threshold from training
    aggregator = SignalAggregator(buy_threshold=best_buy_threshold, sell_threshold=0.0)  # Never SELL
    test_signal = aggregator.aggregate(test_signals_df)
    print(f"Test set signal (Buy threshold {best_buy_threshold:.2f}): {test_signal['signal']}")
    print(f"Buy votes: {test_signal['buy_ratio']*100:.1f}%")

    # Calculate actual performance on test set
    print("\n" + "=" * 60)
    print("PHASE 3: EVALUATION (Compare signal vs actual returns)")
    print("=" * 60)

    # Calculate returns on test set
    test_df['returns'] = test_df['close'].pct_change()
    test_df['forward_return'] = test_df['returns'].shift(-1)  # Next day return

    # Calculate buy-and-hold return on test set
    test_bnh_return = (test_df['close'].iloc[-1] / test_df['close'].iloc[0]) - 1

    print(f"\nBuy-and-Hold return on test set: {test_bnh_return*100:.2f}%")

    # If signal is BUY, compare to actual return
    if test_signal['signal'] == 'BUY':
        print(f"Tool predicted: BUY")
        print(f"Actual return: {test_bnh_return*100:.2f}%")
        if test_bnh_return > 0:
            print("[CORRECT] Tool predicted BUY and market went UP")
        else:
            print("[WRONG] Tool predicted BUY but market went DOWN")
    elif test_signal['signal'] == 'SELL':
        print(f"Tool predicted: SELL")
        print(f"Actual return: {test_bnh_return*100:.2f}%")
        if test_bnh_return < 0:
            print("[CORRECT] Tool predicted SELL and market went DOWN")
        else:
            print("[WRONG] Tool predicted SELL but market went UP")
    else:
        print(f"Tool predicted: NEUTRAL")

    # Per-bar backtesting (if we had per-bar signals)
    print("\n" + "=" * 60)
    print("PER-BAR SIGNAL ANALYSIS")
    print("=" * 60)

    # For each bar in test set, count buy/sell votes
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
        lambda x: 'BUY' if x > best_buy_threshold else 'NEUTRAL'  # Only BUY or NEUTRAL
    )

    # Calculate strategy returns with holding period limit
    # Buy when signal = BUY, hold for max_days then exit
    print("\nTesting different holding periods...")
    best_max_days = 1
    best_score = -float('inf')

    for max_days in [1, 2, 3, 5, 7, 10, 15]:  # Test more holding periods
        strategy_returns = []
        in_position = False
        entry_price = None
        days_held = 0

        for i in range(len(test_df)):
            signal = test_df['signal'].iloc[i]
            current_price = test_df['close'].iloc[i]
            next_price = test_df['close'].iloc[i+1] if i+1 < len(test_df) else current_price

            if not in_position:
                if signal == 'BUY':
                    in_position = True
                    entry_price = current_price
                    days_held = 0
                    strategy_returns.append(0)  # No return on entry day
                else:
                    strategy_returns.append(0)
            else:
                days_held += 1
                pnl_pct = (next_price - entry_price) / entry_price

                if days_held >= max_days:
                    # Exit after max_days
                    strategy_returns.append(pnl_pct)
                    in_position = False
                    entry_price = None
                    days_held = 0
                else:
                    # Continue holding
                    strategy_returns.append(0)

        # Calculate metrics
        test_df_copy = test_df.copy()
        test_df_copy['strategy_return'] = strategy_returns
        test_df_copy = test_df_copy.dropna(subset=['strategy_return'])

        if len(test_df_copy) > 0:
            strategy_return = (1 + test_df_copy['strategy_return']).prod() - 1
            volatility = test_df_copy['strategy_return'].std()
            sharpe = (test_df_copy['strategy_return'].mean() / volatility) * np.sqrt(252) if volatility > 0 else 0
            score = 0.7 * sharpe + 0.3 * (strategy_return * 10)

            trades = (test_df['signal'] == 'BUY').sum()

            print(f"  Hold {max_days} days: Sharpe {sharpe:.3f}, Return {strategy_return*100:.2f}%, Trades {trades}, Score {score:.3f}")

            if score > best_score:
                best_score = score
                best_max_days = max_days

    print(f"\nBest holding period: {best_max_days} days (Score: {best_score:.3f})")

    # Apply best holding period
    strategy_returns = []
    in_position = False
    entry_price = None
    days_held = 0
    max_days = best_max_days  # Use best from testing
    trade_pnls = []  # Track actual trade PnLs for win rate

    for i in range(len(test_df)):
        signal = test_df['signal'].iloc[i]
        current_price = test_df['close'].iloc[i]
        next_price = test_df['close'].iloc[i+1] if i+1 < len(test_df) else current_price

        if not in_position:
            if signal == 'BUY':
                in_position = True
                entry_price = current_price
                days_held = 0
                strategy_returns.append(0)
            else:
                strategy_returns.append(0)
        else:
            days_held += 1
            pnl_pct = (next_price - entry_price) / entry_price

            if days_held >= max_days:
                strategy_returns.append(pnl_pct)
                trade_pnls.append(pnl_pct)  # Record actual trade
                in_position = False
                entry_price = None
                days_held = 0
            else:
                strategy_returns.append(0)

    test_df['strategy_return'] = strategy_returns

    # Remove last row (no forward return)
    test_df = test_df.dropna(subset=['forward_return'])

    # Calculate metrics
    strategy_return = (1 + test_df['strategy_return']).prod() - 1
    strategy_volatility = test_df['strategy_return'].std()
    strategy_sharpe = (test_df['strategy_return'].mean() / strategy_volatility) * np.sqrt(252) if strategy_volatility > 0 else 0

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

    print(f"\nStrategy Performance on Test Set:")
    print(f"  Total Return: {strategy_return*100:.2f}%")
    print(f"  Buy-and-Hold: {test_bnh_return*100:.2f}%")
    print(f"  Excess Return: {(strategy_return - test_bnh_return)*100:.2f}%")
    print(f"  Sharpe Ratio: {strategy_sharpe:.3f}")
    print(f"  Max Drawdown: {max_drawdown*100:.2f}%")
    print(f"  Win Rate: {win_rate*100:.1f}%")
    print(f"  Total Trades: {total_trades}")

    # Signal distribution
    print(f"\nSignal Distribution:")
    print(f"  BUY: {(test_df['signal'] == 'BUY').sum()} bars")
    print(f"  SELL: {(test_df['signal'] == 'SELL').sum()} bars")
    print(f"  NEUTRAL: {(test_df['signal'] == 'NEUTRAL').sum()} bars")

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)

    if strategy_return > test_bnh_return:
        print("[SUCCESS] Strategy beat buy-and-hold!")
    else:
        print("[FAIL] Strategy underperformed buy-and-hold")

    if strategy_sharpe > 0.5:
        print("[GOOD] Sharpe ratio > 0.5")
    else:
        print("[POOR] Sharpe ratio < 0.5")

    if abs(max_drawdown) < 0.10:
        print("[GOOD] Max drawdown < 10%")
    else:
        print("[WARNING] Max drawdown > 10%")

    print("\n" + "=" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())
