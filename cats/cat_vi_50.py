from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vi_50(
    volume: pd.Series,
    close: pd.Series | None = None,
    open_: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volume Intensity & Flow Indicators (50 equations: vi01 .. vi50).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    v = volume.astype(np.float64)
    c = v.astype(np.float64) if close is None else close.astype(np.float64)
    o = c.astype(np.float64) if open_ is None else open_.astype(np.float64)
    h = c.astype(np.float64) if high is None else high.astype(np.float64)
    l = c.astype(np.float64) if low is None else low.astype(np.float64)
    idx = index if index is not None else v.index


    v_mean = v.rolling(n, min_periods=n).mean()
    v_med = v.rolling(n, min_periods=n).median()
    v_std = v.rolling(n, min_periods=n).std()
    v_var = v.rolling(n, min_periods=n).var()
    v_max = v.rolling(n, min_periods=n).max()
    v_min = v.rolling(n, min_periods=n).min()
    v_sum = v.rolling(n, min_periods=n).sum()


    # 1. Relative Volume
    vi01 = v / (v_mean + EPS)
    vi02 = v / (v_med + EPS)
    vi03 = (v - v_mean) / (v_std + EPS)
    vi04 = v / (v_max + EPS)
    vi05 = v / (v_min + EPS)


    # 2. Volume Acceleration
    v_pct1 = v.pct_change(1)
    v_lag1 = v.shift(1)
    v_diff1 = v.diff(1)


    vi06 = v_pct1
    vi07 = v_pct1.diff(1)
    vi08 = v_diff1 / (v_lag1.abs() + EPS)
    vi09 = v_mean.pct_change(1)
    vi10 = v_diff1.rolling(n, min_periods=n).mean()


    # 3. Volume Momentum
    v_lag_n = v.shift(n)
    v_mean_2n = v.rolling(2 * n, min_periods=2 * n).mean()
    v_ewm_n = v.ewm(span=n, adjust=False).mean()
    v_ewm_2n = v.ewm(span=2 * n, adjust=False).mean()
    v_diff_n = v.diff(n)


    vi11 = v - v_lag_n
    vi12 = v / (v_lag_n + EPS)
    vi13 = v_mean / (v_mean_2n + EPS)
    vi14 = v_ewm_n / (v_ewm_2n + EPS)
    vi15 = v_diff_n / (v_std + EPS)


    # 4. Volume Distribution
    vi16 = v_std
    vi17 = v_var
    vi18 = v.rolling(n, min_periods=n).skew()
    vi19 = v.rolling(n, min_periods=n).kurt()
    vi20 = v.rolling(n, min_periods=n).quantile(0.95)


    # 5. Volume Concentration
    vi21 = v / (v_sum + EPS)
    vi22 = v_max / (v_sum + EPS)
    vi23 = v_min / (v_sum + EPS)
    vi24 = v_std / (v_mean + EPS)
    vi25 = v_sum / float(n)


    # 6. Volume Anomaly
    q90_n = v.rolling(n, min_periods=n).quantile(0.90)
    q10_n = v.rolling(n, min_periods=n).quantile(0.10)
    q75_n = v.rolling(n, min_periods=n).quantile(0.75)
    q25_n = v.rolling(n, min_periods=n).quantile(0.25)


    vi26 = _causal_bool(v > (v_mean * 2.0), v.notna() & v_mean.notna())
    vi27 = _causal_bool(v > q90_n, v.notna() & q90_n.notna())
    vi28 = _causal_bool(v < q10_n, v.notna() & q10_n.notna())
    vi29 = v.rolling(n, min_periods=n).apply(_rolling_cdf_le_last, raw=True)
    vi30 = (v - v_med) / ((q75_n - q25_n).abs() + EPS)


    # 7. Volume Persistence
    gt_mean_mask = _causal_bool(v > v_mean, v.notna() & v_mean.notna())
    dv_gt0_mask = _causal_bool(v_diff1 > 0.0, v_diff1.notna())
    dv_lt0_mask = _causal_bool(v_diff1 < 0.0, v_diff1.notna())


    vi31 = gt_mean_mask.rolling(n, min_periods=n).mean()
    vi32 = dv_gt0_mask.rolling(n, min_periods=n).mean()
    vi33 = dv_lt0_mask.rolling(n, min_periods=n).mean()
    vi34 = v.rolling(n, min_periods=n).apply(_rolling_autocorr_lag1, raw=False)
    vi35 = v_diff1.rolling(n, min_periods=n).std()


    # 8. Volume Regime
    v_mean_3n = v.rolling(3 * n, min_periods=3 * n).mean()
    v_std_3n = v.rolling(3 * n, min_periods=3 * n).std()
    v_max_3n = v.rolling(3 * n, min_periods=3 * n).max()


    vi36 = v_mean / (v_mean_3n + EPS)
    vi37 = v_std / (v_std_3n + EPS)
    vi38 = v_max / (v_max_3n + EPS)
    vi39 = q90_n / (v_med + EPS)
    vi40 = q10_n / (v_med + EPS)


    # 9. Volume-Weighted Intensity
    c_pct1 = c.pct_change(1)
    hl_rng = (h - l).abs()


    vi41 = (v * c_pct1.abs()).rolling(n, min_periods=n).sum()
    vi42 = (v * c_pct1).rolling(n, min_periods=n).sum()
    vi43 = (v * c_pct1.abs()).rolling(n, min_periods=n).mean()
    vi44 = (v * hl_rng).rolling(n, min_periods=n).sum()
    vi45 = (v * (c - o)).rolling(n, min_periods=n).sum()


    # 10. Advanced Volume Intensity
    v_ewm_std = v.ewm(span=n, adjust=False).std()
    v_sum_2n = v.rolling(2 * n, min_periods=2 * n).sum()
    v_mean_lag1 = v_mean.shift(1)


    vi46 = v / (v_mean + EPS)
    vi47 = v_ewm_std / (v_ewm_n + EPS)
    vi48 = v_sum / (v_sum_2n + EPS)
    vi49 = v_mean.diff(1) / (v_mean_lag1.abs() + EPS)
    vi50 = (v.rank(pct=True) - 0.5) * 2.0


    data = {f"vi{i:02d}": locals()[f"vi{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=v.index)
    return sanitize_output(out, idx)


2. tests/test_cat_vi_50.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_vi_50 import build_cat_vi_50  # noqa: E402




def _make_ohlcv(n: int = 350, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n)
    volume = rng.integers(500, 5000, size=n).astype(float)
    return pd.DataFrame(
        {"open": open_, "high": high, "low": low, "close": close, "volume": volume}
    )