"""
Analyze win rate by time-of-day to find best trading hours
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

df['future_close'] = df['close'].shift(-5)
df['next_return_5m'] = (df['future_close'] - df['close']) / df['close']
df['next_up_5m'] = df['next_return_5m'] > 0
df = df.dropna(subset=['next_return_5m'])

df['hour'] = df['datetime'].dt.hour
df['minute'] = df['datetime'].dt.minute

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

cats = [build_b1_01, build_b1_02, build_b1_03, build_b1_04, build_b1_05, build_b1_06,
        build_b1_07, build_b1_09, build_b1_10, build_b1_11, build_b1_12, build_b1_13,
        build_b1_14, build_b1_15, build_b1_16, build_b1_17, build_b1_18, build_b1_19, build_b1_20]

all_features = {}
for cat in cats:
    all_features.update(cat(df))

features_df = pd.DataFrame(all_features)
features_df = features_df.replace([np.inf, -np.inf], np.nan)
features_df = features_df.fillna(0)

model = xgb.XGBClassifier()
model.load_model(f'{ROOT}/momentum_xgboost_350eq.json')

split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
df['next_up'] = df['close'].shift(-5) > df['close']
y_train = df['next_up'].iloc[:split_idx].values

selector = SelectKBest(f_classif, k=200)
selector.fit(X_train, y_train)

features_selected = selector.transform(features_df)
proba = model.predict_proba(features_selected)[:, 1]

df['signal_proba'] = proba
test_df = df.iloc[split_idx:].copy()

print("\n" + "="*60)
print("TIME-OF-DAY ANALYSIS - Test Set")
print("="*60)

# Lower threshold to get more signals
threshold = 0.65
test_df['buy_signal'] = test_df['signal_proba'] > threshold

for hour in range(9, 16):
    hour_df = test_df[test_df['hour'] == hour]
    if len(hour_df) > 0:
        signals = hour_df['buy_signal'].sum()
        if signals > 10:
            actual_wins = hour_df[hour_df['buy_signal']]['next_up_5m'].sum()
            win_rate = actual_wins / signals * 100 if signals > 0 else 0
            print(f"Hour {hour:02d}: {signals} signals, {win_rate:.1f}% win rate")

print("\n" + "="*60)
