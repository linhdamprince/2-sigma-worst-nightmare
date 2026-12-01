from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_10(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 10 — RSI / oscillators (short) (20 equations: eq_201 .. eq_220).
    Không lookahead; EMA/Wilder adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    rsi_2 = _rsi(c, 2)
    rsi_3 = _rsi(c, 3)
    rsi_5 = _rsi(c, 5)
    rsi_7 = _rsi(c, 7)
    rsi_14 = _rsi(c, 14)


    hh5 = h.rolling(5, min_periods=5).max()
    ll5 = l.rolling(5, min_periods=5).min()
    hh9 = h.rolling(9, min_periods=9).max()
    ll9 = l.rolling(9, min_periods=9).min()
    hh14 = h.rolling(14, min_periods=14).max()
    ll14 = l.rolling(14, min_periods=14).min()


    stoch_5_k = (c - ll5) / (hh5 - ll5 + EPS)
    stoch_9_k = (c - ll9) / (hh9 - ll9 + EPS)
    stoch_14_k = (c - ll14) / (hh14 - ll14 + EPS)


    tp = (h + l + c) / 3.0


    prev_c = c.shift(1)
    bp = c - np.minimum(l, prev_c)
    tr = np.maximum(h, prev_c) - np.minimum(l, prev_c)
    avg1 = bp.rolling(5, min_periods=5).sum() / (tr.rolling(5, min_periods=5).sum() + EPS)
    avg2 = bp.rolling(10, min_periods=10).sum() / (tr.rolling(10, min_periods=10).sum() + EPS)
    avg3 = bp.rolling(20, min_periods=20).sum() / (tr.rolling(20, min_periods=20).sum() + EPS)
    uo = 100.0 * (4.0 * avg1 + 2.0 * avg2 + avg3) / 7.0


    rsi14_min14 = rsi_14.rolling(14, min_periods=14).min()
    rsi14_max14 = rsi_14.rolling(14, min_periods=14).max()
    stoch_rsi_14 = (rsi_14 - rsi14_min14) / (rsi14_max14 - rsi14_min14 + EPS)


    eq_201 = rsi_2
    eq_202 = rsi_3
    eq_203 = rsi_5
    eq_204 = rsi_7
    eq_205 = rsi_14
    eq_206 = (rsi_5 - 50.0) / 50.0
    eq_207 = (rsi_14 - 50.0) / 50.0
    eq_208 = rsi_5.diff(3)
    eq_209 = stoch_5_k
    eq_210 = stoch_5_k.rolling(3, min_periods=3).mean()
    eq_211 = stoch_9_k
    eq_212 = stoch_14_k
    eq_213 = -100.0 * (hh5 - c) / (hh5 - ll5 + EPS)
    eq_214 = -100.0 * (hh14 - c) / (hh14 - ll14 + EPS)
    eq_215 = _cci(tp, 10)
    eq_216 = _cci(tp, 20)
    eq_217 = c.pct_change(5)
    eq_218 = c.pct_change(10)
    eq_219 = uo
    eq_220 = stoch_rsi_14


    out = pd.DataFrame(
        {
            "eq_201": eq_201,
            "eq_202": eq_202,
            "eq_203": eq_203,
            "eq_204": eq_204,
            "eq_205": eq_205,
            "eq_206": eq_206,
            "eq_207": eq_207,
            "eq_208": eq_208,
            "eq_209": eq_209,
            "eq_210": eq_210,
            "eq_211": eq_211,
            "eq_212": eq_212,
            "eq_213": eq_213,
            "eq_214": eq_214,
            "eq_215": eq_215,
            "eq_216": eq_216,
            "eq_217": eq_217,
            "eq_218": eq_218,
            "eq_219": eq_219,
            "eq_220": eq_220,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_10.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_10 import build_cat_10  # noqa: E402
from helpers import EPS, _rsi  # noqa: E402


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