"""
REAL BACKTEST - 300 equations model
"""
import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.feature_selection import SelectKBest, f_classif
import warnings
warnings.filterwarnings('ignore')

ROOT = "C:/Users/HAI VU/Downloads/New folder (3)"

# Load 1-minute data
df = pd.read_csv(f'{ROOT}/VN30F1M_1m.csv')
df['datetime'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('datetime').reset_index(drop=True)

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

# Load trained model
model = xgb.XGBClassifier()
model.load_model(f'{ROOT}/momentum_xgboost_300eq.json')

# Re-train selector
split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
df['future_close'] = df['close'].shift(-5)
df['next_up'] = df['future_close'] > df['close']
y_train = df['next_up'].iloc[:split_idx].values

selector = SelectKBest(f_classif, k=150)
selector.fit(X_train, y_train)

features_selected = selector.transform(features_df)
print(f"Selected features: {features_selected.shape}")

# Generate signals
proba = model.predict_proba(features_selected)[:, 1]
df['signal_proba'] = proba
df['close_5m_ahead'] = df['close'].shift(-5)
df['return_5m'] = (df['close_5m_ahead'] - df['close']) / df['close']

# Split
train_df = df.iloc[:split_idx].copy()
test_df = df.iloc[split_idx:].copy()

print(f"Test period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")

# REAL BACKTEST
print("\n" + "="*60)
print("REAL BACKTEST - 300 Equations Model")
print("="*60)

for threshold in [0.65, 0.68, 0.70, 0.72, 0.75, 0.78]:
    test_df['buy_signal'] = test_df['signal_proba'] > threshold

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

        print(f"\nThreshold {threshold:.2f}:")
        print(f"  Total Trades: {len(trades)}")
        print(f"  Win Rate: {win_rate:.1f}%")
        print(f"  Avg PnL per trade: {avg_pnl:.3f}%")
        print(f"  Total PnL: {total_pnl:.2f}%")
        print(f"  Max Drawdown: {max_drawdown:.2f}%")
    else:
        print(f"\nThreshold {threshold:.2f}: No trades")

print("\n" + "="*60)
print("BACKTEST COMPLETE")
print("="*60)
