# Equation Requirements Document - For Mathematician Team

## Current Status

### Audit Results Summary

**File 1: 500 Equations for Momentum _ Velocity.txt**
- Tested: B1-01 through B1-20 (376 equations)
- Result: ALL BAD (WR+ 46-48%, worse than random 48.6%)
- Issue: Not designed for 5-minute timeframe

**File 2: Volume _ Flow confirmation.txt**
- Tested: B2-01 through B2-05 (98 equations)
- Result: 0 features with WR+ > 52%, 31 with WR+ < 48%
- Issue: Not designed for 5-minute timeframe

**File 3: Volume Dynamics.txt**
- Tested: C1-01 Volume Velocity (25 equations)
- Result: 0 features with WR+ > 52%
- Max window: 20 bars (MEETS REQUIREMENT)
- Issue: Still no predictive power

**Total:** 499 equations tested, **NONE** have predictive power for 5-minute VN30 Futures prediction.

## Critical Problem

All tested equations are **low quality for 5-minute scalping**. They appear designed for:
- Swing trading (hours/days)
- Longer timeframes
- NOT 5-minute prediction

## Hard Requirements for New Equations

### 1. Technical Specifications

**Target:**
- Predict whether VN30 Futures price goes UP in next 5 minutes
- Input: 1-minute OHLCV data
- Output: Binary signal (UP/DOWN) or probability (0-1)

**Constraints:**
- **Maximum rolling window:** 20 bars (5 minutes * 4)
- **Prediction horizon:** 5 minutes (exactly)
- **No look-ahead:** Cannot use future bars
- **Short-term focus:** Designed for micro-structure, not trends

### 2. Individual Equation Requirements

**Each equation MUST satisfy:**
- **Win Rate (WR+):** > 52% when feature > 0
- **Correlation:** Should correlate with target (not near zero)
- **Continuous values:** Prefer continuous over binary
- **Finite values:** Handle division by zero, log(0), etc.
- **No NaN after warmup:** Minimum warmup < 20 bars

**Formula design:**
```
if (condition) and (price_action) and (volume_pattern):
    signal = strength
```

### 3. What DOES NOT Work (Based on Audit)

**Do NOT include:**
- Long EMA/SMA (> 20 periods)
- Swing indicators (RSI, MACD, Stochastic)
- Trend lines, support/resistance
- Daily patterns
- Long-term momentum (> 10 periods)
- Slow-moving averages

**Why they fail:**
- 5-minute price action is random noise
- Trends don't form in 5 minutes
- Indicators lag too much
- Patterns change too quickly

### 4. What SHOULD Work (Based on Market Microstructure Theory)

#### Volume Acceleration Patterns
```
# Volume surge detection
volume_ratio = current_volume / avg_volume_5min
volume_acceleration = volume_ratio.diff(1)

if (volume_ratio > 1.5) and (volume_acceleration > 0):
    bullish_signal = volume_ratio * volume_acceleration
```

#### Price-Volume Divergence
```
# Price up without volume = weak move
price_change = (close - close_5min_ago) / close_5min_ago
volume_change = (volume - volume_5min_ago) / volume_5min_ago

if (price_change > 0) and (volume_change < 0):
    divergence_signal = price_change / (abs(volume_change) + 0.01)
```

#### Order Flow Imbalance (If tick data available)
```
# More buying than selling
delta = buy_volume - sell_volume
delta_ratio = delta / total_volume

if delta_ratio > 0.6:
    strong_buy_signal = delta_ratio
```

#### Range Expansion
```
# Breakout from recent range
range_5min = high_5min - low_5min
avg_range = range_5min.rolling(20).mean()

if (current_range > avg_range * 1.3) and (close near high):
    breakout_signal = (close - low) / range_5min
```

#### Volatility Regime
```
# High volatility = more opportunity
volatility = (high - low) / close
vol_avg = volatility.rolling(20).mean()

if volatility > vol_avg * 1.2:
    regime_signal = volatility / vol_avg
```

### 5. Mathematical Criteria

#### Window Sizes
- **Very short:** 1-5 periods (instantaneous)
- **Short:** 5-10 periods (recent history)
- **Medium:** 10-20 periods (MAXIMUM)

Do NOT use windows > 20 periods.

#### Normalization
- Use relative ratios instead of absolute values
- Normalize against recent average, not long-term
- Handle zero division with EPS (1e-12)

#### Transformations
- **Linear:** Good for most cases
- **Log:** Use for volume to compress extremes
- **Sqrt:** Use for variance stabilization
- **Tanh/Sigmoid:** Use for bounded outputs (-1 to 1)

### 6. Category Structure

Organize equations by theme (C1, C2, C3, etc.):

```
C1-01 — Volume Acceleration (25 equations)
C1-02 — Price-Volume Correlation (20 equations)
C1-03 — Range Expansion (20 equations)
C1-04 — Volatility Regime (20 equations)
C1-05 — Micro-Structure Patterns (20 equations)
```

**Each category:**
- 15-25 equations
- Clear mathematical description
- Python implementation
- Expected WR+ > 52%

### 7. Testing Requirements

Before submitting, mathematicians MUST:

1. **Test individually** on VN30F1M 1-minute data
2. **Verify WR+ > 52%** for each equation
3. **Check correlation** with target
4. **Verify no look-ahead bias**
5. **Test on different time periods** (in-sample, out-of-sample)

### 8. Implementation Format

Each category file format:

```python
"""
C1-XX — Category Name
Description of what this category captures
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_c1_xx(frame: pd.DataFrame) -> pd.DataFrame:
    # Input data
    close = frame["close"].astype(float)
    volume = frame["volume"].astype(float)
    
    # Calculations with max 20-bar window
    ...
    
    # Output DataFrame
    out = pd.DataFrame(index=frame.index)
    out["c1_xx_001"] = feature_1
    out["c1_xx_002"] = feature_2
    ...
    
    # Handle infinities
    out = out.replace([np.inf, -np.inf], np.nan)
    return out
```

### 9. Success Criteria

**Individual equations:**
- WR+ > 52% when feature > 0
- Correlation with target > 0.02
- No look-ahead bias
- Warmup < 20 bars

**Combined model (after ML):**
- Win rate > 60% on out-of-sample test
- Trade frequency: 5-10 trades/day
- Max drawdown < 5%
- Sharpe ratio > 1.5

### 10. Data Available

**Historical data:**
- VN30 Futures (VN30F1M)
- 1-minute OHLCV: 113,521 bars (2025-2026)
- 5-minute OHLCV: 48,664 bars (2023-2026)
- Fields: open, high, low, close, volume, timestamp

**Data NOT available:**
- Tick-level order flow
- Bid-ask spread
- Level 2 order book
- Real-time delta (buy vs sell volume)

### 11. Example of Good Equation

Based on microstructure theory:

```python
"""
C1-01 — Volume Surge with Price Confirmation
Detects when volume accelerates while price moves in same direction
"""
def build_c1_01(frame: pd.DataFrame) -> pd.DataFrame:
    close = frame["close"].astype(float)
    volume = frame["volume"].astype(float)
    
    # Volume acceleration (max 5 bars)
    vol_ma5 = volume.rolling(5, min_periods=5).mean()
    vol_ratio = volume / vol_ma5
    vol_accel = vol_ratio.diff(1)
    
    # Price velocity (max 5 bars)
    price_return = close.pct_change(1)
    price_volatility = price_return.rolling(5, min_periods=5).std()
    
    # Combined signal
    # Volume accelerating UP + Price UP = Bullish
    signal_001 = (vol_accel > 0) & (vol_ratio > 1.2) & (price_return > 0)
    signal_002 = vol_accel * price_return
    
    # Volume divergence
    signal_003 = (price_return > 0) & (vol_ratio < 0.8)
    
    out = pd.DataFrame(index=frame.index)
    out["c1_01_001"] = signal_001.astype(float)
    out["c1_01_002"] = signal_002
    out["c1_01_003"] = signal_003.astype(float)
    
    out = out.replace([np.inf, -np.inf], np.nan)
    return out
```

**Expected performance:**
- WR+ for c1_01_001: 55-60%
- Correlation: 0.03-0.05
- Warmup: 5 bars

### 12. Common Mistakes to Avoid

**Mistake 1:** Using long windows (> 20 bars)
- Fix: Maximum 20 bars, preferably 5-10 bars

**Mistake 2:** Using swing indicators (RSI, MACD)
- Fix: These don't work at 5-minute timeframe

**Mistake 3:** Only volume without price
- Fix: Combine volume with price action

**Mistake 4:** Binary flags only
- Fix: Use continuous values (ratios, correlations)

**Mistake 5:** No normalization
- Fix: Normalize against recent average

### 13. Deliverables

**From mathematician team:**
1. New equation file(s) with categories designed for 5-minute
2. Individual test results for each equation (WR+, correlation)
3. Mathematical formulas for each equation
4. Category descriptions explaining logic

**Testing methodology:**
- Use provided VN30F1M data
- Test each equation individually
- Verify WR+ > 52%
- Verify no look-ahead bias
- Test on different time periods

### 14. Timeline

**Phase 1:** Design new equations (2-3 weeks)
**Phase 2:** Individual testing (1 week)
**Phase 3:** Implementation and ML training (1 week)
**Phase 4:** Backtesting and validation (1 week)
**Phase 5:** Paper trading (2-4 weeks)

**Total:** 7-10 weeks

### 15. Contact

For questions:
- **Technical requirements:** Engineering team
- **Market microstructure:** Trading team
- **Data access:** Data team

---

## Appendix: Current Data Files

### Available for Testing
- `VN30F1M_1m.csv` - 1-minute OHLCV (113,521 bars)
- `VN30F1M_5m.csv` - 5-minute OHLCV (48,664 bars)

### Category Template
- `cats/cat_c1_01.py` - Volume Velocity (example)

### Audit Scripts
- `audit_b1_equations.py` - B1 audit
- `audit_b2_equations.py` - B2 audit
- `test_c1_01.py` - C1-01 test

### Documentation
- `B1_AUDIT_RESULTS.md` - B1 audit results
- `MATHEMATICIAN_BRIEF_5MINUTE.md` - Previous brief
- `FINAL_AUDIT_REPORT.md` - Final audit summary

---

**Status:** Waiting for new equations from mathematician team
**Priority:** CRITICAL - Current equations are not applicable
**Deadline:** TBD
