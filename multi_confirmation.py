"""
Multi-signal confirmation: Lower threshold but need multiple momentum categories to agree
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
print("MULTI-CONFIRMATION STRATEGY")
print("="*60)

# Get top features for confirmation
selected_features = features_df.columns[selector.get_support()]
print(f"Top features: {selected_features[:10].tolist()}")

# Strategy: Lower base threshold but require multiple momentum categories to agree
base_threshold = 0.60
confirmation_count = 3  # Need 3 out of 5 top features to be positive

# Select top 5 momentum features
top_features = ['b1_02_034', 'b1_02_038', 'b1_12_238', 'b1_13_252', 'b1_16_302']

test_df['base_signal'] = test_df['signal_proba'] > base_threshold

# Count positive confirmations
test_df['confirmations'] = 0
for feat in top_features:
    if feat in test_df.columns:
        test_df['confirmations'] += (test_df[feat] > 0).astype(int)

# Final signal: base threshold + enough confirmations
test_df['buy_signal'] = test_df['base_signal'] & (test_df['confirmations'] >= confirmation_count)

print(f"\nBase threshold: {base_threshold}")
print(f"Required confirmations: {confirmation_count}/{len(top_features)}")
print(f"Total buy signals: {test_df['buy_signal'].sum()}")

# Backtest
trades = []
position = None
entry_price = None
entry_time = None

for i, row in test_df.iterrows():
    if position is not None:
        if i - entry_time >= 5:
            exit_price = row['close']
            pnl_pct = (exit_price - entry_price) / entry_price * 100
            trades.append({
                'entry_time': entry_time,
                'exit_time': row['datetime'],
                'entry_price': entry_price,
                'exit_price': exit_price,
                'pnl_pct': pnl_pct,
                'win': pnl_pct > 0
            })
            position = None
            entry_price = None
            entry_time = None
    elif row['buy_signal'] and position is None:
        position = 'long'
        entry_price = row['close']
        entry_time = i

if len(trades) > 0:
    trades_df = pd.DataFrame(trades)
    win_rate = trades_df['win'].mean() * 100
    avg_pnl = trades_df['pnl_pct'].mean()
    total_pnl = trades_df['pnl_pct'].sum()
    max_drawdown = (trades_df['pnl_pct'].cumsum() - trades_df['pnl_pct'].cumsum().cummax()).min()

    print(f"\nMulti-Confirmation Results:")
    print(f"  Total Trades: {len(trades)}")
    print(f"  Trades/Day: {len(trades) / 135:.1f}")  # ~135 trading days
    print(f"  Win Rate: {win_rate:.1f}%")
    print(f"  Avg PnL per trade: {avg_pnl:.3f}%")
    print(f"  Total PnL: {total_pnl:.2f}%")
    print(f"  Max Drawdown: {max_drawdown:.2f}%")
else:
    print(f"\nNo trades")

print("\n" + "="*60)
