"""
Ensemble XGBoost + LightGBM with Parallel Positions
"""
import pandas as pd
import numpy as np
import xgboost as xgb
import lightgbm as lgb
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.ensemble import VotingClassifier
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

split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
df['future_close'] = df['close'].shift(-5)
df['next_up'] = df['future_close'] > df['close']
y_train = df['next_up'].iloc[:split_idx].values

selector = SelectKBest(f_classif, k=200)
selector.fit(X_train, y_train)

features_selected = selector.transform(features_df)
X_train_sel = selector.transform(X_train)

print("Training XGBoost...")
xgb_model = xgb.XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)
xgb_model.fit(X_train_sel, y_train)

print("Training LightGBM...")
lgb_model = lgb.LGBMClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    verbose=-1
)
lgb_model.fit(X_train_sel, y_train)

X_test_sel = selector.transform(features_df.iloc[split_idx:])

xgb_proba = xgb_model.predict_proba(X_test_sel)[:, 1]
lgb_proba = lgb_model.predict_proba(X_test_sel)[:, 1]

ensemble_proba = (xgb_proba + lgb_proba) / 2

df['signal_proba'] = np.nan
df.iloc[split_idx:, df.columns.get_loc('signal_proba')] = ensemble_proba

df['close_5m_ahead'] = df['close'].shift(-5)
df['return_5m'] = (df['close_5m_ahead'] - df['close']) / df['close']

test_df = df.iloc[split_idx:].copy()
print(f"Test period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")

print("\n" + "="*60)
print("ENSEMBLE XGBOOST + LIGHTGBM - PARALLEL POSITIONS")
print("="*60)

max_positions = 5

for threshold in [0.65, 0.68, 0.70, 0.72]:
    test_df['buy_signal'] = test_df['signal_proba'] > threshold

    positions = []
    trades = []

    for i, row in test_df.iterrows():
        active_positions = [p for p in positions if i - p['entry_time'] >= 5]
        for pos in active_positions:
            exit_price = row['close']
            pnl_pct = (exit_price - pos['entry_price']) / pos['entry_price'] * 100
            trades.append({
                'entry_time': pos['entry_time'],
                'exit_time': row['datetime'],
                'entry_price': pos['entry_price'],
                'exit_price': exit_price,
                'pnl_pct': pnl_pct,
                'win': pnl_pct > 0
            })

        positions = [p for p in positions if i - p['entry_time'] < 5]

        if row['buy_signal'] and len(positions) < max_positions:
            positions.append({
                'entry_idx': i,
                'entry_price': row['close'],
                'entry_time': i
            })

    if len(trades) > 0:
        trades_df = pd.DataFrame(trades)
        win_rate = trades_df['win'].mean() * 100
        avg_pnl = trades_df['pnl_pct'].mean()
        total_pnl = trades_df['pnl_pct'].sum()
        max_drawdown = (trades_df['pnl_pct'].cumsum() - trades_df['pnl_pct'].cumsum().cummax()).min()

        print(f"\nThreshold {threshold:.2f}:")
        print(f"  Total Trades: {len(trades)}")
        print(f"  Trades/Day: {len(trades) / 135:.1f}")
        print(f"  Win Rate: {win_rate:.1f}%")
        print(f"  Avg PnL per trade: {avg_pnl:.3f}%")
        print(f"  Total PnL: {total_pnl:.2f}%")
        print(f"  Max Drawdown: {max_drawdown:.2f}%")
    else:
        print(f"\nThreshold {threshold:.2f}: No trades")

print("\n" + "="*60)
print("BACKTEST COMPLETE")
print("="*60)
