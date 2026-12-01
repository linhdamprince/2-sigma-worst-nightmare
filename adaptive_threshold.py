"""
Adaptive Threshold - Adjust based on recent performance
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

model = xgb.XGBClassifier()
model.load_model(f'{ROOT}/momentum_xgboost_optimized.json')

split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
df['future_close'] = df['close'].shift(-5)
df['next_up'] = df['future_close'] > df['close']
y_train = df['next_up'].iloc[:split_idx].values

selector = SelectKBest(f_classif, k=200)
selector.fit(X_train, y_train)

features_selected = selector.transform(features_df)
proba = model.predict_proba(features_selected)[:, 1]

df['signal_proba'] = proba
df['close_5m_ahead'] = df['close'].shift(-5)
df['return_5m'] = (df['close_5m_ahead'] - df['close']) / df['close']

test_df = df.iloc[split_idx:].copy()
print(f"Test period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")

print("\n" + "="*60)
print("ADAPTIVE THRESHOLD STRATEGY")
print("="*60)

max_positions = 5
base_threshold = 0.68
lookback_trades = 20  # Adjust threshold based on last 20 trades

positions = []
trades = []
recent_trades_results = []
current_threshold = base_threshold

for i, row in test_df.iterrows():
    # Adaptive threshold based on recent performance
    if len(recent_trades_results) >= lookback_trades:
        recent_win_rate = sum(recent_trades_results) / len(recent_trades_results)
        if recent_win_rate > 0.70:
            current_threshold = max(0.62, base_threshold - 0.06)  # Lower threshold if doing well
        elif recent_win_rate < 0.55:
            current_threshold = min(0.74, base_threshold + 0.06)  # Raise threshold if doing poorly
        else:
            current_threshold = base_threshold
    else:
        current_threshold = base_threshold
    
    row['signal_proba'] = row['signal_proba']
    buy_signal = row['signal_proba'] > current_threshold
    
    # Close old positions
    active_positions = [p for p in positions if i - p['entry_time'] >= 5]
    for pos in active_positions:
        exit_price = row['close']
        pnl_pct = (exit_price - pos['entry_price']) / pos['entry_price'] * 100
        win = pnl_pct > 0
        trades.append({
            'entry_time': pos['entry_time'],
            'exit_time': row['datetime'],
            'entry_price': pos['entry_price'],
            'exit_price': exit_price,
            'pnl_pct': pnl_pct,
            'win': win,
            'threshold_used': pos['threshold_used']
        })
        recent_trades_results.append(win)
        if len(recent_trades_results) > lookback_trades:
            recent_trades_results.pop(0)
    
    positions = [p for p in positions if i - p['entry_time'] < 5]
    
    # Open new position
    if buy_signal and len(positions) < max_positions:
        positions.append({
            'entry_idx': i,
            'entry_price': row['close'],
            'entry_time': i,
            'threshold_used': current_threshold
        })

if len(trades) > 0:
    trades_df = pd.DataFrame(trades)
    win_rate = trades_df['win'].mean() * 100
    avg_pnl = trades_df['pnl_pct'].mean()
    total_pnl = trades_df['pnl_pct'].sum()
    max_drawdown = (trades_df['pnl_pct'].cumsum() - trades_df['pnl_pct'].cumsum().cummax()).min()
    
    print(f"\nAdaptive Threshold Results:")
    print(f"  Total Trades: {len(trades)}")
    print(f"  Trades/Day: {len(trades) / 135:.1f}")
    print(f"  Win Rate: {win_rate:.1f}%")
    print(f"  Avg PnL per trade: {avg_pnl:.3f}%")
    print(f"  Total PnL: {total_pnl:.2f}%")
    print(f"  Max Drawdown: {max_drawdown:.2f}%")
    
    # Threshold distribution
    print(f"\n  Threshold Used Distribution:")
    for thresh in sorted(trades_df['threshold_used'].unique()):
        count = (trades_df['threshold_used'] == thresh).sum()
        win_rate_thresh = trades_df[trades_df['threshold_used'] == thresh]['win'].mean() * 100
        print(f"    {thresh:.2f}: {count} trades, {win_rate_thresh:.1f}% win rate")
else:
    print(f"\nNo trades")

print("\n" + "="*60)
