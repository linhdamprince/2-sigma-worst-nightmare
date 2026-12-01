import requests
import time
import pandas as pd
from datetime import datetime, timedelta

url = "https://services.entrade.com.vn/chart-api/v2/ohlcs/derivative"

headers = {
    "Origin": "https://banggia.dnse.com.vn",
    "Referer": "https://banggia.dnse.com.vn/",
    "User-Agent": "Mozilla/5.0"
}

def download_vn30f5m(start_date, end_date):
    """Download VN30F1M 5-minute data from start_date to end_date"""
    all_data = []
    current_from = int(datetime.strptime(start_date, "%Y-%m-%d").timestamp())
    end_timestamp = int(datetime.strptime(end_date, "%Y-%m-%d").timestamp())

    print(f"Downloading VN30F1M 5-minute data from {start_date} to {end_date}...")

    while current_from < end_timestamp:
        # Request 90 days at a time to avoid hitting limits
        current_to = min(current_from + 86400 * 90, end_timestamp)

        params = {
            "symbol": "VN30F1M",
            "resolution": 5,
            "from": current_from,
            "to": current_to
        }

        try:
            r = requests.get(url, params=params, headers=headers, timeout=30)
            r.raise_for_status()
            data = r.json()

            if not data.get("t") or len(data["t"]) == 0:
                print(f"No data for period {current_from} to {current_to}")
                break

            df = pd.DataFrame({
                "timestamp": data["t"],
                "open": data["o"],
                "high": data["h"],
                "low": data["l"],
                "close": data["c"],
                "volume": data["v"]
            })

            all_data.append(df)
            print(f"Downloaded {len(df)} bars from {datetime.fromtimestamp(current_from)} to {datetime.fromtimestamp(current_to)}")

            # Use nextTime if available, otherwise move to next period
            if "nextTime" in data and data["nextTime"]:
                current_from = data["nextTime"]
            else:
                current_from = current_to

            time.sleep(0.5)  # Rate limiting

        except Exception as e:
            print(f"Error downloading period {current_from} to {current_to}: {e}")
            break

    if all_data:
        result = pd.concat(all_data, ignore_index=True)
        result["timestamp"] = pd.to_datetime(result["timestamp"], unit="s")
        result = result.sort_values("timestamp").drop_duplicates()
        return result
    else:
        return pd.DataFrame()

# Download from 2023-01-01 to 2026-11-27
df = download_vn30f5m("2023-01-01", "2026-11-27")

if not df.empty:
    df.to_csv("VN30F1M_5m.csv", index=False)
    print(f"\nTotal bars downloaded: {len(df)}")
    print(f"Date range: {df['timestamp'].min()} to {df['timestamp'].max()}")
    print(df.head())
    print(df.tail())
    print("Saved to VN30F1M_5m.csv")
else:
    print("No data downloaded")
