# Mathematician Brief - Requirements for 5-Minute Scalping Equations

## Executive Summary

After comprehensive testing of 574 equations from two provided files, **none have predictive power for 5-minute VN30 Futures prediction**. The mathematician team needs to design new equations specifically for this timeframe.

## Audit Results

### File 1: "500 Equations for Momentum _ Velocity.txt"
- **Tested:** B1-01 through B1-20 (376 equations)
- **Result:** ALL BAD
- **Best individual feature:** WR+ = 47.8% (worse than random 48.6%)
- **Correlation:** -0.009 to -0.039 (negative or near zero)
- **Conclusion:** Not designed for 5-minute timeframe

### File 2: "Volume _ Flow confirmation.txt"
- **Tested:** B2-01 through B2-05 (98 equations)
- **Result:** 0 features with WR+ > 52%, 31 features with WR+ < 48%
- **Best individual feature:** WR+ = 49.3% (barely at random)
- **Conclusion:** Also not designed for 5-minute timeframe

### Why ML Model Showed ~60% Win Rate
The XGBoost model achieved ~60% win rate NOT because individual equations are good, but due to:
1. **Overfitting** - repeated testing on same test period
2. **Chance correlations** - with 376 features, some correlate by chance
3. **Feature engineering** - ML finding spurious patterns
4. **Not production-ready** - will likely fail in live trading

## Critical Requirement

**The equations must be designed specifically for 5-minute price prediction.**

Current equations appear to be designed for:
- Swing trading (hours/days)
- Trend following on longer timeframes
- NOT 5-minute scalping

Market noise at 5-minute level overwhelms these slow-moving signals.

## Data Available

### Historical Data
- **Instrument:** VN30 Futures (VN30F1M)
- **Timeframe:** 1-minute OHLCV (113,521 bars, 2025-2026)
- **5-minute data:** 48,664 bars (2023-2026)
- **Source:** DNSE Chart API

### Current Data Fields
- open, high, low, close, volume
- timestamp
- Available: 1-minute and 5-minute resolution

### Data NOT Available (But Needed)
- Tick-level order flow
- Bid-ask spread
- Level 2 order book
- Real-time delta (buy vs sell volume)
- Trade-by-trade data

## Target

**Predict whether price will go UP in the next 5 minutes.**

### Success Criteria
- **Individual equation:** WR+ > 52% when feature > 0
- **Minimum target:** 60% win rate for combined model
- **Ideal target:** 70%+ win rate
- **Trade frequency:** 5-10 trades/day applicable
- **Maximum drawdown:** < 5%

## Technical Requirements for New Equations

### 1. Timeframe Specificity
- **Prediction horizon:** 5 minutes (next bar)
- **Signal generation:** Every minute (1-minute bars)
- **Holding period:** 5 minutes (exactly 5 bars)
- **No look-ahead:** Cannot use future bars in calculation

### 2. Feature Characteristics
- **Short windows:** 1-20 periods maximum
- **No long EMA:** EMA > 20 periods too slow for 5-minute
- **Continuous values:** Prefer continuous over binary flags
- **High volatility:** Must handle noisy 5-minute data
- **No swing indicators:** Moving averages, trend lines don't work

### 3. What Works at 5-Minute Timeframe

Based on market microstructure theory, effective features include:

#### Volume Patterns
- **Volume acceleration:** dv/dt, d²v/dt²
- **Volume surges:** abnormal volume vs recent average
- **Volume divergence:** price moves without volume
- **Order flow imbalance:** (buy volume - sell volume) / total volume

#### Momentum Micro-Structure
- **Short-term velocity:** price change over 1-3 periods
- **Acceleration:** change in velocity
- **Jerk:** change in acceleration
- **Tick direction:** consecutive up/down ticks

#### Price-Volume Relationships
- **Volume-price correlation:** Rolling correlation (5-10 periods)
- **Relative volume:** current volume / average volume
- **Volume spikes:** sudden volume increases
- **Volume exhaustion:** declining volume after spike

#### Range & Volatility
- **Range expansion:** (high - low) vs recent average
- **Volatility regime:** high vs low volatility states
- **Gap patterns:** opening gaps
- **Inside/outside bars:** compression/expansion

#### Market Microstructure (If Available)
- **Bid-ask spread:** spread width
- **Order book imbalance:** bid vs ask volume
- **Trade intensity:** trades per minute
- **Delta:** buy volume - sell volume

### 4. What Does NOT Work at 5-Minute Timeframe

#### Indicators to AVOID
- **Long EMA/SMA:** > 20 periods
- **Swing indicators:** RSI, MACD with default parameters
- **Trend lines:** Too slow
- **Support/resistance:** Not relevant at 5-minute
- **Daily patterns:** Needs tick data
- **Oscillators:** Stochastic, CCI (designed for longer timeframes)

#### Why They Fail
- 5-minute price action is mostly random noise
- Trends don't form in 5 minutes
- Patterns change too quickly
- Indicators lag too much

## Implementation Guidelines

### Equation Design Principles

1. **Causality:** Only use past data (no future bars)
2. **Short windows:** Maximum 20 periods for rolling calculations
3. **Avoid NaN:** Ensure enough warmup data
4. **Continuous values:** Prefer normalized values over binary
5. **Finite values:** Handle division by zero, log(0), etc.

### Feature Engineering Approach

Instead of single equations, consider:

#### Composite Signals
```
if (volume > avg_volume * 1.5) and (velocity > 0) and (acceleration > 0):
    bullish = True
```

#### Regime Detection
```
if volatility < low_threshold:
    use_range_expansion_signals
else:
    use_momentum_signals
```

#### Multi-Timeframe Confirmation
```
if (1m_bullish) and (5m_bullish):
    strong_signal = True
```

### Testing Methodology

Before submitting equations, mathematicians should:

1. **Test individually:** Each equation should have WR+ > 52%
2. **Test on historical data:** Use provided VN30F1M data
3. **Verify no look-ahead:** Ensure causality
4. **Check correlation:** Feature should correlate with target
5. **Avoid redundancy:** Don't create duplicate features

## Format for New Equations

### Category Structure
Organize by theme (e.g., C1-01, C1-02, etc.):

```
C1-01 — Short-Term Volume Acceleration
- Description: Detect rapid volume changes
- Equations: 20 features
- Window: 5-10 periods
```

### Example of Good Equation

```python
# Volume surge detection
volume_ma5 = volume.rolling(5).mean()
volume_ma20 = volume.rolling(20).mean()
volume_ratio = volume / volume_ma5

# Signal: Volume surge (> 2x average)
c1_01_001 = (volume_ratio > 2.0).astype(float)
```

This would have:
- Clear logic
- Short window (5 periods)
- Specific threshold
- Interpretable meaning

## Deliverables

### Required
1. **New equation file** with categories designed for 5-minute
2. **Individual test results** for each equation (WR+, correlation)
3. **Category description** explaining the logic
4. **Mathematical formula** for each equation

### Optional but Recommended
1. **Backtest results** using provided data
2. **Expected performance** metrics
3. **Risk assessment** (max drawdown, etc.)
4. **Live trading considerations**

## Timeline

**Phase 1:** Design new equations (focus on volume acceleration, short-term momentum)
**Phase 2:** Test individually on historical data
**Phase 3:** Submit for implementation and ML training
**Phase 4:** Backtest with hybrid tiered strategy
**Phase 5:** Live paper trading validation

## Contact

For questions about:
- Data format: [Data team]
- Implementation: [Engineering team]
- Market microstructure: [Trading team]

---

## Appendix: Example of Working Equation (Hypothetical)

Based on audit, a potentially effective equation might be:

```
C1-01 — Volume Acceleration with Price Confirmation

c1_01_001 = (volume_ratio > 1.5) & (price_velocity > 0) & (volume_acceleration > 0)

Where:
- volume_ratio = current_volume / avg_volume_5min
- price_velocity = (close - close_5min_ago) / close_5min_ago
- volume_acceleration = volume_ratio.diff(1)

Logic: High volume, accelerating, with upward price momentum = bullish signal

Expected WR+: 55-60% (based on microstructure theory)
```

## Important Notes

1. **Do not copy from existing files** - They don't work for 5-minute
2. **Focus on market microstructure** - Order flow, volume patterns
3. **Keep it simple** - Complex formulas don't work better at 5-minute
4. **Test thoroughly** - Don't assume, verify with data
5. **Be specific** - Define exact windows, thresholds, formulas

---

**Status:** Waiting for new equations from mathematician team
**Priority:** HIGH - Current equations are not applicable
**Deadline:** TBD (based on mathematician availability)
