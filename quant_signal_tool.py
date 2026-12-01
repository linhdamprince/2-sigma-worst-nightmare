"""
VN30 Futures Quant Signal Tool
Real-time streaming with 2000 equations for buy/sell signals
"""
from __future__ import annotations

import argparse
import time
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional, Tuple
import numpy as np
import pandas as pd

# Add current directory to path
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from helpers import EPS, sanitize_output


class QuantSignalEngine:
    """Engine to load and run all quant equations."""
    
    def __init__(self):
        self.categories: Dict[str, callable] = {}
        self.load_all_categories()
    
    def load_all_categories(self):
        """Load all 49 build_cat functions using the same approach as test_from_original.py."""
        from test_from_original import extract_all_cat_code, extract_function_from_blocks, create_module_from_code
        
        print("=" * 60)
        print("Loading quant equations from 4 files...")
        print("=" * 60)
        
        all_cat_blocks = []
        for i in range(1, 5):
            file_path = ROOT / f"quant1.{i}.txt"
            print(f"Loading quant1.{i}.txt...")
            
            with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
            
            cat_blocks = extract_all_cat_code(content)
            all_cat_blocks.extend(cat_blocks)
        
        print(f"Extracted {len(all_cat_blocks)} cat code blocks")
        
        # Find all build_cat functions
        import re
        all_content = '\n\n'.join(all_cat_blocks)
        pattern = r'^def (build_cat_\w+)\s*\('
        matches = re.findall(pattern, all_content, re.MULTILINE)
        
        unique_funcs = sorted(set(matches))
        print(f"Found {len(unique_funcs)} functions to load\n")
        
        # Load each function
        for func_name in unique_funcs:
            try:
                func_code = extract_function_from_blocks(all_cat_blocks, func_name)
                if not func_code:
                    print(f"  [FAIL] {func_name}: not found")
                    continue
                
                module = create_module_from_code(func_name, func_code)
                func = getattr(module, func_name)
                self.categories[func_name] = func
                print(f"  [OK] {func_name}")
                
            except Exception as e:
                print(f"  [FAIL] {func_name}: {e}")
        
        print(f"\nLoaded {len(self.categories)} categories successfully")
    
    def _clean_code(self, code: str) -> str:
        """Clean code by removing invalid characters."""
        code = code.replace('\u2013', '-')
        code = re.sub(r'[\uec00-\uecff]', '', code)
        return code
    
    def compute_all_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """Compute signals from all categories."""
        print(f"\nComputing signals from {len(self.categories)} categories...")
        
        all_signals = []
        for cat_name, cat_func in self.categories.items():
            try:
                # Determine correct signature
                import inspect
                sig = inspect.signature(cat_func)
                params = list(sig.parameters.keys())
                
                kwargs = {}
                
                # Common optional params
                if 'n' in params:
                    kwargs['n'] = 20
                if 'index' in params:
                    kwargs['index'] = df.index
                if 'high' in params:
                    kwargs['high'] = df['high']
                if 'low' in params:
                    kwargs['low'] = df['low']
                if 'open_' in params:
                    kwargs['open_'] = df['open']
                if 'session_id' in params:
                    sessions = np.repeat(np.arange(1, 10), len(df) // 9 + 1)[:len(df)]
                    kwargs['session_id'] = pd.Series(sessions, index=df.index)
                
                # Main required arguments - check in order of specificity
                if 'frame' in params:
                    kwargs['frame'] = df
                elif 'r' in params:
                    kwargs['r'] = df['close'].pct_change()
                    if 'returns' in params:
                        kwargs['returns'] = df['close'].pct_change()
                    if 'index' in params:
                        kwargs['index'] = df.index
                    if 'p' in params:
                        kwargs['p'] = df['close']
                    if 'v' in params:
                        kwargs['v'] = df['volume']
                elif 'p' in params:
                    kwargs['p'] = df['close']
                    if 'v' in params:
                        kwargs['v'] = df['volume']
                    if 'o' in params:
                        kwargs['o'] = df['open']
                    if 'h' in params:
                        kwargs['h'] = df['high']
                    if 'l' in params:
                        kwargs['l'] = df['low']
                elif 'close' in params:
                    kwargs['close'] = df['close']
                    if 'volume' in params:
                        kwargs['volume'] = df['volume']
                    if 'returns' in params:
                        kwargs['returns'] = df['close'].pct_change()
                elif 'volume' in params:
                    kwargs['volume'] = df['volume']
                    if 'returns' in params:
                        kwargs['returns'] = df['close'].pct_change()
                    if 'close' in params:
                        kwargs['close'] = df['close']
                elif 'returns' in params:
                    kwargs['returns'] = df['close'].pct_change()
                else:
                    print(f"  [SKIP] {cat_name}: unknown signature")
                    continue
                
                result = cat_func(**kwargs)
                all_signals.append(result)
                
            except Exception as e:
                print(f"  [ERROR] {cat_name}: {e}")
        
        if all_signals:
            combined = pd.concat(all_signals, axis=1)
            return combined
        return pd.DataFrame()


class SignalAggregator:
    """Aggregate signals from all equations using majority vote."""
    
    def __init__(self, buy_threshold: float = 0.5, sell_threshold: float = 0.5):
        self.buy_threshold = buy_threshold
        self.sell_threshold = sell_threshold
    
    def aggregate(self, signals_df: pd.DataFrame) -> Dict[str, any]:
        """
        Aggregate signals using majority vote.
        
        Each equation produces a value. We interpret:
        - Positive values -> Buy signal
        - Negative values -> Sell signal
        - Near zero -> Neutral
        """
        if signals_df.empty:
            return {"signal": "NEUTRAL", "buy_votes": 0, "sell_votes": 0, "total": 0}
        
        # Count buy/sell votes
        buy_votes = (signals_df > 0).sum().sum()
        sell_votes = (signals_df < 0).sum().sum()
        total = buy_votes + sell_votes
        
        if total == 0:
            return {"signal": "NEUTRAL", "buy_votes": 0, "sell_votes": 0, "total": 0}
        
        buy_ratio = buy_votes / total
        sell_ratio = sell_votes / total
        
        # Determine final signal
        if buy_ratio >= self.buy_threshold:
            signal = "BUY"
        elif sell_ratio >= self.sell_threshold:
            signal = "SELL"
        else:
            signal = "NEUTRAL"
        
        return {
            "signal": signal,
            "buy_votes": int(buy_votes),
            "sell_votes": int(sell_votes),
            "total": int(total),
            "buy_ratio": buy_ratio,
            "sell_ratio": sell_ratio
        }


class DataConnector:
    """Base class for data connectors (modular design)."""
    
    def get_realtime_data(self) -> Optional[pd.DataFrame]:
        """Get latest OHLCV data. Override in subclasses."""
        raise NotImplementedError
    
    def start_streaming(self, callback):
        """Start streaming data. Override in subclasses."""
        raise NotImplementedError


class MockDataConnector(DataConnector):
    """Mock connector for testing with synthetic data."""
    
    def __init__(self, n_bars: int = 100):
        self.n_bars = n_bars
        self.current_bar = 0
        self.data = self._generate_initial_data()
    
    def _generate_initial_data(self) -> pd.DataFrame:
        """Generate initial synthetic VN30 data."""
        rng = np.random.default_rng(42)
        n = self.n_bars
        
        steps = rng.normal(loc=0.0, scale=1.5, size=n)
        close = 1300.0 + np.cumsum(steps)
        open_ = np.roll(close, 1)
        open_[0] = 1300.0
        spread_up = rng.uniform(0.2, 2.5, size=n)
        spread_dn = rng.uniform(0.2, 2.5, size=n)
        high = np.maximum(open_, close) + spread_up
        low = np.minimum(open_, close) - spread_dn
        volume = rng.integers(500, 5000, size=n).astype(float)
        
        timestamps = pd.date_range("2026-11-26 09:00:00", periods=n, freq="5min")
        
        return pd.DataFrame({
            "datetime": timestamps,
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "volume": volume,
        })
    
    def get_realtime_data(self) -> Optional[pd.DataFrame]:
        """Get latest data (simulate streaming)."""
        if self.current_bar >= len(self.data):
            # Generate new bar
            rng = np.random.default_rng(self.current_bar)
            last_close = self.data.iloc[-1]['close']
            step = rng.normal(0, 1.5)
            new_close = last_close + step
            new_open = last_close
            spread = rng.uniform(0.2, 2.5)
            new_high = max(new_open, new_close) + spread
            new_low = min(new_open, new_close) - spread
            new_volume = rng.integers(500, 5000)
            new_time = self.data.iloc[-1]['datetime'] + pd.Timedelta(minutes=5)
            
            new_row = pd.DataFrame({
                "datetime": [new_time],
                "open": [new_open],
                "high": [new_high],
                "low": [new_low],
                "close": [new_close],
                "volume": [new_volume],
            })
            
            self.data = pd.concat([self.data, new_row], ignore_index=True)
            self.data = self.data.tail(self.n_bars).reset_index(drop=True)
        
        self.current_bar += 1
        return self.data.copy()
    
    def start_streaming(self, callback, interval: float = 5.0):
        """Start mock streaming."""
        print(f"Starting mock data stream (interval: {interval}s)...")
        print("Press Ctrl+C to stop\n")
        
        try:
            while True:
                data = self.get_realtime_data()
                if data is not None:
                    callback(data)
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n\nStopped streaming.")


def print_signal_summary(aggregated: Dict, latest_price: float):
    """Print signal summary to console."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"\n{'='*60}")
    print(f"VN30 Futures Signal - {timestamp}")
    print(f"{'='*60}")
    print(f"Latest Price: {latest_price:.2f}")
    print(f"\nSignal Aggregation (Majority Vote):")
    if aggregated['total'] > 0:
        print(f"  BUY votes:    {aggregated['buy_votes']} ({aggregated['buy_ratio']*100:.1f}%)")
        print(f"  SELL votes:   {aggregated['sell_votes']} ({aggregated['sell_ratio']*100:.1f}%)")
        print(f"  Total votes:  {aggregated['total']}")
    else:
        print(f"  No signals available")
    print(f"\n>>> FINAL SIGNAL: {aggregated['signal']} <<<")
    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description="VN30 Futures Quant Signal Tool")
    parser.add_argument("--mode", choices=["mock", "csv", "web", "api"], default="mock",
                        help="Data source mode")
    parser.add_argument("--interval", type=float, default=60.0,
                        help="Update interval in seconds")
    parser.add_argument("--buy-threshold", type=float, default=0.5,
                        help="Buy threshold (0.0-1.0)")
    parser.add_argument("--sell-threshold", type=float, default=0.5,
                        help="Sell threshold (0.0-1.0)")
    parser.add_argument("--file-path", type=str, default="vn30_data.csv",
                        help="CSV file path (for csv mode)")
    parser.add_argument("--web-source", type=str, default="vndirect",
                        choices=["vndirect", "cafef", "investing"],
                        help="Web scraping source (for web mode)")
    
    args = parser.parse_args()
    
    print("\n" + "="*60)
    print("VN30 FUTURES QUANT SIGNAL TOOL")
    print("="*60)
    print(f"Mode: {args.mode}")
    if args.mode == "web":
        print(f"Web source: {args.web_source}")
    print(f"Update interval: {args.interval}s")
    print(f"Buy threshold: {args.buy_threshold*100}%")
    print(f"Sell threshold: {args.sell_threshold*100}%")
    print("="*60 + "\n")
    
    # Initialize components
    engine = QuantSignalEngine()
    aggregator = SignalAggregator(
        buy_threshold=args.buy_threshold,
        sell_threshold=args.sell_threshold
    )
    
    # Choose data connector
    if args.mode == "mock":
        connector = MockDataConnector(n_bars=100)
    elif args.mode == "csv":
        from data_connectors import CSVConnector
        connector = CSVConnector(file_path=args.file_path)
    elif args.mode == "web":
        from data_connectors import WebScrapingConnector
        connector = WebScrapingConnector(source=args.web_source)
    elif args.mode == "api":
        from data_connectors import VNDXConnector
        connector = VNDXConnector()
    else:
        print("ERROR: Invalid mode")
        return 1
    
    # Define callback for new data
    def on_new_data(df: pd.DataFrame):
        latest_price = df.iloc[-1]['close']
        
        # Compute all signals
        signals_df = engine.compute_all_signals(df)
        
        # Aggregate signals
        aggregated = aggregator.aggregate(signals_df)
        
        # Print summary
        print_signal_summary(aggregated, latest_price)
    
    # Start streaming
    connector.start_streaming(on_new_data, interval=args.interval)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
