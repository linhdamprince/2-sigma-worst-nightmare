from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vf_50(
    returns: pd.Series,
    hv: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volatility Forecasting & Conditional Variance (50 equations: vf01 .. vf50).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    r = returns.astype(np.float64)
    idx = index if index is not None else r.index


    r_sq = r.pow(2)
    r_sq_lag1 = r_sq.shift(1)
    hv_s = r.rolling(n, min_periods=n).std() if hv is None else hv.astype(np.float64)
    hv_lag1_sq = hv_s.shift(1).pow(2)


    # 1. EWMA Volatility Forecasting
    vf01 = r_sq_lag1.ewm(span=n, adjust=False).mean()
    vf02 = r_sq_lag1.ewm(alpha=0.06, adjust=False).mean()
    vf03 = r_sq_lag1.ewm(alpha=0.10, adjust=False).mean()
    vf04 = r_sq_lag1.ewm(alpha=0.20, adjust=False).mean()
    vf05 = np.sqrt(vf01.clip(lower=0.0))


    # 2. ARCH Conditional Variance
    vf06 = r_sq_lag1.rolling(n, min_periods=n).mean()
    vf07 = r_sq_lag1.ewm(span=n, adjust=False).mean()
    vf08 = r_sq_lag1.rolling(n, min_periods=n).sum() / float(n)
    vf09 = r_sq_lag1.rolling(n, min_periods=n).quantile(0.90)
    vf10 = r_sq_lag1.rolling(n, min_periods=n).max()


    # 3. GARCH-Inspired Variance Proxies
    vf11 = 0.10 * r_sq_lag1 + 0.85 * hv_lag1_sq
    vf12 = 0.05 * r_sq_lag1 + 0.90 * hv_lag1_sq
    vf13 = 0.10 * r_sq_lag1 + 0.80 * hv_lag1_sq
    vf14 = 0.05 * r_sq_lag1 + 0.94 * hv_lag1_sq
    vf15 = np.sqrt(vf11.clip(lower=0.0))


    # 4. Multi-Scale Variance Forecasts
    vf16 = r_sq_lag1.rolling(6, min_periods=6).mean()
    vf17 = r_sq_lag1.rolling(12, min_periods=12).mean()
    vf18 = r_sq_lag1.rolling(24, min_periods=24).mean()
    vf19 = r_sq_lag1.rolling(48, min_periods=48).mean()
    vf20 = vf16 / (vf19 + EPS)


    # 5. HAR-Style Volatility Forecast Features
    vf21 = np.sqrt(vf16.clip(lower=0.0))
    vf22 = np.sqrt(vf18.clip(lower=0.0))
    vf23 = np.sqrt(vf19.clip(lower=0.0))
    vf24 = (vf21 + vf22 + vf23) / 3.0
    vf25 = 0.50 * vf21 + 0.30 * vf22 + 0.20 * vf23


    # 6. Forecast Dispersion
    vf26 = vf16 - vf17
    vf27 = vf17 - vf18
    vf28 = vf18 - vf19
    vf29 = vf16 / (vf18 + EPS)
    vf30 = vf17 / (vf19 + EPS)


    # 7. Conditional Volatility Momentum
    vf01_lag_n = vf01.shift(n)
    vf31 = vf01.diff(1)
    vf32 = (vf01 - vf01.shift(1)) / (vf01.shift(1).abs() + EPS)
    vf33 = vf01.diff(1).ewm(span=n, adjust=False).mean()
    vf34 = vf01.diff(1).rolling(n, min_periods=n).std()
    vf35 = vf01 / (vf01_lag_n.abs() + EPS)


    # 8. Forecast Uncertainty
    vf01_mean_n = vf01.rolling(n, min_periods=n).mean()
    vf01_std_n = vf01.rolling(n, min_periods=n).std()


    vf36 = vf01_std_n
    vf37 = vf01.rolling(n, min_periods=n).var()
    vf38 = vf36 / (vf01_mean_n + EPS)
    vf39 = vf01.rolling(n, min_periods=n).quantile(0.90)
    vf40 = vf01.rolling(n, min_periods=n).quantile(0.10)


    # 9. Forecast Error & Model Diagnostics
    vf41 = r_sq - vf01
    vf41_lag1 = vf41.shift(1)


    vf42 = vf41_lag1.rolling(n, min_periods=n).mean()
    vf43 = vf41_lag1.rolling(n, min_periods=n).std()
    vf44 = vf41_lag1.rolling(n, min_periods=n).apply(_rolling_autocorr_lag1, raw=True)
    vf45 = vf41_lag1.pow(2).rolling(n, min_periods=n).mean()


    # 10. Forecast Regime Features
    hv_lag1 = hv_s.shift(1)
    vf46 = vf05 / (hv_lag1.abs() + EPS)
    vf47 = (vf01 - vf01_mean_n) / (vf01_std_n + EPS)
    vf48 = vf01.rolling(n, min_periods=n).rank(pct=True)
    vf49 = vf01.diff(1) / (vf01.shift(1).abs() + EPS)
    vf50 = vf24 / (hv_lag1.abs() + EPS)


    data = {f"vf{i:02d}": locals()[f"vf{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=r.index)
    return sanitize_output(out, idx)


4. cats/cat_vt_50.py
Python

from __future__ import annotations


import numpy as np
import pandas as pd


from helpers import EPS, sanitize_output




def _causal_bool_float(cond: pd.Series, valid: pd.Series) -> pd.Series:
    """Trả về 1.0/0.0 khi valid=True, giữ NaN khi thiếu dữ liệu warmup."""
    out = pd.Series(np.nan, index=cond.index, dtype=np.float64)
    out.loc[valid] = cond.loc[valid].astype(np.float64)
    return out




def _rolling_es_lower(x: np.ndarray, q_level: float) -> float:
    if np.isnan(x).any() or len(x) == 0:
        return np.nan
    thr = float(np.quantile(x, q_level))
    tail = x[x <= thr]
    if tail.size == 0:
        return 0.0
    return float(-np.mean(tail))