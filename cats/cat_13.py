from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_13(frame: pd.DataFrame, n_bars_day: int = N_BARS_DAY_DEFAULT) -> pd.DataFrame:
    """
    CAT 13 — Mean reversion vs momentum (5m) (20 equations: eq_261 .. eq_280).
    Không lookahead; EMA/Wilder adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    r1 = c.pct_change(1)
    r3 = c.pct_change(3)


    r1_mean20 = r1.rolling(20, min_periods=20).mean()
    r1_std20 = r1.rolling(20, min_periods=20).std()
    r1_z20 = (r1 - r1_mean20) / (r1_std20 + EPS)


    r3_mean20 = r3.rolling(20, min_periods=20).mean()
    r3_std20 = r3.rolling(20, min_periods=20).std()
    r3_z20 = (r3 - r3_mean20) / (r3_std20 + EPS)


    rsi_5 = _rsi(c, 5)
    rsi_14 = _rsi(c, 14)
    _ = rsi_14


    bb_mid_20 = c.rolling(20, min_periods=20).mean()
    bb_std_20 = c.rolling(20, min_periods=20).std()
    bb_upper_20 = bb_mid_20 + 2.0 * bb_std_20
    bb_lower_20 = bb_mid_20 - 2.0 * bb_std_20


    c_mean50 = c.rolling(50, min_periods=50).mean()
    c_std50 = c.rolling(50, min_periods=50).std()


    c_mean48 = c.rolling(48, min_periods=48).mean()
    c_std48 = c.rolling(48, min_periods=48).std()


    ema21 = c.ewm(span=21, adjust=False).mean()
    ema50 = c.ewm(span=50, adjust=False).mean()


    atr14 = _atr(h, l, c, 14)
    atr14_daily = atr14 * np.sqrt(float(n_bars_day))


    vol_mean20 = v.rolling(20, min_periods=20).mean()
    vol_std20 = v.rolling(20, min_periods=20).std()
    vol_z_20_series = (v - vol_mean20) / (vol_std20 + EPS)


    day = pd.to_datetime(frame["datetime"]).dt.date
    day_open = o.groupby(day).transform("first")
    prev_close_by_day = c.groupby(day).last().shift(1)
    prev_close = day.map(prev_close_by_day).astype(np.float64)
    overnight_gap = (day_open - prev_close) / (prev_close + EPS)


    r1_lag1 = r1.shift(1)
    r1_z20_lag1 = r1_z20.shift(1)
    sign_r1_lag1 = pd.Series(np.nan, index=c.index, dtype=np.float64)
    s_valid = r1_lag1.notna()
    sign_r1_lag1.loc[s_valid] = np.sign(r1_lag1.loc[s_valid])


    big_bar_lag1_mask = _causal_bool(r1_z20_lag1.abs() > 2.0, r1_z20_lag1.notna())
    big_up_lag1_mask = _causal_bool(r1_z20_lag1 > 2.0, r1_z20_lag1.notna())
    big_dn_lag1_mask = _causal_bool(r1_z20_lag1 < -2.0, r1_z20_lag1.notna())


    mr1_mask = _causal_bool(r1_z20.abs() > 1.5, r1_z20.notna())
    mr3_mask = _causal_bool(r3_z20.abs() > 1.5, r3_z20.notna())


    gap_thresh = 0.5 * atr14_daily / (c + EPS)
    gap_rev_valid = overnight_gap.notna() & gap_thresh.notna()
    gap_rev_mask = _causal_bool(overnight_gap.abs() > gap_thresh, gap_rev_valid)


    vol_z_lag1 = vol_z_20_series.shift(1)
    climax_lag1_mask = _causal_bool(vol_z_lag1 > 2.0, vol_z_lag1.notna())


    eq_261 = -sign_r1_lag1 * big_bar_lag1_mask
    eq_262 = r1 * big_up_lag1_mask
    eq_263 = r1 * big_dn_lag1_mask
    eq_264 = _causal_bool(rsi_5 < 20.0, rsi_5.notna())
    eq_265 = _causal_bool(rsi_5 > 80.0, rsi_5.notna())
    eq_266 = _causal_bool(c < bb_lower_20, c.notna() & bb_lower_20.notna())
    eq_267 = _causal_bool(c > bb_upper_20, c.notna() & bb_upper_20.notna())
    eq_268 = (c - bb_mid_20) / (bb_std_20 + EPS)
    eq_269 = (c - c_mean50) / (c_std50 + EPS)
    eq_270 = (c - ema21) / (atr14 + EPS)
    eq_271 = (c - ema50) / (atr14 + EPS)
    eq_272 = (c - bb_mid_20) / (bb_std_20 + EPS)
    eq_273 = (c - c_mean48) / (c_std48 + EPS)
    eq_274 = -r1 * mr1_mask
    eq_275 = -r3 * mr3_mask
    eq_276 = _causal_bool(c > (ema21 + 2.0 * atr14), c.notna() & ema21.notna() & atr14.notna())
    eq_277 = _causal_bool(c < (ema21 - 2.0 * atr14), c.notna() & ema21.notna() & atr14.notna())
    eq_278 = -overnight_gap * gap_rev_mask
    eq_279 = -r1 * climax_lag1_mask
    eq_280 = (c - bb_lower_20) / (bb_upper_20 - bb_lower_20 + EPS)


    out = pd.DataFrame(
        {
            "eq_261": eq_261,
            "eq_262": eq_262,
            "eq_263": eq_263,
            "eq_264": eq_264,
            "eq_265": eq_265,
            "eq_266": eq_266,
            "eq_267": eq_267,
            "eq_268": eq_268,
            "eq_269": eq_269,
            "eq_270": eq_270,
            "eq_271": eq_271,
            "eq_272": eq_272,
            "eq_273": eq_273,
            "eq_274": eq_274,
            "eq_275": eq_275,
            "eq_276": eq_276,
            "eq_277": eq_277,
            "eq_278": eq_278,
            "eq_279": eq_279,
            "eq_280": eq_280,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_13.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_13 import build_cat_13  # noqa: E402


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