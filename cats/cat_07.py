from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_07(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 07 — Breakouts (Donchian / HH-LL) (20 equations: eq_136 .. eq_155).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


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


    break_hh5 = _causal_gt(h, hh5.shift(1))
    break_hh10 = _causal_gt(h, hh10.shift(1))
    break_hh20 = _causal_gt(h, hh20.shift(1))
    break_ll5 = _causal_lt(l, ll5.shift(1))
    break_ll10 = _causal_lt(l, ll10.shift(1))
    break_ll20 = _causal_lt(l, ll20.shift(1))


    break_both_20 = break_hh20 - break_ll20
    dist_hh10 = (hh10 - c) / (c + EPS)
    dist_hh20 = (hh20 - c) / (c + EPS)
    dist_ll10 = (c - ll10) / (c + EPS)


    out = pd.DataFrame(
        {
            "eq_136": hh5,
            "eq_137": hh10,
            "eq_138": hh20,
            "eq_139": hh40,
            "eq_140": hh60,
            "eq_141": ll5,
            "eq_142": ll10,
            "eq_143": ll20,
            "eq_144": ll40,
            "eq_145": ll60,
            "eq_146": break_hh5,
            "eq_147": break_hh10,
            "eq_148": break_hh20,
            "eq_149": break_ll5,
            "eq_150": break_ll10,
            "eq_151": break_ll20,
            "eq_152": break_both_20,
            "eq_153": dist_hh10,
            "eq_154": dist_hh20,
            "eq_155": dist_ll10,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_07.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_07 import build_cat_07  # noqa: E402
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