"""
Download VN30 data using vietfin library
"""
from vietfin import vf
import pandas as pd

print("Downloading VN30 historical data from TCBS...")

# Download VN30 index historical data
df = vf.index.price.historical(symbol="vn30", start_date="2020-01-01", end_date="2026-11-26", interval="1d")

print(f"Downloaded {len(df)} rows")
print(f"Columns: {df.columns.tolist()}")
print(f"Sample data:\n{df.head()}")

# Rename columns to match tool format
df = df.rename(columns={
    'date': 'datetime',
    'open': 'open',
    'high': 'high',
    'low': 'low',
    'close': 'close',
    'volume': 'volume'
})

# Select needed columns
df = df[['datetime', 'open', 'high', 'low', 'close', 'volume']]

# Save
df.to_csv('vn30_daily_vietfin.csv', index=False)
print(f"Saved to vn30_daily_vietfin.csv")
print(f"Date range: {df['datetime'].min()} to {df['datetime'].max()}")
