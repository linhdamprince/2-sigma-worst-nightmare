from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_av_50(
    returns: pd.Series,
    open_: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Asymmetric Volatility & Leverage Effects (50 equations: av01 .. av50).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    r = returns.astype(np.float64)
    idx = index if index is not None else r.index


    if open_ is None:
        o = (100.0 * (1.0 + r.fillna(0.0)).cumprod()).where(r.notna(), np.nan)
    else:
        o = np.maximum(open_.astype(np.float64), EPS)


    if high is None:
        h = np.maximum(o, np.maximum(o * (1.0 + r.clip(lower=0.0)), EPS))
    else:
        h = np.maximum(high.astype(np.float64), EPS)


    if low is None:
        l = np.maximum(np.minimum(o, o * (1.0 + r.clip(upper=0.0))), EPS)
    else:
        l = np.maximum(low.astype(np.float64), EPS)


    r_pos = r.clip(lower=0.0)
    r_neg = r.clip(upper=0.0)
    r_abs = r.abs()
    r_sq = r.pow(2)


    # 1. Upside and Downside Variance
    av01 = r_pos.pow(2).rolling(n, min_periods=n).mean()
    av02 = r_neg.pow(2).rolling(n, min_periods=n).mean()
    av03 = av01 / (av02 + EPS)
    av04 = av01 - av02
    av05 = av02 / (av01 + av02 + EPS)


    # 2. Semivolatility
    av06 = np.sqrt(av01.clip(lower=0.0))
    av07 = np.sqrt(av02.clip(lower=0.0))
    av08 = av06 - av07
    av09 = av07 / (av06 + EPS)
    av10 = av07 / (r_sq.rolling(n, min_periods=n).mean().clip(lower=0.0).pow(0.5) + EPS)


    # 3. Leverage Effect (nhân quả, không dùng shift(-1) nhìn tương lai)
    r_lag1 = r.shift(1)
    r_lag2 = r.shift(2)
    r_lag1_sq = r_lag1.pow(2)


    av11 = r.rolling(n, min_periods=n).corr(r_lag1_sq)
    av12 = r_lag1.rolling(n, min_periods=n).corr(r_sq)
    av13 = r_lag1.rolling(n, min_periods=n).corr(r_abs)
    av14 = r_lag2.rolling(n, min_periods=n).corr(r_lag1_sq)
    av15 = r_lag1.rolling(n, min_periods=n).corr(r_lag1_sq)


    # 4. Conditional Downside Volatility
    neg_abs = r_neg.abs()
    av16 = neg_abs.rolling(n, min_periods=n).mean()
    av17 = neg_abs.rolling(n, min_periods=n).std()
    av18 = r_neg.pow(2).rolling(n, min_periods=n).sum()
    av19 = r_neg.rolling(n, min_periods=n).quantile(0.05)
    av20 = r_neg.rolling(n, min_periods=n).quantile(0.01)


    # 5. Conditional Upside Volatility
    av21 = r_pos.rolling(n, min_periods=n).mean()
    av22 = r_pos.rolling(n, min_periods=n).std()
    av23 = r_pos.pow(2).rolling(n, min_periods=n).sum()
    av24 = r_pos.rolling(n, min_periods=n).quantile(0.95)
    av25 = r_pos.rolling(n, min_periods=n).quantile(0.99)


    # 6. Negative Shock Sensitivity
    r_sq_mean_n = r_sq.rolling(n, min_periods=n).mean()
    neg_lag1_valid = r_lag1.notna()
    lt0_lag1 = pd.Series(np.nan, index=r.index, dtype=np.float64)
    lt0_lag1.loc[neg_lag1_valid] = (r_lag1.loc[neg_lag1_valid] < 0.0).astype(np.float64)


    av26 = r_lag1.clip(upper=0.0).pow(2)
    av27 = av26.ewm(span=n, adjust=False).mean()
    av28 = av26.rolling(n, min_periods=n).sum()
    av29 = av26.rolling(n, min_periods=n).mean() / (r_sq_mean_n + EPS)
    av30 = lt0_lag1.rolling(n, min_periods=n).mean()


    # 7. Positive Shock Sensitivity
    gt0_lag1 = pd.Series(np.nan, index=r.index, dtype=np.float64)
    gt0_lag1.loc[neg_lag1_valid] = (r_lag1.loc[neg_lag1_valid] > 0.0).astype(np.float64)


    av31 = r_lag1.clip(lower=0.0).pow(2)
    av32 = av31.ewm(span=n, adjust=False).mean()
    av33 = av31.rolling(n, min_periods=n).sum()
    av34 = av31.rolling(n, min_periods=n).mean() / (r_sq_mean_n + EPS)
    av35 = gt0_lag1.rolling(n, min_periods=n).mean()


    # 8. Downside Tail Asymmetry
    q50 = r.rolling(n, min_periods=n).quantile(0.50)
    q05 = r.rolling(n, min_periods=n).quantile(0.05)
    q95 = r.rolling(n, min_periods=n).quantile(0.95)


    av36 = r.rolling(n, min_periods=n).skew()
    av37 = q50 - q05
    av38 = q95 - q50
    av39 = av37 / (av38.abs() + EPS)
    av40 = neg_abs.rolling(n, min_periods=n).quantile(0.95)


    # 9. Asymmetric Range Behavior
    av41 = np.log(np.maximum(o / np.maximum(l, EPS), EPS))
    av42 = np.log(np.maximum(h / np.maximum(o, EPS), EPS))
    av43 = av41.rolling(n, min_periods=n).mean() / (av42.rolling(n, min_periods=n).mean().abs() + EPS)
    av44 = av41.pow(2).rolling(n, min_periods=n).mean()
    av45 = av42.pow(2).rolling(n, min_periods=n).mean()


    # 10. Asymmetric Volatility Dynamics
    av46 = av02.diff(1)
    av47 = av01.diff(1)
    av48 = av46 - av47
    av49 = av02.ewm(span=n, adjust=False).mean() / (av01.ewm(span=n, adjust=False).mean() + EPS)
    av50 = av49.diff(1)


    data = {f"av{i:02d}": locals()[f"av{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=r.index)
    return sanitize_output(out, idx)


3. cats/cat_vf_50.py
Python

from __future__ import annotations


import numpy as np
import pandas as pd


from helpers import EPS, sanitize_output




def _rolling_autocorr_lag1(x: np.ndarray) -> float:
    if np.isnan(x).any() or len(x) < 2:
        return np.nan
    a = x[:-1]
    b = x[1:]
    ca = a - np.mean(a)
    cb = b - np.mean(b)
    denom = float(np.sqrt(np.sum(ca * ca) * np.sum(cb * cb)))
    if denom <= EPS:
        return 0.0
    return float(np.sum(ca * cb) / denom)