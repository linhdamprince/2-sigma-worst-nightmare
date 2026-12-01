from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vp_50(
    volume: pd.Series,
    returns: pd.Series | None = None,
    close: pd.Series | None = None,
    open_: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volume-Price Relationship & Confirmation (50 equations: vp01 .. vp50).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    v = volume.astype(np.float64)
    if close is None and returns is None:
        raise ValueError("Cần truyền ít nhất `returns` hoặc `close`")


    c = v.astype(np.float64) if close is None else close.astype(np.float64)
    r = c.pct_change(1) if returns is None else returns.astype(np.float64)
    o = c.shift(1).fillna(c) if open_ is None else open_.astype(np.float64)
    h = np.maximum(o, c) if high is None else high.astype(np.float64)
    l = np.minimum(o, c) if low is None else low.astype(np.float64)
    idx = index if index is not None else v.index


    abs_r = r.abs()
    sgn_r = _causal_sign(r)
    v_mean = v.rolling(n, min_periods=n).mean()
    v_std = v.rolling(n, min_periods=n).std()
    v_sum = v.rolling(n, min_periods=n).sum()
    v_pct1 = v.pct_change(1)
    c_pct1 = c.pct_change(1)


    rel_vol = v / (v_mean + EPS)


    # 1. Basic Price-Volume Relationship
    vp01 = r * v
    vp02 = abs_r * v
    vp03 = r / (v + EPS)
    vp04 = abs_r / (v + EPS)
    vp05 = r / (rel_vol + EPS)
    vp06 = v_pct1 - r
    vp07 = v_pct1 / (abs_r + EPS)
    vp08 = sgn_r * np.log1p(np.maximum(v, 0.0))
    vp09 = r * np.log1p(np.maximum(v, 0.0))
    vp10 = r * rel_vol


    # 2. Price-Volume Correlation
    log1p_v = np.log1p(np.maximum(v, 0.0))
    v_lag1 = v.shift(1)
    abs_r_v = abs_r * v


    vp11 = r.rolling(n, min_periods=n).corr(v)
    vp12 = abs_r.rolling(n, min_periods=n).corr(v)
    vp13 = c_pct1.rolling(n, min_periods=n).corr(v_pct1)
    vp14 = r.rolling(n, min_periods=n).corr(log1p_v)
    vp15 = r.rolling(n, min_periods=n).corr(v_mean)
    vp16 = c_pct1.rolling(n, min_periods=n).corr(v_lag1)
    vp17 = r.rolling(n, min_periods=n).corr(abs_r_v)
    vp18 = r.rolling(n, min_periods=n).corr(v_pct1)
    vp19 = r.rolling(n, min_periods=n).cov(v)
    vp20 = r.rolling(n, min_periods=n).cov(log1p_v)


    # 3. Breakout Volume Confirmation
    h_lag1 = h.shift(1)
    l_lag1 = l.shift(1)
    hh_n_prev = h.rolling(n, min_periods=n).max().shift(1)
    ll_n_prev = l.rolling(n, min_periods=n).min().shift(1)


    br_up_bar = _causal_bool_float(c > h_lag1, c.notna() & h_lag1.notna())
    br_dn_bar = _causal_bool_float(c < l_lag1, c.notna() & l_lag1.notna())
    br_up_n = _causal_bool_float(c > hh_n_prev, c.notna() & hh_n_prev.notna())
    br_dn_n = _causal_bool_float(c < ll_n_prev, c.notna() & ll_n_prev.notna())


    r_gt0 = _causal_bool_float(r > 0.0, r.notna())
    r_lt0 = _causal_bool_float(r < 0.0, r.notna())
    v_gt_mean = _causal_bool_float(v > v_mean, v.notna() & v_mean.notna())


    c_safe = c.abs() + EPS


    vp21 = rel_vol
    vp22 = br_up_bar * vp21
    vp23 = br_dn_bar * vp21
    vp24 = br_up_n * vp21
    vp25 = br_dn_n * vp21
    vp26 = r_gt0 * v_gt_mean
    vp27 = r_lt0 * v_gt_mean
    vp28 = r * v_gt_mean
    vp29 = ((c - hh_n_prev) / c_safe) * vp21
    vp30 = ((c - ll_n_prev) / c_safe) * vp21


    # 4. Price Impact & Volume Efficiency
    sqrt_v = np.sqrt(np.maximum(v, 0.0) + EPS)
    r_sum_n = r.rolling(n, min_periods=n).sum()
    abs_r_sum_n = abs_r.rolling(n, min_periods=n).sum()
    co_diff = c - o
    hl_rng = (h - l).abs()
    hl_denom = hl_rng + EPS


    vp31 = r / (v + EPS)
    vp32 = abs_r / (v + EPS)
    vp33 = r / sqrt_v
    vp34 = abs_r / sqrt_v
    vp35 = r_sum_n / (v_sum + EPS)
    vp36 = abs_r_sum_n / (v_sum + EPS)
    vp37 = co_diff / (v + EPS)
    vp38 = hl_rng / (v + EPS)
    vp39 = (co_diff * v) / hl_denom
    vp40 = (co_diff / hl_denom) * vp21


    # 5. Advanced Price-Volume Confirmation
    r_mean_n = r.rolling(n, min_periods=n).mean()
    v_pct_mean_n = v_pct1.rolling(n, min_periods=n).mean()
    rv_prod = r * v
    rv_prod_sum = rv_prod.rolling(n, min_periods=n).sum()
    rv_prod_mean = rv_prod.rolling(n, min_periods=n).mean()
    abs_rv_sum = abs_r_v.rolling(n, min_periods=n).sum()
    abs_rv_mean = abs_r_v.rolling(n, min_periods=n).mean()


    vp41 = r_mean_n * v_mean
    vp42 = r_sum_n * v_pct_mean_n
    vp43 = vp11 * vp21
    vp44 = sgn_r * vp21 * abs_r
    vp45 = r * (v / (v_std + EPS))
    vp46 = r_sum_n / (v_mean + EPS)
    vp47 = rv_prod_sum / (v_sum + EPS)
    vp48 = rv_prod_mean / (abs_rv_mean + EPS)
    vp49 = r.rolling(n, min_periods=n).corr(v_pct1)
    vp50 = rv_prod_sum / (abs_rv_sum + EPS)


    data = {f"vp{i:02d}": locals()[f"vp{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=v.index)
    return sanitize_output(out, idx)


2. tests/test_cat_vp_50.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_vp_50 import build_cat_vp_50  # noqa: E402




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