from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_pd_40(
    p: pd.Series,
    h: pd.Series | None = None,
    l: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Price Distribution (40 equations: pd01 .. pd40).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    s = p.astype(np.float64)
    hi = s.astype(np.float64) if h is None else h.astype(np.float64)
    lo = s.astype(np.float64) if l is None else l.astype(np.float64)
    idx = index if index is not None else s.index


    # 1-10: Price Distribution Statistics
    p_mean = s.rolling(n, min_periods=n).mean()
    p_med = s.rolling(n, min_periods=n).median()
    p_std = s.rolling(n, min_periods=n).std()
    p_q10 = s.rolling(n, min_periods=n).quantile(0.10)
    p_q25 = s.rolling(n, min_periods=n).quantile(0.25)
    p_q75 = s.rolling(n, min_periods=n).quantile(0.75)
    p_q90 = s.rolling(n, min_periods=n).quantile(0.90)


    pd01 = p_mean
    pd02 = p_med
    pd03 = p_std
    pd04 = s.rolling(n, min_periods=n).skew()
    pd05 = s.rolling(n, min_periods=n).kurt()
    pd06 = p_q10
    pd07 = p_q25
    pd08 = p_q75
    pd09 = p_q90
    pd10 = (s - p_mean) / (p_std + EPS)


    # 11-20: Price Position & Distribution
    p_min = s.rolling(n, min_periods=n).min()
    p_max = s.rolling(n, min_periods=n).max()
    p_q50 = s.rolling(n, min_periods=n).quantile(0.50)
    p_q05 = s.rolling(n, min_periods=n).quantile(0.05)
    p_q95 = s.rolling(n, min_periods=n).quantile(0.95)


    rng_mm = (p_max - p_min).abs() + EPS
    iqr_75_25 = (p_q75 - p_q25).abs() + EPS
    rng_95_05 = (p_q95 - p_q05).abs() + EPS


    pd11 = (s - p_min) / rng_mm
    pd12 = s.rolling(n, min_periods=n).apply(_rolling_le_last, raw=True)
    pd13 = s.rolling(n, min_periods=n).apply(_rolling_ge_last, raw=True)
    pd14 = (s - p_med) / iqr_75_25
    pd15 = (s - p_q50) / rng_95_05
    pd16 = s - p_q10
    pd17 = s - p_q90
    pd18 = p_q90 - p_q10
    pd19 = p_q75 - p_q25
    pd20 = (s - p_min) / (p_max.abs() + EPS)


    # 21-30: Distribution Density & Concentration
    pd21 = p_std / (p_mean.abs() + EPS)
    pd22 = s.rolling(n, min_periods=n).apply(_rolling_abs_mean_dev, raw=True)
    pd23 = s.rolling(n, min_periods=n).apply(_rolling_cen_m2, raw=True)
    pd24 = s.rolling(n, min_periods=n).apply(_rolling_cen_m3, raw=True)
    pd25 = s.rolling(n, min_periods=n).apply(_rolling_cen_m4, raw=True)
    pd26 = s.rolling(n, min_periods=n).apply(_rolling_cen_sse, raw=True)
    pd27 = s.rolling(n, min_periods=n).apply(_rolling_abs_med_dev, raw=True)
    pd28 = s.rolling(n, min_periods=n).apply(_rolling_abs_mean_dev_p3, raw=True)
    pd29 = s.rolling(n, min_periods=n).apply(_rolling_abs_mean_dev_p4, raw=True)
    pd30 = s.rolling(n, min_periods=n).apply(_rolling_diff_mse, raw=True)


    # 31-40: High-Low Price Structure
    bar_rng = hi - lo
    bar_rng_safe = bar_rng.abs() + EPS
    hh_n = hi.rolling(n, min_periods=n).max()
    ll_n = lo.rolling(n, min_periods=n).min()
    mid_hl_n = 0.5 * (hh_n + ll_n)
    span_hl_n = (hh_n - ll_n).abs() + EPS


    pd31 = bar_rng.rolling(n, min_periods=n).mean()
    pd32 = bar_rng.rolling(n, min_periods=n).std()
    pd33 = hh_n - ll_n
    pd34 = hh_n - hi
    pd35 = lo - ll_n
    pd36 = (s - lo) / bar_rng_safe
    pd37 = (hi - s) / bar_rng_safe
    pd38 = s - mid_hl_n
    pd39 = (s - mid_hl_n) / span_hl_n
    pd40 = (hh_n - s) / span_hl_n


    data = {f"pd{i:02d}": locals()[f"pd{i:02d}"] for i in range(1, 41)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)


2. tests/test_cat_pd_40.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_pd_40 import build_cat_pd_40  # noqa: E402




def _make_ohlcv(n: int = 350, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n)
    return pd.DataFrame({"open": open_, "high": high, "low": low, "close": close})