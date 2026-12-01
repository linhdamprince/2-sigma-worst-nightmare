"""
Data Connectors for VN30 Futures
Multiple options for data sources
"""
from __future__ import annotations

import pandas as pd
import numpy as np
from typing import Optional, Callable
from abc import ABC, abstractmethod
from datetime import datetime
import time


class DataConnector(ABC):
    """Base class for data connectors."""
    
    @abstractmethod
    def get_latest_data(self) -> Optional[pd.DataFrame]:
        """Get latest OHLCV data."""
        pass
    
    @abstractmethod
    def start_streaming(self, callback: Callable, interval: float = 5.0):
        """Start streaming data."""
        pass


class VNDXConnector(DataConnector):
    """
    VNDX Exchange Connector.
    
    Note: VNDX doesn't have public API for retail. 
    Options:
    1. Use broker's API (SSI, VPS, VCSC, etc.)
    2. Use data vendor API (Bloomberg, Reuters, etc.)
    3. Web scraping (if allowed)
    4. Manual CSV import
    
    This is a template - modify according to your actual data source.
    """
    
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        self.api_key = api_key
        self.api_secret = api_secret
        self.last_data = None
    
    def get_latest_data(self) -> Optional[pd.DataFrame]:
        """
        Get latest VN30 futures data from VNDX.
        
        TODO: Implement based on your actual access method:
        - If you have broker API: use their SDK
        - If you have data vendor: use their API
        - If you have web access: use requests/selenium
        """
        # Placeholder - replace with actual implementation
        print("[WARNING] VNDX connector not implemented - using mock data")
        return self._get_mock_data()
    
    def _get_mock_data(self) -> pd.DataFrame:
        """Generate mock data for testing."""
        rng = np.random.default_rng(int(time.time()))
        n = 100
        
        steps = rng.normal(0, 1.5, n)
        close = 1300.0 + np.cumsum(steps)
        open_ = np.roll(close, 1)
        open_[0] = 1300.0
        spread = rng.uniform(0.2, 2.5, n)
        high = np.maximum(open_, close) + spread
        low = np.minimum(open_, close) - spread
        volume = rng.integers(500, 5000, n).astype(float)
        
        timestamps = pd.date_range(datetime.now(), periods=n, freq="5min")
        
        return pd.DataFrame({
            "datetime": timestamps,
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "volume": volume,
        })
    
    def start_streaming(self, callback: Callable, interval: float = 5.0):
        """Start streaming - replace with actual WebSocket/polling."""
        print(f"[WARNING] VNDX streaming not implemented - using mock polling")
        
        try:
            while True:
                data = self.get_latest_data()
                if data is not None:
                    callback(data)
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\nStopped streaming.")


class CSVConnector(DataConnector):
    """Connector for CSV/Excel file data."""
    
    def __init__(self, file_path: str, refresh_interval: int = 60):
        self.file_path = file_path
        self.refresh_interval = refresh_interval
        self.last_modified = 0
    
    def get_latest_data(self) -> Optional[pd.DataFrame]:
        """Read latest data from CSV file."""
        try:
            if self.file_path.endswith('.csv'):
                df = pd.read_csv(self.file_path)
            elif self.file_path.endswith('.xlsx') or self.file_path.endswith('.xls'):
                df = pd.read_excel(self.file_path)
            else:
                print(f"[ERROR] Unsupported file format: {self.file_path}")
                return None
            
            # Ensure datetime column
            if 'datetime' in df.columns:
                df['datetime'] = pd.to_datetime(df['datetime'])
            elif 'date' in df.columns:
                df['datetime'] = pd.to_datetime(df['date'])
            
            # Ensure required columns
            required = ['open', 'high', 'low', 'close', 'volume']
            if not all(col in df.columns for col in required):
                print(f"[ERROR] Missing required columns: {required}")
                return None
            
            return df.tail(100)  # Return last 100 bars
            
        except Exception as e:
            print(f"[ERROR] Failed to read CSV: {e}")
            return None
    
    def start_streaming(self, callback: Callable, interval: float = 5.0):
        """Poll CSV file for changes."""
        print(f"Starting CSV polling (interval: {interval}s)...")
        print("Press Ctrl+C to stop\n")
        
        try:
            while True:
                data = self.get_latest_data()
                if data is not None:
                    callback(data)
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\nStopped streaming.")


class BrokerAPIConnector(DataConnector):
    """
    Generic Broker API Connector.
    
    Modify this to work with your specific broker (SSI, VPS, VCSC, etc.)
    """
    
    def __init__(self, broker: str, api_key: str, api_secret: str):
        self.broker = broker
        self.api_key = api_key
        self.api_secret = api_secret
    
    def get_latest_data(self) -> Optional[pd.DataFrame]:
        """
        Get data from broker API.
        
        TODO: Implement based on your broker's API documentation
        Examples:
        - SSI: https://ssi.com.vn/api-documentation
        - VPS: https://vps.com.vn/api
        - VCSC: https://vcsc.com.vn/api
        """
        print(f"[INFO] {self.broker} API connector - implement based on broker docs")
        return None
    
    def start_streaming(self, callback: Callable, interval: float = 5.0):
        """Start streaming via broker WebSocket."""
        print(f"[INFO] {self.broker} WebSocket - implement based on broker docs")


class WebScrapingConnector(DataConnector):
    """
    Web scraping connector for VN30 futures data.
    
    Targets: VNDirect.com.vn, CafeF.vn, Investing.com
    
    WARNING: 
    - Check terms of service before using
    - Add delays to respect server
    - For personal/educational use only
    """
    
    def __init__(self, source: str = "vndirect"):
        """
        Args:
            source: 'vndirect', 'cafef', 'investing'
        """
        self.source = source.lower()
        self.urls = {
            'vndirect': 'https://vndirect.com.vn/vn30-index',
            'cafef': 'https://s.cafef.vn/Ajax/Crawl/ChartData/VC030100F-2',
            'investing': 'https://www.investing.com/commodities/vn30-futures'
        }
        self.url = self.urls.get(self.source)
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def get_latest_data(self) -> Optional[pd.DataFrame]:
        """Scrape data from website."""
        try:
            import requests
            from bs4 import BeautifulSoup
            import time
            
            print(f"[INFO] Scraping from {self.source}...")
            
            if self.source == 'vndirect':
                return self._scrape_vndirect()
            elif self.source == 'cafef':
                return self._scrape_cafef()
            elif self.source == 'investing':
                return self._scrape_investing()
            else:
                print(f"[ERROR] Unknown source: {self.source}")
                return None
                
        except ImportError:
            print("[ERROR] Required packages not installed. Run: pip install requests beautifulsoup4")
            return None
        except Exception as e:
            print(f"[ERROR] Scraping failed: {e}")
            return None
    
    def _scrape_vndirect(self) -> Optional[pd.DataFrame]:
        """Scrape from VNDirect."""
        import requests
        import time
        
        try:
            # VNDirect uses JavaScript to load data, so we need to check their API
            # This is a placeholder - VNDirect might require Selenium/Puppeteer
            print("[INFO] VNDirect uses dynamic content - attempting API endpoint...")
            
            # Try to find API endpoint (common pattern: /api/chart)
            api_url = "https://vndirect.com.vn/ajax/Chart/Future"
            params = {
                'symbol': 'VN30F1M',
                'resolution': '5',
                'from': int(time.time() - 86400),  # Last 24 hours
                'to': int(time.time())
            }
            
            response = requests.get(api_url, params=params, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                # Parse JSON response and convert to DataFrame
                # This depends on actual API response structure
                return self._parse_json_response(data)
            else:
                print(f"[WARNING] API request failed: {response.status_code}")
                return self._get_fallback_data()
                
        except Exception as e:
            print(f"[ERROR] VNDirect scraping failed: {e}")
            return self._get_fallback_data()
    
    def _scrape_cafef(self) -> Optional[pd.DataFrame]:
        """Scrape from CafeF."""
        import requests
        
        try:
            # CafeF has a JSON API endpoint
            response = requests.get(self.url, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return self._parse_cafef_json(data)
            else:
                print(f"[WARNING] CafeF request failed: {response.status_code}")
                return self._get_fallback_data()
                
        except Exception as e:
            print(f"[ERROR] CafeF scraping failed: {e}")
            return self._get_fallback_data()
    
    def _scrape_investing(self) -> Optional[pd.DataFrame]:
        """Scrape from Investing.com."""
        import requests
        from bs4 import BeautifulSoup
        
        try:
            response = requests.get(self.url, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                # Investing.com uses dynamic charts - may need their API
                print("[INFO] Investing.com uses dynamic charts - try API endpoint")
                return self._get_fallback_data()
            else:
                print(f"[WARNING] Investing.com request failed: {response.status_code}")
                return self._get_fallback_data()
                
        except Exception as e:
            print(f"[ERROR] Investing.com scraping failed: {e}")
            return self._get_fallback_data()
    
    def _parse_json_response(self, data: dict) -> Optional[pd.DataFrame]:
        """Parse JSON response from API."""
        # This depends on actual API structure
        # Placeholder - implement based on actual response
        print("[INFO] Parsing JSON response - implement based on actual structure")
        return self._get_fallback_data()
    
    def _parse_cafef_json(self, data: dict) -> Optional[pd.DataFrame]:
        """Parse CafeF JSON response."""
        try:
            # CafeF returns data in format: [[timestamp, o, h, l, c, v], ...]
            if isinstance(data, list) and len(data) > 0:
                df = pd.DataFrame(data, columns=['datetime', 'open', 'high', 'low', 'close', 'volume'])
                df['datetime'] = pd.to_datetime(df['datetime'], unit='ms')
                return df.tail(100)
            return None
        except Exception as e:
            print(f"[ERROR] Failed to parse CafeF data: {e}")
            return None
    
    def _get_fallback_data(self) -> Optional[pd.DataFrame]:
        """Generate mock data when scraping fails."""
        print("[INFO] Using fallback mock data")
        rng = np.random.default_rng(int(time.time()))
        n = 100
        
        steps = rng.normal(0, 1.5, n)
        close = 1300.0 + np.cumsum(steps)
        open_ = np.roll(close, 1)
        open_[0] = 1300.0
        spread = rng.uniform(0.2, 2.5, n)
        high = np.maximum(open_, close) + spread
        low = np.minimum(open_, close) - spread
        volume = rng.integers(500, 5000, n).astype(float)
        
        timestamps = pd.date_range(datetime.now(), periods=n, freq="5min")
        
        return pd.DataFrame({
            "datetime": timestamps,
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "volume": volume,
        })
    
    def start_streaming(self, callback: Callable, interval: float = 60.0):
        """Poll website for updates."""
        print(f"Starting web scraping from {self.source} (interval: {interval}s)...")
        print("Press Ctrl+C to stop\n")
        
        try:
            while True:
                data = self.get_latest_data()
                if data is not None:
                    callback(data)
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\nStopped streaming.")


def get_connector(source: str, **kwargs) -> DataConnector:
    """
    Factory function to get the appropriate connector.
    
    Args:
        source: 'vndx', 'csv', 'broker', 'web', 'mock'
        **kwargs: Additional args for specific connectors
    
    Returns:
        DataConnector instance
    """
    source = source.lower()
    
    if source == 'vndx':
        return VNDXConnector(
            api_key=kwargs.get('api_key'),
            api_secret=kwargs.get('api_secret')
        )
    elif source == 'csv':
        return CSVConnector(
            file_path=kwargs.get('file_path', 'vn30_data.csv'),
            refresh_interval=kwargs.get('refresh_interval', 60)
        )
    elif source == 'broker':
        return BrokerAPIConnector(
            broker=kwargs.get('broker', 'SSI'),
            api_key=kwargs.get('api_key'),
            api_secret=kwargs.get('api_secret')
        )
    elif source == 'web':
        return WebScrapingConnector(
            url=kwargs.get('url', 'https://finance.vndirect.com.vn/vn30-index')
        )
    elif source == 'mock':
        from quant_signal_tool import MockDataConnector
        return MockDataConnector(n_bars=kwargs.get('n_bars', 100))
    else:
        raise ValueError(f"Unknown source: {source}")


# Example usage:
if __name__ == "__main__":
    # Test CSV connector
    print("Testing CSV connector...")
    csv_conn = CSVConnector("vn30_data.csv")
    data = csv_conn.get_latest_data()
    if data is not None:
        print(f"Got {len(data)} bars from CSV")
    
    # Test VNDX connector (mock)
    print("\nTesting VNDX connector...")
    vndx_conn = VNDXConnector()
    data = vndx_conn.get_latest_data()
    if data is not None:
        print(f"Got {len(data)} bars from VNDX (mock)")
