from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_me_45(
    p: pd.Series,
    v: pd.Series | None = None,
    h: pd.Series | None = None,
    l: pd.Series | None = None,
    n: int = 14,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Momentum Exhaustion (45 equations: me01 .. me45).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    s = p.astype(np.float64)
    vol = pd.Series(1.0, index=s.index, dtype=np.float64) if v is None else v.astype(np.float64)
    hi = s.astype(np.float64) if h is None else h.astype(np.float64)
    lo = s.astype(np.float64) if l is None else l.astype(np.float64)
    idx = index if index is not None else s.index


    dp = s.diff(1)
    pct1 = s.pct_change(1)


    # 1-10: Momentum Deceleration
    dp_mean = dp.rolling(n, min_periods=n).mean()
    dp_std = dp.rolling(n, min_periods=n).std()
    dp_sum = dp.rolling(n, min_periods=n).sum()
    dp_abs_sum = dp.abs().rolling(n, min_periods=n).sum()
    pct_mean = pct1.rolling(n, min_periods=n).mean()


    me01 = s.diff(n)
    me02 = s.pct_change(n)
    me03 = dp.diff(1)
    me04 = dp.diff(1).diff(1)
    me05 = dp_mean
    me06 = dp_std
    me07 = dp_mean.diff(1)
    me08 = pct_mean
    me09 = pct_mean.diff(1)
    me10 = dp_sum / (dp_abs_sum + EPS)


    # 11-20: Downside Momentum Exhaustion
    down_abs = dp.clip(upper=0.0).abs()
    down_mean = down_abs.rolling(n, min_periods=n).mean()
    abs_mean = dp.abs().rolling(n, min_periods=n).mean()


    me11 = down_mean
    me12 = down_mean.diff(1)
    me13 = down_abs.rolling(n, min_periods=n).sum()
    me14 = down_abs.rolling(n, min_periods=n).max()
    me15 = down_abs.rolling(n, min_periods=n).std()
    me16 = down_mean / (abs_mean + EPS)
    me17 = dp.clip(upper=0.0).rolling(n, min_periods=n).count()
    me18 = down_mean.pct_change(1)
    me19 = down_abs.ewm(span=n, adjust=False).mean()
    me20 = down_abs.rolling(n, min_periods=n).quantile(0.90)


    # 21-30: Momentum Reversal & Divergence
    dp_n = s.diff(n)
    dp_lag1 = dp.shift(1)
    r_max = s.rolling(n, min_periods=n).max()
    r_min = s.rolling(n, min_periods=n).min()


    me21 = dp_n.diff(1)
    me22 = dp_n.rolling(n, min_periods=n).corr(dp)
    me23 = dp.rolling(n, min_periods=n).corr(dp_lag1)
    me24 = dp.rolling(n, min_periods=n).apply(_rolling_accel_up_frac, raw=True)
    me25 = dp.rolling(n, min_periods=n).apply(_rolling_accel_dn_frac, raw=True)
    me26 = r_max.diff(1)
    me27 = r_min.diff(1)
    me28 = dp_n / (dp_abs_sum + EPS)
    me29 = dp_mean / (dp_std + EPS)
    me30 = dp.rolling(n, min_periods=n).skew()


    # 31-40: Volume-Momentum Exhaustion
    signed_pv = dp * vol
    vol_dn_sum = vol.where(dp < 0.0, 0.0).rolling(n, min_periods=n).sum()
    vol_up_sum = vol.where(dp > 0.0, 0.0).rolling(n, min_periods=n).sum()
    vol_sum_n = vol.rolling(n, min_periods=n).sum()
    vol_mean_n = vol.rolling(n, min_periods=n).mean()
    vol_mean_3n = vol.rolling(3 * n, min_periods=3 * n).mean()
    vol_pct = vol.pct_change(1)


    me31 = (down_abs * vol).rolling(n, min_periods=n).mean()
    me32 = signed_pv.rolling(n, min_periods=n).sum()
    me33 = signed_pv.rolling(n, min_periods=n).corr(vol)
    me34 = dp.rolling(n, min_periods=n).corr(vol_pct)
    me35 = vol_dn_sum
    me36 = vol_up_sum
    me37 = vol_dn_sum / (vol_up_sum + EPS)
    me38 = down_abs.rolling(n, min_periods=n).sum() / (vol_sum_n + EPS)
    me39 = vol_mean_n / (vol_mean_3n + EPS)
    me40 = dp.rolling(n, min_periods=n).corr(vol_mean_n)


    # 41-45: Candle & Range Exhaustion
    hl_rng = (hi - lo).abs()
    hl_denom = hl_rng + EPS
    hl_mean = hl_rng.rolling(n, min_periods=n).mean()
    hl_std = hl_rng.rolling(n, min_periods=n).std()
    close_pos = (s - lo) / hl_denom


    me41 = close_pos
    me42 = (hi - s) / hl_denom
    me43 = hl_mean
    me44 = hl_std
    me45 = close_pos * hl_mean


    data = {f"me{i:02d}": locals()[f"me{i:02d}"] for i in range(1, 46)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)


2. tests/test_cat_me_45.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_me_45 import build_cat_me_45  # noqa: E402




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