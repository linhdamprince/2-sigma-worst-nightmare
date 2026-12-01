from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_os_70(
    p: pd.Series,
    n: int = 14,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    volume: pd.Series | None = None,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Triển khai rút gọn 70 công thức Oversold & Selling Exhaustion (os01 .. os70).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    s = p.astype(np.float64)
    h = s.astype(np.float64) if high is None else high.astype(np.float64)
    l = s.astype(np.float64) if low is None else low.astype(np.float64)
    v = pd.Series(1.0, index=s.index, dtype=np.float64) if volume is None else volume.astype(np.float64)
    idx = index if index is not None else s.index


    dp = s.diff(1)
    pct1 = s.pct_change(1)


    gain = dp.clip(lower=0.0)
    loss_abs = dp.clip(upper=0.0).abs()


    avg_gain = gain.rolling(n, min_periods=n).mean()
    avg_loss = loss_abs.rolling(n, min_periods=n).mean()
    rs = avg_gain / (avg_loss + EPS)


    # 1-10: RSI & Momentum Oscillators
    os01 = 100.0 - (100.0 / (1.0 + rs))
    os02 = s.diff(n)
    os03 = s.pct_change(n) * 100.0
    os04 = dp.rolling(n, min_periods=n).mean()
    os05 = dp.rolling(n, min_periods=n).sum()
    os06 = dp.rolling(n, min_periods=n).std()
    os07 = dp.rolling(n, min_periods=n).min()
    os08 = dp.rolling(n, min_periods=n).max()
    os09 = os04 / (os06 + EPS)
    os10 = dp.rolling(n, min_periods=n).apply(_rolling_frac_lt_zero, raw=True)


    # 11-20: Stochastic & Price Position
    hh_hl = h.rolling(n, min_periods=n).max()
    ll_hl = l.rolling(n, min_periods=n).min()
    rng_hl = (hh_hl - ll_hl).abs() + EPS


    r_min = s.rolling(n, min_periods=n).min()
    r_max = s.rolling(n, min_periods=n).max()
    rng_mm = (r_max - r_min).abs() + EPS


    r_med = s.rolling(n, min_periods=n).median()
    q10 = s.rolling(n, min_periods=n).quantile(0.10)
    q90 = s.rolling(n, min_periods=n).quantile(0.90)
    q50 = s.rolling(n, min_periods=n).quantile(0.50)
    q05 = s.rolling(n, min_periods=n).quantile(0.05)
    q95 = s.rolling(n, min_periods=n).quantile(0.95)
    iqr_95_05 = (q95 - q05).abs() + EPS


    os11 = 100.0 * (s - ll_hl) / rng_hl
    os12 = -100.0 * (hh_hl - s) / rng_hl
    os13 = (s - r_min) / rng_mm
    os14 = s.rolling(n, min_periods=n).rank(pct=True)
    os15 = q10 - s
    os16 = s - q90
    os17 = (s - r_min) / rng_mm
    os18 = (s - r_med) / rng_mm
    os19 = (s - q50) / iqr_95_05
    os20 = s.rolling(n, min_periods=n).apply(_rolling_le_last, raw=True)


    # 21-30: Selling Pressure & Downside Intensity
    down_sum = loss_abs.rolling(n, min_periods=n).sum()
    down_mean = loss_abs.rolling(n, min_periods=n).mean()
    up_sum = gain.rolling(n, min_periods=n).sum()
    abs_dp_mean = dp.abs().rolling(n, min_periods=n).mean()
    abs_dp_sum = dp.abs().rolling(n, min_periods=n).sum()


    os21 = down_sum
    os22 = down_mean
    os23 = up_sum
    os24 = down_sum / (up_sum + EPS)
    os25 = dp.clip(upper=0.0).rolling(n, min_periods=n).count()
    os26 = loss_abs.rolling(n, min_periods=n).max()
    os27 = loss_abs.rolling(n, min_periods=n).std()
    os28 = down_mean / (abs_dp_mean + EPS)
    os29 = dp.rolling(n, min_periods=n).apply(_rolling_neg_sq_sum, raw=True)
    os30 = down_sum / (abs_dp_sum + EPS)


    # 31-40: Downside Exhaustion
    os31 = dp.rolling(n, min_periods=n).apply(_rolling_count_lt_zero, raw=True)
    os32 = dp.rolling(n, min_periods=n).apply(_rolling_diff_lt_zero_count, raw=True)
    os33 = dp.rolling(n, min_periods=n).apply(_rolling_frac_lt_zero, raw=True)
    os34 = dp.rolling(n, min_periods=n).apply(_rolling_min_val, raw=True)
    os35 = dp.rolling(n, min_periods=n).apply(_rolling_neg_abs_mean, raw=True)
    os36 = dp.rolling(n, min_periods=n).apply(_rolling_neg_share_abs, raw=True)
    os37 = dp.rolling(n, min_periods=n).apply(_rolling_neg_sq_sum, raw=True)
    os38 = dp.rolling(n, min_periods=n).apply(_rolling_neg_abs_max, raw=True)
    os39 = dp.rolling(n, min_periods=n).apply(_rolling_neg_std, raw=True)
    os40 = dp.rolling(n, min_periods=n).apply(_rolling_neg_mean_over_std, raw=True)


    # 41-50: Volume-Weighted Oversold
    dw_vol = loss_abs * v
    signed_pv = dp * v
    abs_pv = dp.abs() * v
    vol_sum_n = v.rolling(n, min_periods=n).sum()
    vol_dn_sum = v.where(dp < 0.0, 0.0).rolling(n, min_periods=n).sum()
    vol_up_sum = v.where(dp > 0.0, 0.0).rolling(n, min_periods=n).sum()
    dw_vol_sum = dw_vol.rolling(n, min_periods=n).sum()
    up_vol_sum = (gain * v).rolling(n, min_periods=n).sum()
    abs_pv_sum = abs_pv.rolling(n, min_periods=n).sum()


    os41 = dw_vol_sum
    os42 = dw_vol.rolling(n, min_periods=n).mean()
    os43 = signed_pv.rolling(n, min_periods=n).sum()
    os44 = dw_vol_sum / (vol_sum_n + EPS)
    os45 = dw_vol_sum / (abs_pv_sum + EPS)
    os46 = vol_dn_sum / (vol_sum_n + EPS)
    os47 = signed_pv.rolling(n, min_periods=n).mean()
    os48 = dp.rolling(n, min_periods=n).corr(v)
    os49 = dw_vol_sum / (up_vol_sum + EPS)
    os50 = vol_dn_sum - vol_up_sum


    # 51-60: Volatility & Downside Asymmetry
    pct_down = pct1.clip(upper=0.0).abs()
    pct_up = pct1.clip(lower=0.0)
    pct_std_n = pct1.rolling(n, min_periods=n).std()
    pct_abs_mean_n = pct1.abs().rolling(n, min_periods=n).mean()
    pct_down_std_n = pct_down.rolling(n, min_periods=n).std()
    pct_down_mean_n = pct_down.rolling(n, min_periods=n).mean()


    os51 = pct_down_std_n
    os52 = pct_up.rolling(n, min_periods=n).std()
    os53 = pct_down_mean_n
    os54 = pct_down.rolling(n, min_periods=n).sum()
    os55 = pct_down_std_n / (pct_std_n + EPS)
    os56 = pct1.rolling(n, min_periods=n).skew()
    os57 = pct1.rolling(n, min_periods=n).kurt()
    os58 = pct_down.rolling(n, min_periods=n).max()
    os59 = pct_down.rolling(n, min_periods=n).quantile(0.95)
    os60 = pct_down_mean_n / (pct_abs_mean_n + EPS)


    # 61-70: Nonlinear Oversold Transformations
    os61 = np.tanh(os01 / 50.0 - 1.0)
    os62 = np.exp(-((os01 - 50.0).abs() / 10.0).clip(upper=60.0))
    os63 = 1.0 / (1.0 + np.exp(((os01 - 30.0) / 5.0).clip(lower=-60.0, upper=60.0)))
    os64 = np.sign(os02) * np.log1p(os02.abs())
    os65 = np.sign(os03) * np.sqrt(os03.abs())
    os66 = np.arctan(os09)
    os67 = np.exp(-os54.clip(lower=-60.0, upper=60.0))
    os68 = np.sign(os10 - 0.5) * ((os10 - 0.5).abs() ** 2)
    os69 = np.tanh(os30)
    os70 = 1.0 - np.exp(-os21.clip(lower=-60.0, upper=60.0))


    data = {f"os{i:02d}": locals()[f"os{i:02d}"] for i in range(1, 71)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)
2. tests/test_cat_os_70.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_os_70 import build_cat_os_70  # noqa: E402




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