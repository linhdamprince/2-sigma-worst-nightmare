from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_15(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 15 — Divergences (short lookback) (20 equations: eq_296 .. eq_315).
    Không lookahead; EMA/Wilder adjust=False; dùng helper từ helpers.py; giữ NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    rsi_14 = _rsi(c, 14)
    ema5 = c.ewm(span=5, adjust=False).mean()
    ema13 = c.ewm(span=13, adjust=False).mean()
    macd_line_5_13 = ema5 - ema13
    macd_hist_5_13 = macd_line_5_13 - macd_line_5_13.ewm(span=5, adjust=False).mean()


    r1 = c.pct_change(1)
    sign_r1 = _causal_sign(r1)
    obv = (sign_r1 * v).cumsum()


    tp = (h + l + c) / 3.0
    tp_mean20 = tp.rolling(20, min_periods=20).mean()
    mad = tp.rolling(20, min_periods=20).apply(
        lambda x: float(np.abs(x - x.mean()).mean()),
        raw=True,
    )
    cci_20 = (tp - tp_mean20) / (0.015 * mad + EPS)


    hh10 = h.rolling(10, min_periods=10).max()
    ll10 = l.rolling(10, min_periods=10).min()
    vol_mean10 = v.rolling(10, min_periods=10).mean()


    dc5 = c.diff(5)
    dc10 = c.diff(10)
    drsi5 = rsi_14.diff(5)
    drsi10 = rsi_14.diff(10)
    dmacd5 = macd_hist_5_13.diff(5)
    dobv5 = obv.diff(5)
    dvol5 = v.diff(5)
    dcci5 = cci_20.diff(5)


    v_bull_rsi5 = dc5.notna() & drsi5.notna()
    v_bull_macd5 = dc5.notna() & dmacd5.notna()
    v_bull_obv5 = dc5.notna() & dobv5.notna()


    eq_296 = _causal_bool((dc5 < 0.0) & (drsi5 > 0.0), v_bull_rsi5)
    eq_297 = _causal_bool((dc5 > 0.0) & (drsi5 < 0.0), v_bull_rsi5)
    eq_298 = -_causal_sign(dc5) * _causal_sign(drsi5)
    eq_299 = -_causal_sign(dc10) * _causal_sign(drsi10)


    eq_300 = _causal_bool((dc5 < 0.0) & (dmacd5 > 0.0), v_bull_macd5)
    eq_301 = _causal_bool((dc5 > 0.0) & (dmacd5 < 0.0), v_bull_macd5)
    eq_302 = -_causal_sign(dc5) * _causal_sign(dmacd5)


    eq_303 = _causal_bool((dc5 < 0.0) & (dobv5 > 0.0), v_bull_obv5)
    eq_304 = _causal_bool((dc5 > 0.0) & (dobv5 < 0.0), v_bull_obv5)
    eq_305 = -_causal_sign(dc5) * _causal_sign(dobv5)


    eq_306 = -_causal_sign(dc5) * _causal_sign(dvol5)


    v_hh_vol = h.notna() & hh10.notna() & v.notna() & vol_mean10.notna()
    v_ll_vol = l.notna() & ll10.notna() & v.notna() & vol_mean10.notna()


    eq_307 = _causal_bool((h == hh10) & (v < vol_mean10), v_hh_vol)
    eq_308 = _causal_bool((l == ll10) & (v < vol_mean10), v_ll_vol)
    eq_309 = _causal_bool((h == hh10) & (v > vol_mean10), v_hh_vol)
    eq_310 = _causal_bool((l == ll10) & (v > vol_mean10), v_ll_vol)


    eq_311 = _causal_sign(rsi_14 - 50.0) * _causal_sign(macd_hist_5_13)
    eq_312 = -_causal_sign(dc5) * _causal_sign(dcci5)


    eq_313 = _linreg_slope(rsi_14, 10) - _linreg_slope(c, 10)
    eq_314 = _linreg_slope(obv, 10) - _linreg_slope(c, 10)
    eq_315 = eq_298 + eq_302 + eq_305


    out = pd.DataFrame(
        {
            "eq_296": eq_296,
            "eq_297": eq_297,
            "eq_298": eq_298,
            "eq_299": eq_299,
            "eq_300": eq_300,
            "eq_301": eq_301,
            "eq_302": eq_302,
            "eq_303": eq_303,
            "eq_304": eq_304,
            "eq_305": eq_305,
            "eq_306": eq_306,
            "eq_307": eq_307,
            "eq_308": eq_308,
            "eq_309": eq_309,
            "eq_310": eq_310,
            "eq_311": eq_311,
            "eq_312": eq_312,
            "eq_313": eq_313,
            "eq_314": eq_314,
            "eq_315": eq_315,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_15.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_15 import build_cat_15  # noqa: E402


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