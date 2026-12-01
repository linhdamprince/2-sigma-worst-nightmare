from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_of_45(
    p: pd.Series,
    v: pd.Series,
    o: pd.Series | None = None,
    h: pd.Series | None = None,
    l: pd.Series | None = None,
    buy: pd.Series | None = None,
    sell: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Order Flow & Liquidity (45 equations: of01 .. of45).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    s = p.astype(np.float64)
    vol = v.astype(np.float64)
    _ = o
    hi = s.astype(np.float64) if h is None else h.astype(np.float64)
    lo = s.astype(np.float64) if l is None else l.astype(np.float64)
    idx = index if index is not None else s.index


    dp = s.diff(1)
    pct_p = s.pct_change(1)
    pct_v = vol.pct_change(1)
    dv = vol.diff(1)


    # 1-10: Volume Statistics
    v_mean = vol.rolling(n, min_periods=n).mean()
    v_std = vol.rolling(n, min_periods=n).std()


    of01 = v_mean
    of02 = v_std
    of03 = vol / (v_mean + EPS)
    of04 = (vol - v_mean) / (v_std + EPS)
    of05 = vol.pct_change(n)
    of06 = vol.rolling(n, min_periods=n).sum()
    of07 = vol.rolling(n, min_periods=n).max()
    of08 = vol.rolling(n, min_periods=n).min()
    of09 = vol.rolling(n, min_periods=n).skew()
    of10 = vol.rolling(n, min_periods=n).kurt()


    # 11-20: Buying & Selling Pressure
    up_vol = vol.where(dp > 0.0, 0.0)
    dn_vol = vol.where(dp < 0.0, 0.0)
    up_vol_sum = up_vol.rolling(n, min_periods=n).sum()
    dn_vol_sum = dn_vol.rolling(n, min_periods=n).sum()
    v_sum_n = vol.rolling(n, min_periods=n).sum()


    signed_pv = dp * vol
    pos_pv_sum = (dp.clip(lower=0.0) * vol).rolling(n, min_periods=n).sum()
    neg_pv_sum = (dp.clip(upper=0.0).abs() * vol).rolling(n, min_periods=n).sum()
    signed_pv_sum = signed_pv.rolling(n, min_periods=n).sum()


    of11 = up_vol_sum
    of12 = dn_vol_sum
    of13 = (up_vol_sum - dn_vol_sum) / (v_sum_n + EPS)
    of14 = signed_pv_sum
    of15 = pos_pv_sum
    of16 = neg_pv_sum
    of17 = pos_pv_sum / (neg_pv_sum + EPS)
    of18 = signed_pv.rolling(n, min_periods=n).mean()
    of19 = signed_pv.rolling(n, min_periods=n).std()
    of20 = signed_pv_sum / (v_sum_n + EPS)


    # 21-30: Volume-Price Relationship
    abs_pv_sum = (dp.abs() * vol).rolling(n, min_periods=n).sum()
    vp_sum = (vol * s).rolling(n, min_periods=n).sum()
    vwap_n = vp_sum / (v_sum_n + EPS)


    of21 = pct_p.rolling(n, min_periods=n).corr(pct_v)
    of22 = dp.rolling(n, min_periods=n).corr(vol)
    of23 = dp.rolling(n, min_periods=n).corr(dv)
    of24 = pct_p.rolling(n, min_periods=n).corr(vol)
    of25 = (pct_p * vol).rolling(n, min_periods=n).sum()
    of26 = signed_pv_sum / (v_sum_n + EPS)
    of27 = abs_pv_sum
    of28 = abs_pv_sum / (v_sum_n + EPS)
    of29 = vwap_n
    of30 = vwap_n - s


    # 31-40: Order Flow Imbalance
    if buy is None or sell is None:
        rng_hl = (hi - lo).abs()
        has_rng = rng_hl > 0.0
        clv = pd.Series(
            np.where(has_rng, (s - lo) / (rng_hl + EPS), np.where(dp > 0.0, 1.0, np.where(dp < 0.0, 0.0, 0.5))),
            index=s.index,
            dtype=np.float64,
        ).clip(lower=0.0, upper=1.0)
        b_vol = vol * clv if buy is None else buy.astype(np.float64)
        s_vol = vol * (1.0 - clv) if sell is None else sell.astype(np.float64)
    else:
        b_vol = buy.astype(np.float64)
        s_vol = sell.astype(np.float64)


    imb = b_vol - s_vol
    tot_bs = b_vol + s_vol
    imb_sum = imb.rolling(n, min_periods=n).sum()
    imb_mean = imb.rolling(n, min_periods=n).mean()
    bs_sum = tot_bs.rolling(n, min_periods=n).sum()
    bs_mean = tot_bs.rolling(n, min_periods=n).mean()
    sell_sum = s_vol.rolling(n, min_periods=n).sum()
    buy_sum = b_vol.rolling(n, min_periods=n).sum()


    of31 = imb_sum
    of32 = imb_sum / (bs_sum + EPS)
    of33 = buy_sum / (sell_sum + EPS)
    of34 = imb_mean
    of35 = imb.rolling(n, min_periods=n).std()
    of36 = imb_mean / (bs_mean + EPS)
    of37 = imb.diff(1)
    of38 = imb.rolling(n, min_periods=n).apply(_rolling_gt_zero_frac, raw=True)
    of39 = imb.rolling(n, min_periods=n).apply(_rolling_lt_zero_frac, raw=True)
    of40 = imb_sum / (buy_sum + sell_sum + EPS)


    # 41-45: Liquidity & Trading Intensity
    hl_rng = (hi - lo).abs()
    abs_dp = dp.abs()
    abs_dp_sum = abs_dp.rolling(n, min_periods=n).sum()


    of41 = hl_rng / (vol + EPS)
    of42 = abs_dp / (vol + EPS)
    of43 = abs_dp_sum / (v_sum_n + EPS)
    of44 = (vol * abs_dp).rolling(n, min_periods=n).mean()
    of45 = v_std / (v_mean + EPS)


    data = {f"of{i:02d}": locals()[f"of{i:02d}"] for i in range(1, 46)}
    out = pd.DataFrame(data, index=s.index)
    return sanitize_output(out, idx)


2. tests/test_cat_of_45.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_of_45 import build_cat_of_45  # noqa: E402




def _make_ohlcv_flow(n: int = 300, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n)
    volume = rng.integers(500, 5000, size=n).astype(float)
    ratio = rng.uniform(0.2, 0.8, size=n)
    buy_vol = volume * ratio
    sell_vol = volume * (1.0 - ratio)
    return pd.DataFrame(
        {
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "volume": volume,
            "buy_vol": buy_vol,
            "sell_vol": sell_vol,
        }
    )