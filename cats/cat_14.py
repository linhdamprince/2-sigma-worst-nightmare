from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_14(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 14 — Compression / breakout prep (15 equations: eq_281 .. eq_295).
    Không lookahead; Wilder/EMA adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    range_pct = (h - l) / (c + EPS)
    bb_mid_20 = c.rolling(20, min_periods=20).mean()
    bb_std_20 = c.rolling(20, min_periods=20).std()
    bb_width_20 = 2.0 * bb_std_20 / (bb_mid_20 + EPS)


    hh20 = h.rolling(20, min_periods=20).max()
    ll20 = l.rolling(20, min_periods=20).min()
    dc_width_20 = (hh20 - ll20) / (c + EPS)


    atr14 = _atr(h, l, c, 14)


    bb_w_mean100 = bb_width_20.rolling(100, min_periods=100).mean()
    bb_width_ratio_20_100 = bb_width_20 / (bb_w_mean100 + EPS)
    bb_width_pctile_100 = bb_width_20.rolling(100, min_periods=100).rank(pct=True)


    dc_width_pctile = dc_width_20.rolling(100, min_periods=100).rank(pct=True)


    r_min4 = range_pct.rolling(4, min_periods=4).min()
    r_min7 = range_pct.rolling(7, min_periods=7).min()
    r_max4 = range_pct.rolling(4, min_periods=4).max()
    r_max7 = range_pct.rolling(7, min_periods=7).max()


    nr4 = _causal_bool(range_pct == r_min4, range_pct.notna() & r_min4.notna())
    nr7 = _causal_bool(range_pct == r_min7, range_pct.notna() & r_min7.notna())
    nb4 = _causal_bool(range_pct == r_max4, range_pct.notna() & r_max4.notna())
    nb7 = _causal_bool(range_pct == r_max7, range_pct.notna() & r_max7.notna())
    nr7_streak = nr7.rolling(5, min_periods=5).sum()


    atr_mean50 = atr14.rolling(50, min_periods=50).mean()
    atr_compression = atr14 / (atr_mean50 + EPS)


    range_mean20 = range_pct.rolling(20, min_periods=20).mean()
    range_compression = range_pct / (range_mean20 + EPS)


    range_mean100 = range_pct.rolling(100, min_periods=100).mean()
    range_compression_100 = range_pct / (range_mean100 + EPS)


    sq_valid = bb_width_ratio_20_100.notna() & range_compression.notna()
    squeeze_flag = _causal_bool(
        (bb_width_ratio_20_100 < 0.7) & (range_compression < 0.7),
        sq_valid,
    )


    atr_lag20 = atr14.shift(20)
    atr_compression_20 = atr14 / (atr_lag20 + EPS)


    tight_ind = _causal_bool(range_pct < 0.001, range_pct.notna())
    tight_bars_count = tight_ind.rolling(10, min_periods=10).sum()


    out = pd.DataFrame(
        {
            "eq_281": bb_width_ratio_20_100,
            "eq_282": bb_width_pctile_100,
            "eq_283": dc_width_20,
            "eq_284": dc_width_pctile,
            "eq_285": nr4,
            "eq_286": nr7,
            "eq_287": nb4,
            "eq_288": nb7,
            "eq_289": nr7_streak,
            "eq_290": atr_compression,
            "eq_291": range_compression,
            "eq_292": range_compression_100,
            "eq_293": squeeze_flag,
            "eq_294": atr_compression_20,
            "eq_295": tight_bars_count,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_14.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_14 import build_cat_14  # noqa: E402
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