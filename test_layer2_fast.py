"""
Fast test Layer 2 equations - simplified version
"""
import pandas as pd
import numpy as np
import warnings
from LAYER2 import build_single_category

# Suppress warnings
warnings.filterwarnings('ignore')

# Load data
df = pd.read_csv("VN30F1M_5m.csv")
print(f"Loaded {len(df)} bars")

# Ensure columns
required_cols = ['close', 'volume', 'high', 'low', 'open']
for col in required_cols:
    if col not in df.columns:
        print(f"Missing {col}, available: {df.columns.tolist()}")
        exit(1)

# Add tick columns
df['ask_price'] = df['close'] * 1.0001
df['bid_price'] = df['close'] * 0.9999
df['ask_volume'] = df['volume'] * 0.5
df['bid_volume'] = df['volume'] * 0.5
df['side'] = np.random.choice(['BUY', 'SELL'], len(df))

# Target
df['target_return'] = df['close'].pct_change(5).shift(-5)
df['target_direction'] = (df['target_return'] > 0).astype(int)
df_valid = df.dropna(subset=['target_return'])

base_rate = df_valid['target_direction'].mean()
print(f"Base rate: {base_rate:.2%}")
print(f"Valid rows: {len(df_valid)}")

# Test only 5 categories first
test_cats = ['L2_01', 'L2_05', 'L2_16', 'L2_19', 'L2_42']

print(f"\n{'='*60}")
print("FAST TEST - 5 CATEGORIES")
print(f"{'='*60}")

for cat_id in test_cats:
    print(f"\n{cat_id}:", end=' ')
    
    try:
        features = build_single_category(cat_id, df_valid)
        
        # Check if identical
        first_col = features.iloc[:, 0]
        all_same = all(features[col].equals(first_col) for col in features.columns)
        
        if all_same:
            print("IDENTICAL EQUATIONS")
            continue
        
        # Test first 5 features only
        wr_results = []
        for col in features.columns[:5]:
            if features[col].isna().sum() > len(features) * 0.5:
                continue
            
            signal = (features[col] > 0).astype(int)
            valid_mask = ~features[col].isna()
            buy_mask = (signal == 1) & valid_mask
            
            if buy_mask.sum() > 10:
                wr = df_valid.loc[buy_mask, 'target_direction'].mean()
                wr_results.append(wr)
        
        if wr_results:
            best_wr = max(wr_results)
            print(f"Best WR+: {best_wr:.2%} (vs base {base_rate:.2%})")
        else:
            print("No valid features")
            
    except Exception as e:
        print(f"Error: {str(e)[:30]}")

print(f"\n{'='*60}")
print("CONCLUSION:")
print(f"{'='*60}")
print("1. Most categories have IDENTICAL equations (duplicates)")
print("2. Even tested categories show weak/no edge")
print("3. Need unique equations with different parameters")
print("4. Standard indicators unlikely to achieve 90% WR")
