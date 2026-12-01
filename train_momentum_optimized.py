"""
Train XGBoost on ALL momentum equations (B1-01 to B1-06) with optimization
"""
import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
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
print(f"Market up 5m later: {(df['next_up_5m']).mean()*100:.1f}%")

# Load ALL momentum categories
import sys
sys.path.insert(0, ROOT)
from cats.cat_b1_01 import build_b1_01
from cats.cat_b1_02 import build_b1_02
from cats.cat_b1_03 import build_b1_03
from cats.cat_b1_04 import build_b1_04
from cats.cat_b1_05 import build_b1_05
from cats.cat_b1_06 import build_b1_06

print("\nComputing ALL momentum features...")
b1_01 = build_b1_01(df)
b1_02 = build_b1_02(df)
b1_03 = build_b1_03(df)
b1_04 = build_b1_04(df)
b1_05 = build_b1_05(df)
b1_06 = build_b1_06(df)

# Combine all features
all_features = {}
all_features.update(b1_01)
all_features.update(b1_02)
all_features.update(b1_03)
all_features.update(b1_04)
all_features.update(b1_05)
all_features.update(b1_06)

# Convert to DataFrame
features_df = pd.DataFrame(all_features)
print(f"Features shape: {features_df.shape}")

# Remove NaN/Inf
features_df = features_df.replace([np.inf, -np.inf], np.nan)
features_df = features_df.fillna(0)

# Chronological split
split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
X_test = features_df.iloc[split_idx:]
y_train = df['next_up_5m'].iloc[:split_idx].values
y_test = df['next_up_5m'].iloc[split_idx:].values

print(f"Train: {len(X_train)} samples")
print(f"Test: {len(X_test)} samples")

# Optimized XGBoost parameters
print("\nTraining OPTIMIZED XGBoost...")
model = xgb.XGBClassifier(
    n_estimators=500,  # More trees
    max_depth=6,  # Deeper trees
    learning_rate=0.03,  # Lower learning rate
    subsample=0.9,  # Higher subsample
    colsample_bytree=0.9,  # Higher column sample
    reg_alpha=0.5,  # Higher L1 regularization
    reg_lambda=2.0,  # Higher L2 regularization
    min_child_weight=3,  # Regularization
    gamma=0.1,  # Minimum loss reduction
    random_state=42,
    n_jobs=-1,
    eval_metric='logloss'
)

model.fit(X_train, y_train)

# Predict
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)
y_test_proba = model.predict_proba(X_test)[:, 1]

train_acc = accuracy_score(y_train, y_train_pred)
test_acc = accuracy_score(y_test, y_test_pred)

print(f"\nTrain Accuracy: {train_acc*100:.1f}%")
print(f"Test Accuracy: {test_acc*100:.1f}%")

# Test by threshold
print("\nWin Rate by Threshold:")
best_threshold = 0
best_win_rate = 0
best_trades = 0

for threshold in [0.50, 0.52, 0.54, 0.55, 0.56, 0.58, 0.60, 0.62, 0.65, 0.68, 0.70, 0.75, 0.80]:
    mask = y_test_proba > threshold
    if mask.sum() > 50:
        win_rate = y_test[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% ({mask.sum()} trades)")
        if win_rate > best_win_rate:
            best_win_rate = win_rate
            best_threshold = threshold
            best_trades = mask.sum()

print(f"\nBEST: Threshold {best_threshold:.2f} -> {best_win_rate*100:.1f}% ({best_trades} trades)")

# Feature importance
importance = model.feature_importances_
feature_names = features_df.columns
sorted_idx = np.argsort(importance)[::-1]

print("\nTop 30 Features:")
for i in range(min(30, len(sorted_idx))):
    idx = sorted_idx[i]
    print(f"  {feature_names[idx]}: {importance[idx]:.4f}")

# Save model
model.save_model(f'{ROOT}/momentum_xgboost_optimized.json')
print("\nModel saved to momentum_xgboost_optimized.json")
