from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_23(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 23 — Cross-TF intraday (20 equations: eq_451 .. eq_470).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    c = frame["close"].astype(np.float64)


    r1 = c.pct_change(1)
    r3 = c.pct_change(3)
    r5 = c.pct_change(5)
    r10 = c.pct_change(10)
    r20 = c.pct_change(20)
    r60 = c.pct_change(60)


    r_15m = r3
    r_30m = c.pct_change(6)
    r_1h = c.pct_change(12)
    r_2h = c.pct_change(24)
    r_4h = c.pct_change(48)


    s1 = _causal_sign(r1)
    s3 = _causal_sign(r3)
    s5 = _causal_sign(r5)
    s10 = _causal_sign(r10)
    s20 = _causal_sign(r20)


    s_15m = _causal_sign(r_15m)
    s_30m = _causal_sign(r_30m)
    s_1h = _causal_sign(r_1h)


    eq_451 = r_15m
    eq_452 = r_30m
    eq_453 = r_1h
    eq_454 = r_2h
    eq_455 = r_4h


    eq_456 = r1 + r_15m - r1
    eq_457 = r_30m - r_15m
    eq_458 = r_1h - r_30m
    eq_459 = r_2h - r_1h
    eq_460 = r_4h - r_2h


    eq_461 = s1 * s_15m
    eq_462 = s1 * s_1h
    eq_463 = s_15m * s_1h


    eq_464 = s1 + s_15m + s_30m + s_1h
    eq_465 = s1 + s3 + s5 + s10 + s20
    eq_466 = s1 + s5 + s20
    eq_467 = s1 + s3 + s5 + s10 + s20


    eq_468 = (r5 / (r20.abs() + EPS)).clip(lower=-10.0, upper=10.0)
    eq_469 = (r1 / (r20.abs() + EPS)).clip(lower=-10.0, upper=10.0)
    eq_470 = (r1 / (r60.abs() + EPS)).clip(lower=-10.0, upper=10.0)


    out = pd.DataFrame(
        {
            "eq_451": eq_451,
            "eq_452": eq_452,
            "eq_453": eq_453,
            "eq_454": eq_454,
            "eq_455": eq_455,
            "eq_456": eq_456,
            "eq_457": eq_457,
            "eq_458": eq_458,
            "eq_459": eq_459,
            "eq_460": eq_460,
            "eq_461": eq_461,
            "eq_462": eq_462,
            "eq_463": eq_463,
            "eq_464": eq_464,
            "eq_465": eq_465,
            "eq_466": eq_466,
            "eq_467": eq_467,
            "eq_468": eq_468,
            "eq_469": eq_469,
            "eq_470": eq_470,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_23.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_23 import build_cat_23  # noqa: E402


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