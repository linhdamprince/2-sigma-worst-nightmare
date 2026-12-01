from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_24(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 24 — Composite ensembles (20 equations: eq_471 .. eq_490).
    Không lookahead; EMA/Wilder adjust=False; dùng helper từ helpers.py; giữ NaN warmup; inf -> NaN.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    r1 = c.pct_change(1)
    r3 = c.pct_change(3)
    r5 = c.pct_change(5)
    r10 = c.pct_change(10)
    r20 = c.pct_change(20)
    r48 = c.pct_change(48)
    _ = r48


    ema3 = c.ewm(span=3, adjust=False).mean()
    ema5 = c.ewm(span=5, adjust=False).mean()
    ema8 = c.ewm(span=8, adjust=False).mean()
    ema13 = c.ewm(span=13, adjust=False).mean()
    ema21 = c.ewm(span=21, adjust=False).mean()


    rsi_14 = _rsi(c, 14)


    hh14 = h.rolling(14, min_periods=14).max()
    ll14 = l.rolling(14, min_periods=14).min()
    stoch_14 = (c - ll14) / (hh14 - ll14 + EPS)


    tp = (h + l + c) / 3.0
    tp_mean20 = tp.rolling(20, min_periods=20).mean()
    mad = tp.rolling(20, min_periods=20).apply(
        lambda x: float(np.abs(x - x.mean()).mean()),
        raw=True,
    )
    cci_20 = (tp - tp_mean20) / (0.015 * mad + EPS)


    atr14 = _atr(h, l, c, 14)
    atr30 = _atr(h, l, c, 30)


    vol_mean20 = v.rolling(20, min_periods=20).mean()
    vol_std20 = v.rolling(20, min_periods=20).std()
    vol_z_20 = (v - vol_mean20) / (vol_std20 + EPS)


    atr_mean20 = atr14.rolling(20, min_periods=20).mean()
    atr_std20 = atr14.rolling(20, min_periods=20).std()
    atr_z_20 = (atr14 - atr_mean20) / (atr_std20 + EPS)


    real_vol_24 = r1.rolling(24, min_periods=24).std()
    r1_sig20 = r1.rolling(20, min_periods=20).std()


    day = pd.to_datetime(frame["datetime"]).dt.date
    day_open = o.groupby(day).transform("first")
    prev_close_by_day = c.groupby(day).last().shift(1)
    prev_close = day.map(prev_close_by_day).astype(np.float64)


    overnight_gap = (day_open - prev_close) / (prev_close + EPS)
    vs_day_open = (c - day_open) / (day_open + EPS)
    vs_prev_close = c / (prev_close + EPS) - 1.0


    cum_pv = (tp * v).groupby(day).cumsum()
    cum_v = v.groupby(day).cumsum()
    vwap = cum_pv / (cum_v + EPS)
    vwap_dev = (c - vwap) / (c + EPS)
    vwap_slope_3 = vwap.diff(3) / (vwap + EPS)


    hh10_prev = h.rolling(10, min_periods=10).max().shift(1)
    ll10_prev = l.rolling(10, min_periods=10).min().shift(1)
    hh20_prev = h.rolling(20, min_periods=20).max().shift(1)
    ll20_prev = l.rolling(20, min_periods=20).min().shift(1)


    slope_20 = _linreg_slope(c, 20)
    ema_align_3 = (
        _causal_sign(ema3 - ema5)
        + _causal_sign(ema5 - ema8)
        + _causal_sign(ema8 - ema13)
    )
    atr_ratio_14_30 = atr14 / (atr30 + EPS)


    s_r1 = _causal_sign(r1)
    s_r3 = _causal_sign(r3)
    s_r5 = _causal_sign(r5)
    s_r10 = _causal_sign(r10)
    s_r20 = _causal_sign(r20)


    eq_471 = 0.4 * s_r1 + 0.3 * s_r5 + 0.3 * s_r20
    eq_472 = 0.5 * s_r5 + 0.3 * s_r10 + 0.2 * s_r20
    eq_473 = (s_r1 + s_r3 + s_r5 + s_r10 + s_r20) / 5.0


    z_r1 = r1 / (r1_sig20 + EPS)
    z_r5 = r5 / (r1_sig20 * np.sqrt(5.0) + EPS)
    z_r10 = r10 / (r1_sig20 * np.sqrt(10.0) + EPS)
    z_r20 = r20 / (r1_sig20 * np.sqrt(20.0) + EPS)


    eq_474 = (z_r1 + z_r5 + z_r10 + z_r20) / 4.0
    eq_475 = 0.5 * z_r5 + 0.3 * z_r10 + 0.2 * z_r20


    eq_476 = s_r1 + s_r3 + s_r5 + s_r10 + s_r20
    eq_477 = _causal_sign(ema13 - ema21) + s_r10


    b_hh10 = _causal_bool(h > hh10_prev, h.notna() & hh10_prev.notna())
    b_hh20 = _causal_bool(h > hh20_prev, h.notna() & hh20_prev.notna())
    b_ll10 = _causal_bool(l < ll10_prev, l.notna() & ll10_prev.notna())
    b_ll20 = _causal_bool(l < ll20_prev, l.notna() & ll20_prev.notna())
    eq_478 = b_hh10 + b_hh20 - b_ll10 - b_ll20


    eq_479 = (
        _causal_sign(rsi_14 - 50.0)
        + _causal_sign(stoch_14 - 0.5)
        + _causal_sign(cci_20 / 100.0)
    )
    eq_480 = _causal_sign(vol_z_20) + _causal_sign(atr_z_20)
    eq_481 = vs_prev_close + vs_day_open + overnight_gap


    vol_z_clip = vol_z_20.clip(lower=-2.0, upper=2.0)
    eq_482 = eq_475 * (1.0 + vol_z_clip / 2.0)


    atr_hi_cond = _causal_bool(atr_ratio_14_30 > 1.5, atr_ratio_14_30.notna())
    eq_483 = -eq_475 * (1.0 + atr_hi_cond / 2.0)


    eq_484 = _causal_bool(eq_476.abs() >= 3.0, eq_476.notna())
    eq_485 = 0.3 * ema_align_3 + 0.3 * _causal_sign(slope_20) + 0.4 * s_r20
    eq_486 = eq_471 + eq_472 + eq_478 / 2.0
    eq_487 = _causal_sign(vwap_dev) + s_r5 + _causal_sign(vwap_slope_3)
    eq_488 = _causal_sign(vs_day_open) + s_r5 + s_r3
    eq_489 = eq_475 / (real_vol_24 + EPS)
    eq_490 = (s_r1 + s_r5 + _causal_sign(vwap_dev) + _causal_sign(slope_20)) / 4.0


    out = pd.DataFrame(
        {
            "eq_471": eq_471,
            "eq_472": eq_472,
            "eq_473": eq_473,
            "eq_474": eq_474,
            "eq_475": eq_475,
            "eq_476": eq_476,
            "eq_477": eq_477,
            "eq_478": eq_478,
            "eq_479": eq_479,
            "eq_480": eq_480,
            "eq_481": eq_481,
            "eq_482": eq_482,
            "eq_483": eq_483,
            "eq_484": eq_484,
            "eq_485": eq_485,
            "eq_486": eq_486,
            "eq_487": eq_487,
            "eq_488": eq_488,
            "eq_489": eq_489,
            "eq_490": eq_490,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_24.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_24 import build_cat_24  # noqa: E402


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