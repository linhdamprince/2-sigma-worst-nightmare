"""
Ensemble XGBoost + LightGBM for better win rate
"""
import pandas as pd
import numpy as np
import xgboost as xgb
import lightgbm as lgb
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

split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
X_test = features_df.iloc[split_idx:]
y_train = df['next_up_5m'].iloc[:split_idx].values
y_test = df['next_up_5m'].iloc[split_idx:].values

selector = SelectKBest(f_classif, k=200)
X_train_selected = selector.fit_transform(X_train, y_train)
X_test_selected = selector.transform(X_test)

# Train XGBoost
xgb_model = xgb.XGBClassifier(n_estimators=1000, max_depth=10, learning_rate=0.01, random_state=42, n_jobs=-1)
xgb_model.fit(X_train_selected, y_train)

# Train LightGBM
lgb_model = lgb.LGBMClassifier(n_estimators=1000, max_depth=10, learning_rate=0.01, random_state=42, n_jobs=-1, verbose=-1)
lgb_model.fit(X_train_selected, y_train)

# Ensemble
xgb_proba = xgb_model.predict_proba(X_test_selected)[:, 1]
lgb_proba = lgb_model.predict_proba(X_test_selected)[:, 1]
ensemble_proba = (xgb_proba + lgb_proba) / 2

print("\n=== Ensemble Results ===")
for threshold in [0.75, 0.78, 0.80]:
    mask = ensemble_proba > threshold
    if mask.sum() > 20:
        win_rate = y_test[mask].mean()
        print(f"  {threshold:.2f}: {win_rate*100:.1f}% ({mask.sum()} trades)")

# Save ensemble model
import joblib
joblib.dump({'xgb': xgb_model, 'lgb': lgb_model, 'selector': selector}, f'{ROOT}/ensemble_model.pkl')
print("\nEnsemble model saved")
