"""
Benchmark script for VN30 Futures Quant Signal Tool
Compare tool signals against standard industry benchmarks
Based on algotrade-education research and industry metrics
"""
from __future__ import annotations

import pandas as pd
import numpy as np
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quant_signal_tool import QuantSignalEngine, SignalAggregator


class BenchmarkEngine:
    """Benchmark engine to compare against industry-standard metrics."""

    # Industry benchmarks from algotrade-education VN30F research
    INDUSTRY_BENCHMARKS = {
        'mommean_in_sample': {
            'hpr': 0.2874,  # 28.74%
            'max_dd': -0.0753,  # -7.53%
            'sharpe': 0.421,
            'sortino': -0.856,
        },
        'mommean_out_sample': {
            'hpr': 0.6453,  # 64.53%
            'max_dd': -0.1003,  # -10.03%
            'sharpe': 0.871,
            'sortino': -0.722,
        },
        'meanreversion_in_sample': {
            'net_pnl': 0.3773,  # +37.73%
            'win_rate': 0.2410,  # 24.10%
            'sharpe': 0.92,
            'sortino': 3.52,
            'max_dd': -0.0837,  # -8.37%
        },
        'meanreversion_out_sample': {
            'net_pnl': 0.109,  # +10.9%
            'sharpe': 0.52,
        },
    }

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.metrics = {}
        self.compute_metrics()

    def compute_metrics(self):
        """Compute industry-standard performance metrics."""
        # Ensure datetime is index
        if 'datetime' in self.df.columns:
            self.df = self.df.set_index('datetime')

        price = self.df['close']

        # 1. Returns
        self.metrics['returns'] = price.pct_change()
        self.metrics['total_return'] = (price.iloc[-1] / price.iloc[0]) - 1

        # 2. Volatility (daily, not annualized)
        self.metrics['volatility'] = self.metrics['returns'].std()

        # 3. Maximum Drawdown
        cumulative = (1 + self.metrics['returns']).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        self.metrics['max_drawdown'] = drawdown.min()

        # 4. Sharpe Ratio (annualized, 252 trading days)
        mean_return = self.metrics['returns'].mean()
        std_return = self.metrics['returns'].std()
        if std_return > 0:
            self.metrics['sharpe'] = (mean_return / std_return) * np.sqrt(252)
        else:
            self.metrics['sharpe'] = 0

        # 5. Sortino Ratio (downside volatility only)
        downside_returns = self.metrics['returns'][self.metrics['returns'] < 0]
        if len(downside_returns) > 0:
            downside_std = downside_returns.std()
            if downside_std > 0:
                self.metrics['sortino'] = (mean_return / downside_std) * np.sqrt(252)
            else:
                self.metrics['sortino'] = 0
        else:
            self.metrics['sortino'] = 0

        # 6. Calmar Ratio (CAGR / max drawdown)
        # Approximate CAGR
        n_days = len(self.df)
        if n_days > 0 and self.metrics['max_drawdown'] != 0:
            cagr = (1 + self.metrics['total_return']) ** (252 / n_days) - 1
            self.metrics['calmar'] = cagr / abs(self.metrics['max_drawdown'])
        else:
            self.metrics['calmar'] = 0

        # 7. Recovery Factor (total return / max drawdown)
        if self.metrics['max_drawdown'] != 0:
            self.metrics['recovery_factor'] = self.metrics['total_return'] / abs(self.metrics['max_drawdown'])
        else:
            self.metrics['recovery_factor'] = 0

    def compare_with_industry(self) -> dict:
        """Compare metrics against industry benchmarks."""
        comparison = {}

        for name, benchmark in self.INDUSTRY_BENCHMARKS.items():
            comparison[name] = {}

            if 'sharpe' in benchmark:
                comparison[name]['sharpe_diff'] = self.metrics['sharpe'] - benchmark['sharpe']
            if 'sortino' in benchmark:
                comparison[name]['sortino_diff'] = self.metrics['sortino'] - benchmark['sortino']
            if 'max_dd' in benchmark:
                comparison[name]['max_dd_diff'] = self.metrics['max_drawdown'] - benchmark['max_dd']

        return comparison


def main():
    print("=" * 60)
    print("VN30 FUTURES QUANT SIGNAL BENCHMARK")
    print("Industry-standard metrics comparison")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    # Try to use VN30 Index data from user's file
    try:
        df = pd.read_csv('vn30_daily_bars.csv')
        print("Using VN30 daily bars (from user's VN30_index.csv)")
    except:
        print("vn30_daily_bars.csv not found, using vn30_5min_bars.csv")
        df = pd.read_csv('vn30_5min_bars.csv')

    df['datetime'] = pd.to_datetime(df['datetime'])
    latest_price = df.iloc[-1]['close']
    print(f"Loaded {len(df)} bars")
    print(f"Date range: {df['datetime'].min()} to {df['datetime'].max()}")
    print(f"Latest price: {latest_price:.2f}")

    # Compute quant signals
    print("\nComputing quant signals (2000 equations)...")
    engine = QuantSignalEngine()
    signals_df = engine.compute_all_signals(df)
    aggregator = SignalAggregator()
    quant_signal = aggregator.aggregate(signals_df)

    # Compute metrics
    print("\nComputing performance metrics...")
    benchmark = BenchmarkEngine(df)
    comparison = benchmark.compare_with_industry()

    # Print comparison
    print("\n" + "=" * 60)
    print("QUANT TOOL SIGNAL (2000 equations)")
    print("=" * 60)
    print(f"Signal: {quant_signal['signal']}")
    print(f"Buy votes: {quant_signal['buy_votes']} ({quant_signal['buy_ratio']*100:.1f}%)")
    print(f"Sell votes: {quant_signal['sell_votes']} ({quant_signal['sell_ratio']*100:.1f}%)")

    print("\n" + "=" * 60)
    print("PERFORMANCE METRICS")
    print("=" * 60)
    print(f"Total Return: {benchmark.metrics['total_return']*100:.2f}%")
    print(f"Volatility: {benchmark.metrics['volatility']*100:.2f}%")
    print(f"Max Drawdown: {benchmark.metrics['max_drawdown']*100:.2f}%")
    print(f"Sharpe Ratio: {benchmark.metrics['sharpe']:.3f}")
    print(f"Sortino Ratio: {benchmark.metrics['sortino']:.3f}")
    print(f"Calmar Ratio: {benchmark.metrics['calmar']:.3f}")
    print(f"Recovery Factor: {benchmark.metrics['recovery_factor']:.3f}")

    print("\n" + "=" * 60)
    print("INDUSTRY BENCHMARK COMPARISON")
    print("(Based on algotrade-education VN30F research)")
    print("=" * 60)

    for name, comp in comparison.items():
        print(f"\n{name.upper().replace('_', ' ')}:")
        if 'sharpe_diff' in comp:
            icon = "[+]" if comp['sharpe_diff'] > 0 else "[-]"
            print(f"  {icon} Sharpe: {comp['sharpe_diff']:+.3f}")
        if 'sortino_diff' in comp:
            icon = "[+]" if comp['sortino_diff'] > 0 else "[-]"
            print(f"  {icon} Sortino: {comp['sortino_diff']:+.3f}")
        if 'max_dd_diff' in comp:
            icon = "[+]" if comp['max_dd_diff'] < 0 else "[-]"  # Lower drawdown is better
            print(f"  {icon} Max DD: {comp['max_dd_diff']*100:+.2f}%")

    print("\n" + "=" * 60)
    print("ASSESSMENT")
    print("=" * 60)

    # Data adequacy check
    if len(df) < 1000:
        print("[!] WARNING: Only {} bars available.".format(len(df)))
        print("    Industry benchmarks require 1000+ bars for reliable metrics.")
    else:
        print("[OK] Sufficient data for reliable benchmarking")

    # Sharpe assessment
    if benchmark.metrics['sharpe'] > 1.0:
        print("[OK] Sharpe > 1.0: Good risk-adjusted performance")
    elif benchmark.metrics['sharpe'] > 0.5:
        print("[INFO] Sharpe 0.5-1.0: Moderate performance")
    else:
        print("[!] Sharpe < 0.5: Poor risk-adjusted performance")

    # Sortino assessment
    if benchmark.metrics['sortino'] > 1.0:
        print("[OK] Sortino > 1.0: Downside risk well controlled")
    elif benchmark.metrics['sortino'] > 0:
        print("[INFO] Sortino > 0: Some downside protection")
    else:
        print("[!] Sortino < 0: Negative downside-adjusted returns")

    # Drawdown assessment
    if abs(benchmark.metrics['max_drawdown']) < 0.05:
        print("[OK] Max DD < 5%: Low drawdown risk")
    elif abs(benchmark.metrics['max_drawdown']) < 0.10:
        print("[INFO] Max DD 5-10%: Moderate drawdown")
    else:
        print("[!] Max DD > 10%: High drawdown risk")

    print("\n" + "=" * 60)
    print("RECOMMENDATION")
    print("=" * 60)
    print("NOTE: Using VN30 Index data (not VN30 Futures)")
    print("For futures-specific benchmarking:")
    print("1. Export VN30F tick data from SSI when account is fixed")
    print("2. Convert to 5-minute bars")
    print("3. Re-run benchmark with futures data")
    print("4. Compare metrics against industry benchmarks")

    print("\n" + "=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
