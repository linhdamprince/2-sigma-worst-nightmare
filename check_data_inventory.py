"""
Check all available data files
"""
import pandas as pd
import os

files = [
    'VN30F1M_1m.csv',
    'VN30F1M_5m.csv',
    'VN30F1M_5m_test.csv',
    'vn30_5min_bars.csv',
    'vn30_daily_bars.csv',
    'vn30f_raw_huggingface.csv'
]

print('DATA INVENTORY:')
print('='*80)

for f in files:
    if os.path.exists(f):
        df = pd.read_csv(f)
        print(f'\nFILE: {f}:')
        print(f'   Rows: {len(df):,}')
        print(f'   Columns: {df.columns.tolist()}')
        print(f'   Date range: {df.iloc[:, 0].min()} to {df.iloc[:, 0].max()}')
        print(f'   Size: {os.path.getsize(f) / 1024 / 1024:.2f} MB')
    else:
        print(f'\nMISSING: {f}: NOT FOUND')

print('\n' + '='*80)
print('SUMMARY:')
print('='*80)
print('Tick-level data: vn30f_raw_huggingface.csv (311,849 ticks)')
print('1-minute OHLCV: VN30F1M_1m.csv')
print('5-minute OHLCV: VN30F1M_5m.csv, vn30_5min_bars.csv')
print('Daily OHLCV: vn30_daily_bars.csv')
