from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_sp_15(
    returns: pd.Series,
    n: int = 20,
    threshold: float = 0.005,
    volume: pd.Series | None = None,
    oversold: pd.Series | None = None,
    oversold_threshold: float = 30.0,
    bullish_count: pd.Series | None = None,
    bearish_count: pd.Series | None = None,
    total_count: pd.Series | None = None,
    alpha: float = 1.0,
    beta: float = 1.0,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Statistical & Bayesian Probability (15 equations: sp01 .. sp15).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    r = returns.astype(np.float64)
    idx = index if index is not None else r.index
    r_valid = r.notna()


    # 1. Return Probability
    c_gt0 = _causal_bool_series(r > 0.0, r_valid)
    c_lt0 = _causal_bool_series(r < 0.0, r_valid)
    c_gt_thr = _causal_bool_series(r > threshold, r_valid)
    c_abs_gt_thr = _causal_bool_series(r.abs() > threshold, r_valid)


    sp01 = c_gt0.rolling(n, min_periods=n).mean()
    sp02 = c_lt0.rolling(n, min_periods=n).mean()
    sp03 = c_gt_thr.rolling(n, min_periods=n).mean()
    sp04 = c_abs_gt_thr.rolling(n, min_periods=n).mean()


    # 2. Conditional Probability
    r_lag1 = r.shift(1)
    both_r_valid = r_valid & r_lag1.notna()
    c_up_up = _causal_bool_series((r > 0.0) & (r_lag1 > 0.0), both_r_valid)
    c_dn_dn = _causal_bool_series((r < 0.0) & (r_lag1 < 0.0), both_r_valid)


    if volume is None:
        c_up_hi_vol = pd.Series(np.nan, index=r.index, dtype=np.float64)
    else:
        vol = volume.astype(np.float64)
        vol_mean = vol.rolling(n, min_periods=n).mean()
        vol_valid = r_valid & vol.notna() & vol_mean.notna()
        c_up_hi_vol = _causal_bool_series((r > 0.0) & (vol > vol_mean), vol_valid)


    if oversold is None:
        # Fallback nhân quả từ chuỗi returns: tỷ lệ phần tử hiện tại nhỏ hơn trung vị cửa sổ n
        r_med = r.rolling(n, min_periods=n).median()
        os_proxy = ((r - r_med) / (r.rolling(n, min_periods=n).std() + EPS)) * 10.0 + 50.0
        os_valid = r_valid & os_proxy.notna()
        c_dn_os = _causal_bool_series((r < 0.0) & (os_proxy < oversold_threshold), os_valid)
    else:
        os_s = oversold.astype(np.float64)
        os_valid = r_valid & os_s.notna()
        c_dn_os = _causal_bool_series((r < 0.0) & (os_s < oversold_threshold), os_valid)


    sp05 = c_up_up.rolling(n, min_periods=n).mean()
    sp06 = c_dn_dn.rolling(n, min_periods=n).mean()
    sp07 = c_up_hi_vol.rolling(n, min_periods=n).mean()
    sp08 = c_dn_os.rolling(n, min_periods=n).mean()


    # 3. Distribution Probability
    r_mean = r.rolling(n, min_periods=n).mean()
    r_std = r.rolling(n, min_periods=n).std()


    sp09 = r.rolling(n, min_periods=n).apply(_rolling_cdf_le_last, raw=True)
    sp10 = (r - r_mean) / (r_std + EPS)


    # 4. Bayesian Probability (mặc định đếm nhân quả trong cửa sổ n nếu không truyền sẵn)
    if bullish_count is None:
        b_cnt = c_gt0.fillna(0.0).rolling(n, min_periods=n).sum()
        b_cnt = b_cnt.where(r_mean.notna())
    else:
        b_cnt = bullish_count.astype(np.float64)


    if bearish_count is None:
        s_cnt = c_lt0.fillna(0.0).rolling(n, min_periods=n).sum()
        s_cnt = s_cnt.where(r_mean.notna())
    else:
        s_cnt = bearish_count.astype(np.float64)


    if total_count is None:
        t_cnt = r_valid.astype(np.float64).rolling(n, min_periods=n).sum()
        t_cnt = t_cnt.where(r_mean.notna())
    else:
        t_cnt = total_count.astype(np.float64)


    denom_bayes = t_cnt + float(alpha) + float(beta) + EPS
    sp11 = (b_cnt + float(alpha)) / denom_bayes
    sp12 = (s_cnt + float(alpha)) / denom_bayes


    # 5. Tail Risk & Probability
    q05 = r.rolling(n, min_periods=n).quantile(0.05)
    q95 = r.rolling(n, min_periods=n).quantile(0.95)
    tail_valid = r_valid & q05.notna()
    c_lt_q05 = _causal_bool_series(r < q05, tail_valid)


    sp13 = q05
    sp14 = q95
    sp15 = c_lt_q05.rolling(n, min_periods=n).mean()


    data = {f"sp{i:02d}": locals()[f"sp{i:02d}"] for i in range(1, 16)}
    out = pd.DataFrame(data, index=r.index)
    return sanitize_output(out, idx)


2. tests/test_cat_sp_15.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_sp_15 import build_cat_sp_15  # noqa: E402




def _make_returns_and_vol(n: int = 350, seed: int = 42) -> tuple[pd.Series, pd.Series]:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    ret = pd.Series(close, name="close").pct_change(1)
    vol = pd.Series(rng.integers(500, 5000, size=n).astype(float), name="volume")
    return ret, vol