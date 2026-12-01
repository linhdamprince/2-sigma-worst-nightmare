from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_sd_55(
    p: pd.Series,
    r: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Group 3 — Statistical Deviation (55 equations: sd01 .. sd55).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    s = p.astype(np.float64)
    ret = s.pct_change(1) if r is None else r.astype(np.float64)
    idx = index if index is not None else s.index


    # 1-10: Standard Statistical Moments (on price p)
    p_mean = s.rolling(n, min_periods=n).mean()
    p_std = s.rolling(n, min_periods=n).std()
    p_var = s.rolling(n, min_periods=n).var()
    p_skew = s.rolling(n, min_periods=n).skew()
    p_kurt = s.rolling(n, min_periods=n).kurt()
    p_med = s.rolling(n, min_periods=n).median()
    p_mad = s.rolling(n, min_periods=n).apply(_rolling_mad_mean, raw=True)
    p_q50 = s.rolling(n, min_periods=n).quantile(0.50)
    p_min = s.rolling(n, min_periods=n).min()
    p_max = s.rolling(n, min_periods=n).max()


    sd01 = p_mean
    sd02 = p_std
    sd03 = p_var
    sd04 = p_skew
    sd05 = p_kurt
    sd06 = p_med
    sd07 = p_mad
    sd08 = p_q50
    sd09 = p_min
    sd10 = p_max


    # 11-20: Robust Statistics (on price p)
    p_mad_med = s.rolling(n, min_periods=n).apply(_rolling_mad_median, raw=True)
    p_q25 = s.rolling(n, min_periods=n).quantile(0.25)
    p_q75 = s.rolling(n, min_periods=n).quantile(0.75)
    p_q05 = s.rolling(n, min_periods=n).quantile(0.05)
    p_q95 = s.rolling(n, min_periods=n).quantile(0.95)
    p_q10 = s.rolling(n, min_periods=n).quantile(0.10)
    p_q90 = s.rolling(n, min_periods=n).quantile(0.90)
    p_q01 = s.rolling(n, min_periods=n).quantile(0.01)
    p_q99 = s.rolling(n, min_periods=n).quantile(0.99)


    sd11 = (s - p_med) / (1.4826 * p_mad_med + EPS)
    sd12 = s - p_med
    sd13 = (s - p_med) / ((p_q75 - p_q25).abs() + EPS)
    sd14 = (s - p_q50) / ((p_q95 - p_q05).abs() + EPS)
    sd15 = p_mad_med
    sd16 = p_q75 - p_q25
    sd17 = p_q90 - p_q10
    sd18 = p_q99 - p_q01
    sd19 = s.rolling(n, min_periods=n).apply(_rolling_mean_abs_dev_median, raw=True)
    sd20 = s.rolling(n, min_periods=n).apply(_rolling_med_over_med, raw=True)


    # 21-30: Percentile & Empirical Distribution (on price p)
    sd21 = s.rolling(n, min_periods=n).apply(_rolling_le_last, raw=True)
    sd22 = s.rolling(n, min_periods=n).apply(_rolling_lt_last, raw=True)
    sd23 = s.rolling(n, min_periods=n).apply(_rolling_ge_last, raw=True)
    sd24 = s.rolling(n, min_periods=n).apply(_rolling_sum_le_last_frac, raw=True)
    sd25 = s.rolling(n, min_periods=n).rank(pct=True)
    sd26 = s.rolling(n, min_periods=n).apply(_rolling_le_q05_frac, raw=True)
    sd27 = s.rolling(n, min_periods=n).apply(_rolling_minmax_pos, raw=True)
    sd28 = s.rolling(n, min_periods=n).apply(_rolling_last_gt_frac, raw=True)
    sd29 = s.rolling(n, min_periods=n).apply(_rolling_lt_last, raw=True)
    sd30 = s.rolling(n, min_periods=n).apply(_rolling_gt_last, raw=True)


    # 31-40: Tail Risk & Extreme Deviation (on returns r)
    sd31 = ret.rolling(n, min_periods=n).quantile(0.01)
    sd32 = ret.rolling(n, min_periods=n).quantile(0.05)
    sd33 = ret.rolling(n, min_periods=n).quantile(0.95)
    sd34 = ret.rolling(n, min_periods=n).quantile(0.99)
    sd35 = ret.rolling(n, min_periods=n).apply(_rolling_cvar_le_q05, raw=True)
    sd36 = ret.rolling(n, min_periods=n).apply(_rolling_cvar_le_q01, raw=True)
    sd37 = ret.rolling(n, min_periods=n).apply(_rolling_cvar_ge_q95, raw=True)
    sd38 = ret.rolling(n, min_periods=n).apply(_rolling_lt_q05_frac, raw=True)
    sd39 = ret.rolling(n, min_periods=n).apply(_rolling_gt_q95_frac, raw=True)
    sd40 = ret.rolling(n, min_periods=n).apply(_rolling_max_abs_dev_med, raw=True)


    # 41-50: Distribution Shape & Asymmetry (on returns r)
    r_mean = ret.rolling(n, min_periods=n).mean()
    r_std = ret.rolling(n, min_periods=n).std()


    sd41 = ret.rolling(n, min_periods=n).skew()
    sd42 = ret.rolling(n, min_periods=n).kurt()
    sd43 = r_mean / (r_std + EPS)
    sd44 = r_std / (r_mean.abs() + EPS)
    sd45 = ret.rolling(n, min_periods=n).apply(_rolling_raw_skew, raw=True)
    sd46 = ret.rolling(n, min_periods=n).apply(_rolling_raw_kurt, raw=True)
    sd47 = ret.rolling(n, min_periods=n).apply(_rolling_mad_mean, raw=True)
    sd48 = ret.rolling(n, min_periods=n).apply(_rolling_neg_mse, raw=True)
    sd49 = ret.rolling(n, min_periods=n).apply(_rolling_pos_mse, raw=True)
    sd50 = ret.rolling(n, min_periods=n).apply(_rolling_neg_minus_pos_freq, raw=True)


    # 51-55: Statistical Anomaly Scores (on returns r)
    r_med = ret.rolling(n, min_periods=n).median()
    r_mad_med = ret.rolling(n, min_periods=n).apply(_rolling_mad_median, raw=True)


    abs_r = ret.abs()
    abs_r_mean = abs_r.rolling(n, min_periods=n).mean()
    abs_r_std = abs_r.rolling(n, min_periods=n).std()
    abs_r_q95 = abs_r.rolling(n, min_periods=n).quantile(0.95)


    sgn_r = pd.Series(np.nan, index=ret.index, dtype=np.float64)
    r_valid = ret.notna()
    sgn_r.loc[r_valid] = np.sign(ret.loc[r_valid])


    sd51 = (ret - r_mean) / (r_std + EPS)
    sd52 = (ret - r_med) / (1.4826 * r_mad_med + EPS)
    sd53 = (abs_r - abs_r_mean) / (abs_r_std + EPS)
    sd54 = sgn_r * (abs_r / (abs_r_q95 + EPS))
    sd55 = np.log1p(sd51.abs())


    data = {f"sd{i:02d}": locals()[f"sd{i:02d}"] for i in range(1, 56)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)


2. tests/test_cat_sd_55.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_sd_55 import build_cat_sd_55  # noqa: E402




def _make_price_series(n: int = 350, seed: int = 42) -> pd.Series:
    rng = np.random.default_rng(seed)
    steps = rng.normal(loc=0.0, scale=1.3, size=n)
    return pd.Series(1300.0 + np.cumsum(steps), name="close")