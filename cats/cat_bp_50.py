from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_bp_50(
    close: pd.Series,
    volume: pd.Series,
    open_: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    n: int = 20,
    threshold: float = 0.25,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Buying & Selling Pressure (50 equations: bp01 .. bp50).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    v = volume.astype(np.float64)
    o = c.shift(1).fillna(c) if open_ is None else open_.astype(np.float64)
    h = np.maximum(o, c) if high is None else high.astype(np.float64)
    l = np.minimum(o, c) if low is None else low.astype(np.float64)
    idx = index if index is not None else c.index


    # 1. Directional Volume
    co_valid = c.notna() & o.notna()
    is_up_bar = _causal_bool(c > o, co_valid)
    is_dn_bar = _causal_bool(c < o, co_valid)


    bp01 = v * is_up_bar
    bp02 = v * is_dn_bar
    v_safe = v + EPS
    bp03 = (bp01 - bp02) / v_safe
    bp04 = bp01 / v_safe
    bp05 = bp02 / v_safe


    net_dir_vol = bp01 - bp02
    bp06 = net_dir_vol.rolling(n, min_periods=n).sum()
    bp07 = bp01.rolling(n, min_periods=n).sum() / (bp02.rolling(n, min_periods=n).sum() + EPS)
    bp08 = bp01.rolling(n, min_periods=n).mean() - bp02.rolling(n, min_periods=n).mean()
    bp09 = net_dir_vol.rolling(n, min_periods=n).mean()
    bp10 = net_dir_vol.rolling(n, min_periods=n).std()


    # 2. Candle Buying / Selling Pressure
    hl_denom = (h - l).abs() + EPS
    bp11 = v * (c - l) / hl_denom
    bp12 = v * (h - c) / hl_denom
    bp13 = (bp11 - bp12) / v_safe
    bp14 = bp11 / (bp12 + EPS)
    bp15 = ((c - o) / hl_denom) * v
    bp16 = ((2.0 * c - h - l) / hl_denom)
    bp17 = bp16 * v
    bp18 = bp17.rolling(n, min_periods=n).sum()
    bp19 = bp17.rolling(n, min_periods=n).mean()
    bp20 = bp17.rolling(n, min_periods=n).std()


    # 3. Pressure Momentum
    bp03_mean = bp03.rolling(n, min_periods=n).mean()
    bp03_std = bp03.rolling(n, min_periods=n).std()
    v_sum_n = v.rolling(n, min_periods=n).sum()
    bp07_lag1 = bp07.shift(1)


    bp21 = bp03.diff(1)
    bp22 = bp03.diff(n)
    bp23 = bp03_mean
    bp24 = bp03_std
    bp25 = bp03 / (bp03_std + EPS)
    bp26 = bp06.diff(1)
    bp27 = bp06 / (v_sum_n + EPS)
    bp28 = bp08.diff(1)
    bp29 = bp09 / (bp10 + EPS)
    bp30 = (bp07 - bp07_lag1) / (bp07_lag1.abs() + EPS)


    # 4. Pressure Persistence
    bp03_valid = bp03.notna()
    c_bp_gt0 = _causal_bool(bp03 > 0.0, bp03_valid)
    c_bp_lt0 = _causal_bool(bp03 < 0.0, bp03_valid)
    c_bp_gt_thr = _causal_bool(bp03 > threshold, bp03_valid)
    c_bp_lt_nthr = _causal_bool(bp03 < -threshold, bp03_valid)


    bp31 = c_bp_gt0.rolling(n, min_periods=n).mean()
    bp32 = c_bp_lt0.rolling(n, min_periods=n).mean()
    bp33 = c_bp_gt_thr.rolling(n, min_periods=n).mean()
    bp34 = c_bp_lt_nthr.rolling(n, min_periods=n).mean()
    bp35 = bp03.rolling(n, min_periods=n).apply(_rolling_count_gt_zero, raw=True)
    bp36 = bp03.rolling(n, min_periods=n).apply(_rolling_count_lt_zero, raw=True)
    bp37 = bp03.ewm(span=n, adjust=False).mean()
    bp38 = bp03.ewm(span=n, adjust=False).std()
    bp39 = bp03.rolling(n, min_periods=n).apply(_rolling_autocorr_lag1, raw=False)
    bp40 = bp03.rolling(n, min_periods=n).corr(bp03.shift(1))


    # 5. Pressure Exhaustion & Reversal
    bp03_max = bp03.rolling(n, min_periods=n).max()
    bp03_min = bp03.rolling(n, min_periods=n).min()
    bp03_q95 = bp03.rolling(n, min_periods=n).quantile(0.95)
    bp03_q05 = bp03.rolling(n, min_periods=n).quantile(0.05)
    bp03_abs_lag1 = bp03.abs().shift(1)


    q05_valid = bp03_valid & bp03_q05.notna()
    q95_valid = bp03_valid & bp03_q95.notna()


    bp41 = bp03 - bp03_mean
    bp42 = bp03_max - bp03
    bp43 = bp03 - bp03_min
    bp44 = bp03.diff(1) / (bp03_abs_lag1 + EPS)
    bp45 = bp03_q95
    bp46 = bp03_q05
    bp47 = _causal_bool(bp03 < bp03_q05, q05_valid)
    bp48 = _causal_bool(bp03 > bp03_q95, q95_valid)
    bp49 = bp03.rolling(n, min_periods=n).skew()
    bp50 = bp03.rolling(n, min_periods=n).kurt()


    data = {f"bp{i:02d}": locals()[f"bp{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


2. tests/test_cat_bp_50.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_bp_50 import build_cat_bp_50  # noqa: E402




def _make_ohlcv(n: int = 350, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n)
    volume = rng.integers(500, 5000, size=n).astype(float)
    return pd.DataFrame(
        {"open": open_, "high": high, "low": low, "close": close, "volume": volume}
    )