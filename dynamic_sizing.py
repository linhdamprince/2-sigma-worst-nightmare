"""
Dynamic Position Sizing + More Concurrent Positions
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
print("DYNAMIC POSITION SIZING + MORE POSITIONS")
print("="*60)

# Test different strategies
for max_pos in [3, 5, 7]:
    for base_threshold in [0.65, 0.68, 0.70]:
        test_df['buy_signal'] = test_df['signal_proba'] > base_threshold
        
        positions = []
        trades = []
        
        for i, row in test_df.iterrows():
            # Close old positions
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
                    'size': pos['size']
                })
            
            positions = [p for p in positions if i - p['entry_time'] < 5]
            
            # Dynamic sizing: larger size for higher confidence
            if row['buy_signal'] and len(positions) < max_pos:
                confidence = row['signal_proba']
                if confidence > 0.80:
                    size = 2.0  # Double size for high confidence
                elif confidence > 0.75:
                    size = 1.5
                else:
                    size = 1.0
                
                positions.append({
                    'entry_idx': i,
                    'entry_price': row['close'],
                    'entry_time': i,
                    'size': size
                })
        
        if len(trades) > 0:
            trades_df = pd.DataFrame(trades)
            win_rate = trades_df['win'].mean() * 100
            total_pnl = (trades_df['pnl_pct'] * trades_df['size']).sum()
            max_drawdown = (trades_df['pnl_pct'].cumsum() - trades_df['pnl_pct'].cumsum().cummax()).min()
            
            print(f"\nMax {max_pos} pos, Threshold {base_threshold:.2f}:")
            print(f"  Total Trades: {len(trades)}")
            print(f"  Trades/Day: {len(trades) / 135:.1f}")
            print(f"  Win Rate: {win_rate:.1f}%")
            print(f"  Total PnL: {total_pnl:.2f}%")
            print(f"  Max Drawdown: {max_drawdown:.2f}%")

print("\n" + "="*60)
