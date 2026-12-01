from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_01(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 01 — Bar-level returns & microstructure proxies (20 equations: eq_001 .. eq_020).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN; xử lý an toàn khi high == low.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    prev_c = c.shift(1)
    hl_diff = h - l
    has_range = hl_diff > 0.0
    denom = hl_diff + EPS


    r1 = c.pct_change(1)
    r2 = c.pct_change(2)
    r3 = c.pct_change(3)
    r4 = c.pct_change(4)
    r5 = c.pct_change(5)
    r8 = c.pct_change(8)
    r12 = c.pct_change(12)


    log_return_1 = np.log(c / (prev_c + EPS))
    body_pct = (c - o) / (o + EPS)


    body_range_ratio = pd.Series(
        np.where(has_range, (c - o).abs() / denom, 0.0),
        index=frame.index,
        dtype=np.float64,
    )
    close_loc = pd.Series(
        np.where(has_range, (c - l) / denom, 0.5),
        index=frame.index,
        dtype=np.float64,
    )
    open_loc = pd.Series(
        np.where(has_range, (o - l) / denom, 0.5),
        index=frame.index,
        dtype=np.float64,
    )
    upper_wick = pd.Series(
        np.where(has_range, (h - np.maximum(o, c)) / denom, 0.0),
        index=frame.index,
        dtype=np.float64,
    )
    lower_wick = pd.Series(
        np.where(has_range, (np.minimum(o, c) - l) / denom, 0.0),
        index=frame.index,
        dtype=np.float64,
    )


    delta_proxy = (2.0 * close_loc - 1.0) * v
    vol_ma20 = v.rolling(20, min_periods=20).mean()
    delta_proxy_norm = delta_proxy / (vol_ma20 + EPS)


    r1_mean20 = r1.rolling(20, min_periods=20).mean()
    r1_std20 = r1.rolling(20, min_periods=20).std()
    r1_z20 = (r1 - r1_mean20) / (r1_std20 + EPS)


    r1_mean48 = r1.rolling(48, min_periods=48).mean()
    r1_std48 = r1.rolling(48, min_periods=48).std()
    r1_z48 = (r1 - r1_mean48) / (r1_std48 + EPS)


    r1_signed_vol = r1 * np.sign(close_loc - 0.5)
    bar_mid_dev = ((h + l) / 2.0 - prev_c) / (prev_c + EPS)


    out = pd.DataFrame(
        {
            "eq_001": r1,
            "eq_002": r2,
            "eq_003": r3,
            "eq_004": r4,
            "eq_005": r5,
            "eq_006": r8,
            "eq_007": r12,
            "eq_008": log_return_1,
            "eq_009": body_pct,
            "eq_010": body_range_ratio,
            "eq_011": close_loc,
            "eq_012": open_loc,
            "eq_013": upper_wick,
            "eq_014": lower_wick,
            "eq_015": delta_proxy,
            "eq_016": delta_proxy_norm,
            "eq_017": r1_z20,
            "eq_018": r1_z48,
            "eq_019": r1_signed_vol,
            "eq_020": bar_mid_dev,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)


2. tests/test_cat_01.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_01 import build_cat_01  # noqa: E402
from helpers import EPS  # noqa: E402


FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "golden_ohlcv.csv"




def _make_synthetic_vn30f(n_bars: int = 800, seed: int = 42) -> pd.DataFrame:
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