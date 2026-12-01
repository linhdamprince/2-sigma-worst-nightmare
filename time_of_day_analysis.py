"""
Time-of-Day Analysis - Find best trading hours
"""
import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.feature_selection import SelectKBest, f_classif
import warnings
warnings.filterwarnings('ignore')

ROOT = "C:/Users/HAI VU/Downloads/New folder (3)"

df = pd.read_csv(f'{ROOT}/VN30F1M_1m.csv')
df['datetime'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('datetime').reset_index(drop=True)

print(f"Total bars: {len(df)}")

import sys
sys.path.insert(0, ROOT)
from cats.cat_b1_01 import build_b1_01
from cats.cat_b1_02 import build_b1_02
from cats.cat_b1_03 import build_b1_03
from cats.cat_b1_04 import build_b1_04
from cats.cat_b1_05 import build_b1_05
from cats.cat_b1_06 import build_b1_06
from cats.cat_b1_07 import build_b1_07
from cats.cat_b1_09 import build_b1_09
from cats.cat_b1_10 import build_b1_10
from cats.cat_b1_11 import build_b1_11
from cats.cat_b1_12 import build_b1_12
from cats.cat_b1_13 import build_b1_13
from cats.cat_b1_14 import build_b1_14
from cats.cat_b1_15 import build_b1_15
from cats.cat_b1_16 import build_b1_16
from cats.cat_b1_17 import build_b1_17
from cats.cat_b1_18 import build_b1_18
from cats.cat_b1_19 import build_b1_19
from cats.cat_b1_20 import build_b1_20

print("Computing features...")
cats = [build_b1_01, build_b1_02, build_b1_03, build_b1_04, build_b1_05, build_b1_06,
        build_b1_07, build_b1_09, build_b1_10, build_b1_11, build_b1_12, build_b1_13,
        build_b1_14, build_b1_15, build_b1_16, build_b1_17, build_b1_18, build_b1_19, build_b1_20]

all_features = {}
for cat in cats:
    all_features.update(cat(df))

features_df = pd.DataFrame(all_features)
features_df = features_df.replace([np.inf, -np.inf], np.nan)
features_df = features_df.fillna(0)

print(f"Features shape: {features_df.shape}")

model = xgb.XGBClassifier()
model.load_model(f'{ROOT}/momentum_xgboost_optimized.json')

split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
df['future_close'] = df['close'].shift(-5)
df['next_up'] = df['future_close'] > df['close']
y_train = df['next_up'].iloc[:split_idx].values

selector = SelectKBest(f_classif, k=200)
selector.fit(X_train, y_train)

features_selected = selector.transform(features_df)
proba = model.predict_proba(features_selected)[:, 1]

df['signal_proba'] = proba
df['close_5m_ahead'] = df['close'].shift(-5)
df['return_5m'] = (df['close_5m_ahead'] - df['close']) / df['close']

# Add time features
df['hour'] = df['datetime'].dt.hour
df['minute'] = df['datetime'].dt.minute

test_df = df.iloc[split_idx:].copy()
print(f"Test period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")

print("\n" + "="*60)
print("TIME-OF-DAY ANALYSIS")
print("="*60)

threshold = 0.68
test_df['buy_signal'] = test_df['signal_proba'] > threshold

# Analyze by hour
print("\n--- Win Rate by Hour ---")
for hour in range(9, 16):
    hour_df = test_df[test_df['hour'] == hour]
    if len(hour_df) > 0:
        signals = hour_df['buy_signal'].sum()
        if signals > 10:
            actual_wins = hour_df[hour_df['buy_signal']]['next_up'].sum()
            win_rate = actual_wins / signals * 100 if signals > 0 else 0
            avg_return = hour_df[hour_df['buy_signal']]['return_5m'].mean() * 100
            print(f"Hour {hour:02d}: {signals:4d} signals, {win_rate:5.1f}% win rate, {avg_return:6.3f}% avg return")

# Analyze by 30-minute blocks
print("\n--- Win Rate by 30-min Blocks ---")
for hour in range(9, 15):
    for half in [0, 1]:
        start_min = half * 30
        end_min = (half + 1) * 30 if half == 0 else 60
        block_df = test_df[(test_df['hour'] == hour) & (test_df['minute'] >= start_min) & (test_df['minute'] < end_min)]
        if len(block_df) > 0:
            signals = block_df['buy_signal'].sum()
            if signals > 5:
                actual_wins = block_df[block_df['buy_signal']]['next_up'].sum()
                win_rate = actual_wins / signals * 100 if signals > 0 else 0
                avg_return = block_df[block_df['buy_signal']]['return_5m'].mean() * 100
                print(f"{hour:02d}:{start_min:02d}-{hour:02d}:{end_min:02d}: {signals:4d} signals, {win_rate:5.1f}% win rate, {avg_return:6.3f}% avg return")

print("\n" + "="*60)
