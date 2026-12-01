from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_08(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 08 — Volatility (5m) (19 implemented: eq_156 .. eq_174; eq_175 BLOCKED).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    r1 = c.pct_change(1)


    atr5 = _atr(h, l, c, 5)
    atr14 = _atr(h, l, c, 14)
    atr30 = _atr(h, l, c, 30)


    real_vol_5 = r1.rolling(5, min_periods=5).std()
    real_vol_12 = r1.rolling(12, min_periods=12).std()
    real_vol_24 = r1.rolling(24, min_periods=24).std()
    real_vol_48 = r1.rolling(48, min_periods=48).std()


    bb_mid_20 = c.rolling(20, min_periods=20).mean()
    bb_std_20 = c.rolling(20, min_periods=20).std()
    range_pct = (h - l) / (c + EPS)


    hl_log_sq = np.log(h / (l + EPS)) ** 2
    co_log_sq = np.log(c / (o + EPS)) ** 2
    parkinson_vol_5 = np.sqrt(hl_log_sq.rolling(5, min_periods=5).mean() / (4.0 * np.log(2.0)))


    gk_inner = (
        0.5 * hl_log_sq - (2.0 * np.log(2.0) - 1.0) * co_log_sq
    ).rolling(5, min_periods=5).mean()
    garman_klass_5 = np.sqrt(gk_inner.clip(lower=0.0))


    rs_term = (
        np.log(h / (c + EPS)) * np.log(h / (o + EPS))
        + np.log(l / (c + EPS)) * np.log(l / (o + EPS))
    ).rolling(5, min_periods=5).mean()
    rogers_satchell_5 = np.sqrt(rs_term.clip(lower=0.0))


    bb_width_20 = (2.0 * bb_std_20) / (bb_mid_20 + EPS)
    bb_width_ma50 = bb_width_20.rolling(50, min_periods=50).mean()


    eq_156 = atr5
    eq_157 = atr14
    eq_158 = atr30
    eq_159 = atr5 / (atr14 + EPS)
    eq_160 = atr14 / (atr30 + EPS)
    eq_161 = real_vol_5
    eq_162 = real_vol_12
    eq_163 = real_vol_24
    eq_164 = real_vol_48
    eq_165 = real_vol_5 / (real_vol_48 + EPS)
    eq_166 = _causal_lt(real_vol_5, real_vol_48 * 0.7)
    eq_167 = _causal_gt(real_vol_5, real_vol_48 * 1.5)
    eq_168 = parkinson_vol_5
    eq_169 = garman_klass_5
    eq_170 = rogers_satchell_5
    eq_171 = atr14.rolling(60, min_periods=60).rank(pct=True)
    eq_172 = range_pct.rolling(100, min_periods=100).rank(pct=True)
    eq_173 = bb_width_20
    eq_174 = _causal_lt(bb_width_20, 0.7 * bb_width_ma50)


    out = pd.DataFrame(
        {
            "eq_156": eq_156,
            "eq_157": eq_157,
            "eq_158": eq_158,
            "eq_159": eq_159,
            "eq_160": eq_160,
            "eq_161": eq_161,
            "eq_162": eq_162,
            "eq_163": eq_163,
            "eq_164": eq_164,
            "eq_165": eq_165,
            "eq_166": eq_166,
            "eq_167": eq_167,
            "eq_168": eq_168,
            "eq_169": eq_169,
            "eq_170": eq_170,
            "eq_171": eq_171,
            "eq_172": eq_172,
            "eq_173": eq_173,
            "eq_174": eq_174,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
3. tests/test_cat_08.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_08 import build_cat_08  # noqa: E402
from helpers import _atr  # noqa: E402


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