"""
VN30 Futures Quant Signal Tool - Simple Version (Run Once)
"""
from __future__ import annotations

import sys
from pathlib import Path
from datetime import datetime
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quant_signal_tool import QuantSignalEngine, SignalAggregator, MockDataConnector


def main():
    print("=" * 60)
    print("VN30 FUTURES QUANT SIGNAL TOOL - SIMPLE MODE")
    print("=" * 60)
    
    # Load engine
    print("\nLoading quant equations...")
    engine = QuantSignalEngine()
    print(f"Loaded {len(engine.categories)} categories")
    
    # Load real data from CSV
    print("\nLoading VN30 data from CSV...")
    df = pd.read_csv('vn30_5min_bars.csv')
    df['datetime'] = pd.to_datetime(df['datetime'])
    latest_price = df.iloc[-1]['close']
    print(f"Loaded {len(df)} bars")
    print(f"Date range: {df['datetime'].min()} to {df['datetime'].max()}")
    print(f"Latest price: {latest_price:.2f}")
    
    # Compute signals
    print("\nComputing signals from all equations...")
    signals_df = engine.compute_all_signals(df)
    print(f"Computed {signals_df.shape[1]} equation values across {len(df)} bars")
    
    # Aggregate
    print("\nAggregating signals (Majority Vote)...")
    aggregator = SignalAggregator(buy_threshold=0.5, sell_threshold=0.5)
    aggregated = aggregator.aggregate(signals_df)
    
    # Print result
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n{'='*60}")
    print(f"VN30 Futures Signal - {timestamp}")
    print(f"{'='*60}")
    print(f"Latest Price: {latest_price:.2f}")
    print(f"\nSignal Aggregation (Majority Vote):")
    print(f"  BUY votes:    {aggregated['buy_votes']} ({aggregated['buy_ratio']*100:.1f}%)")
    print(f"  SELL votes:   {aggregated['sell_votes']} ({aggregated['sell_ratio']*100:.1f}%)")
    print(f"  Total votes:  {aggregated['total']}")
    print(f"\n>>> FINAL SIGNAL: {aggregated['signal']} <<<")
    print(f"{'='*60}\n")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
