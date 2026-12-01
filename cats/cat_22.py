from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_22(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 22 — Conditional (5m) (20 equations: eq_431 .. eq_450).
    Không lookahead; EMA/Wilder adjust=False; dùng helper từ helpers.py; giữ NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    r1 = c.pct_change(1)
    r5 = c.pct_change(5)


    dt = pd.to_datetime(frame["datetime"])
    day = dt.dt.date
    hour_min = dt.dt.hour * 60 + dt.dt.minute
    _ = hour_min


    bars_since_open = frame.groupby(day).cumcount()
    bars_to_close = SESSION_BARS_PER_DAY - bars_since_open - 1


    vol_mean20 = v.rolling(20, min_periods=20).mean()
    vol_std20 = v.rolling(20, min_periods=20).std()
    vol_z_20 = (v - vol_mean20) / (vol_std20 + EPS)


    range_pct = (h - l) / (c + EPS)
    range_mean20 = range_pct.rolling(20, min_periods=20).mean()
    range_z20 = range_pct / (range_mean20 + EPS)


    tp = (h + l + c) / 3.0
    cum_pv = (tp * v).groupby(day).cumsum()
    cum_v = v.groupby(day).cumsum()
    vwap = cum_pv / (cum_v + EPS)


    ema21 = c.ewm(span=21, adjust=False).mean()
    rsi_14 = _rsi(c, 14)


    hh10_prev = h.rolling(10, min_periods=10).max().shift(1)
    ll10_prev = l.rolling(10, min_periods=10).min().shift(1)
    hh20_prev = h.rolling(20, min_periods=20).max().shift(1)
    ll20_prev = l.rolling(20, min_periods=20).min().shift(1)


    bb_mid_20 = c.rolling(20, min_periods=20).mean()
    bb_std_20 = c.rolling(20, min_periods=20).std()
    bb_width_20 = 2.0 * bb_std_20 / (bb_mid_20 + EPS)
    bb_w_mean50 = bb_width_20.rolling(50, min_periods=50).mean()
    squeeze_flag = _causal_mask(
        bb_width_20 < 0.7 * bb_w_mean50,
        bb_width_20.notna() & bb_w_mean50.notna(),
    )


    adx_14, _, _ = _adx_di(h, l, c, 14)
    slope_20 = _linreg_slope(c, 20)
    choppiness_14 = _choppiness(h, l, c, 14)


    r1_mean20 = r1.rolling(20, min_periods=20).mean()
    r1_std20 = r1.rolling(20, min_periods=20).std()
    r1_z20_shift1 = ((r1 - r1_mean20) / (r1_std20 + EPS)).shift(1)


    m_high_vol = _causal_mask(vol_z_20 > 1.0, vol_z_20.notna())
    m_low_vol = _causal_mask(vol_z_20 < -0.5, vol_z_20.notna())
    m_high_rng = _causal_mask(range_z20 > 1.0, range_z20.notna())
    m_low_rng = _causal_mask(range_z20 < 0.5, range_z20.notna())
    m_above_vwap = _causal_mask(c > vwap, c.notna() & vwap.notna())
    m_below_vwap = _causal_mask(c < vwap, c.notna() & vwap.notna())
    m_above_ema21 = _causal_mask(c > ema21, c.notna() & ema21.notna())
    m_below_ema21 = _causal_mask(c < ema21, c.notna() & ema21.notna())
    m_at_open = (bars_since_open <= 5).astype(np.float64)
    m_at_close = (bars_to_close <= 5).astype(np.float64)


    h_lag1 = h.shift(1)
    l_lag1 = l.shift(1)
    m_after_bo = _causal_mask(h_lag1 > hh20_prev, h_lag1.notna() & hh20_prev.notna())
    m_after_bd = _causal_mask(l_lag1 < ll20_prev, l_lag1.notna() & ll20_prev.notna())


    m_big_up_lag1 = _causal_mask(r1_z20_shift1 > 2.0, r1_z20_shift1.notna())
    m_big_dn_lag1 = _causal_mask(r1_z20_shift1 < -2.0, r1_z20_shift1.notna())


    m_rsi_ob = _causal_mask(rsi_14 > 70.0, rsi_14.notna())
    m_rsi_os = _causal_mask(rsi_14 < 30.0, rsi_14.notna())


    brk_hh10 = _causal_mask(h > hh10_prev, h.notna() & hh10_prev.notna())
    brk_ll10 = _causal_mask(l < ll10_prev, l.notna() & ll10_prev.notna())
    sq_lag1 = squeeze_flag.shift(1)


    chop_low = _causal_mask(choppiness_14 < 38.2, choppiness_14.notna())


    eq_431 = r5 * m_high_vol
    eq_432 = r5 * m_low_vol
    eq_433 = r5 * m_high_rng
    eq_434 = r5 * m_low_rng
    eq_435 = r5 * m_above_vwap
    eq_436 = r5 * m_below_vwap
    eq_437 = r5 * m_above_ema21
    eq_438 = r5 * m_below_ema21
    eq_439 = r5 * m_at_open
    eq_440 = r5 * m_at_close
    eq_441 = r5 * m_after_bo
    eq_442 = r5 * m_after_bd
    eq_443 = r5 * m_big_up_lag1
    eq_444 = r5 * m_big_dn_lag1
    eq_445 = r5 * m_rsi_ob
    eq_446 = r5 * m_rsi_os
    eq_447 = brk_hh10 * sq_lag1
    eq_448 = brk_ll10 * sq_lag1
    eq_449 = adx_14 * _causal_sign(slope_20)
    eq_450 = _causal_sign(r5) * chop_low


    out = pd.DataFrame(
        {
            "eq_431": eq_431,
            "eq_432": eq_432,
            "eq_433": eq_433,
            "eq_434": eq_434,
            "eq_435": eq_435,
            "eq_436": eq_436,
            "eq_437": eq_437,
            "eq_438": eq_438,
            "eq_439": eq_439,
            "eq_440": eq_440,
            "eq_441": eq_441,
            "eq_442": eq_442,
            "eq_443": eq_443,
            "eq_444": eq_444,
            "eq_445": eq_445,
            "eq_446": eq_446,
            "eq_447": eq_447,
            "eq_448": eq_448,
            "eq_449": eq_449,
            "eq_450": eq_450,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
3. tests/test_cat_22.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_22 import build_cat_22  # noqa: E402


FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "golden_ohlcv.csv"




def _make_multiday_vn30f(n_bars: int = 1200, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2026-01-05", periods=(n_bars // 51) + 2)
    timestamps = []
    for d in dates:
        morning = pd.date_range(f"{d.date()} 09:00:00", periods=30, freq="5min")
        afternoon = pd.date_range(f"{d.date()} 13:00:00", periods=21, freq="5min")
        timestamps.extend(morning)
        timestamps.extend(afternoon)
    timestamps = timestamps[:n_bars]


    steps = rng.normal(loc=0.0, scale=1.5, size=n_bars)
    close = 1300.0 + np.cumsum(steps)
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    spread_up = rng.uniform(0.2, 2.5, size=n_bars)
    spread_dn = rng.uniform(0.2, 2.5, size=n_bars)
    high = np.maximum(open_, close) + spread_up
    low = np.minimum(open_, close) - spread_dn
    volume = rng.integers(500, 5000, size=n_bars).astype(float)


    return pd.DataFrame(
        {
            "datetime": timestamps,
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "volume": volume,
        }
    )