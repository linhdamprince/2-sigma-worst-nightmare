from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_17(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 17 — Path / efficiency (15 equations: eq_336 .. eq_350).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    r1 = c.pct_change(1)
    prev_c = c.shift(1)
    tr = pd.Series(
        np.maximum.reduce(
            [
                (h - l).to_numpy(dtype=np.float64),
                (h - prev_c).abs().to_numpy(dtype=np.float64),
                (l - prev_c).abs().to_numpy(dtype=np.float64),
            ]
        ),
        index=frame.index,
        dtype=np.float64,
    )
    tr.iloc[0] = (h.iloc[0] - l.iloc[0]) if (np.isfinite(h.iloc[0]) and np.isfinite(l.iloc[0])) else np.nan


    hh5 = h.rolling(5, min_periods=5).max()
    ll5 = l.rolling(5, min_periods=5).min()
    hh10 = h.rolling(10, min_periods=10).max()
    ll10 = l.rolling(10, min_periods=10).min()
    hh20 = h.rolling(20, min_periods=20).max()
    ll20 = l.rolling(20, min_periods=20).min()
    hh40 = h.rolling(40, min_periods=40).max()
    ll40 = l.rolling(40, min_periods=40).min()


    path_len_5 = r1.abs().rolling(5, min_periods=5).sum()
    path_len_10 = r1.abs().rolling(10, min_periods=10).sum()
    path_len_20 = r1.abs().rolling(20, min_periods=20).sum()
    path_len_40 = r1.abs().rolling(40, min_periods=40).sum()


    eq_336 = (c - c.shift(5)).abs() / (path_len_5 + EPS)
    eq_337 = (c - c.shift(10)).abs() / (path_len_10 + EPS)
    eq_338 = (c - c.shift(20)).abs() / (path_len_20 + EPS)
    eq_339 = (c - c.shift(40)).abs() / (path_len_40 + EPS)


    eq_340 = path_len_5
    eq_341 = path_len_10
    eq_342 = path_len_20


    eq_343 = c.pct_change(5) / (eq_340 + EPS)
    eq_344 = c.pct_change(10) / (eq_341 + EPS)
    eq_345 = c.pct_change(20) / (eq_342 + EPS)


    eq_346 = 100.0 * np.log10(tr.rolling(5, min_periods=5).sum() / (hh5 - ll5 + EPS) + EPS) / np.log10(5.0)
    eq_347 = 100.0 * np.log10(tr.rolling(10, min_periods=10).sum() / (hh10 - ll10 + EPS) + EPS) / np.log10(10.0)
    eq_348 = 100.0 * np.log10(tr.rolling(20, min_periods=20).sum() / (hh20 - ll20 + EPS) + EPS) / np.log10(20.0)


    eq_349 = np.log((hh20 - ll20) / (c + EPS) + EPS) / np.log(20.0)
    eq_350 = np.log((hh40 - ll40) / (c + EPS) + EPS) / np.log(40.0)


    out = pd.DataFrame(
        {
            "eq_336": eq_336,
            "eq_337": eq_337,
            "eq_338": eq_338,
            "eq_339": eq_339,
            "eq_340": eq_340,
            "eq_341": eq_341,
            "eq_342": eq_342,
            "eq_343": eq_343,
            "eq_344": eq_344,
            "eq_345": eq_345,
            "eq_346": eq_346,
            "eq_347": eq_347,
            "eq_348": eq_348,
            "eq_349": eq_349,
            "eq_350": eq_350,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_17.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_17 import build_cat_17  # noqa: E402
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