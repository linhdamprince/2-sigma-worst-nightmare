"""
XGBoost Model for 5-minute ahead prediction
Train on equation outputs to predict 5-minute price direction
"""
import pandas as pd
import numpy as np
from pathlib import Path
import sys
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import xgboost as xgb

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quant_signal_tool import QuantSignalEngine

def main():
    print("=" * 60)
    print("XGBOOST - 5-MINUTE AHEAD PREDICTION")
    print("=" * 60)

    # Load 1-minute data
    df = pd.read_csv('VN30F1M_1m.csv')
    df['datetime'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('datetime').reset_index(drop=True)

    print(f"Total 1-minute bars: {len(df)}")

    # Calculate 5-minute ahead target
    df['future_close'] = df['close'].shift(-5)
    df['next_return_5m'] = (df['future_close'] - df['close']) / df['close']
    df['target'] = (df['next_return_5m'] > 0).astype(int)  # 1 if up, 0 if down
    df = df.dropna(subset=['target'])

    print(f"Total samples: {len(df)}")
    print(f"Target distribution: Up {df['target'].mean()*100:.1f}%, Down {(1-df['target'].mean())*100:.1f}%")

    # Compute equation features
    print("\nComputing equation features...")
    engine = QuantSignalEngine()
    features_df = engine.compute_all_signals(df)

    # Align
    features_df = features_df.iloc[:len(df)].copy()

    # Add price features
    for lag in [1, 5, 10, 20]:
        df[f'return_lag_{lag}'] = df['close'].pct_change(lag)
        df[f'volume_lag_{lag}'] = df['volume'].pct_change(lag)

    # Combine features
    X = pd.concat([features_df, df[[f'return_lag_{lag}' for lag in [1,5,10,20]] + [f'volume_lag_{lag}' for lag in [1,5,10,20]]]], axis=1)
    y = df['target'].values

    # Remove duplicate columns
    X = X.loc[:, ~X.columns.duplicated()]

    # Handle NaN/Inf efficiently with numpy
    feature_names = X.columns
    X_values = X.values.astype(np.float32)  # Reduce memory usage
    X_values = np.nan_to_num(X_values, nan=0.0, posinf=0.0, neginf=0.0)
    X = pd.DataFrame(X_values, columns=feature_names)

    print(f"Features shape: {X.shape}")

    # Train/test split (chronological)
    split_idx = int(len(X) * 0.8)
    X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]

    print(f"Train: {len(X_train)} samples")
    print(f"Test: {len(X_test)} samples")

    # Train XGBoost
    print("\nTraining XGBoost...")
    model = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    # Predict
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)

    # Accuracy
    train_acc = accuracy_score(y_train, y_pred_train)
    test_acc = accuracy_score(y_test, y_pred_test)

    print(f"\nTrain Accuracy: {train_acc*100:.1f}%")
    print(f"Test Accuracy: {test_acc*100:.1f}%")

    # Probability threshold tuning
    y_proba_test = model.predict_proba(X_test)[:, 1]

    print("\nWin Rate by Prediction Threshold:")
    for threshold in [0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80]:
        y_pred_thresh = (y_proba_test > threshold).astype(int)
        acc = accuracy_score(y_test, y_pred_thresh)
        trades = y_pred_thresh.sum()
        if trades > 0:
            print(f"  Threshold {threshold:.2f}: {acc*100:.1f}% accuracy, {trades} BUY signals")

    # Feature importance
    importance = model.feature_importances_
    feature_names = X.columns
    importance_df = pd.DataFrame({'feature': feature_names, 'importance': importance})
    importance_df = importance_df.sort_values('importance', ascending=False)

    print("\nTop 20 Important Features:")
    for _, row in importance_df.head(20).iterrows():
        print(f"  {row['feature']}: {row['importance']:.4f}")

    # Save model
    model.save_model('xgboost_5min_model.json')
    print("\nModel saved to xgboost_5min_model.json")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
