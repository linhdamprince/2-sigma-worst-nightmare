from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_02(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 02 — Short-term momentum (25 equations: eq_021 .. eq_045).
    Không lookahead; EMA luôn adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    c = frame["close"].astype(np.float64)


    ema3 = c.ewm(span=3, adjust=False).mean()
    ema5 = c.ewm(span=5, adjust=False).mean()
    ema8 = c.ewm(span=8, adjust=False).mean()
    ema13 = c.ewm(span=13, adjust=False).mean()
    ema21 = c.ewm(span=21, adjust=False).mean()
    ema34 = c.ewm(span=34, adjust=False).mean()
    ema55 = c.ewm(span=55, adjust=False).mean()


    denom = c + EPS


    mom_1 = c.pct_change(1)
    mom_3 = c.pct_change(3)
    mom_5 = c.pct_change(5)
    mom_6 = c.pct_change(6)
    mom_9 = c.pct_change(9)
    mom_12 = c.pct_change(12)
    mom_16 = c.pct_change(16)
    mom_24 = c.pct_change(24)
    mom_48 = c.pct_change(48)


    ema3_ema5 = (ema3 - ema5) / denom
    ema5_ema8 = (ema5 - ema8) / denom
    ema8_ema13 = (ema8 - ema13) / denom
    ema13_ema21 = (ema13 - ema21) / denom
    ema21_ema34 = (ema21 - ema34) / denom


    ema_align = (
        np.sign(ema3 - ema5)
        + np.sign(ema5 - ema8)
        + np.sign(ema8 - ema13)
        + np.sign(ema13 - ema21)
    )
    stacked_up = ((c > ema5) & (ema5 > ema8) & (ema8 > ema13)).astype(np.float64)
    stacked_dn = ((c < ema5) & (ema5 < ema8) & (ema8 < ema13)).astype(np.float64)
    ema8_slope = ema8.diff(2) / denom


    out = pd.DataFrame(
        {
            "eq_021": mom_1,
            "eq_022": mom_3,
            "eq_023": mom_5,
            "eq_024": mom_6,
            "eq_025": mom_9,
            "eq_026": mom_12,
            "eq_027": mom_16,
            "eq_028": mom_24,
            "eq_029": mom_48,
            "eq_030": ema3,
            "eq_031": ema5,
            "eq_032": ema8,
            "eq_033": ema13,
            "eq_034": ema21,
            "eq_035": ema34,
            "eq_036": ema55,
            "eq_037": ema3_ema5,
            "eq_038": ema5_ema8,
            "eq_039": ema8_ema13,
            "eq_040": ema13_ema21,
            "eq_041": ema21_ema34,
            "eq_042": ema_align,
            "eq_043": stacked_up,
            "eq_044": stacked_dn,
            "eq_045": ema8_slope,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_02.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_02 import build_cat_02  # noqa: E402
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