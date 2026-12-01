"""
REAL BACKTEST - Ensemble XGBoost + LightGBM
"""
import pandas as pd
import numpy as np
import joblib
import warnings
warnings.filterwarnings('ignore')

ROOT = "C:/Users/HAI VU/Downloads/New folder (3)"

df = pd.read_csv(f'{ROOT}/VN30F1M_1m.csv')
df['datetime'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('datetime').reset_index(drop=True)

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

# Load ensemble
ensemble = joblib.load(f'{ROOT}/ensemble_model.pkl')
xgb_model = ensemble['xgb']
lgb_model = ensemble['lgb']
selector = ensemble['selector']

features_selected = selector.transform(features_df)
xgb_proba = xgb_model.predict_proba(features_selected)[:, 1]
lgb_proba = lgb_model.predict_proba(features_selected)[:, 1]
ensemble_proba = (xgb_proba + lgb_proba) / 2

df['signal_proba'] = ensemble_proba
test_df = df.iloc[int(len(df)*0.8):].copy()

print(f"Test period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")

print("\n" + "="*60)
print("REAL BACKTEST - Ensemble Model")
print("="*60)

for threshold in [0.75, 0.78, 0.80]:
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
