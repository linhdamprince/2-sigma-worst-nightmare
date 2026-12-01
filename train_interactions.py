"""
Add interaction features to improve prediction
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

print(f"Base features: {features_df.shape}")

# Add interaction features
# Key momentum features
key_features = ['b1_02_034', 'b1_02_038', 'b1_02_007', 'b1_04_078', 'b1_04_079', 
                  'b1_12_238', 'b1_13_252', 'b1_16_302', 'b1_02_035', 'b1_02_006']

# Create interactions
for i, f1 in enumerate(key_features):
    for f2 in key_features[i+1:]:
        if f1 in features_df.columns and f2 in features_df.columns:
            features_df[f'interaction_{f1}_{f2}'] = features_df[f1] * features_df[f2]

print(f"After interactions: {features_df.shape}")

split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
X_test = features_df.iloc[split_idx:]
y_train = df['next_up_5m'].iloc[:split_idx].values
y_test = df['next_up_5m'].iloc[split_idx:].values

# Select top 300 features
selector = SelectKBest(f_classif, k=300)
X_train_selected = selector.fit_transform(X_train, y_train)
X_test_selected = selector.transform(X_test)

print(f"Selected features: 300")

# Train
model = xgb.XGBClassifier(n_estimators=1500, max_depth=12, learning_rate=0.008, 
                          subsample=0.7, colsample_bytree=0.7, reg_alpha=5.0, 
                          reg_lambda=10.0, min_child_weight=15, gamma=1.0, 
                          random_state=42, n_jobs=-1, eval_metric='logloss')
model.fit(X_train_selected, y_train)

y_test_proba = model.predict_proba(X_test_selected)[:, 1]

print("\n=== Interaction Features Results ===")
for threshold in [0.75, 0.78, 0.80, 0.82]:
    mask = y_test_proba > threshold
    if mask.sum() > 20:
        win_rate = y_test[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% ({mask.sum()} trades)")

model.save_model(f'{ROOT}/momentum_xgboost_interactions.json')
print("\nModel saved")
