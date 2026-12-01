"""
Ensemble Original + Optimized Models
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

# Load both models
model_orig = xgb.XGBClassifier()
model_orig.load_model(f'{ROOT}/momentum_xgboost_350eq.json')

model_opt = xgb.XGBClassifier()
model_opt.load_model(f'{ROOT}/momentum_xgboost_optimized.json')

split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
df['future_close'] = df['close'].shift(-5)
df['next_up'] = df['future_close'] > df['close']
y_train = df['next_up'].iloc[:split_idx].values

selector = SelectKBest(f_classif, k=200)
selector.fit(X_train, y_train)

features_selected = selector.transform(features_df)

# Get predictions from both models
proba_orig = model_orig.predict_proba(features_selected)[:, 1]
proba_opt = model_opt.predict_proba(features_selected)[:, 1]

# Ensemble: weighted average
ensemble_proba = 0.5 * proba_orig + 0.5 * proba_opt

df['signal_proba'] = ensemble_proba
df['close_5m_ahead'] = df['close'].shift(-5)
df['return_5m'] = (df['close_5m_ahead'] - df['close']) / df['close']

test_df = df.iloc[split_idx:].copy()
print(f"Test period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")

print("\n" + "="*60)
print("ENSEMBLE ORIGINAL + OPTIMIZED - HYBRID TIERED")
print("="*60)

# Tiered configuration
configs = [
    (0.72, 0.68, 0.65),  # Balanced
    (0.70, 0.66, 0.62),  # More trades
]

for high_thresh, med_thresh, low_thresh in configs:
    max_high_pos = 3
    max_med_pos = 2
    max_low_pos = 1
    
    positions = []
    trades = []
    
    for i, row in test_df.iterrows():
        proba = row['signal_proba']
        
        if proba >= high_thresh:
            tier = 'high'
            max_for_tier = max_high_pos
        elif proba >= med_thresh:
            tier = 'med'
            max_for_tier = max_med_pos
        elif proba >= low_thresh:
            tier = 'low'
            max_for_tier = max_low_pos
        else:
            tier = None
            max_for_tier = 0
        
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
                'win': pnl_pct > 0,
                'tier': pos['tier']
            })
        
        positions = [p for p in positions if i - p['entry_time'] < 5]
        
        tier_positions = sum(1 for p in positions if p['tier'] == tier)
        
        if tier is not None and tier_positions < max_for_tier:
            positions.append({
                'entry_idx': i,
                'entry_price': row['close'],
                'entry_time': i,
                'tier': tier
            })
    
    if len(trades) > 0:
        trades_df = pd.DataFrame(trades)
        win_rate = trades_df['win'].mean() * 100
        avg_pnl = trades_df['pnl_pct'].mean()
        total_pnl = trades_df['pnl_pct'].sum()
        max_drawdown = (trades_df['pnl_pct'].cumsum() - trades_df['pnl_pct'].cumsum().cummax()).min()
        
        print(f"\nConfig: High {high_thresh:.2f}, Med {med_thresh:.2f}, Low {low_thresh:.2f}")
        print(f"  Total Trades: {len(trades)}")
        print(f"  Trades/Day: {len(trades) / 135:.1f}")
        print(f"  Win Rate: {win_rate:.1f}%")
        print(f"  Avg PnL per trade: {avg_pnl:.3f}%")
        print(f"  Total PnL: {total_pnl:.2f}%")
        print(f"  Max Drawdown: {max_drawdown:.2f}%")
        
        for tier in ['high', 'med', 'low']:
            tier_trades = trades_df[trades_df['tier'] == tier]
            if len(tier_trades) > 0:
                tier_win_rate = tier_trades['win'].mean() * 100
                print(f"    {tier}: {len(tier_trades)} trades, {tier_win_rate:.1f}% win rate")
    else:
        print(f"\nConfig: High {high_thresh:.2f}, Med {med_thresh:.2f}, Low {low_thresh:.2f}: No trades")

print("\n" + "="*60)
print("BACKTEST COMPLETE")
print("="*60)
