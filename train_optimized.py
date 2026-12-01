"""
Re-train XGBoost with optimized hyperparameters
"""
import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import train_test_split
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

# Chronological split
split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
X_test = features_df.iloc[split_idx:]

df['future_close'] = df['close'].shift(-5)
df['next_up'] = df['future_close'] > df['close']
y_train = df['next_up'].iloc[:split_idx].values
y_test = df['next_up'].iloc[split_idx:].values

print(f"Train size: {len(X_train)}, Test size: {len(X_test)}")

# Feature selection
selector = SelectKBest(f_classif, k=200)
selector.fit(X_train, y_train)

X_train_sel = selector.transform(X_train)
X_test_sel = selector.transform(X_test)

print(f"Selected features: {X_train_sel.shape[1]}")

# Optimized XGBoost parameters
print("\nTraining optimized XGBoost...")
model = xgb.XGBClassifier(
    n_estimators=300,
    max_depth=8,
    learning_rate=0.03,
    subsample=0.85,
    colsample_bytree=0.85,
    min_child_weight=3,
    gamma=0.1,
    reg_alpha=0.1,
    reg_lambda=1.0,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train_sel, y_train)

# Save model
model.save_model(f'{ROOT}/momentum_xgboost_optimized.json')
print("Model saved to momentum_xgboost_optimized.json")

# Evaluate
train_proba = model.predict_proba(X_train_sel)[:, 1]
test_proba = model.predict_proba(X_test_sel)[:, 1]

train_pred = (train_proba > 0.5).astype(int)
test_pred = (test_proba > 0.5).astype(int)

train_acc = (train_pred == y_train).mean() * 100
test_acc = (test_pred == y_test).mean() * 100

print(f"\nTrain Accuracy: {train_acc:.1f}%")
print(f"Test Accuracy: {test_acc:.1f}%")

# Test different thresholds
df['signal_proba'] = np.nan
df.iloc[:split_idx, df.columns.get_loc('signal_proba')] = train_proba
df.iloc[split_idx:, df.columns.get_loc('signal_proba')] = test_proba

test_df = df.iloc[split_idx:].copy()
test_df['close_5m_ahead'] = test_df['close'].shift(-5)
test_df['return_5m'] = (test_df['close_5m_ahead'] - test_df['close']) / test_df['close']

print("\n" + "="*60)
print("OPTIMIZED MODEL - THRESHOLD ANALYSIS")
print("="*60)

for threshold in [0.55, 0.60, 0.65, 0.68, 0.70, 0.72, 0.75]:
    test_df['buy_signal'] = test_df['signal_proba'] > threshold
    signals = test_df['buy_signal'].sum()
    
    if signals > 0:
        actual_wins = test_df[test_df['buy_signal']]['next_up'].sum()
        win_rate = actual_wins / signals * 100
        print(f"Threshold {threshold:.2f}: {signals} signals, {win_rate:.1f}% win rate")
    else:
        print(f"Threshold {threshold:.2f}: 0 signals")

print("\n" + "="*60)
