from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_06(frame: pd.DataFrame, n_bars_day: int = N_BARS_DAY_DEFAULT) -> pd.DataFrame:
    """
    CAT 06 — Overnight & lunch gaps (20 equations: eq_116 .. eq_135).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN; hỗ trợ flag n_bars_day.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)
    _ = v


    dt = pd.to_datetime(frame["datetime"])
    day = dt.dt.date
    hour_min = dt.dt.hour * 60 + dt.dt.minute


    day_open = o.groupby(day).transform("first")
    day_close_series = c.groupby(day).last()
    day_open_series = o.groupby(day).first()


    prev_close_by_day = day_close_series.shift(1)
    prev_close = day.map(prev_close_by_day).astype(np.float64)


    day_high_series = h.groupby(day).max()
    day_low_series = l.groupby(day).min()
    _ = day_low_series


    am_mask = hour_min < 690
    pm_mask = (hour_min >= 780) & (hour_min < 885)
    pm_active_mask = hour_min >= 780


    am_last_close_by_day = c.loc[am_mask].groupby(day.loc[am_mask]).last()
    pm_first_open_by_day = o.loc[pm_mask].groupby(day.loc[pm_mask]).first()


    am_last_close = day.map(am_last_close_by_day).astype(np.float64).where(pm_active_mask, np.nan)
    pm_first_open = day.map(pm_first_open_by_day).astype(np.float64).where(pm_active_mask, np.nan)


    atr14 = _atr(h, l, c, 14)
    daily_atr_typical = atr14 * np.sqrt(float(n_bars_day))


    overnight_gap_by_day = (day_open_series - prev_close_by_day) / (prev_close_by_day + EPS)
    gap_rank_by_day = overnight_gap_by_day.rolling(20, min_periods=20).rank(pct=True)


    bars_since_pm_start = pm_mask.astype(np.float64).groupby(day).cumsum()


    overnight_gap = (day_open - prev_close) / (prev_close + EPS)
    og_mean20 = overnight_gap.rolling(20, min_periods=20).mean()
    og_std20 = overnight_gap.rolling(20, min_periods=20).std()


    lunch_gap = (pm_first_open - am_last_close) / (am_last_close + EPS)
    lg_mean20 = lunch_gap.rolling(20, min_periods=20).mean()
    lg_std20 = lunch_gap.rolling(20, min_periods=20).std()


    intraday_return = (c - day_open) / (day_open + EPS)
    gap_pct_rank_20d = day.map(gap_rank_by_day).astype(np.float64)
    prev_day_high = day.map(day_high_series.shift(1)).astype(np.float64)


    eq_116 = overnight_gap
    eq_117 = (overnight_gap - og_mean20) / (og_std20 + EPS)
    eq_118 = lunch_gap
    eq_119 = (lunch_gap - lg_mean20) / (lg_std20 + EPS)
    eq_120 = ((overnight_gap > 0.0) & (l <= prev_close)).astype(np.float64)
    eq_121 = ((overnight_gap < 0.0) & (h >= prev_close)).astype(np.float64)
    eq_122 = intraday_return
    eq_123 = overnight_gap + intraday_return
    eq_124 = ((overnight_gap > 0.0) & (c > day_open)).astype(np.float64)
    eq_125 = ((overnight_gap > 0.0) & (c < day_open)).astype(np.float64)
    eq_126 = ((lunch_gap > 0.0) & (c > pm_first_open)).astype(np.float64)
    eq_127 = ((lunch_gap > 0.0) & (c < pm_first_open)).astype(np.float64)
    eq_128 = bars_since_pm_start
    eq_129 = gap_pct_rank_20d
    eq_130 = (eq_129 > 0.9).astype(np.float64)
    eq_131 = (eq_129 < 0.1).astype(np.float64)
    eq_132 = overnight_gap * day_open / (daily_atr_typical + EPS)
    eq_133 = ((overnight_gap > 0.0) & (h > prev_day_high)).astype(np.float64)
    eq_134 = ((overnight_gap > 0.0) & (c < day_open)).astype(np.float64)
    eq_135 = intraday_return / (overnight_gap.abs() + EPS)


    out = pd.DataFrame(
        {
            "eq_116": eq_116,
            "eq_117": eq_117,
            "eq_118": eq_118,
            "eq_119": eq_119,
            "eq_120": eq_120,
            "eq_121": eq_121,
            "eq_122": eq_122,
            "eq_123": eq_123,
            "eq_124": eq_124,
            "eq_125": eq_125,
            "eq_126": eq_126,
            "eq_127": eq_127,
            "eq_128": eq_128,
            "eq_129": eq_129,
            "eq_130": eq_130,
            "eq_131": eq_131,
            "eq_132": eq_132,
            "eq_133": eq_133,
            "eq_134": eq_134,
            "eq_135": eq_135,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_06.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_06 import build_cat_06  # noqa: E402
from helpers import EPS  # noqa: E402


FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "golden_ohlcv.csv"




def _make_multiday_sessions(n_days: int = 30, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2026-01-05", periods=n_days)
    timestamps = []
    for d in dates:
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