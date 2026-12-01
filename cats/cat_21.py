from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_21(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 21 — Regression slope (short) (20 equations: eq_411 .. eq_430).
    Không lookahead; dùng helper từ helpers.py; giữ nguyên NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    slope_5 = _linreg_slope(c, 5)
    slope_10 = _linreg_slope(c, 10)
    slope_20 = _linreg_slope(c, 20)
    slope_40 = _linreg_slope(c, 40)
    slope_60 = _linreg_slope(c, 60)


    r2_10 = _linreg_r2(c, 10)
    r2_20 = _linreg_r2(c, 20)
    r2_40 = _linreg_r2(c, 40)


    atr14 = _atr(h, l, c, 14)


    lr_val_10 = _linreg_value(c, 10)
    lr_val_20 = _linreg_value(c, 20)
    c_std20 = c.rolling(20, min_periods=20).std()


    sign_slope_10 = _causal_sign(slope_10)
    atr_pct14 = atr14 / (c + EPS)
    vol_mean20 = v.rolling(20, min_periods=20).mean()


    eq_411 = slope_5
    eq_412 = slope_10
    eq_413 = slope_20
    eq_414 = slope_40
    eq_415 = slope_60


    eq_416 = slope_10 / (c + EPS)
    eq_417 = slope_20 / (c + EPS)


    eq_418 = r2_10
    eq_419 = r2_20
    eq_420 = r2_40


    eq_421 = slope_10 * r2_10
    eq_422 = slope_20 * r2_20


    eq_423 = c - lr_val_10
    eq_424 = c - lr_val_20
    eq_425 = (c - lr_val_20) / (c_std20 + EPS)


    eq_426 = slope_10.diff(3)
    eq_427 = slope_20.diff(3)
    eq_428 = sign_slope_10.rolling(5, min_periods=5).sum()


    eq_429 = slope_20 / (atr_pct14 + EPS)
    eq_430 = slope_20 * v / (vol_mean20 + EPS)


    out = pd.DataFrame(
        {
            "eq_411": eq_411,
            "eq_412": eq_412,
            "eq_413": eq_413,
            "eq_414": eq_414,
            "eq_415": eq_415,
            "eq_416": eq_416,
            "eq_417": eq_417,
            "eq_418": eq_418,
            "eq_419": eq_419,
            "eq_420": eq_420,
            "eq_421": eq_421,
            "eq_422": eq_422,
            "eq_423": eq_423,
            "eq_424": eq_424,
            "eq_425": eq_425,
            "eq_426": eq_426,
            "eq_427": eq_427,
            "eq_428": eq_428,
            "eq_429": eq_429,
            "eq_430": eq_430,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_21.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_21 import build_cat_21  # noqa: E402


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