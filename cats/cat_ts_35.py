from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_ts_35(
    p: pd.Series,
    r: pd.Series | None = None,
    w: int = 20,
    w_hurst: int = 40,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Time-Series Structure & Persistence (35 equations: ts01 .. ts35).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if w < 6:
        raise ValueError("w phải >= 6 để tính lag tối đa k=5")
    if w_hurst < 2:
        raise ValueError("w_hurst phải >= 2")


    s = p.astype(np.float64)
    ret = s.pct_change(1) if r is None else r.astype(np.float64)
    idx = index if index is not None else s.index


    # 1-5: Return Autocorrelation
    ac1 = ret.rolling(w, min_periods=w).corr(ret.shift(1))
    ac2 = ret.rolling(w, min_periods=w).corr(ret.shift(2))
    ac3 = ret.rolling(w, min_periods=w).corr(ret.shift(3))
    ac4 = ret.rolling(w, min_periods=w).corr(ret.shift(4))
    ac5 = ret.rolling(w, min_periods=w).corr(ret.shift(5))


    ts01 = ac1
    ts02 = ac2
    ts03 = ac3
    ts04 = ac4
    ts05 = ac5


    # 6-10: Autocorrelation Structure
    ts06 = ac1 + ac2 + ac3
    ts07 = ac1 + ac2 + ac3 + ac4 + ac5
    ts08 = ac1 * ac1 + ac2 * ac2 + ac3 * ac3
    ts09 = ac1 * ac1 + ac2 * ac2 + ac3 * ac3 + ac4 * ac4 + ac5 * ac5
    ts10 = ac1 - ac5


    # 11-15: Return Persistence
    sgn_r = pd.Series(np.nan, index=ret.index, dtype=np.float64)
    r_valid = ret.notna()
    sgn_r.loc[r_valid] = np.sign(ret.loc[r_valid])
    sgn_lag1 = sgn_r.shift(1)
    both_sgn = sgn_r.notna() & sgn_lag1.notna()


    same_sgn_bool = pd.Series(np.nan, index=ret.index, dtype=np.float64)
    same_sgn_bool.loc[both_sgn] = (sgn_r.loc[both_sgn] == sgn_lag1.loc[both_sgn]).astype(np.float64)


    diff_sgn_bool = pd.Series(np.nan, index=ret.index, dtype=np.float64)
    diff_sgn_bool.loc[both_sgn] = (sgn_r.loc[both_sgn] != sgn_lag1.loc[both_sgn]).astype(np.float64)


    r_mean_w = ret.rolling(w, min_periods=w).mean()
    r_std_w = ret.rolling(w, min_periods=w).std()


    ts11 = same_sgn_bool.rolling(w, min_periods=w).mean()
    ts12 = diff_sgn_bool.rolling(w, min_periods=w).mean()
    ts13 = ret.rolling(w, min_periods=w).apply(_rolling_same_sign_step, raw=True)
    ts14 = r_mean_w / (r_std_w + EPS)
    ts15 = r_std_w / (r_mean_w.abs() + EPS)


    # 16-18: Variance Ratio
    r_var_w = ret.rolling(w, min_periods=w).var()
    vr_den_2 = ret.rolling(w, min_periods=w).apply(
        lambda x: _rolling_k_block_var_over_k(x, 2), raw=True
    )
    vr_den_3 = ret.rolling(w, min_periods=w).apply(
        lambda x: _rolling_k_block_var_over_k(x, 3), raw=True
    )
    vr_den_5 = ret.rolling(w, min_periods=w).apply(
        lambda x: _rolling_k_block_var_over_k(x, 5), raw=True
    )


    ts16 = r_var_w / (vr_den_2 + EPS)
    ts17 = r_var_w / (vr_den_3 + EPS)
    ts18 = r_var_w / (vr_den_5 + EPS)


    # 19-23: Rolling AR Features
    ts19 = ret.rolling(w, min_periods=w).apply(_rolling_ar_corr, raw=True)
    ts20 = ret.rolling(w, min_periods=w).apply(_rolling_time_trend_slope, raw=True)
    ts21 = ret.rolling(w, min_periods=w).apply(_rolling_ar1_slope, raw=True)
    ts22 = ret.rolling(w, min_periods=w).apply(_rolling_mean_diff, raw=True)
    ts23 = ret.rolling(w, min_periods=w).apply(_rolling_mean_prod_lag1, raw=True)


    # 24-28: Trend & Differencing
    dp = s.diff(1)
    ts24 = s.pct_change(w)
    ts25 = dp.rolling(w, min_periods=w).mean()
    ts26 = dp.rolling(w, min_periods=w).std()
    ts27 = ret.rolling(w, min_periods=w).apply(_rolling_mean_diff, raw=True)
    ts28 = ret.rolling(w, min_periods=w).apply(_rolling_mean_diff2, raw=True)


    # 29-35: Hurst & Time-Series Complexity
    ts29 = ret.rolling(w_hurst, min_periods=w_hurst).apply(_rolling_hurst_proxy, raw=True)
    ts30 = ret.rolling(w, min_periods=w).apply(_rolling_diff_std_ratio, raw=True)
    ts31 = ret.rolling(w, min_periods=w).apply(_rolling_unique_sign_frac, raw=True)
    ts32 = ret.rolling(w, min_periods=w).apply(_rolling_abs_diff_mean, raw=True)
    ts33 = ret.rolling(w, min_periods=w).apply(_rolling_diff_sq_mean, raw=True)
    ts34 = ret.rolling(w, min_periods=w).apply(_rolling_abs_mean_dev, raw=True)
    ts35 = ret.rolling(w, min_periods=w).apply(_rolling_sign_flips_sum, raw=True)


    data = {f"ts{i:02d}": locals()[f"ts{i:02d}"] for i in range(1, 36)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)


2. tests/test_cat_ts_35.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_ts_35 import build_cat_ts_35  # noqa: E402




def _make_price_series(n: int = 350, seed: int = 42) -> pd.Series:
    rng = np.random.default_rng(seed)
    steps = rng.normal(loc=0.0, scale=1.3, size=n)
    return pd.Series(1300.0 + np.cumsum(steps), name="close")