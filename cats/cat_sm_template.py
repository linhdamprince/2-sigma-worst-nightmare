"""
TEMPLATE FOR 5-MINUTE SCALPING EQUATIONS

Guidelines for designing equations for 5-minute ahead prediction:

1. FOCUS ON INTRADAY MOMENTUM:
   - Short-term price momentum (1-5 minute lags)
   - Volume acceleration/surges
   - Tick direction patterns
   - Bid-ask spread pressure

2. AVOID SWING TRADING FEATURES:
   - Don't use long EMA (20+, 50+ periods)
   - Don't use daily/weekly rolling windows
   - Don't use long-term accumulation/distribution

3. USE SHORT-TERM FEATURES:
   - EMA 3-9 periods
   - Rolling windows 5-20 periods
   - Tick velocity/acceleration
   - Volume ratio comparisons (current vs recent)

4. HANDLE NOISE:
   - Use smoothing filters
   - Threshold-based signals
   - Confirmation from multiple indicators
   - Avoid binary flags - use continuous values

5. EQUATION FORMAT:
   def build_cat_xx(df):
       """
       Category description
       Focus: [momentum/volume/order_flow/etc]
       """
       close = df['close'].values
       volume = df['volume'].values
       high = df['high'].values
       low = df['low'].values

       EPS = 1e-9

       # Example: Short-term momentum
       momentum_3 = (close - np.roll(close, 3)) / (np.roll(close, 3) + EPS)
       momentum_5 = (close - np.roll(close, 5)) / (np.roll(close, 5) + EPS)

       # Example: Volume acceleration
       vol_ma5 = np.convolve(volume, np.ones(5)/5, mode='same')
       vol_accel = (volume - vol_ma5) / (vol_ma5 + EPS)

       # Example: Price velocity
       price_vel = (close - np.roll(close, 1)) / (np.roll(close, 1) + EPS)

       # Return dictionary of equation values
       return {
           'momentum_3': momentum_3,
           'momentum_5': momentum_5,
           'vol_accel': vol_accel,
           'price_vel': price_vel,
       }

6. NAMING CONVENTION:
   - Category: cat_sm_01 (sm = scalping momentum)
   - Equations: sm01, sm02, sm03, etc.
   - Use descriptive names: 'momentum_3m', 'vol_surge_5m', etc.

7. TESTING:
   - Use test_5min_equation.py to test individual equation
   - Check correlation with 5-minute ahead return
   - Win rate should be > 52% to be useful
   - Avoid equations with win rate < 50%

8. EXAMPLE CATEGORIES TO CREATE:
   - Short-term momentum (EMA 3-9)
   - Volume surge detection
   - Tick velocity/acceleration
   - Price range expansion
   - Intraday volatility regime
   - Order flow imbalance proxies
   - Opening/closing gap patterns
   - Time-of-day effects
"""

import numpy as np
import pandas as pd

def build_cat_sm_01(df):
    """
    Short-term momentum - 3-9 period EMA alignment
    Focus: Price momentum over 15-45 minutes
    """
    close = df['close'].values
    EPS = 1e-9

    # Short EMAs
    ema3 = pd.Series(close).ewm(span=3, adjust=False).mean().values
    ema5 = pd.Series(close).ewm(span=5, adjust=False).mean().values
    ema9 = pd.Series(close).ewm(span=9, adjust=False).mean().values

    # Momentum alignment
    mom_3_5 = (ema3 - ema5) / (ema5 + EPS)
    mom_5_9 = (ema5 - ema9) / (ema9 + EPS)
    mom_3_9 = (ema3 - ema9) / (ema9 + EPS)

    # Price velocity
    price_vel_1 = (close - np.roll(close, 1)) / (np.roll(close, 1) + EPS)
    price_vel_3 = (close - np.roll(close, 3)) / (np.roll(close, 3) + EPS)

    return {
        'sm01': mom_3_5,
        'sm02': mom_5_9,
        'sm03': mom_3_9,
        'sm04': price_vel_1,
        'sm05': price_vel_3,
    }

def build_cat_sm_02(df):
    """
    Volume surge detection
    Focus: Volume acceleration indicating potential move
    """
    volume = df['volume'].values
    EPS = 1e-9

    # Volume moving averages
    vol_ma5 = np.convolve(volume, np.ones(5)/5, mode='same')
    vol_ma10 = np.convolve(volume, np.ones(10)/10, mode='same')
    vol_ma20 = np.convolve(volume, np.ones(20)/20, mode='same')

    # Volume acceleration
    vol_accel_5 = (volume - vol_ma5) / (vol_ma5 + EPS)
    vol_accel_10 = (volume - vol_ma10) / (vol_ma10 + EPS)

    # Volume ratio
    vol_ratio_5_10 = vol_ma5 / (vol_ma10 + EPS)
    vol_ratio_10_20 = vol_ma10 / (vol_ma20 + EPS)

    # Volume surge (current vs 5-period avg)
    vol_surge = volume / (vol_ma5 + EPS)

    return {
        'sm06': vol_accel_5,
        'sm07': vol_accel_10,
        'sm08': vol_ratio_5_10,
        'sm09': vol_ratio_10_20,
        'sm10': vol_surge,
    }

def build_cat_sm_03(df):
    """
    Price range expansion
    Focus: Range breakout indicating momentum
    """
    high = df['high'].values
    low = df['low'].values
    close = df['close'].values
    EPS = 1e-9

    # Range calculation
    range_5 = np.maximum(high - np.roll(high, 5), np.roll(low, 5) - low)
    range_10 = np.maximum(high - np.roll(high, 10), np.roll(low, 10) - low)

    # Range expansion
    range_exp_5 = (range_5 - np.roll(range_5, 1)) / (np.roll(range_5, 1) + EPS)
    range_exp_10 = (range_10 - np.roll(range_10, 1)) / (np.roll(range_10, 1) + EPS)

    # Close position in range
    close_pos_5 = (close - np.roll(low, 5)) / (range_5 + EPS)
    close_pos_10 = (close - np.roll(low, 10)) / (range_10 + EPS)

    return {
        'sm11': range_exp_5,
        'sm12': range_exp_10,
        'sm13': close_pos_5,
        'sm14': close_pos_10,
    }

def build_cat_sm_04(df):
    """
    Intraday volatility regime
    Focus: Volatility indicating move potential
    """
    close = df['close'].values
    EPS = 1e-9

    # Rolling volatility
    returns = np.diff(close, prepend=close[0]) / (close + EPS)
    vol_5 = np.convolve(returns**2, np.ones(5)/5, mode='same')
    vol_10 = np.convolve(returns**2, np.ones(10)/10, mode='same')
    vol_20 = np.convolve(returns**2, np.ones(20)/20, mode='same')

    # Volatility change
    vol_change_5 = (vol_5 - np.roll(vol_5, 1)) / (np.roll(vol_5, 1) + EPS)
    vol_change_10 = (vol_10 - np.roll(vol_10, 1)) / (np.roll(vol_10, 1) + EPS)

    # Volatility ratio
    vol_ratio_5_10 = vol_5 / (vol_10 + EPS)
    vol_ratio_10_20 = vol_10 / (vol_20 + EPS)

    return {
        'sm15': vol_change_5,
        'sm16': vol_change_10,
        'sm17': vol_ratio_5_10,
        'sm18': vol_ratio_10_20,
    }

def build_cat_sm_05(df):
    """
    Opening/closing gap patterns
    Focus: Gap behavior indicating intraday bias
    """
    open_ = df['open'].values
    close = df['close'].values
    high = df['high'].values
    low = df['low'].values
    EPS = 1e-9

    # Open to previous close
    prev_close = np.roll(close, 1)
    gap_open = (open_ - prev_close) / (prev_close + EPS)

    # Close to open (intraday move)
    intraday_move = (close - open_) / (open_ + EPS)

    # Close to high/low
    close_to_high = (close - low) / (high - low + EPS)
    close_to_low = (high - close) / (high - low + EPS)

    # Recent gap pattern
    gap_ma5 = np.convolve(gap_open, np.ones(5)/5, mode='same')
    gap_accel = (gap_open - gap_ma5) / (gap_ma5 + EPS)

    return {
        'sm19': gap_open,
        'sm20': intraday_move,
        'sm21': close_to_high,
        'sm22': close_to_low,
        'sm23': gap_accel,
    }
