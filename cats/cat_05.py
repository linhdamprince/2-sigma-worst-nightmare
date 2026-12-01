from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_05(frame: pd.DataFrame, n_bars_day: int = N_BARS_DAY_DEFAULT) -> pd.DataFrame:
    """
    CAT 05 — Session-time interactions (20 equations: eq_096 .. eq_115).
    Dùng _rsi từ helpers.py; giữ nguyên NaN warmup; inf -> NaN; hỗ trợ flag n_bars_day.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    r1 = c.pct_change(1)
    r5 = c.pct_change(5)


    dt = pd.to_datetime(frame["datetime"])
    day = dt.dt.date
    hour_min = dt.dt.hour * 60 + dt.dt.minute


    bars_since_open = frame.groupby(day).cumcount().astype(np.float64)
    bars_to_close = (float(n_bars_day) - bars_since_open - 1.0).astype(np.float64)


    range_pct = (h - l) / (c + EPS)
    range_z20 = range_pct / (range_pct.rolling(20, min_periods=20).mean() + EPS)
    _ = range_z20


    vol_mean30 = v.rolling(30, min_periods=30).mean()
    vol_std30 = v.rolling(30, min_periods=30).std()
    vol_z = (v - vol_mean30) / (vol_std30 + EPS)


    rsi_14 = _rsi(c, 14)


    am_mask = hour_min < 690
    am_last_close_per_day = c.loc[am_mask].groupby(day.loc[am_mask]).last()
    day_open_per_day = o.groupby(day).first()
    am_close_by_day = am_last_close_per_day / (day_open_per_day + EPS) - 1.0


    mask_open3 = (bars_since_open <= 3.0).astype(np.float64)
    mask_open5 = (bars_since_open <= 5.0).astype(np.float64)
    mask_close3 = (bars_to_close <= 3.0).astype(np.float64)
    mask_close5 = (bars_to_close <= 5.0).astype(np.float64)
    mask_mid = ((bars_since_open > 5.0) & (bars_to_close > 10.0)).astype(np.float64)


    eq_096 = r1 * mask_open3
    eq_097 = r5 * mask_open5
    eq_098 = r1 * mask_close3
    eq_099 = r5 * mask_close5
    eq_100 = r5 * mask_mid
    eq_101 = np.sin(2.0 * np.pi * hour_min.astype(np.float64) / 1440.0)
    eq_102 = np.cos(2.0 * np.pi * hour_min.astype(np.float64) / 1440.0)
    eq_103 = ((hour_min >= 540) & (hour_min < 690)).astype(np.float64)
    eq_104 = ((hour_min >= 780) & (hour_min < 885)).astype(np.float64)
    eq_105 = (hour_min >= 885).astype(np.float64)
    eq_106 = bars_to_close / float(n_bars_day)
    eq_107 = bars_since_open / float(n_bars_day)
    eq_108 = r1 * mask_open3
    eq_109 = r1 * mask_close3
    eq_110 = range_pct * mask_open3
    eq_111 = range_pct * mask_close3
    eq_112 = vol_z * mask_open3
    eq_113 = vol_z * mask_close3
    eq_114 = rsi_14 * mask_open3
    eq_115 = day.map(am_close_by_day).astype(np.float64)


    out = pd.DataFrame(
        {
            "eq_096": eq_096,
            "eq_097": eq_097,
            "eq_098": eq_098,
            "eq_099": eq_099,
            "eq_100": eq_100,
            "eq_101": eq_101,
            "eq_102": eq_102,
            "eq_103": eq_103,
            "eq_104": eq_104,
            "eq_105": eq_105,
            "eq_106": eq_106,
            "eq_107": eq_107,
            "eq_108": eq_108,
            "eq_109": eq_109,
            "eq_110": eq_110,
            "eq_111": eq_111,
            "eq_112": eq_112,
            "eq_113": eq_113,
            "eq_114": eq_114,
            "eq_115": eq_115,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_05.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_05 import build_cat_05  # noqa: E402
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