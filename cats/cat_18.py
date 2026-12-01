from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_18(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 18 — Persistence & streaks (19 implemented: eq_351 .. eq_356, eq_358 .. eq_370; eq_357 BLOCKED).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    c = frame["close"].astype(np.float64)


    r1 = c.pct_change(1)
    r5 = c.pct_change(5)
    r10 = c.pct_change(10)


    sign_r1 = pd.Series(np.nan, index=c.index, dtype=np.float64)
    r1_valid = r1.notna()
    sign_r1.loc[r1_valid] = np.sign(r1.loc[r1_valid])


    up_ind = _causal_bool_indicator(r1 > 0.0, r1_valid)
    dn_ind = _causal_bool_indicator(r1 < 0.0, r1_valid)


    eq_351 = up_ind.rolling(5, min_periods=5).mean()
    eq_352 = up_ind.rolling(10, min_periods=10).mean()
    eq_353 = up_ind.rolling(20, min_periods=20).mean()
    eq_354 = up_ind.rolling(48, min_periods=48).mean()


    eq_355 = up_ind.rolling(10, min_periods=10).apply(_max_consec, raw=True)
    eq_356 = dn_ind.rolling(10, min_periods=10).apply(_max_consec, raw=True)
    # eq_357 BLOCKED — ghi trong BLOCKED.md, không code


    sign_diff_abs = sign_r1.diff().abs()
    eq_358 = sign_diff_abs.rolling(10, min_periods=10).mean()
    eq_359 = sign_diff_abs.rolling(20, min_periods=20).mean()


    eq_360 = r1.rolling(20, min_periods=20).apply(
        lambda x: float(pd.Series(x).autocorr(lag=1)),
        raw=False,
    )
    eq_361 = r1.rolling(20, min_periods=20).apply(
        lambda x: float(pd.Series(x).autocorr(lag=2)),
        raw=False,
    )
    eq_362 = r1.rolling(20, min_periods=20).apply(
        lambda x: float(pd.Series(x).autocorr(lag=5)),
        raw=False,
    )


    eq_363 = r1.rolling(5, min_periods=5).mean() / (r1.rolling(5, min_periods=5).std() + EPS)
    eq_364 = r1.rolling(10, min_periods=10).mean() / (r1.rolling(10, min_periods=10).std() + EPS)
    eq_365 = r1.rolling(20, min_periods=20).mean() / (r1.rolling(20, min_periods=20).std() + EPS)
    eq_366 = r1.rolling(48, min_periods=48).mean() / (r1.rolling(48, min_periods=48).std() + EPS)


    eq_367 = sign_r1.rolling(10, min_periods=10).mean()
    eq_368 = (r1 * sign_r1).rolling(10, min_periods=10).mean()


    r1_var48 = r1.rolling(48, min_periods=48).var()
    eq_369 = (r5.rolling(48, min_periods=48).var() / 5.0) / (r1_var48 + EPS)
    eq_370 = (r10.rolling(48, min_periods=48).var() / 10.0) / (r1_var48 + EPS)


    out = pd.DataFrame(
        {
            "eq_351": eq_351,
            "eq_352": eq_352,
            "eq_353": eq_353,
            "eq_354": eq_354,
            "eq_355": eq_355,
            "eq_356": eq_356,
            "eq_358": eq_358,
            "eq_359": eq_359,
            "eq_360": eq_360,
            "eq_361": eq_361,
            "eq_362": eq_362,
            "eq_363": eq_363,
            "eq_364": eq_364,
            "eq_365": eq_365,
            "eq_366": eq_366,
            "eq_367": eq_367,
            "eq_368": eq_368,
            "eq_369": eq_369,
            "eq_370": eq_370,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
3. tests/test_cat_18.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_18 import _max_consec, build_cat_18  # noqa: E402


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