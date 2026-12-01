from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_19(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 19 — Percentile / rank (short windows) (20 equations: eq_371 .. eq_390).
    Không lookahead; EMA/Wilder adjust=False; dùng helper từ helpers.py; giữ NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    r1 = c.pct_change(1)
    r5 = c.pct_change(5)
    r10 = c.pct_change(10)


    rsi_5 = _rsi(c, 5)
    rsi_14 = _rsi(c, 14)
    atr14 = _atr(h, l, c, 14)
    range_pct = (h - l) / (c + EPS)


    ema5 = c.ewm(span=5, adjust=False).mean()
    ema13 = c.ewm(span=13, adjust=False).mean()
    macd_line_5_13 = ema5 - ema13
    macd_hist_5_13 = macd_line_5_13 - macd_line_5_13.ewm(span=5, adjust=False).mean()


    tp = (h + l + c) / 3.0
    tp_mean20 = tp.rolling(20, min_periods=20).mean()
    mad = tp.rolling(20, min_periods=20).apply(
        lambda x: float(np.abs(x - x.mean()).mean()),
        raw=True,
    )
    cci_20 = (tp - tp_mean20) / (0.015 * mad + EPS)
    ema13_slope = ema13.diff(3)


    eq_371 = r1.rolling(20, min_periods=20).rank(pct=True)
    eq_372 = r1.rolling(48, min_periods=48).rank(pct=True)
    eq_373 = r1.rolling(100, min_periods=100).rank(pct=True)


    eq_374 = r5.rolling(48, min_periods=48).rank(pct=True)
    eq_375 = r5.rolling(100, min_periods=100).rank(pct=True)
    eq_376 = r10.rolling(48, min_periods=48).rank(pct=True)


    eq_377 = rsi_5.rolling(60, min_periods=60).rank(pct=True)
    eq_378 = rsi_14.rolling(60, min_periods=60).rank(pct=True)
    eq_379 = atr14.rolling(60, min_periods=60).rank(pct=True)
    eq_380 = range_pct.rolling(100, min_periods=100).rank(pct=True)
    eq_381 = v.rolling(60, min_periods=60).rank(pct=True)
    eq_382 = macd_hist_5_13.rolling(60, min_periods=60).rank(pct=True)
    eq_383 = cci_20.rolling(60, min_periods=60).rank(pct=True)
    eq_384 = ema13_slope.rolling(60, min_periods=60).rank(pct=True)


    eq_385 = _causal_bool(eq_372 > 0.9, eq_372.notna())
    eq_386 = _causal_bool(eq_372 < 0.1, eq_372.notna())
    eq_387 = _causal_bool(eq_374 > 0.75, eq_374.notna())
    eq_388 = _causal_bool(eq_374 < 0.25, eq_374.notna())
    eq_389 = _causal_bool(eq_381 > 0.9, eq_381.notna())
    eq_390 = _causal_bool(eq_379 > 0.85, eq_379.notna())


    out = pd.DataFrame(
        {
            "eq_371": eq_371,
            "eq_372": eq_372,
            "eq_373": eq_373,
            "eq_374": eq_374,
            "eq_375": eq_375,
            "eq_376": eq_376,
            "eq_377": eq_377,
            "eq_378": eq_378,
            "eq_379": eq_379,
            "eq_380": eq_380,
            "eq_381": eq_381,
            "eq_382": eq_382,
            "eq_383": eq_383,
            "eq_384": eq_384,
            "eq_385": eq_385,
            "eq_386": eq_386,
            "eq_387": eq_387,
            "eq_388": eq_388,
            "eq_389": eq_389,
            "eq_390": eq_390,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_19.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_19 import build_cat_19  # noqa: E402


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