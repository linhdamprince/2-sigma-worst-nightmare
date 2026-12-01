"""
Train XGBoost with ALL implemented categories (B1-01 to B1-16) - 300+ equations
"""
import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')

ROOT = "C:/Users/HAI VU/Downloads/New folder (3)"

# Load 1-minute data
df = pd.read_csv(f'{ROOT}/VN30F1M_1m.csv')
df['datetime'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('datetime').reset_index(drop=True)

# Calculate 5-minute ahead target
df['future_close'] = df['close'].shift(-5)
df['next_return_5m'] = (df['future_close'] - df['close']) / df['close']
df['next_up_5m'] = df['next_return_5m'] > 0
df = df.dropna(subset=['next_return_5m'])

print(f"Total bars: {len(df)}")

# Load ALL momentum categories (B1-01 to B1-16)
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

print("Computing ALL momentum features (B1-01 to B1-16)...")
b1_01 = build_b1_01(df)
b1_02 = build_b1_02(df)
b1_03 = build_b1_03(df)
b1_04 = build_b1_04(df)
b1_05 = build_b1_05(df)
b1_06 = build_b1_06(df)
b1_07 = build_b1_07(df)
b1_09 = build_b1_09(df)
b1_10 = build_b1_10(df)
b1_11 = build_b1_11(df)
b1_12 = build_b1_12(df)
b1_13 = build_b1_13(df)
b1_14 = build_b1_14(df)
b1_15 = build_b1_15(df)
b1_16 = build_b1_16(df)

all_features = {}
all_features.update(b1_01)
all_features.update(b1_02)
all_features.update(b1_03)
all_features.update(b1_04)
all_features.update(b1_05)
all_features.update(b1_06)
all_features.update(b1_07)
all_features.update(b1_09)
all_features.update(b1_10)
all_features.update(b1_11)
all_features.update(b1_12)
all_features.update(b1_13)
all_features.update(b1_14)
all_features.update(b1_15)
all_features.update(b1_16)

features_df = pd.DataFrame(all_features)
features_df = features_df.replace([np.inf, -np.inf], np.nan)
features_df = features_df.fillna(0)

print(f"Features shape: {features_df.shape}")

# Chronological split
split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
X_test = features_df.iloc[split_idx:]
y_train = df['next_up_5m'].iloc[:split_idx].values
y_test = df['next_up_5m'].iloc[split_idx:].values

print(f"Train: {len(X_train)}, Test: {len(X_test)}")

# Select top 150 features
print("\nSelecting top 150 features...")
selector = SelectKBest(f_classif, k=150)
X_train_selected = selector.fit_transform(X_train, y_train)
X_test_selected = selector.transform(X_test)

selected_features = features_df.columns[selector.get_support()]
print(f"Selected features: {len(selected_features)}")

# Train XGBoost with aggressive optimization
print("\nTraining OPTIMIZED XGBoost (300+ equations)...")
model = xgb.XGBClassifier(
    n_estimators=1000,  # More trees
    max_depth=10,  # Deeper
    learning_rate=0.015,  # Lower learning rate
    subsample=0.8,
    colsample_bytree=0.8,
    reg_alpha=2.0,  # Stronger L1
    reg_lambda=5.0,  # Stronger L2
    min_child_weight=7,
    gamma=0.3,
    random_state=42,
    n_jobs=-1,
    eval_metric='logloss'
)

model.fit(X_train_selected, y_train)

y_test_proba = model.predict_proba(X_test_selected)[:, 1]

print("\n=== Win Rate by Threshold ===")
best_win_rate = 0
best_threshold = 0
best_trades = 0

for threshold in [0.55, 0.58, 0.60, 0.62, 0.65, 0.68, 0.70, 0.72, 0.75, 0.78, 0.80]:
    mask = y_test_proba > threshold
    if mask.sum() > 30:
        win_rate = y_test[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% ({mask.sum()} trades)")
        if win_rate > best_win_rate:
            best_win_rate = win_rate
            best_threshold = threshold
            best_trades = mask.sum

print(f"\n=== BEST: Threshold {best_threshold:.2f} -> {best_win_rate*100:.1f}% ({best_trades} trades) ===")

# Top features
importance = model.feature_importances_
sorted_idx = np.argsort(importance)[::-1]

print("\nTop 30 Features:")
for i in range(min(30, len(sorted_idx))):
    idx = sorted_idx[i]
    print(f"  {selected_features[idx]}: {importance[idx]:.4f}")

model.save_model(f'{ROOT}/momentum_xgboost_300eq.json')
print("\nModel saved to momentum_xgboost_300eq.json")
