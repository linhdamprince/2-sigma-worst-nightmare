from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_16(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 16 — Relative strength (19 implemented: eq_316 .. eq_334; eq_335 BLOCKED).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    day = pd.to_datetime(frame["datetime"]).dt.date
    day_open = o.groupby(day).transform("first")
    _ = day_open


    hh5 = h.rolling(5, min_periods=5).max()
    ll5 = l.rolling(5, min_periods=5).min()
    hh10 = h.rolling(10, min_periods=10).max()
    ll10 = l.rolling(10, min_periods=10).min()
    hh20 = h.rolling(20, min_periods=20).max()
    ll20 = l.rolling(20, min_periods=20).min()
    hh40 = h.rolling(40, min_periods=40).max()
    ll40 = l.rolling(40, min_periods=40).min()
    hh60 = h.rolling(60, min_periods=60).max()
    ll60 = l.rolling(60, min_periods=60).min()
    hh100 = h.rolling(100, min_periods=100).max()
    ll100 = l.rolling(100, min_periods=100).min()


    r5 = c.pct_change(5)
    r10 = c.pct_change(10)
    r20 = c.pct_change(20)
    r48 = c.pct_change(48)


    r5_mean60 = r5.rolling(60, min_periods=60).mean()
    r5_std60 = r5.rolling(60, min_periods=60).std()


    r10_mean60 = r10.rolling(60, min_periods=60).mean()
    r10_std60 = r10.rolling(60, min_periods=60).std()


    mid_20 = (hh20 + ll20) / 2.0


    eq_316 = c.rolling(20, min_periods=20).rank(pct=True)
    eq_317 = c.rolling(40, min_periods=40).rank(pct=True)
    eq_318 = c.rolling(60, min_periods=60).rank(pct=True)
    eq_319 = c.rolling(100, min_periods=100).rank(pct=True)


    eq_320 = (c - ll20) / (hh20 - ll20 + EPS)
    eq_321 = (c - ll40) / (hh40 - ll40 + EPS)
    eq_322 = (c - ll60) / (hh60 - ll60 + EPS)
    eq_323 = (c - ll100) / (hh100 - ll100 + EPS)
    eq_324 = (c - ll5) / (hh5 - ll5 + EPS)
    eq_325 = (c - ll10) / (hh10 - ll10 + EPS)


    eq_326 = c / (hh20 + EPS)
    eq_327 = c / (ll20 + EPS)
    eq_328 = c / (hh60 + EPS)
    eq_329 = c / (ll60 + EPS)


    eq_330 = r5 - r20
    eq_331 = r5 - r48
    eq_332 = (r5 - r5_mean60) / (r5_std60 + EPS)
    eq_333 = (r10 - r10_mean60) / (r10_std60 + EPS)
    eq_334 = (c - mid_20) / (c + EPS)
    # eq_335 BLOCKED — ghi trong BLOCKED.md, không code


    out = pd.DataFrame(
        {
            "eq_316": eq_316,
            "eq_317": eq_317,
            "eq_318": eq_318,
            "eq_319": eq_319,
            "eq_320": eq_320,
            "eq_321": eq_321,
            "eq_322": eq_322,
            "eq_323": eq_323,
            "eq_324": eq_324,
            "eq_325": eq_325,
            "eq_326": eq_326,
            "eq_327": eq_327,
            "eq_328": eq_328,
            "eq_329": eq_329,
            "eq_330": eq_330,
            "eq_331": eq_331,
            "eq_332": eq_332,
            "eq_333": eq_333,
            "eq_334": eq_334,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
3. tests/test_cat_16.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_16 import build_cat_16  # noqa: E402
from helpers import EPS  # noqa: E402


FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "golden_ohlcv.csv"




def _make_synthetic_vn30f(n_bars: int = 1000, seed: int = 42) -> pd.DataFrame:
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