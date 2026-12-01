from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_mr_80(p: pd.Series, n: int = 20, index: pd.Index | None = None) -> pd.DataFrame:
    """
    Triển khai rút gọn 80 công thức Mean Reversion (mr01 .. mr80) cho series giá p và cửa sổ n.
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    s = p.astype(np.float64)
    idx = index if index is not None else s.index


    r_mean = s.rolling(n, min_periods=n).mean()
    r_std = s.rolling(n, min_periods=n).std()
    r_std0 = s.rolling(n, min_periods=n).std(ddof=0)
    r_med = s.rolling(n, min_periods=n).median()
    r_min = s.rolling(n, min_periods=n).min()
    r_max = s.rolling(n, min_periods=n).max()


    q05 = s.rolling(n, min_periods=n).quantile(0.05)
    q10 = s.rolling(n, min_periods=n).quantile(0.10)
    q25 = s.rolling(n, min_periods=n).quantile(0.25)
    q50 = s.rolling(n, min_periods=n).quantile(0.50)
    q75 = s.rolling(n, min_periods=n).quantile(0.75)
    q90 = s.rolling(n, min_periods=n).quantile(0.90)
    q95 = s.rolling(n, min_periods=n).quantile(0.95)


    ewm_s = s.ewm(span=n, adjust=False).mean()
    ewm_std = s.ewm(span=n, adjust=False).std()
    half_n = max(1, n // 2)
    ewm_half = s.ewm(span=half_n, adjust=False).mean()


    s_lag_n = s.shift(n)
    s_lag_1 = s.shift(1)
    r_mean_lag1 = r_mean.shift(1)
    s_lag_n_mean = s_lag_n.rolling(n, min_periods=n).mean()


    pct1 = s.pct_change(1)
    pct_std = pct1.rolling(n, min_periods=n).std()
    pct_mean = pct1.rolling(n, min_periods=n).mean()


    dp = s.diff(1)
    dp_mean = dp.rolling(n, min_periods=n).mean()
    dp_std = dp.rolling(n, min_periods=n).std()
    dp_abs_mean = dp.abs().rolling(n, min_periods=n).mean()
    dp_abs_med = dp.abs().rolling(n, min_periods=n).median()
    dp_abs_ewm = dp.abs().ewm(span=n, adjust=False).mean()
    dp_std_2n = dp.rolling(2 * n, min_periods=2 * n).std()


    mad_med = (s - r_med).abs().rolling(n, min_periods=n).median()


    # 1-10: Basic Mean Deviation
    mr01 = s - r_mean
    mr02 = (s - r_mean) / (r_std + EPS)
    mr03 = s / (r_mean + EPS) - 1.0
    mr04 = s - ewm_s
    mr05 = s - r_med
    mr06 = (s - r_med) / (r_std + EPS)
    mr07 = r_mean - s
    mr08 = (s - s_lag_n) / (s_lag_n.abs() + EPS)
    mr09 = s - s_lag_n_mean
    mr10 = (s - r_mean) / (r_mean.abs() + EPS)


    # 11-20: Z-Score & Statistical Deviation
    mr11 = (s - r_mean) / (r_std + EPS)
    mr12 = (s - r_med) / (1.4826 * mad_med + EPS)
    mr13 = (s - q50) / (r_std + EPS)
    mr14 = (s - q25) / ((q75 - q25).abs() + EPS)
    mr15 = s.rolling(n, min_periods=n).rank(pct=True)
    mr16 = (s - r_min) / ((r_max - r_min).abs() + EPS)
    mr17 = (s - r_mean) / (r_std0 + EPS)
    mr18 = (s - ewm_s) / (ewm_std + EPS)
    mr19 = (s - r_mean) / (pct_std + EPS)
    mr20 = s.rolling(n, min_periods=n).apply(
        lambda x: np.nan if np.isnan(x).any() else float((x[-1] - np.mean(x)) / (np.std(x) + EPS)),
        raw=True,
    )


    # 21-30: Moving Average Equilibrium
    mr21 = s - r_mean
    mr22 = s - ewm_s
    mr23 = s - ewm_half
    mr24 = ewm_half - ewm_s
    mr25 = s - 0.5 * (r_mean + ewm_s)
    mr26 = s / (ewm_s + EPS) - 1.0
    mr27 = s - r_mean_lag1
    mr28 = s - r_med
    mr29 = s - q50
    mr30 = (s - ewm_s) / (ewm_s.abs() + EPS)


    # 31-40: Bollinger & Band Deviation
    mr31 = (s - r_mean) / (2.0 * r_std + EPS)
    mr32 = r_mean - 2.0 * r_std - s
    mr33 = s - (r_mean + 2.0 * r_std)
    mr34 = (s - r_mean) / (4.0 * r_std + EPS)
    mr35 = q05 - s
    mr36 = q95 - s
    mr37 = (s - q50) / ((q95 - q05).abs() + EPS)
    mr38 = r_mean - r_std - s
    mr39 = s - (r_mean + r_std)
    mr40 = s - (r_mean - r_std)


    # 41-50: Mean Reversion Speed & Autocorrelation
    mr41 = dp.rolling(n, min_periods=n).apply(
        lambda x: np.nan if np.isnan(x).any() else float(pd.Series(x).autocorr(lag=1)),
        raw=False,
    )
    mr42 = pct1.rolling(n, min_periods=n).apply(
        lambda x: np.nan if np.isnan(x).any() else float(pd.Series(x).autocorr(lag=1)),
        raw=False,
    )
    mr43 = dp_mean
    mr44 = dp_std
    mr45 = dp.rolling(n, min_periods=n).corr(s_lag_1)
    mr46 = s.rolling(n, min_periods=n).apply(_rolling_ou_beta, raw=True)
    mr47 = -np.log(2.0) / np.log1p(mr46.clip(upper=-1e-8))
    mr48 = dp.rolling(n, min_periods=n).corr(s_lag_1)
    mr49 = dp_mean / (dp_std + EPS)
    mr50 = dp.rolling(n, min_periods=n).apply(
        lambda x: np.nan
        if np.isnan(x).any() or len(x) < 2
        else float(np.sum(x[:-1] * x[1:]) / (np.sum(x[:-1] * x[:-1]) + 1e-12)),
        raw=True,
    )


    # 51-60: Volatility-Normalized Reversion
    mr51 = dp / (dp_std + EPS)
    mr52 = (s - r_mean) / (dp_abs_mean + EPS)
    mr53 = (s - ewm_s) / (dp_std + EPS)
    mr54 = (s - r_mean) / (pct_std + EPS)
    mr55 = (s - r_mean) / (dp_abs_ewm + EPS)
    mr56 = dp_std / (dp_std_2n + EPS)
    mr57 = dp_abs_mean
    mr58 = dp_std / (dp_abs_mean + EPS)
    mr59 = (s - r_mean) / (dp_abs_mean * np.sqrt(float(n)) + EPS)
    mr60 = (s - r_med) / (dp_abs_med + EPS)


    # 61-70: Nonlinear Mean Reversion (dựa trên mr11)
    mr61 = np.tanh(mr11)
    mr62 = np.sign(mr11) * np.log1p(mr11.abs())
    mr63 = np.exp(-(mr11 * mr11))
    mr64 = mr11 * mr11
    mr65 = mr11 ** 3
    mr66 = 1.0 / (1.0 + np.exp(-mr11.clip(lower=-60.0, upper=60.0)))
    mr67 = np.sign(mr11) * np.sqrt(mr11.abs())
    mr68 = np.arctan(mr11)
    mr69 = np.sign(mr11) * (mr11.abs() ** 0.5)
    mr70 = np.sign(mr11) * (1.0 - np.exp(-mr11.abs()))


    # 71-80: Advanced Statistical Reversion
    mr71 = s.rolling(n, min_periods=n).apply(_rolling_last_rank, raw=True)
    mr72 = s.rolling(n, min_periods=n).apply(_rolling_lt_last, raw=True)
    mr73 = s - q50
    mr74 = q10 - s
    mr75 = q90 - s
    mr76 = s.rolling(n, min_periods=n).skew()
    mr77 = s.rolling(n, min_periods=n).kurt()
    mr78 = pct_mean / (pct_std + EPS)
    mr79 = s.rolling(n, min_periods=n).apply(_rolling_diff_x0, raw=True)
    mr80 = dp.rolling(n, min_periods=n).apply(_rolling_downside_mse, raw=True)


    data = {f"mr{i:02d}": locals()[f"mr{i:02d}"] for i in range(1, 81)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)
2. tests/test_cat_mr_80.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_mr_80 import build_cat_mr_80  # noqa: E402




def _make_price_series(n: int = 400, seed: int = 42) -> pd.Series:
    rng = np.random.default_rng(seed)
    steps = rng.normal(loc=0.0, scale=1.2, size=n)
    return pd.Series(1300.0 + np.cumsum(steps), name="close")