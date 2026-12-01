"""
Feature Selection + Ensemble for higher win rate
"""
import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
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

# Load ALL momentum categories
import sys
sys.path.insert(0, ROOT)
from cats.cat_b1_01 import build_b1_01
from cats.cat_b1_02 import build_b1_02
from cats.cat_b1_03 import build_b1_03
from cats.cat_b1_04 import build_b1_04
from cats.cat_b1_05 import build_b1_05
from cats.cat_b1_06 import build_b1_06

print("Computing features...")
b1_01 = build_b1_01(df)
b1_02 = build_b1_02(df)
b1_03 = build_b1_03(df)
b1_04 = build_b1_04(df)
b1_05 = build_b1_05(df)
b1_06 = build_b1_06(df)

all_features = {}
all_features.update(b1_01)
all_features.update(b1_02)
all_features.update(b1_03)
all_features.update(b1_04)
all_features.update(b1_05)
all_features.update(b1_06)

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

# Feature Selection - Top 50 features
print("\nSelecting top 50 features...")
selector = SelectKBest(f_classif, k=50)
X_train_selected = selector.fit_transform(X_train, y_train)
X_test_selected = selector.transform(X_test)

selected_features = features_df.columns[selector.get_support()]
print(f"Selected features: {len(selected_features)}")

# Train XGBoost on selected features
print("\nTraining XGBoost on selected features...")
xgb_model = xgb.XGBClassifier(
    n_estimators=500,
    max_depth=6,
    learning_rate=0.03,
    subsample=0.9,
    colsample_bytree=0.9,
    reg_alpha=0.5,
    reg_lambda=2.0,
    min_child_weight=3,
    gamma=0.1,
    random_state=42,
    n_jobs=-1
)

xgb_model.fit(X_train_selected, y_train)

# Train Random Forest
print("Training Random Forest...")
rf_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=10,
    min_samples_split=20,
    min_samples_leaf=10,
    random_state=42,
    n_jobs=-1
)

rf_model.fit(X_train_selected, y_train)

# Ensemble predictions
xgb_proba = xgb_model.predict_proba(X_test_selected)[:, 1]
rf_proba = rf_model.predict_proba(X_test_selected)[:, 1]
ensemble_proba = (xgb_proba + rf_proba) / 2

print("\n=== XGBoost Only ===")
for threshold in [0.55, 0.60, 0.65, 0.68, 0.70, 0.75]:
    mask = xgb_proba > threshold
    if mask.sum() > 30:
        win_rate = y_test[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% ({mask.sum()} trades)")

print("\n=== Random Forest Only ===")
for threshold in [0.55, 0.60, 0.65, 0.68, 0.70, 0.75]:
    mask = rf_proba > threshold
    if mask.sum() > 30:
        win_rate = y_test[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% ({mask.sum()} trades)")

print("\n=== Ensemble (XGB + RF) ===")
best_win_rate = 0
best_threshold = 0
best_trades = 0

for threshold in [0.55, 0.60, 0.65, 0.68, 0.70, 0.75, 0.80]:
    mask = ensemble_proba > threshold
    if mask.sum() > 30:
        win_rate = y_test[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% ({mask.sum()} trades)")
        if win_rate > best_win_rate:
            best_win_rate = win_rate
            best_threshold = threshold
            best_trades = mask.sum()

print(f"\nBEST ENSEMBLE: Threshold {best_threshold:.2f} -> {best_win_rate*100:.1f}% ({best_trades} trades)")

# Top selected features
importance = xgb_model.feature_importances_
sorted_idx = np.argsort(importance)[::-1]

print("\nTop 20 Selected Features:")
for i in range(min(20, len(sorted_idx))):
    idx = sorted_idx[i]
    print(f"  {selected_features[idx]}: {importance[idx]:.4f}")
