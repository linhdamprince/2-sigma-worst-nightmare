from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_12(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 12 — Candlestick (5m focus) (20 equations: eq_241 .. eq_260).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    o = frame["open"].astype(np.float64)
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    body_top = np.maximum(o, c)
    body_bot = np.minimum(o, c)
    hl_range = h - l
    body_size = (c - o).abs()
    upper_wick = h - body_top
    lower_wick = body_bot - l


    range_pct = hl_range / (c + EPS)
    prev_range_pct = range_pct.shift(1)


    o1, h1, l1, c1 = o.shift(1), h.shift(1), l.shift(1), c.shift(1)
    o2, c2 = o.shift(2), c.shift(2)


    valid_ohlc = o.notna() & h.notna() & l.notna() & c.notna()
    valid_lag1 = valid_ohlc & o1.notna() & h1.notna() & l1.notna() & c1.notna()
    valid_lag2 = valid_lag1 & o2.notna() & c2.notna()


    bull_mask = (c > o) & ((c - o) > hl_range * 0.6)
    bear_mask = (c < o) & ((o - c) > hl_range * 0.6)
    doji_mask = body_size < (hl_range * 0.1)


    hammer_mask = lower_wick > (2.0 * upper_wick)
    shooting_star_mask = upper_wick > (2.0 * lower_wick)


    marubozu_bull_mask = (
        (c > o)
        & ((h - c) < ((c - o) * 0.1))
        & ((o - l) < ((c - o) * 0.1))
    )
    marubozu_bear_mask = (
        (c < o)
        & ((h - o) < ((o - c) * 0.1))
        & ((c - l) < ((o - c) * 0.1))
    )


    engulf_bull_mask = (c > o) & (c1 < o1) & (c > o1) & (o < c1)
    engulf_bear_mask = (c < o) & (c1 > o1) & (c < o1) & (o > c1)


    inside_bar_mask = (h < h1) & (l > l1)
    outside_bar_mask = (h > h1) & (l < l1)


    three_white_soldiers_mask = (c > o) & (c1 > o1) & (c2 > o2)
    three_black_crows_mask = (c < o) & (c1 < o1) & (c2 < o2)


    bull_ind = _bool_cond(c > o, valid_ohlc)
    bear_ind = _bool_cond(c < o, valid_ohlc)
    doji_ind = _bool_cond(doji_mask, valid_ohlc)
    inside_ind = _bool_cond(inside_bar_mask, valid_lag1)


    range_ma20 = hl_range.rolling(20, min_periods=20).mean()
    nr_prev_valid = valid_ohlc & prev_range_pct.notna()


    eq_241 = _bool_cond(bull_mask, valid_ohlc)
    eq_242 = _bool_cond(bear_mask, valid_ohlc)
    eq_243 = _bool_cond(doji_mask, valid_ohlc)
    eq_244 = _bool_cond(hammer_mask, valid_ohlc)
    eq_245 = _bool_cond(shooting_star_mask, valid_ohlc)
    eq_246 = _bool_cond(marubozu_bull_mask, valid_ohlc)
    eq_247 = _bool_cond(marubozu_bear_mask, valid_ohlc)
    eq_248 = _bool_cond(engulf_bull_mask, valid_lag1)
    eq_249 = _bool_cond(engulf_bear_mask, valid_lag1)
    eq_250 = inside_ind
    eq_251 = _bool_cond(outside_bar_mask, valid_lag1)
    eq_252 = _bool_cond(three_white_soldiers_mask, valid_lag2)
    eq_253 = _bool_cond(three_black_crows_mask, valid_lag2)
    eq_254 = bull_ind.rolling(3, min_periods=3).sum()
    eq_255 = bear_ind.rolling(3, min_periods=3).sum()
    eq_256 = (c - o) / (range_ma20 + EPS)
    eq_257 = (lower_wick - upper_wick) / (hl_range + EPS)
    eq_258 = doji_ind.rolling(3, min_periods=3).sum()
    eq_259 = _bool_cond(range_pct < prev_range_pct, nr_prev_valid)
    eq_260 = inside_ind.rolling(3, min_periods=3).sum()


    out = pd.DataFrame(
        {
            "eq_241": eq_241,
            "eq_242": eq_242,
            "eq_243": eq_243,
            "eq_244": eq_244,
            "eq_245": eq_245,
            "eq_246": eq_246,
            "eq_247": eq_247,
            "eq_248": eq_248,
            "eq_249": eq_249,
            "eq_250": eq_250,
            "eq_251": eq_251,
            "eq_252": eq_252,
            "eq_253": eq_253,
            "eq_254": eq_254,
            "eq_255": eq_255,
            "eq_256": eq_256,
            "eq_257": eq_257,
            "eq_258": eq_258,
            "eq_259": eq_259,
            "eq_260": eq_260,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_12.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_12 import build_cat_12  # noqa: E402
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