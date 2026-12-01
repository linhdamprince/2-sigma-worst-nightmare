"""
REAL BACKTEST - Execute trades using momentum XGBoost model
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

# Load trained model
model = xgb.XGBClassifier()
model.load_model(f'{ROOT}/momentum_xgboost_max.json')

# Re-train selector to get same 80 features
# Use same split as training
split_idx = int(len(df) * 0.8)
X_train = features_df.iloc[:split_idx]
df['future_close'] = df['close'].shift(-5)
df['next_up'] = df['future_close'] > df['close']
y_train = df['next_up'].iloc[:split_idx].values

selector = SelectKBest(f_classif, k=80)
selector.fit(X_train, y_train)

# Select features
features_selected = selector.transform(features_df)
print(f"Selected features: {features_selected.shape}")

# Generate signals for entire dataset (chronological)
print("\nGenerating signals...")
proba = model.predict_proba(features_selected)[:, 1]

# Add signals to dataframe
df['signal_proba'] = proba
df['close_5m_ahead'] = df['close'].shift(-5)
df['return_5m'] = (df['close_5m_ahead'] - df['close']) / df['close']

# Split train/test
split_idx = int(len(df) * 0.8)
train_df = df.iloc[:split_idx].copy()
test_df = df.iloc[split_idx:].copy()

print(f"Train period: {train_df['datetime'].min()} to {train_df['datetime'].max()}")
print(f"Test period: {test_df['datetime'].min()} to {test_df['datetime'].max()}")

# REAL BACKTEST on test set
print("\n" + "="*60)
print("REAL BACKTEST - Test Set")
print("="*60)

# Test different thresholds
for threshold in [0.55, 0.60, 0.65, 0.68, 0.70, 0.72, 0.75]:
    # Generate BUY signals
    test_df['buy_signal'] = test_df['signal_proba'] > threshold

    # Execute trades
    trades = []
    position = None
    entry_price = None
    entry_time = None

    for i, row in test_df.iterrows():
        # If we have a position, check if 5 minutes passed
        if position is not None:
            # Close position after 5 minutes (5 bars = 5 minutes for 1-minute data)
            if i - entry_time >= 5:
                exit_price = row['close']
                exit_time = row['datetime']
                pnl_pct = (exit_price - entry_price) / entry_price * 100

                trades.append({
                    'entry_time': entry_time,
                    'exit_time': exit_time,
                    'entry_price': entry_price,
                    'exit_price': exit_price,
                    'pnl_pct': pnl_pct,
                    'win': pnl_pct > 0
                })

                position = None
                entry_price = None
                entry_time = None

        # If no position and signal is BUY, enter
        elif row['buy_signal'] and position is None:
            position = 'long'
            entry_price = row['close']
            entry_time = i

    # Calculate metrics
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
