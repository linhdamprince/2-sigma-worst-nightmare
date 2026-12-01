from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vv_50(
    returns: pd.Series,
    hv: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volatility-of-Volatility & Volatility Dynamics (50 equations: vv01 .. vv50).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 4:
        raise ValueError("n phải >= 4 để tính lag tối đa k=3")


    r = returns.astype(np.float64)
    idx = index if index is not None else r.index


    hv_s = r.rolling(n, min_periods=n).std() if hv is None else hv.astype(np.float64)
    r_abs = r.abs()
    r_sq = r.pow(2)


    hv_mean_n = hv_s.rolling(n, min_periods=n).mean()
    hv_std_n = hv_s.rolling(n, min_periods=n).std()
    hv_med_n = hv_s.rolling(n, min_periods=n).median()
    hv_diff1 = hv_s.diff(1)
    hv_lag1 = hv_s.shift(1)
    hv_lag_n = hv_s.shift(n)


    # 1. Volatility-of-Volatility
    vv01 = hv_std_n
    vv02 = hv_s.rolling(n, min_periods=n).var()
    vv03 = hv_diff1.rolling(n, min_periods=n).std()
    vv04 = hv_diff1.rolling(n, min_periods=n).var()
    vv05 = hv_std_n / (hv_mean_n + EPS)


    # 2. Volatility Acceleration
    hv_pct1 = (hv_s - hv_lag1) / (hv_lag1.abs() + EPS)
    hv_diff_abs_mean = hv_diff1.abs().rolling(n, min_periods=n).mean()


    vv06 = hv_diff1.diff(1)
    vv07 = hv_pct1.diff(1)
    vv08 = hv_diff1.rolling(n, min_periods=n).mean()
    vv09 = hv_diff1.rolling(n, min_periods=n).std() / (hv_mean_n + EPS)
    vv10 = hv_diff1 / (hv_diff_abs_mean + EPS)


    # 3. Volatility Shock Dynamics
    vv11 = hv_diff1 / (hv_lag1.abs() + EPS)
    vv12 = hv_s.pow(2).diff(1)
    vv13 = (hv_s - hv_med_n).abs()
    vv14 = vv13 / (hv_med_n.abs() + EPS)
    vv15 = (vv14 - vv14.rolling(n, min_periods=n).mean()) / (
        vv14.rolling(n, min_periods=n).std() + EPS
    )


    # 4. Volatility Distribution Dynamics
    vv16 = hv_s.rolling(n, min_periods=n).skew()
    vv17 = hv_s.rolling(n, min_periods=n).kurt()
    vv18 = hv_diff1.rolling(n, min_periods=n).skew()
    vv19 = hv_diff1.rolling(n, min_periods=n).kurt()
    vv20 = hv_s.rolling(n, min_periods=n).quantile(0.90) - hv_s.rolling(n, min_periods=n).quantile(0.10)


    # 5. Volatility Instability
    hv_max_n = hv_s.rolling(n, min_periods=n).max()
    hv_min_n = hv_s.rolling(n, min_periods=n).min()


    vv21 = hv_max_n / (hv_min_n + EPS)
    vv22 = hv_max_n - hv_min_n
    vv23 = hv_std_n / (hv_med_n.abs() + EPS)
    vv24 = hv_diff_abs_mean
    vv25 = hv_diff1.abs().rolling(n, min_periods=n).sum()


    # 6. Volatility Momentum
    hv_diff_n = hv_s.diff(n)
    vv26 = hv_s / (hv_lag_n.abs() + EPS)
    vv27 = hv_diff_n
    vv28 = hv_diff_n / (hv_lag_n.abs() + EPS)
    vv29 = hv_s.ewm(span=n, adjust=False).mean() - hv_s.ewm(span=2 * n, adjust=False).mean()
    vv30 = hv_s.ewm(span=n, adjust=False).std()


    # 7. Volatility Autocorrelation Structure
    vv31 = hv_s.rolling(n, min_periods=n).apply(lambda x: _rolling_autocorr_lag(x, 1), raw=True)
    vv32 = hv_s.rolling(n, min_periods=n).apply(lambda x: _rolling_autocorr_lag(x, 2), raw=True)
    vv33 = hv_s.rolling(n, min_periods=n).apply(lambda x: _rolling_autocorr_lag(x, 3), raw=True)
    vv34 = hv_diff1.rolling(n, min_periods=n).apply(lambda x: _rolling_autocorr_lag(x, 1), raw=True)
    vv35 = hv_diff1.rolling(n, min_periods=n).apply(lambda x: _rolling_autocorr_lag(x, 2), raw=True)


    # 8. Volatility Shock Frequency
    hvd_q90 = hv_diff1.rolling(n, min_periods=n).quantile(0.90)
    hvd_q10 = hv_diff1.rolling(n, min_periods=n).quantile(0.10)
    hv_q95 = hv_s.rolling(n, min_periods=n).quantile(0.95)
    hv_q05 = hv_s.rolling(n, min_periods=n).quantile(0.05)
    hvda_q90 = hv_diff1.abs().rolling(n, min_periods=n).quantile(0.90)


    vv36 = _causal_bool_float(hv_diff1 > hvd_q90, hv_diff1.notna() & hvd_q90.notna()).rolling(
        n, min_periods=n
    ).mean()
    vv37 = _causal_bool_float(hv_diff1 < hvd_q10, hv_diff1.notna() & hvd_q10.notna()).rolling(
        n, min_periods=n
    ).mean()
    vv38 = _causal_bool_float(hv_s > hv_q95, hv_s.notna() & hv_q95.notna()).rolling(
        n, min_periods=n
    ).mean()
    vv39 = _causal_bool_float(hv_s < hv_q05, hv_s.notna() & hv_q05.notna()).rolling(
        n, min_periods=n
    ).mean()
    vv40 = _causal_bool_float(
        hv_diff1.abs() > hvda_q90, hv_diff1.notna() & hvda_q90.notna()
    ).rolling(n, min_periods=n).mean()


    # 9. Multi-Scale Volatility Dynamics
    std_6 = hv_s.rolling(6, min_periods=6).std()
    std_12 = hv_s.rolling(12, min_periods=12).std()
    std_24 = hv_s.rolling(24, min_periods=24).std()
    std_48 = hv_s.rolling(48, min_periods=48).std()
    mean_6 = hv_s.rolling(6, min_periods=6).mean()
    mean_12 = hv_s.rolling(12, min_periods=12).mean()
    mean_24 = hv_s.rolling(24, min_periods=24).mean()
    mean_48 = hv_s.rolling(48, min_periods=48).mean()


    vv41 = std_6 / (std_24 + EPS)
    vv42 = std_12 / (std_48 + EPS)
    vv43 = mean_6 - mean_24
    vv44 = mean_12 - mean_48
    vv45 = std_6 - std_24


    # 10. Volatility Dynamics Interaction
    vv46 = hv_diff1 * hv_diff1.shift(1)
    vv47 = hv_diff1.abs() * r_abs
    vv48 = hv_diff1.rolling(n, min_periods=n).corr(r_abs)
    vv49 = hv_diff1.rolling(n, min_periods=n).corr(r_sq)
    vv50 = hv_diff1.rolling(n, min_periods=n).mean() / (hv_diff1.rolling(n, min_periods=n).std() + EPS)


    data = {f"vv{i:02d}": locals()[f"vv{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=r.index)
    return sanitize_output(out, idx)


2. cats/cat_av_50.py
Python

from __future__ import annotations


import numpy as np
import pandas as pd


from helpers import EPS, sanitize_output