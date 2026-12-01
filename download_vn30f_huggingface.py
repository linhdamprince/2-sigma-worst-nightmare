"""
Download VN30F1M data from Hugging Face and convert to 5-minute bars
Use streaming to avoid memory issues
"""
from datasets import load_dataset
import pandas as pd
import numpy as np

print("Loading VN30F1M dataset from Hugging Face (streaming mode)...")
print("This may take several minutes...")

# Load dataset in streaming mode
dataset = load_dataset("smtrading/VN30F1M_CSV", split="train", streaming=True)

# Process in batches
batch_size = 50000
all_bars = []
batch = []

print("Processing stream...")
for i, row in enumerate(dataset):
    if i % 50000 == 0:
        print(f"Processed {i} rows...")

    batch.append(row)

    if len(batch) >= batch_size:
        # Convert batch to DataFrame
        df = pd.DataFrame(batch)

        # Parse datetime
        df['datetime'] = pd.to_datetime(df['DateTime'])

        # Rename columns
        df = df.rename(columns={'Price': 'close', 'Volume': 'volume'})

        # Sort and resample
        df = df.sort_values('datetime')
        df = df.set_index('datetime')

        bars = df.resample('5min').agg({
            'close': 'ohlc',
            'volume': 'sum'
        }).dropna()

        # Flatten columns
        bars.columns = ['open', 'high', 'low', 'close', 'volume']
        bars = bars.reset_index()

        all_bars.append(bars)
        batch = []

# Process remaining batch
if batch:
    df = pd.DataFrame(batch)
    df['datetime'] = pd.to_datetime(df['DateTime'])
    df = df.rename(columns={'Price': 'close', 'Volume': 'volume'})
    df = df.sort_values('datetime')
    df = df.set_index('datetime')
    bars = df.resample('5min').agg({
        'close': 'ohlc',
        'volume': 'sum'
    }).dropna()
    bars.columns = ['open', 'high', 'low', 'close', 'volume']
    bars = bars.reset_index()
    all_bars.append(bars)

# Combine all bars
print("Combining all chunks...")
final_bars = pd.concat(all_bars, ignore_index=True)

# Sort by datetime and drop duplicates
final_bars = final_bars.sort_values('datetime').drop_duplicates(subset='datetime')

# Save
print(f"Saving {len(final_bars)} 5-minute bars...")
final_bars.to_csv('vn30f_5min_bars_huggingface.csv', index=False)
print(f"Converted to {len(final_bars)} 5-minute bars")
print(f"Saved to vn30f_5min_bars_huggingface.csv")
print(f"Date range: {final_bars['datetime'].min()} to {final_bars['datetime'].max()}")
