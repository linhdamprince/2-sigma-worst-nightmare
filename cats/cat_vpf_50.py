from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vpf_50(
    close: pd.Series,
    volume: pd.Series,
    open_: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volume Profile & Price-Volume Flow (50 equations: vpf01 .. vpf50).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    v = volume.astype(np.float64)
    o = c.shift(1).fillna(c) if open_ is None else open_.astype(np.float64)
    h = np.maximum(o, c) if high is None else high.astype(np.float64)
    l = np.minimum(o, c) if low is None else low.astype(np.float64)
    idx = index if index is not None else c.index


    v_sum_n = v.rolling(n, min_periods=n).sum()
    v_mean_n = v.rolling(n, min_periods=n).mean()
    v_std_n = v.rolling(n, min_periods=n).std()
    v_max_n = v.rolling(n, min_periods=n).max()


    v_sum_safe = v_sum_n + EPS
    v_mean_safe = v_mean_n + EPS
    v_std_safe = v_std_n + EPS
    v_safe = v + EPS


    hl_rng = (h - l).abs()
    hl_safe = hl_rng + EPS
    co_diff = c - o


    # 1. Volume Distribution
    vpf01 = v / v_sum_safe
    vpf02 = v / v_mean_safe
    vpf03 = v_std_n / v_mean_safe
    vpf04 = (v - v_mean_n) / v_std_safe
    vpf05 = v_max_n / v_sum_safe


    # 2. Price-Volume Concentration
    vpf06 = (c * v) / v_safe
    vpf07 = hl_rng * v
    vpf08 = v / hl_safe
    vpf09 = co_diff.abs() / hl_safe
    vpf10 = (c - l) / hl_safe


    # 3. Volume Weighted Price
    vpf11 = (c * v).rolling(n, min_periods=n).sum() / v_sum_safe
    vpf12 = (h * v).rolling(n, min_periods=n).sum() / v_sum_safe
    vpf13 = (l * v).rolling(n, min_periods=n).sum() / v_sum_safe
    vpf14 = (c - vpf11) / (vpf11.abs() + EPS)
    vpf15 = c - vpf11


    # 4. Price Acceptance
    valid_vwap = c.notna() & vpf11.notna()
    c_gt_vwap = _causal_bool_float(c > vpf11, valid_vwap)
    c_lt_vwap = _causal_bool_float(c < vpf11, valid_vwap)


    dc = c.diff(1)
    valid_dc = dc.notna()
    c_up = _causal_bool_float(dc > 0.0, valid_dc)
    c_dn = _causal_bool_float(dc < 0.0, valid_dc)


    vpf16 = c_gt_vwap.rolling(n, min_periods=n).mean()
    vpf17 = c_lt_vwap.rolling(n, min_periods=n).mean()
    vpf18 = c_up.rolling(n, min_periods=n).mean()
    vpf19 = c_dn.rolling(n, min_periods=n).mean()
    vpf20 = (c - vpf11).rolling(n, min_periods=n).std()


    # 5. Volume Node Proxies
    above_mask = pd.Series(False, index=c.index, dtype=bool)
    below_mask = pd.Series(False, index=c.index, dtype=bool)
    above_mask.loc[valid_vwap] = (c.loc[valid_vwap] > vpf11.loc[valid_vwap]).to_numpy()
    below_mask.loc[valid_vwap] = (c.loc[valid_vwap] < vpf11.loc[valid_vwap]).to_numpy()


    vpf21 = v.where(above_mask, 0.0).rolling(n, min_periods=n).sum()
    vpf22 = v.where(below_mask, 0.0).rolling(n, min_periods=n).sum()
    node_tot_safe = (vpf21 + vpf22).abs() + EPS


    vpf23 = vpf21 / node_tot_safe
    vpf24 = vpf22 / node_tot_safe
    vpf25 = vpf21 - vpf22


    # 6. Price Distribution
    vpf26 = c.rolling(n, min_periods=n).quantile(0.25)
    vpf27 = c.rolling(n, min_periods=n).quantile(0.50)
    vpf28 = c.rolling(n, min_periods=n).quantile(0.75)
    vpf29 = vpf28 - vpf26
    vpf30 = (c - vpf27) / (vpf29.abs() + EPS)


    # 7. Volume Distribution Dynamics
    vpf31 = v.diff(1)
    vpf32 = v.pct_change(1)
    vpf33 = v_mean_n.diff(1)
    vpf34 = v_std_n.diff(1)
    vpf35 = v / (v.shift(1).abs() + EPS)


    # 8. Price Acceptance Strength
    vpf36 = (c_gt_vwap * v).rolling(n, min_periods=n).sum()
    vpf37 = (c_lt_vwap * v).rolling(n, min_periods=n).sum()
    vpf38 = vpf36 / v_sum_safe
    vpf39 = vpf37 / v_sum_safe
    vpf40 = vpf38 - vpf39


    # 9. Range & Volume Relationship
    vpf41 = hl_rng / v_safe
    vpf42 = v / hl_safe
    vpf43 = co_diff / v_safe
    vpf44 = co_diff.abs() / v_safe
    vpf45 = hl_rng * v_mean_n


    # 10. Volume Profile Dynamics
    vpf11_lag_n = vpf11.shift(n)
    vpf11_mean_n = vpf11.rolling(n, min_periods=n).mean()
    vpf11_std_n = vpf11.rolling(n, min_periods=n).std()


    vpf46 = vpf11.diff(1)
    vpf47 = (vpf11 - vpf11_lag_n) / (vpf11_lag_n.abs() + EPS)
    vpf48 = (c - vpf11) / hl_safe
    vpf49 = (vpf11 - vpf11_mean_n) / (vpf11_std_n + EPS)
    vpf50 = vpf23 - vpf23.shift(1)


    data = {f"vpf{i:02d}": locals()[f"vpf{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


2. tests/test_cat_vpf_50.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_vpf_50 import build_cat_vpf_50  # noqa: E402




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