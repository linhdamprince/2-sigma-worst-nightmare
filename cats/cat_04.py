from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_04(frame: pd.DataFrame, n_bars_day: int = N_BARS_DAY_DEFAULT) -> pd.DataFrame:
    """
    CAT 04 — Session structure (25 equations: eq_071 .. eq_095).
    Giữ nguyên NaN warmup; inf -> NaN; hỗ trợ flag n_bars_day.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    dt = pd.to_datetime(frame["datetime"])
    day = dt.dt.date
    hour_min = dt.dt.hour * 60 + dt.dt.minute


    day_open = o.groupby(day).transform("first")
    day_high_cum = h.groupby(day).cummax()
    day_low_cum = l.groupby(day).cummin()


    bars_since_open = frame.groupby(day).cumcount().astype(np.float64)
    bars_to_close = (float(n_bars_day) - bars_since_open - 1.0).astype(np.float64)


    # OR15 = high/low của 3 bar đầu ngày; OR30 = 6 bar đầu ngày
    or15_high = h.where(bars_since_open < 3).groupby(day).transform("max").ffill()
    or15_low = l.where(bars_since_open < 3).groupby(day).transform("min").ffill()
    or30_high = h.where(bars_since_open < 6).groupby(day).transform("max").ffill()
    or30_low = l.where(bars_since_open < 6).groupby(day).transform("min").ffill()


    day_close_series = c.groupby(day).last()
    day_high_series = h.groupby(day).max()
    day_low_series = l.groupby(day).min()


    prev_close_per_day = day_close_series.shift(1)
    prev_high_per_day = day_high_series.shift(1)
    prev_low_per_day = day_low_series.shift(1)


    prev_close = day.map(prev_close_per_day).astype(np.float64)
    prev_day_high = day.map(prev_high_per_day).astype(np.float64)
    prev_day_low = day.map(prev_low_per_day).astype(np.float64)


    eq_071 = day_open
    eq_072 = (c - day_open) / (day_open + EPS)
    eq_073 = c / (prev_close + EPS) - 1.0
    eq_074 = day_high_cum
    eq_075 = day_low_cum
    eq_076 = (c - day_low_cum) / (day_high_cum - day_low_cum + EPS)
    eq_077 = (c == day_high_cum).astype(np.float64)
    eq_078 = (c == day_low_cum).astype(np.float64)
    eq_079 = bars_since_open
    eq_080 = bars_to_close
    eq_081 = ((hour_min >= 540) & (hour_min < 690)).astype(np.float64)
    eq_082 = ((hour_min >= 780) & (hour_min < 885)).astype(np.float64)
    eq_083 = or15_high
    eq_084 = or15_low
    eq_085 = or30_high
    eq_086 = or30_low
    eq_087 = (c > or15_high).astype(np.float64)
    eq_088 = (c < or15_low).astype(np.float64)
    eq_089 = (c > or30_high).astype(np.float64)
    eq_090 = (c < or30_low).astype(np.float64)
    eq_091 = (or15_high - c) / (c + EPS)
    eq_092 = (c - or15_low) / (c + EPS)
    eq_093 = prev_day_high
    eq_094 = prev_day_low
    eq_095 = prev_close


    out = pd.DataFrame(
        {
            "eq_071": eq_071,
            "eq_072": eq_072,
            "eq_073": eq_073,
            "eq_074": eq_074,
            "eq_075": eq_075,
            "eq_076": eq_076,
            "eq_077": eq_077,
            "eq_078": eq_078,
            "eq_079": eq_079,
            "eq_080": eq_080,
            "eq_081": eq_081,
            "eq_082": eq_082,
            "eq_083": eq_083,
            "eq_084": eq_084,
            "eq_085": eq_085,
            "eq_086": eq_086,
            "eq_087": eq_087,
            "eq_088": eq_088,
            "eq_089": eq_089,
            "eq_090": eq_090,
            "eq_091": eq_091,
            "eq_092": eq_092,
            "eq_093": eq_093,
            "eq_094": eq_094,
            "eq_095": eq_095,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_04.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_04 import build_cat_04  # noqa: E402
from helpers import EPS  # noqa: E402


FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "golden_ohlcv.csv"




def _make_full_sessions_vn30f(n_days: int = 15, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2026-01-05", periods=n_days)
    timestamps = []
    for d in dates:
        # 30 bars sáng (09:00..11:25) + 21 bars chiều (13:00..14:40) = 51 bars/ngày
        morning = pd.date_range(f"{d.date()} 09:00:00", periods=30, freq="5min")
        afternoon = pd.date_range(f"{d.date()} 13:00:00", periods=21, freq="5min")
        timestamps.extend(morning)
        timestamps.extend(afternoon)


    n_bars = len(timestamps)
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