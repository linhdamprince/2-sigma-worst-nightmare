from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_09(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 09 — Volume & flow (24 implemented: eq_176 .. eq_197, eq_199 .. eq_200; eq_198 BLOCKED).
    Không lookahead; EMA luôn adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)
    v = frame["volume"].astype(np.float64)


    r1 = c.pct_change(1)
    day = pd.to_datetime(frame["datetime"]).dt.date


    vol_mean20 = v.rolling(20, min_periods=20).mean()
    vol_std20 = v.rolling(20, min_periods=20).std()
    vol_z_20_series = (v - vol_mean20) / (vol_std20 + EPS)


    vol_mean60 = v.rolling(60, min_periods=60).mean()
    vol_std60 = v.rolling(60, min_periods=60).std()
    vol_z_60_series = (v - vol_mean60) / (vol_std60 + EPS)


    hl_diff = h - l
    has_range = hl_diff > 0.0
    close_loc = pd.Series(
        np.where(has_range, (c - l) / (hl_diff + EPS), 0.5),
        index=frame.index,
        dtype=np.float64,
    )
    delta_proxy = (2.0 * close_loc - 1.0) * v


    tp = (h + l + c) / 3.0
    cum_pv = (tp * v).groupby(day).cumsum()
    cum_v = v.groupby(day).cumsum()
    vwap = cum_pv / (cum_v + EPS)
    _ = vwap


    range_pct = (h - l) / (c + EPS)
    range_ma20 = range_pct.rolling(20, min_periods=20).mean()


    sign_r1 = pd.Series(np.nan, index=frame.index, dtype=np.float64)
    r1_valid = r1.notna()
    sign_r1.loc[r1_valid] = np.sign(r1.loc[r1_valid])
    obv = (sign_r1 * v).cumsum()


    ad_mult = pd.Series(
        np.where(has_range, (2.0 * c - h - l) / (hl_diff + EPS), 0.0),
        index=frame.index,
        dtype=np.float64,
    )
    ad_line = (ad_mult * v).cumsum()


    vpt = (r1 * v).cumsum()
    cum_delta_intraday = delta_proxy.groupby(day).cumsum()
    cum_delta_5 = delta_proxy.rolling(5, min_periods=5).sum()
    cum_delta_10 = delta_proxy.rolling(10, min_periods=10).sum()
    cum_delta_20_abs = delta_proxy.rolling(20, min_periods=20).sum().abs()


    vol_sum10 = v.rolling(10, min_periods=10).sum()


    climax_cond = (vol_z_20_series > 2.0).astype(np.float64).where(vol_z_20_series.notna(), np.nan)
    drought_cond = (vol_z_20_series < -1.0).astype(np.float64).where(vol_z_20_series.notna(), np.nan)


    eq_176 = vol_z_20_series
    eq_177 = vol_z_60_series
    eq_178 = v / (vol_mean20 + EPS)
    eq_179 = v / (vol_mean60 + EPS)
    eq_180 = v.rolling(100, min_periods=100).rank(pct=True)
    eq_181 = _causal_and_gt(climax_cond, range_pct, 2.0 * range_ma20)
    eq_182 = _causal_and_lt(drought_cond, range_pct, range_ma20 * 0.5)
    eq_183 = obv
    eq_184 = obv.diff(5)
    eq_185 = obv.diff(10)
    eq_186 = obv.diff(20)
    eq_187 = ad_line
    eq_188 = ad_line.diff(5)
    eq_189 = ad_line.ewm(span=3, adjust=False).mean() - ad_line.ewm(span=10, adjust=False).mean()
    eq_190 = vpt
    eq_191 = vpt.diff(10)
    eq_192 = _mfi(h, l, c, v, 14)
    eq_193 = _mfi(h, l, c, v, 5)
    eq_194 = cum_delta_intraday
    eq_195 = cum_delta_5
    eq_196 = cum_delta_10
    eq_197 = cum_delta_5 / (cum_delta_20_abs + EPS)
    # eq_198 BLOCKED — ghi trong BLOCKED.md, không code
    eq_199 = (r1 * v).rolling(10, min_periods=10).sum() / (vol_sum10 + EPS)
    eq_200 = r1.rolling(10, min_periods=10).corr(v)


    out = pd.DataFrame(
        {
            "eq_176": eq_176,
            "eq_177": eq_177,
            "eq_178": eq_178,
            "eq_179": eq_179,
            "eq_180": eq_180,
            "eq_181": eq_181,
            "eq_182": eq_182,
            "eq_183": eq_183,
            "eq_184": eq_184,
            "eq_185": eq_185,
            "eq_186": eq_186,
            "eq_187": eq_187,
            "eq_188": eq_188,
            "eq_189": eq_189,
            "eq_190": eq_190,
            "eq_191": eq_191,
            "eq_192": eq_192,
            "eq_193": eq_193,
            "eq_194": eq_194,
            "eq_195": eq_195,
            "eq_196": eq_196,
            "eq_197": eq_197,
            "eq_199": eq_199,
            "eq_200": eq_200,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
3. tests/test_cat_09.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_09 import build_cat_09  # noqa: E402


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