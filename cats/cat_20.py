from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_20(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 20 — Volume-price confirmation (20 equations: eq_391 .. eq_410).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    r1 = c.pct_change(1)
    r5 = c.pct_change(5)
    day = pd.to_datetime(frame["datetime"]).dt.date


    r1_mean20 = r1.rolling(20, min_periods=20).mean()
    r1_std20 = r1.rolling(20, min_periods=20).std()
    r1_z20 = (r1 - r1_mean20) / (r1_std20 + EPS)


    vol_mean20 = v.rolling(20, min_periods=20).mean()
    vol_std20 = v.rolling(20, min_periods=20).std()
    vol_z_20_series = (v - vol_mean20) / (vol_std20 + EPS)


    hl_diff = h - l
    has_range = hl_diff > 0.0
    close_loc = pd.Series(
        np.where(has_range, (c - l) / (hl_diff + EPS), 0.5),
        index=frame.index,
        dtype=np.float64,
    )


    tp = (h + l + c) / 3.0
    cum_pv = (tp * v).groupby(day).cumsum()
    cum_v = v.groupby(day).cumsum()
    vwap = cum_pv / (cum_v + EPS)


    delta_proxy = (2.0 * close_loc - 1.0) * v
    cum_delta_intraday = delta_proxy.groupby(day).cumsum()


    sign_r1 = _causal_sign(r1)
    obv = (sign_r1 * v).cumsum()
    obv_slope_5_series = obv.diff(5)


    ad_mult = pd.Series(
        np.where(has_range, (2.0 * c - h - l) / (hl_diff + EPS), 0.0),
        index=frame.index,
        dtype=np.float64,
    )
    ad_line = (ad_mult * v).cumsum()
    ad_slope_5_series = ad_line.diff(5)


    v_r1_vol20 = r1.notna() & v.notna() & vol_mean20.notna()
    v_z2 = r1_z20.notna() & vol_z_20_series.notna()
    v_exh = v_z_20_series.notna() & close_loc.notna() & r1_z20.notna()


    sgn_obv5 = _causal_sign(obv_slope_5_series)
    sgn_r5 = _causal_sign(r5)
    v_obv_r5 = sgn_obv5.notna() & sgn_r5.notna()


    sgn_ad5 = _causal_sign(ad_slope_5_series)
    v_ad_r5 = sgn_ad5.notna() & sgn_r5.notna()


    v_c_vwap_r1 = c.notna() & vwap.notna() & r1.notna()
    v_delta_r1 = delta_proxy.notna() & r1.notna()


    obv_diff10 = obv.diff(10)
    obv_d10_mean60 = obv_diff10.rolling(60, min_periods=60).mean()
    obv_d10_std60 = obv_diff10.rolling(60, min_periods=60).std()


    eq_391 = _causal_bool((r1 > 0.0) & (v > vol_mean20), v_r1_vol20)
    eq_392 = _causal_bool((r1 < 0.0) & (v > vol_mean20), v_r1_vol20)
    eq_393 = _causal_bool((r1 > 0.0) & (v < vol_mean20), v_r1_vol20)
    eq_394 = _causal_bool((r1 < 0.0) & (v < vol_mean20), v_r1_vol20)


    eq_395 = _causal_bool((r1_z20 > 2.0) & (vol_z_20_series > 2.0), v_z2)
    eq_396 = _causal_bool((r1_z20 < -2.0) & (vol_z_20_series > 2.0), v_z2)
    eq_397 = _causal_bool((vol_z_20_series > 2.0) & (r1_z20.abs() < 0.5), v_z2)
    eq_398 = _causal_bool(
        (vol_z_20_series > 2.0) & (close_loc < 0.3) & (r1_z20 > 1.0),
        v_exh,
    )
    eq_399 = _causal_bool(
        (vol_z_20_series > 2.0) & (close_loc > 0.7) & (r1_z20 < -1.0),
        v_exh,
    )


    eq_400 = _causal_bool(sgn_obv5 == sgn_r5, v_obv_r5)
    eq_401 = _causal_bool(sgn_obv5 != sgn_r5, v_obv_r5)
    eq_402 = _causal_bool(sgn_ad5 == sgn_r5, v_ad_r5)
    eq_403 = _causal_bool((c > vwap) & (r1 > 0.0), v_c_vwap_r1)


    eq_404 = _causal_bool((delta_proxy > 0.0) & (r1 > 0.0), v_delta_r1)
    eq_405 = _causal_bool((delta_proxy < 0.0) & (r1 < 0.0), v_delta_r1)
    eq_406 = _causal_bool((delta_proxy < 0.0) & (r1 > 0.0), v_delta_r1)
    eq_407 = _causal_bool((delta_proxy > 0.0) & (r1 < 0.0), v_delta_r1)


    eq_408 = cum_delta_intraday.diff(10)
    eq_409 = (obv_diff10 - obv_d10_mean60) / (obv_d10_std60 + EPS)
    eq_410 = r1.rolling(20, min_periods=20).corr(v)


    out = pd.DataFrame(
        {
            "eq_391": eq_391,
            "eq_392": eq_392,
            "eq_393": eq_393,
            "eq_394": eq_394,
            "eq_395": eq_395,
            "eq_396": eq_396,
            "eq_397": eq_397,
            "eq_398": eq_398,
            "eq_399": eq_399,
            "eq_400": eq_400,
            "eq_401": eq_401,
            "eq_402": eq_402,
            "eq_403": eq_403,
            "eq_404": eq_404,
            "eq_405": eq_405,
            "eq_406": eq_406,
            "eq_407": eq_407,
            "eq_408": eq_408,
            "eq_409": eq_409,
            "eq_410": eq_410,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_20.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_20 import build_cat_20  # noqa: E402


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