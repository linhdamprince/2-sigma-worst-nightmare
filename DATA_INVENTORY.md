# DATA INVENTORY
## Available VN30 Futures Data

**Last Updated:** 2026-11-30

---

## 📊 TICK-LEVEL DATA

### vn30f_raw_huggingface.csv
- **Type:** Tick-level trade data
- **Rows:** 311,849 ticks
- **Size:** 11.62 MB
- **Date Range:** 2025-09-15 09:00:00.000001 to 2025-09-19 13:22:36.052241
- **Duration:** ~4.5 days (Sep 15-19, 2025)
- **Columns:**
  - `DateTime`: Timestamp with microsecond precision
  - `Volume`: Trade volume
  - `Price`: Trade price
  - `MarketOrderType`: Order type ('B' = Buy, 'M' = Market, '-' = Unknown)

**Capabilities:**
- ✅ Trade-by-trade data
- ✅ Trade direction (Buy/Sell)
- ✅ Volume per trade
- ✅ Microsecond timestamps
- ❌ No bid/ask prices
- ❌ No order book depth
- ❌ No queue position

**Use Cases:**
- Order flow imbalance
- Trade intensity analysis
- Volume acceleration
- Microstructure features
- Short-term momentum (sub-minute)

---

## 📈 1-MINUTE OHLCV DATA

### VN30F1M_1m.csv
- **Type:** 1-minute OHLCV bars
- **Rows:** 113,521 bars
- **Size:** 5.77 MB
- **Date Range:** 2025-01-02 02:35:00 to 2026-11-26 07:45:00
- **Duration:** ~1.9 years
- **Columns:**
  - `timestamp`: Timestamp
  - `open`: Open price
  - `high`: High price
  - `low`: Low price
  - `close`: Close price
  - `volume`: Volume

**Capabilities:**
- ✅ High frequency (1-minute)
- ✅ Long historical (1.9 years)
- ✅ Standard OHLCV
- ❌ No trade direction
- ❌ No bid/ask

**Use Cases:**
- Short-term indicators (1-60 minute horizon)
- Intraday patterns
- Volatility analysis
- Standard technical indicators

---

## 📊 5-MINUTE OHLCV DATA

### VN30F1M_5m.csv
- **Type:** 5-minute OHLCV bars
- **Rows:** 48,664 bars
- **Size:** 2.51 MB
- **Date Range:** 2023-01-03 02:00:00 to 2026-11-26 07:45:00
- **Duration:** ~3.9 years
- **Columns:**
  - `timestamp`: Timestamp
  - `open`: Open price
  - `high`: High price
  - `low`: Low price
  - `close`: Close price
  - `volume`: Volume

**Capabilities:**
- ✅ 5-minute granularity (matches target horizon)
- ✅ Long historical (3.9 years)
- ✅ Standard OHLCV
- ❌ No trade direction
- ❌ No bid/ask

**Use Cases:**
- 5-minute prediction (target horizon)
- Medium-term indicators
- Backtesting 5-minute strategies
- Model training/validation

### vn30_5min_bars.csv
- **Type:** 5-minute OHLCV bars (recent)
- **Rows:** 39 bars
- **Size:** 0.00 MB
- **Date Range:** 2026-11-26 09:00:00 to 2026-11-26 13:40:00
- **Duration:** 1 day (Nov 26, 2026)
- **Columns:**
  - `datetime`: Timestamp
  - `open`, `high`, `low`, `close`, `volume`

**Capabilities:**
- ✅ Recent data
- ❌ Very short history (39 bars only)

**Use Cases:**
- Recent data verification
- Real-time testing

### VN30F1M_5m_test.csv
- **Type:** 5-minute OHLCV bars (test set)
- **Rows:** 1,029 bars
- **Size:** 0.05 MB
- **Date Range:** 2026-10-28 06:00:00 to 2026-11-27 04:20:00
- **Duration:** ~1 month
- **Columns:**
  - `timestamp`, `open`, `high`, `low`, `close`, `volume`

**Use Cases:**
- Out-of-sample testing
- Model validation

---

## 📅 DAILY OHLCV DATA

### vn30_daily_bars.csv
- **Type:** Daily OHLCV bars
- **Rows:** 4,290 bars
- **Size:** 0.20 MB
- **Date Range:** 2009-01-05 to 2026-03-18
- **Duration:** ~17 years
- **Columns:**
  - `datetime`: Timestamp
  - `open`, `high`, `low`, `close`, `volume`

**Capabilities:**
- ✅ Very long historical (17 years)
- ✅ Daily granularity
- ❌ Too coarse for 5-minute prediction

**Use Cases:**
- Long-term trend analysis
- Seasonality studies
- Reference only (not for 5-minute models)

---

## 🎯 DATA RECOMMENDATION FOR LAYER 2

### For Layer 2 Microstructure Equations:

**Primary Data Source:** `vn30f_raw_huggingface.csv` (Tick-level)
- ✅ Contains trade direction (Buy/Sell)
- ✅ Contains volume per trade
- ✅ Contains microsecond timestamps
- ✅ Enables true microstructure features

**Limitations:**
- ❌ Only 4.5 days of data (311,849 ticks)
- ❌ No bid/ask prices
- ❌ No order book depth

**Workarounds:**
1. **Derive bid/ask from tick data:**
   - If consecutive trades at same price with B → S direction change, assume that price is a bid/ask level
   - Use rolling mid-price estimation

2. **Aggregation:**
   - Aggregate ticks to 1-second or 5-second bars
   - Compute order flow imbalance per second
   - Compute trade intensity per second

3. **DNSE Live Streaming:**
   - Use DNSE WebSocket for real-time tick data with bid/ask
   - Archive real-time data for historical use

---

## 📋 FEATURE MATRIX

| Feature | 1m OHLCV | 5m OHLCV | Tick Data | DNSE Live |
|---------|----------|----------|-----------|-----------|
| Price | ✅ | ✅ | ✅ | ✅ |
| Volume | ✅ | ✅ | ✅ | ✅ |
| Trade Direction | ❌ | ❌ | ✅ | ✅ |
| Bid/Ask | ❌ | ❌ | ❌ | ✅ |
| Order Book Depth | ❌ | ❌ | ❌ | ❓ |
| Microsecond Timestamp | ❌ | ❌ | ✅ | ✅ |
| Historical Length | 1.9y | 3.9y | 4.5d | ❌ (live only) |

---

## 🔧 DATA PROCESSING RECOMMENDATIONS

### 1. Aggregate Tick Data to Higher Frequency
```python
# Convert tick data to 1-second bars
df_tick = pd.read_csv('vn30f_raw_huggingface.csv')
df_tick['DateTime'] = pd.to_datetime(df_tick['DateTime'])
df_tick.set_index('DateTime', inplace=True)

# Resample to 1-second
df_1s = df_tick.resample('1S').agg({
    'Price': 'ohlc',
    'Volume': 'sum',
    'MarketOrderType': lambda x: (x == 'B').sum()  # Count buy trades
})
```

### 2. Compute Order Flow Imbalance
```python
# OFI = buy_volume - sell_volume
df_tick['buy_vol'] = df_tick['Volume'].where(df_tick['MarketOrderType'] == 'B', 0)
df_tick['sell_vol'] = df_tick['Volume'].where(df_tick['MarketOrderType'] != 'B', 0)
df_tick['ofi'] = df_tick['buy_vol'] - df_tick['sell_vol']
```

### 3. Compute Trade Intensity
```python
# Trades per second
df_tick['trade_count'] = 1
df_intensity = df_tick.resample('1S')['trade_count'].sum()
```

### 4. Merge with OHLCV Data
```python
# Align tick-based features with 5-minute bars
df_5m = pd.read_csv('VN30F1M_5m.csv')
df_5m['timestamp'] = pd.to_datetime(df_5m['timestamp'])
df_5m.set_index('timestamp', inplace=True)

# Aggregate tick features to 5-minute
ofi_5m = df_tick.resample('5T')['ofi'].sum()
```

---

## 📊 DATA QUALITY CHECKS

### Tick Data (vn30f_raw_huggingface.csv)
- ✅ 311,849 ticks over 4.5 days
- ✅ Average: ~69,000 ticks/day
- ✅ ~860 ticks/minute during trading hours
- ⚠️ Short duration (only 4.5 days)
- ⚠️ Need more historical tick data for robust testing

### 1-Minute Data (VN30F1M_1m.csv)
- ✅ 113,521 bars over 1.9 years
- ✅ Good for backtesting
- ✅ Sufficient sample size

### 5-Minute Data (VN30F1M_5m.csv)
- ✅ 48,664 bars over 3.9 years
- ✅ Ideal for 5-minute prediction target
- ✅ Sufficient for train/validation/test split

---

## 🎯 RECOMMENDED DATA STRATEGY

### For Layer 2 Development:

**Phase 1: Use Available Data**
1. Primary: `VN30F1M_5m.csv` for backtesting
2. Secondary: `vn30f_raw_huggingface.csv` for microstructure feature development
3. Limit tick data features to short lookback (due to 4.5-day history)

**Phase 2: Acquire More Tick Data**
1. Use DNSE WebSocket to archive real-time tick data
2. Target: 6-12 months of historical tick data
3. Required: bid/ask, order book depth if available

**Phase 3: Alternative Data Sources**
1. TCBS derivative WebSocket
2. SSI FastConnect
3. Vietstock DataFeed
4. Consider purchasing from institutional providers

---

## 📝 DATA LIMITATIONS

### Current Limitations:
1. **Tick data duration:** Only 4.5 days (insufficient for robust testing)
2. **No bid/ask:** Cannot compute spread, order book imbalance
3. **No order book depth:** Cannot compute queue position, depth features
4. **No institutional tick data:** Missing from alternative providers

### Impact on Layer 2:
- Microstructure features limited to trade-level (OFI, intensity)
- Cannot implement order book features (depth imbalance, queue position)
- Tick-based features may overfit to 4.5-day sample
- Need DNSE live streaming for real microstructure features

---

## 🔍 NEXT STEPS

1. **Immediate:** Use `VN30F1M_5m.csv` for initial Layer 2 testing
2. **Short-term:** Aggregate `vn30f_raw_huggingface.csv` to 1-second bars
3. **Medium-term:** Set up DNSE WebSocket to archive real-time tick data
4. **Long-term:** Acquire 6-12 months of historical tick data with bid/ask

---

**Document Owner:** Data Team
**Last Updated:** 2026-11-30
