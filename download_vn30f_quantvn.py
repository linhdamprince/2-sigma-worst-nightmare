"""
Simple QuantVN API test with your API key
"""
import quantvn

API_KEY = "Ia2XiEZjgEWm2MWNQ9W652IvIZQvTxWmkKn5VCMWYaeKvWRq1NvWS9k9mFIUYDWlWXk0UtboWRd0R6SJSZlXGmmIW3JIhGTNtiy8Q1FreiC1iWZZkaBzSEbwYW1si2t"

print("Testing QuantVN API patterns...")

# Pattern 1: Try different client init methods
try:
    client = quantvn.client(API_KEY)
    print(f"Client type: {type(client)}")
    if callable(client):
        result = client("VN30F1M", start="2024-01-01", end="2026-11-27", interval="5m")
        print(f"Result: {len(result)} rows")
        result.to_csv("vn30f_5min_bars.csv", index=False)
        print("SUCCESS - saved to vn30f_5min_bars.csv")
except Exception as e:
    print(f"Pattern 1 failed: {e}")

# Pattern 2: Try without API key
try:
    result = quantvn.get_futures("VN30F1M", start="2024-01-01", end="2026-11-27", interval="5m")
    print(f"Pattern 2: {len(result)} rows")
    result.to_csv("vn30f_5min_bars.csv", index=False)
    print("SUCCESS - saved to vn30f_5min_bars.csv")
except Exception as e:
    print(f"Pattern 2 failed: {e}")
