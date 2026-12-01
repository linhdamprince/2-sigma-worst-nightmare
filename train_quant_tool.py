"""
Training script to optimize quant tool parameters
Find optimal buy/sell thresholds using historical data
"""
import pandas as pd
import numpy as np
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quant_signal_tool import QuantSignalEngine, SignalAggregator

def calculate_metrics(df, signals):
    """Calculate performance metrics for a set of signals."""
    # Calculate returns
    df = df.copy()
    df['signal'] = signals
    df['returns'] = df['close'].pct_change()

    # Forward returns (if we buy at close, what's next period return?)
    df['forward_return'] = df['returns'].shift(-1)

    # Filter out last row (no forward return)
    df = df.dropna(subset=['forward_return'])

    if len(df) == 0:
        return None

    # Calculate strategy returns
    df['strategy_return'] = df['forward_return'] * df['signal'].map({'BUY': 1, 'SELL': -1, 'NEUTRAL': 0})

    # Calculate metrics
    total_return = (1 + df['strategy_return']).prod() - 1
    volatility = df['strategy_return'].std()
    sharpe = (df['strategy_return'].mean() / volatility) * np.sqrt(252) if volatility > 0 else 0

    # Drawdown
    cumulative = (1 + df['strategy_return']).cumprod()
    running_max = cumulative.expanding().max()
    drawdown = (cumulative - running_max) / running_max
    max_drawdown = drawdown.min()

    # Win rate
    wins = (df['strategy_return'] > 0).sum()
    total_trades = (df['signal'] != 'NEUTRAL').sum()
    win_rate = wins / total_trades if total_trades > 0 else 0

    return {
        'total_return': total_return,
        'volatility': volatility,
        'sharpe': sharpe,
        'max_drawdown': max_drawdown,
        'win_rate': win_rate,
        'total_trades': total_trades
    }

def main():
    print("=" * 60)
    print("QUANT TOOL PARAMETER OPTIMIZATION")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    try:
        df = pd.read_csv('vn30_daily_bars.csv')
    except:
        df = pd.read_csv('vn30_5min_bars.csv')

    df['datetime'] = pd.to_datetime(df['datetime'])
    print(f"Loaded {len(df)} bars")
    print(f"Date range: {df['datetime'].min()} to {df['datetime'].max()}")

    # Load quant engine
    print("\nLoading quant equations...")
    engine = QuantSignalEngine()
    signals_df = engine.compute_all_signals(df)
    print(f"Computed {len(signals_df.columns)} equation values")

    # Test different threshold combinations
    print("\nOptimizing thresholds...")
    print("Testing buy_threshold from 0.5 to 0.9")
    print("Testing sell_threshold from 0.5 to 0.9")

    results = []
    best_sharpe = -float('inf')
    best_params = None

    for buy_threshold in np.arange(0.5, 0.95, 0.05):
        for sell_threshold in np.arange(0.5, 0.95, 0.05):
            # Aggregate signals with these thresholds
            aggregator = SignalAggregator(buy_threshold=buy_threshold, sell_threshold=sell_threshold)
            signal_result = aggregator.aggregate(signals_df)

            # Create signal series
            signals = []
            for i in range(len(df)):
                if i < len(signals_df):
                    signals.append(signal_result['signal'])
                else:
                    signals.append('NEUTRAL')

            # Pad if needed
            while len(signals) < len(df):
                signals.append('NEUTRAL')

            # Calculate metrics
            metrics = calculate_metrics(df, signals)

            if metrics:
                results.append({
                    'buy_threshold': buy_threshold,
                    'sell_threshold': sell_threshold,
                    **metrics
                })

                print(f"Buy: {buy_threshold:.2f}, Sell: {sell_threshold:.2f} | "
                      f"Sharpe: {metrics['sharpe']:.3f} | "
                      f"Return: {metrics['total_return']*100:.2f}% | "
                      f"DD: {metrics['max_drawdown']*100:.2f}% | "
                      f"WinRate: {metrics['win_rate']*100:.1f}%")

                if metrics['sharpe'] > best_sharpe:
                    best_sharpe = metrics['sharpe']
                    best_params = (buy_threshold, sell_threshold, metrics)

    # Print best results
    print("\n" + "=" * 60)
    print("OPTIMIZATION RESULTS")
    print("=" * 60)

    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values('sharpe', ascending=False)

    print("\nTop 5 Parameter Combinations (by Sharpe):")
    print(results_df.head(5).to_string(index=False))

    print("\n" + "=" * 60)
    print("BEST PARAMETERS")
    print("=" * 60)
    if best_params:
        buy_th, sell_th, metrics = best_params
        print(f"Buy Threshold: {buy_th:.2f}")
        print(f"Sell Threshold: {sell_th:.2f}")
        print(f"Sharpe Ratio: {metrics['sharpe']:.3f}")
        print(f"Total Return: {metrics['total_return']*100:.2f}%")
        print(f"Max Drawdown: {metrics['max_drawdown']*100:.2f}%")
        print(f"Win Rate: {metrics['win_rate']*100:.1f}%")
        print(f"Total Trades: {metrics['total_trades']}")

    print("\n" + "=" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())
