from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_nl_35(
    r: pd.Series,
    p: pd.Series | None = None,
    v: pd.Series | None = None,
    w: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Nonlinear Dependence & Transformations (35 equations: nl01 .. nl35).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if w < 2:
        raise ValueError("w phải >= 2")


    ret = r.astype(np.float64)
    _ = (p, v)
    idx = index if index is not None else ret.index


    sgn_r = _causal_sign(ret)
    abs_r = ret.abs()
    r_std_global = ret.rolling(w, min_periods=w).std()


    # 1-7: Nonlinear Transformations
    nl01 = sgn_r * np.log1p(abs_r)
    nl02 = sgn_r * (abs_r ** 1.5)
    nl03 = sgn_r * (abs_r ** 2.0)
    nl04 = np.tanh(ret / (r_std_global + EPS))
    nl05 = ret / (1.0 + abs_r)
    nl06 = np.sqrt(abs_r) * sgn_r
    nl07 = np.arcsinh(ret)


    # 8-13: Nonlinear Volatility & Sensitivity
    nl08 = ret.rolling(w, min_periods=w).apply(lambda x: _rolling_abs_pow_mean(x, 3.0), raw=True)
    nl09 = ret.rolling(w, min_periods=w).apply(lambda x: _rolling_pow_mean(x, 4), raw=True)
    nl10 = ret.rolling(w, min_periods=w).apply(lambda x: _rolling_abs_pow_mean(x, 1.5), raw=True)
    nl11 = ret.rolling(w, min_periods=w).apply(_rolling_max_abs_over_mean_abs, raw=True)
    nl12 = ret.rolling(w, min_periods=w).apply(_rolling_abs_diff2_mean, raw=True)
    nl13 = ret.rolling(w, min_periods=w).apply(_rolling_sq_mean_over_sq_abs_mean, raw=True)


    # 14-19: Nonlinear Dependence
    nl14 = ret.rolling(w, min_periods=w).apply(_rolling_sq_corr, raw=True)
    nl15 = ret.rolling(w, min_periods=w).apply(_rolling_abs_corr, raw=True)
    nl16 = ret.rolling(w, min_periods=w).apply(_rolling_sq_lag_corr, raw=True)
    nl17 = ret.rolling(w, min_periods=w).apply(_rolling_abs_lag_corr, raw=True)
    nl18 = ret.rolling(w, min_periods=w).apply(_rolling_lag1_sq_lead_mean, raw=True)
    nl19 = ret.rolling(w, min_periods=w).apply(_rolling_sq_lag1_lead_mean, raw=True)


    # 20-24: Nonlinear Mean Reversion
    nl20 = ret.rolling(w, min_periods=w).apply(_rolling_neg_prod_mean, raw=True)
    nl21 = ret.rolling(w, min_periods=w).apply(_rolling_neg_sgn_lead_mean, raw=True)
    nl22 = ret.rolling(w, min_periods=w).apply(_rolling_sign_flip_frac, raw=True)
    nl23 = ret.rolling(w, min_periods=w).apply(lambda x: _rolling_cond_lead_mean(x, False), raw=True)
    nl24 = ret.rolling(w, min_periods=w).apply(lambda x: _rolling_cond_lead_mean(x, True), raw=True)


    # 25-29: Regime & Threshold Functions
    nl25 = ret.rolling(w, min_periods=w).apply(lambda x: _rolling_gt_std_frac(x, 1.0), raw=True)
    nl26 = ret.rolling(w, min_periods=w).apply(_rolling_gt_mean_frac, raw=True)
    nl27 = ret.rolling(w, min_periods=w).apply(_rolling_lt_mean_frac, raw=True)
    nl28 = ret.rolling(w, min_periods=w).apply(_rolling_ptp, raw=True)
    nl29 = ret.rolling(w, min_periods=w).apply(lambda x: _rolling_gt_std_frac(x, 2.0), raw=True)


    # 30-35: Nonlinear Distribution & Information
    nl30 = ret.rolling(w, min_periods=w).apply(_rolling_signed_log1p_mean, raw=True)
    nl31 = ret.rolling(w, min_periods=w).apply(_rolling_sq_sum_over_sq_abs_sum, raw=True)
    nl32 = ret.rolling(w, min_periods=w).apply(_rolling_med_abs_dev_mean, raw=True)
    nl33 = ret.rolling(w, min_periods=w).apply(_rolling_sign_diff_abs_mean, raw=True)
    nl34 = ret.rolling(w, min_periods=w).apply(_rolling_signed_sq_mean, raw=True)
    nl35 = ret.rolling(w, min_periods=w).apply(_rolling_signed_sqrt_mean, raw=True)


    data = {f"nl{i:02d}": locals()[f"nl{i:02d}"] for i in range(1, 36)}
    out = pd.DataFrame(data, index=ret.index)
    return sanitize_output(out, idx)


2. tests/test_cat_nl_35.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_nl_35 import build_cat_nl_35  # noqa: E402




def _make_returns(n: int = 350, seed: int = 42) -> pd.Series:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    return pd.Series(close, name="close").pct_change(1)