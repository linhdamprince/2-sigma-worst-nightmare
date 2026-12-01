"""
XGBoost with feature selection and regularization
"""
import pandas as pd
import numpy as np
from pathlib import Path
import sys
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.feature_selection import SelectKBest, f_classif
import xgboost as xgb

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quant_signal_tool import QuantSignalEngine

def main():
    print("=" * 60)
    print("XGBOOST WITH FEATURE SELECTION")
    print("=" * 60)

    # Load data
    df = pd.read_csv('VN30F1M_1m.csv')
    df['datetime'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('datetime').reset_index(drop=True)

    # Calculate target
    df['future_close'] = df['close'].shift(-5)
    df['next_return_5m'] = (df['future_close'] - df['close']) / df['close']
    df['target'] = (df['next_return_5m'] > 0).astype(int)
    df = df.dropna(subset=['target'])

    # Add price features
    for lag in [1, 5, 10, 20]:
        df[f'return_lag_{lag}'] = df['close'].pct_change(lag)
        df[f'volume_lag_{lag}'] = df['volume'].pct_change(lag)

    # Compute equation features
    print("Computing equation features...")
    engine = QuantSignalEngine()
    features_df = engine.compute_all_signals(df)

    # Align
    features_df = features_df.iloc[:len(df)].copy()

    # Combine
    X = pd.concat([features_df, df[[f'return_lag_{lag}' for lag in [1,5,10,20]] + [f'volume_lag_{lag}' for lag in [1,5,10,20]]]], axis=1)
    X = X.loc[:, ~X.columns.duplicated()]
    y = df['target'].values

    # Handle NaN/Inf
    feature_names = X.columns
    X_values = X.values.astype(np.float32)
    X_values = np.nan_to_num(X_values, nan=0.0, posinf=0.0, neginf=0.0)
    X = pd.DataFrame(X_values, columns=feature_names)

    print(f"Features: {X.shape}")

    # Feature selection - keep top 200 features
    print("\nSelecting top 200 features...")
    selector = SelectKBest(f_classif, k=200)
    X_selected = selector.fit_transform(X, y)
    selected_features = X.columns[selector.get_support()]
    X = pd.DataFrame(X_selected, columns=selected_features)

    # Train/test split
    split_idx = int(len(X) * 0.8)
    X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]

    print(f"Train: {len(X_train)}, Test: {len(X_test)}")

    # Train with regularization
    print("\nTraining XGBoost with regularization...")
    model = xgb.XGBClassifier(
        n_estimators=300,
        max_depth=4,  # Reduce depth
        learning_rate=0.03,  # Lower learning rate
        subsample=0.7,
        colsample_bytree=0.7,
        reg_alpha=0.1,  # L1 regularization
        reg_lambda=1.0,  # L2 regularization
        min_child_weight=3,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    # Predict
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)

    train_acc = accuracy_score(y_train, y_pred_train)
    test_acc = accuracy_score(y_test, y_pred_test)

    print(f"\nTrain Accuracy: {train_acc*100:.1f}%")
    print(f"Test Accuracy: {test_acc*100:.1f}%")

    # Threshold tuning
    y_proba_test = model.predict_proba(X_test)[:, 1]

    print("\nWin Rate by Threshold:")
    for threshold in [0.50, 0.55, 0.60, 0.65, 0.70]:
        y_pred_thresh = (y_proba_test > threshold).astype(int)
        acc = accuracy_score(y_test, y_pred_thresh)
        trades = y_pred_thresh.sum()
        if trades > 0:
            print(f"  {threshold:.2f}: {acc*100:.1f}%, {trades} trades")

    # Feature importance
    importance = model.feature_importances_
    importance_df = pd.DataFrame({'feature': selected_features, 'importance': importance})
    importance_df = importance_df.sort_values('importance', ascending=False)

    print("\nTop 10 Features:")
    for _, row in importance_df.head(10).iterrows():
        print(f"  {row['feature']}: {row['importance']:.4f}")

    model.save_model('xgboost_5min_optimized.json')
    print("\nModel saved")

    print("\n" + "=" * 60)
    if test_acc >= 0.60:
        print("[SUCCESS] Test accuracy >= 60%")
    else:
        print(f"[RESULT] Test accuracy {test_acc*100:.1f}% - 5-minute prediction very difficult")

if __name__ == "__main__":
    main()
