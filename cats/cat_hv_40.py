from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_hv_40(
    close: pd.Series,
    returns: pd.Series | None = None,
    session_id: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Historical Volatility & Return Dispersion (40 equations: hv01 .. hv40).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    idx = index if index is not None else c.index


    if returns is None:
        c_safe = np.maximum(c, EPS)
        r = np.log(c_safe / np.maximum(c_safe.shift(1), EPS))
        if session_id is not None:
            same_sess = session_id.astype(str) == session_id.shift(1).astype(str)
            r = r.where(same_sess, np.nan)
    else:
        r = returns.astype(np.float64)


    r_abs = r.abs()
    r_sq = r.pow(2)
    r_std = r.rolling(n, min_periods=n).std()


    # 1. Basic Historical Volatility
    hv01 = r_std
    hv02 = r.rolling(n, min_periods=n).var()
    hv03 = np.sqrt(r_sq.rolling(n, min_periods=n).mean().clip(lower=0.0))
    hv04 = r_abs.rolling(n, min_periods=n).mean()
    hv05 = r_sq.rolling(n, min_periods=n).sum()


    # 2. Normalized Volatility
    hv06 = r_std / (r_abs.rolling(n, min_periods=n).mean() + EPS)
    hv07 = r_std / (c.rolling(n, min_periods=n).mean().abs() + EPS)
    hv08 = r_std / (c.pct_change(1).abs().rolling(n, min_periods=n).mean() + EPS)
    hv09 = r_std / (r.rolling(n, min_periods=n).mean().abs() + EPS)
    hv10 = r_std * np.sqrt(float(n))


    # 3. Return Dispersion
    hv11 = r.rolling(n, min_periods=n).max() - r.rolling(n, min_periods=n).min()
    hv12 = r.rolling(n, min_periods=n).quantile(0.75) - r.rolling(n, min_periods=n).quantile(0.25)
    hv13 = r.rolling(n, min_periods=n).quantile(0.90) - r.rolling(n, min_periods=n).quantile(0.10)
    hv14 = r.rolling(n, min_periods=n).apply(_rolling_mad, raw=True)
    hv15 = r.rolling(n, min_periods=n).apply(_rolling_median_abs_dev, raw=True)


    # 4. Higher Moments
    hv16 = r.rolling(n, min_periods=n).skew()
    hv17 = r.rolling(n, min_periods=n).kurt()
    hv18 = r.pow(3).rolling(n, min_periods=n).mean()
    hv19 = r.pow(4).rolling(n, min_periods=n).mean()
    hv20 = r_abs.rolling(n, min_periods=n).std()


    # 5. Downside Dispersion
    down_sq_mean = r.clip(upper=0.0).pow(2).rolling(n, min_periods=n).mean()
    up_sq_mean = r.clip(lower=0.0).pow(2).rolling(n, min_periods=n).mean()
    down_rms = np.sqrt(down_sq_mean.clip(lower=0.0))


    hv21 = down_sq_mean
    hv22 = down_rms
    hv23 = up_sq_mean
    hv24 = hv22 / (hv01 + EPS)
    hv25 = hv21 / (r_sq.rolling(n, min_periods=n).mean() + EPS)


    # 6. Volatility Distribution
    hv26 = r_abs.rolling(n, min_periods=n).quantile(0.50)
    hv27 = r_abs.rolling(n, min_periods=n).quantile(0.75)
    hv28 = r_abs.rolling(n, min_periods=n).quantile(0.90)
    hv29 = r_abs.rolling(n, min_periods=n).quantile(0.95)
    hv30 = r_abs.rolling(n, min_periods=n).quantile(0.99)


    # 7. Volatility Relative Position
    hv01_min = hv01.rolling(n, min_periods=n).min()
    hv01_max = hv01.rolling(n, min_periods=n).max()
    hv01_mean = hv01.rolling(n, min_periods=n).mean()
    hv01_std = hv01.rolling(n, min_periods=n).std()
    hv01_med = hv01.rolling(n, min_periods=n).median()


    hv31 = (hv01 - hv01_min) / ((hv01_max - hv01_min).abs() + EPS)
    hv32 = hv01 / (hv01_mean + EPS)
    hv33 = (hv01 - hv01_mean) / (hv01_std + EPS)
    hv34 = hv01.rolling(n, min_periods=n).rank(pct=True)
    hv35 = hv01 - hv01_med


    # 8. Absolute Return Dynamics
    r_abs_diff = r_abs.diff(1)
    hv36 = r_abs_diff
    hv37 = r_abs_diff.rolling(n, min_periods=n).mean()
    hv38 = r_abs_diff.rolling(n, min_periods=n).std()
    hv39 = r_abs.ewm(span=n, adjust=False).mean()
    hv40 = r_abs.ewm(span=n, adjust=False).std()


    data = {f"hv{i:02d}": locals()[f"hv{i:02d}"] for i in range(1, 41)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


2. cats/cat_rv_25.py
Python

from __future__ import annotations


import numpy as np
import pandas as pd


from helpers import EPS, sanitize_output