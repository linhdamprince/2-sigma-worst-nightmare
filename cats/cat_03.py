from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_03(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 03 — Intraday VWAP & bands (25 equations: eq_046 .. eq_070).
    VWAP và range trong ngày reset theo session-day = date của datetime; không lookahead.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    tp = (h + l + c) / 3.0
    day = pd.to_datetime(frame["datetime"]).dt.date


    cum_pv = (tp * v).groupby(day).cumsum()
    cum_v = v.groupby(day).cumsum()
    vwap = cum_pv / (cum_v + EPS)


    vwap_dev = (c - vwap) / (c + EPS)
    vwap_dev_std = vwap_dev.rolling(20, min_periods=20).std()


    vwap_upper1 = vwap + 1.0 * vwap_dev_std
    vwap_upper2 = vwap + 2.0 * vwap_dev_std
    vwap_lower1 = vwap - 1.0 * vwap_dev_std
    vwap_lower2 = vwap - 2.0 * vwap_dev_std


    sign_c_vwap = np.sign(c - vwap)
    vwap_cross = sign_c_vwap.diff()


    vwap_diff_3 = vwap.diff(3)
    vwap_diff_10 = vwap.diff(10)
    vwap_diff_10_mean60 = vwap_diff_10.rolling(60, min_periods=60).mean()
    vwap_diff_10_std60 = vwap_diff_10.rolling(60, min_periods=60).std()


    atr14 = _atr(h, l, c, 14)
    vol_ma20 = v.rolling(20, min_periods=20).mean()


    day_high = h.groupby(day).cummax()
    day_low = l.groupby(day).cummin()
    day_range = day_high - day_low


    eq_046 = vwap
    eq_047 = vwap_dev
    eq_048 = vwap_dev_std
    eq_049 = vwap_dev / (vwap_dev_std + EPS)
    eq_050 = vwap_upper1
    eq_051 = vwap_upper2
    eq_052 = vwap_lower1
    eq_053 = vwap_lower2
    eq_054 = (c > vwap).astype(np.float64)
    eq_055 = (c < vwap).astype(np.float64)
    eq_056 = vwap_cross
    eq_057 = vwap_diff_3 / (vwap + EPS)
    eq_058 = vwap_diff_10 / (vwap + EPS)
    eq_059 = (c - vwap_upper1) / (vwap_upper1 - vwap_upper2 + EPS)
    eq_060 = (c - vwap) / (2.0 * vwap_dev_std + EPS)
    eq_061 = (c - vwap) / (atr14 + EPS)
    eq_062 = (c > vwap).astype(np.float64).rolling(3, min_periods=3).sum()
    eq_063 = (vwap_diff_10 - vwap_diff_10_mean60) / (vwap_diff_10_std60 + EPS)
    eq_064 = tp
    eq_065 = c / (tp + EPS) - 1.0
    eq_066 = tp / (vwap + EPS) - 1.0
    eq_067 = (c - vwap) / (day_range + EPS)
    eq_068 = np.sign(vwap_diff_3)
    eq_069 = vwap_cross.abs().rolling(10, min_periods=10).sum()
    eq_070 = ((c - vwap) * v) / (vol_ma20 + EPS)


    out = pd.DataFrame(
        {
            "eq_046": eq_046,
            "eq_047": eq_047,
            "eq_048": eq_048,
            "eq_049": eq_049,
            "eq_050": eq_050,
            "eq_051": eq_051,
            "eq_052": eq_052,
            "eq_053": eq_053,
            "eq_054": eq_054,
            "eq_055": eq_055,
            "eq_056": eq_056,
            "eq_057": eq_057,
            "eq_058": eq_058,
            "eq_059": eq_059,
            "eq_060": eq_060,
            "eq_061": eq_061,
            "eq_062": eq_062,
            "eq_063": eq_063,
            "eq_064": eq_064,
            "eq_065": eq_065,
            "eq_066": eq_066,
            "eq_067": eq_067,
            "eq_068": eq_068,
            "eq_069": eq_069,
            "eq_070": eq_070,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_03.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_03 import build_cat_03  # noqa: E402
from helpers import EPS  # noqa: E402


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