from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vr_45(
    p: pd.Series,
    h: pd.Series | None = None,
    l: pd.Series | None = None,
    r: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volatility & Regime (45 equations: vr01 .. vr45).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    s = p.astype(np.float64)
    hi = s.astype(np.float64) if h is None else h.astype(np.float64)
    lo = s.astype(np.float64) if l is None else l.astype(np.float64)
    ret = s.pct_change(1) if r is None else r.astype(np.float64)
    idx = index if index is not None else s.index


    # 1-10: Historical Volatility
    ret_std = ret.rolling(n, min_periods=n).std()
    ret_var = ret.rolling(n, min_periods=n).var()
    ret_abs_mean = ret.abs().rolling(n, min_periods=n).mean()
    ret_std_2n = ret.rolling(2 * n, min_periods=2 * n).std()
    ret_mean_abs = ret.rolling(n, min_periods=n).mean().abs()


    dp = s.diff(1)
    dp_std = dp.rolling(n, min_periods=n).std()
    dp_abs_mean = dp.abs().rolling(n, min_periods=n).mean()


    vr01 = ret_std
    vr02 = ret_var
    vr03 = ret_abs_mean
    vr04 = ret_std * np.sqrt(float(n))
    vr05 = ret_std / (ret_std_2n + EPS)
    vr06 = ret_std / (ret_mean_abs + EPS)
    vr07 = dp_std
    vr08 = dp_abs_mean
    vr09 = ret.rolling(n, min_periods=n).apply(_rolling_l2_norm, raw=True)
    vr10 = ret.rolling(n, min_periods=n).apply(_rolling_rms, raw=True)


    # 11-20: High-Low Volatility Estimators
    log_hl = np.log(np.maximum(hi / (lo + EPS), EPS))
    log_hl_sq = log_hl * log_hl
    ln2_4 = 4.0 * np.log(2.0)


    log_hl_mean = log_hl.rolling(n, min_periods=n).mean()
    log_hl_std = log_hl.rolling(n, min_periods=n).std()
    hl_diff = (hi - lo).abs()
    p_mean = s.rolling(n, min_periods=n).mean()


    vr11 = log_hl_mean
    vr12 = np.sqrt(np.maximum(log_hl_sq / ln2_4, 0.0)).rolling(n, min_periods=n).mean()
    vr13 = np.sqrt(np.maximum(log_hl_sq.rolling(n, min_periods=n).mean() / ln2_4, 0.0))
    vr14 = np.maximum(log_hl_mean, 0.0) ** 0.5
    vr15 = log_hl_sq.rolling(n, min_periods=n).sum()
    vr16 = np.sqrt(np.maximum(log_hl_sq.rolling(n, min_periods=n).mean(), 0.0))
    vr17 = log_hl_std
    vr18 = log_hl_mean / (log_hl_std + EPS)
    vr19 = hl_diff.rolling(n, min_periods=n).mean() / (p_mean.abs() + EPS)
    vr20 = hl_diff.rolling(n, min_periods=n).std()


    # 21-30: Volatility Clustering & Persistence
    ret_sq = ret * ret
    ret_abs = ret.abs()


    vr21 = ret_sq.rolling(n, min_periods=n).apply(
        lambda x: np.nan if np.isnan(x).any() else float(pd.Series(x).autocorr(lag=1)),
        raw=False,
    )
    vr22 = ret_abs.rolling(n, min_periods=n).apply(
        lambda x: np.nan if np.isnan(x).any() else float(pd.Series(x).autocorr(lag=1)),
        raw=False,
    )
    vr23 = ret_sq.rolling(n, min_periods=n).mean()
    vr24 = ret_abs.ewm(span=n, adjust=False).mean()
    vr25 = ret_sq.ewm(span=n, adjust=False).mean()
    vr26 = ret_abs.rolling(n, min_periods=n).std()
    vr27 = ret_sq.rolling(n, min_periods=n).std()
    vr28 = ret_abs.rolling(n, min_periods=n).corr(ret_abs.shift(1))
    vr29 = ret_sq.rolling(n, min_periods=n).corr(ret_sq.shift(1))
    vr30 = ret_abs_mean / (ret_std + EPS)


    # 31-40: Volatility Regime Detection
    ret_std_3n = ret.rolling(3 * n, min_periods=3 * n).std()
    ret_std_5n = ret.rolling(5 * n, min_periods=5 * n).std()
    ret_abs_mean_3n = ret_abs.rolling(3 * n, min_periods=3 * n).mean()


    vr31 = ret_std / (ret_std_3n + EPS)
    vr32 = ret_std / (ret_std_5n + EPS)
    vr33 = ret_abs_mean / (ret_abs_mean_3n + EPS)
    vr34 = ret_std.rolling(n, min_periods=n).rank(pct=True)
    vr35 = ret_std.rolling(3 * n, min_periods=3 * n).quantile(0.90)
    vr36 = ret_std.rolling(3 * n, min_periods=3 * n).quantile(0.10)
    vr37 = ret_std.diff(1)
    vr38 = ret_std.pct_change(1)
    vr39 = ret_abs_mean.diff(1)
    vr40 = np.log(np.maximum(ret_std, 0.0) + EPS)


    # 41-45: Downside & Asymmetric Volatility
    ret_down_sq = ret.clip(upper=0.0) ** 2
    ret_up_sq = ret.clip(lower=0.0) ** 2
    ret_down_abs = ret.clip(upper=0.0).abs()
    ret_up_abs = ret.clip(lower=0.0).abs()


    vr41 = ret_down_sq.rolling(n, min_periods=n).mean()
    vr42 = ret_up_sq.rolling(n, min_periods=n).mean()
    vr43 = np.sqrt(np.maximum(vr41, 0.0)) / (np.sqrt(np.maximum(vr42, 0.0)) + EPS)
    vr44 = ret_down_abs.rolling(n, min_periods=n).std()
    vr45 = ret_up_abs.rolling(n, min_periods=n).std()


    data = {f"vr{i:02d}": locals()[f"vr{i:02d}"] for i in range(1, 46)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)


2. tests/test_cat_vr_45.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_vr_45 import build_cat_vr_45  # noqa: E402




def _make_ohlcv(n: int = 350, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n)
    return pd.DataFrame({"open": open_, "high": high, "low": low, "close": close})