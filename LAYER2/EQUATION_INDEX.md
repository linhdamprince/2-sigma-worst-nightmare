# Layer 2 Microstructure Mathematics - Equation Index

**Total Equations: 5000**
**Categories: 50**
**Equations per Category: 100**

## Category List

| Category ID | Category Name | Equation IDs |
|-------------|---------------|--------------|
| L2_01 | Order Flow Imbalance | L2_01_001 to L2_01_100 |
| L2_02 | Spread Dynamics | L2_02_001 to L2_02_100 |
| L2_03 | Trade Intensity | L2_03_001 to L2_03_100 |
| L2_04 | Volume Acceleration | L2_04_001 to L2_04_100 |
| L2_05 | Price Momentum | L2_05_001 to L2_05_100 |
| L2_06 | Volatility Regime | L2_06_001 to L2_06_100 |
| L2_07 | Range Expansion | L2_07_001 to L2_07_100 |
| L2_08 | Candle Structure | L2_08_001 to L2_08_100 |
| L2_09 | Close Location | L2_09_001 to L2_09_100 |
| L2_10 | Volume-Price Correlation | L2_10_001 to L2_10_100 |
| L2_11 | Order Book Imbalance | L2_11_001 to L2_11_100 |
| L2_12 | Bid-Ask Spread Ratio | L2_12_001 to L2_12_100 |
| L2_13 | Volume Surges | L2_13_001 to L2_13_100 |
| L2_14 | Price Velocity | L2_14_001 to L2_14_100 |
| L2_15 | Momentum Reversal | L2_15_001 to L2_15_100 |
| L2_16 | RSI-like Oscillators | L2_16_001 to L2_16_100 |
| L2_17 | Bollinger Band Width | L2_17_001 to L2_17_100 |
| L2_18 | MACD-like Signals | L2_18_001 to L2_18_100 |
| L2_19 | Stochastic Oscillator | L2_19_001 to L2_19_100 |
| L2_20 | ATR-Based Features | L2_20_001 to L2_20_100 |
| L2_21 | Williams %R | L2_21_001 to L2_21_100 |
| L2_22 | Commodity Channel Index | L2_22_001 to L2_22_100 |
| L2_23 | Money Flow Index | L2_23_001 to L2_23_100 |
| L2_24 | On-Balance Volume | L2_24_001 to L2_24_100 |
| L2_25 | Volume Weighted Average Price | L2_25_001 to L2_25_100 |
| L2_26 | Cumulative Volume Delta | L2_26_001 to L2_26_100 |
| L2_27 | Tick Volume Analysis | L2_27_001 to L2_27_100 |
| L2_28 | Price Change Distribution | L2_28_001 to L2_28_100 |
| L2_29 | Volume Change Distribution | L2_29_001 to L2_29_100 |
| L2_30 | Price-Volume Rank | L2_30_001 to L2_30_100 |
| L2_31 | Z-Score Normalization | L2_31_001 to L2_31_100 |
| L2_32 | Rolling Correlation | L2_32_001 to L2_32_100 |
| L2_33 | Regression Slope | L2_33_001 to L2_33_100 |
| L2_34 | Exponential Moving Average | L2_34_001 to L2_34_100 |
| L2_35 | Weighted Moving Average | L2_35_001 to L2_35_100 |
| L2_36 | Median Filter | L2_36_001 to L2_36_100 |
| L2_37 | Quantile Based | L2_37_001 to L2_37_100 |
| L2_38 | Percentile Rank | L2_38_001 to L2_38_100 |
| L2_39 | Skewness and Kurtosis | L2_39_001 to L2_39_100 |
| L2_40 | Rate of Change | L2_40_001 to L2_40_100 |
| L2_41 | Momentum Score | L2_41_001 to L2_41_100 |
| L2_42 | Relative Strength Index | L2_42_001 to L2_42_100 |
| L2_43 | True Range | L2_43_001 to L2_43_100 |
| L2_44 | Average True Range | L2_44_001 to L2_44_100 |
| L2_45 | Donchian Channel | L2_45_001 to L2_45_100 |
| L2_46 | Keltner Channel | L2_46_001 to L2_46_100 |
| L2_47 | Ichimoku Cloud | L2_47_001 to L2_47_100 |
| L2_48 | Parabolic SAR | L2_48_001 to L2_48_100 |
| L2_49 | Average Directional Index | L2_49_001 to L2_49_100 |
| L2_50 | Volume Profile | L2_50_001 to L2_50_100 |

## Usage

```python
import pandas as pd
from LAYER2 import build_all_layer2, build_single_category

# Build all 5000 features
frame = pd.DataFrame({...})  # with columns: close, volume, high, low, open, ask_price, bid_price, ask_volume, bid_volume, side
all_features = build_all_layer2(frame)

# Build single category
single_cat = build_single_category("L2_01", frame)
```

## Required Input Columns

- `close`: Close price
- `volume`: Volume
- `high`: High price
- `low`: Low price
- `open`: Open price
- `ask_price`: Ask price (optional, for tick data)
- `bid_price`: Bid price (optional, for tick data)
- `ask_volume`: Ask volume (optional, for tick data)
- `bid_volume`: Bid volume (optional, for tick data)
- `side`: Trade direction - 'BUY' or 'SELL' (optional, for tick data)
