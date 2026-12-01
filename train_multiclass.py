"""
Train XGBoost with multi-class target: Strong Buy / Buy / Neutral / Sell / Strong Sell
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

# Calculate 5-minute ahead return
df['future_close'] = df['close'].shift(-5)
df['next_return_5m'] = (df['future_close'] - df['close']) / df['close']
df = df.dropna(subset=['next_return_5m'])

# Multi-class target based on return magnitude
# 0: Strong Sell (< -0.5%)
# 1: Sell (-0.5% to -0.1%)
# 2: Neutral (-0.1% to 0.1%)
# 3: Buy (0.1% to 0.5%)
# 4: Strong Buy (> 0.5%)

def classify_return(ret):
    if ret < -0.005:
        return 0
    elif ret < -0.001:
        return 1
    elif ret < 0.001:
        return 2
    elif ret < 0.005:
        return 3
    else:
        return 4

df['target_class'] = df['next_return_5m'].apply(classify_return)

print(f"Total bars: {len(df)}")
print(f"Class distribution:")
print(df['target_class'].value_counts().sort_index())

# Load ALL momentum categories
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

print("Computing features...")
b1_01 = build_b1_01(df)
b1_02 = build_b1_02(df)
b1_03 = build_b1_03(df)
b1_04 = build_b1_04(df)
b1_05 = build_b1_05(df)
b1_06 = build_b1_06(df)
b1_07 = build_b1_07(df)
b1_09 = build_b1_09(df)
b1_10 = build_b1_10(df)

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

features_df = pd.DataFrame(all_features)
features_df = features_df.replace([np.inf, -np.inf], np.nan)
features_df = features_df.fillna(0)

print(f"Features shape: {features_df.shape}")

# Chronological split
split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
X_test = features_df.iloc[split_idx:]
y_train = df['target_class'].iloc[:split_idx].values
y_test = df['target_class'].iloc[split_idx:].values
y_test_return = df['next_return_5m'].iloc[split_idx:].values

print(f"Train: {len(X_train)}, Test: {len(X_test)}")

# Select top 100 features
selector = SelectKBest(f_classif, k=100)
X_train_selected = selector.fit_transform(X_train, y_train)
X_test_selected = selector.transform(X_test)

# Train XGBoost multi-class
print("\nTraining XGBoost multi-class...")
model = xgb.XGBClassifier(
    n_estimators=800,
    max_depth=8,
    learning_rate=0.02,
    subsample=0.85,
    colsample_bytree=0.85,
    reg_alpha=1.0,
    reg_lambda=3.0,
    min_child_weight=5,
    gamma=0.2,
    random_state=42,
    n_jobs=-1,
    num_class=5,
    objective='multi:softprob',
    eval_metric='mlogloss'
)

model.fit(X_train_selected, y_train)

# Predict probabilities
y_test_proba = model.predict_proba(X_test_selected)

# For BUY signals (class 3 and 4)
buy_proba = y_test_proba[:, 3] + y_test_proba[:, 4]

print("\n=== BUY Signal Win Rate (class 3+4) ===")
for threshold in [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]:
    mask = buy_proba > threshold
    if mask.sum() > 50:
        # Check if actual return was positive
        win_rate = (y_test_return[mask] > 0).mean()
        avg_return = y_test_return[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% win rate, avg return {avg_return*100:.2f}% ({mask.sum()} trades)")

# For Strong BUY only (class 4)
strong_buy_proba = y_test_proba[:, 4]

print("\n=== Strong BUY Signal Win Rate (class 4 only) ===")
for threshold in [0.15, 0.20, 0.25, 0.30, 0.35, 0.40]:
    mask = strong_buy_proba > threshold
    if mask.sum() > 30:
        win_rate = (y_test_return[mask] > 0).mean()
        avg_return = y_test_return[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% win rate, avg return {avg_return*100:.2f}% ({mask.sum()} trades)")

model.save_model(f'{ROOT}/momentum_xgboost_multiclass.json')
print("\nModel saved")
