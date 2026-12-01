from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_lf_50(
    close: pd.Series,
    volume: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    ask_price: pd.Series | None = None,
    bid_price: pd.Series | None = None,
    mid_price: pd.Series | None = None,
    bid_depth: pd.Series | None = None,
    ask_depth: pd.Series | None = None,
    trade_volume: pd.Series | None = None,
    buy_volume: pd.Series | None = None,
    sell_volume: pd.Series | None = None,
    total_volume: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Liquidity & Execution Flow (50 equations: lf01 .. lf50).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    idx = index if index is not None else c.index


    v_base = (
        pd.Series(1.0, index=c.index, dtype=np.float64)
        if volume is None
        else volume.astype(np.float64)
    )
    h = c.astype(np.float64) if high is None else high.astype(np.float64)
    l = c.astype(np.float64) if low is None else low.astype(np.float64)


    dp = c.diff(1)
    abs_dp = dp.abs()
    hl_rng = (h - l).abs()


    if ask_price is None or bid_price is None:
        half_sp = np.maximum(0.5 * hl_rng, EPS)
        ask_p = (c + half_sp) if ask_price is None else ask_price.astype(np.float64)
        bid_p = (c - half_sp) if bid_price is None else bid_price.astype(np.float64)
    else:
        ask_p = ask_price.astype(np.float64)
        bid_p = bid_price.astype(np.float64)


    mid_p = (0.5 * (ask_p + bid_p)) if mid_price is None else mid_price.astype(np.float64)
    spread = ask_p - bid_p
    spread_safe = spread.abs() + EPS


    # 1. Bid-Ask Spread
    sp_mean_n = spread.rolling(n, min_periods=n).mean()
    sp_std_n = spread.rolling(n, min_periods=n).std()


    lf01 = spread
    lf02 = spread / (mid_p.abs() + EPS)
    lf03 = spread / (sp_mean_n.abs() + EPS)
    lf04 = spread / (sp_std_n + EPS)
    lf05 = mid_p.diff(1) / spread_safe


    # 2. Order Book Liquidity
    if bid_depth is None or ask_depth is None:
        sgn_dp = np.sign(dp.fillna(0.0))
        b_share = (0.5 + 0.2 * sgn_dp).clip(lower=0.1, upper=0.9)
        b_dep = (v_base * b_share) if bid_depth is None else bid_depth.astype(np.float64)
        a_dep = (v_base * (1.0 - b_share)) if ask_depth is None else ask_depth.astype(np.float64)
    else:
        b_dep = bid_depth.astype(np.float64)
        a_dep = ask_depth.astype(np.float64)


    tot_depth = b_dep + a_dep


    lf06 = b_dep / (a_dep + EPS)
    lf07 = (b_dep - a_dep) / (tot_depth.abs() + EPS)
    lf08 = 0.5 * tot_depth
    lf09 = b_dep - b_dep.shift(1)
    lf10 = a_dep - a_dep.shift(1)


    # 3. Liquidity Consumption
    t_vol = v_base if trade_volume is None else trade_volume.astype(np.float64)
    t_vol_safe = t_vol.abs() + EPS


    lf11 = t_vol / (b_dep + EPS)
    lf12 = t_vol / (a_dep + EPS)
    lf13 = t_vol / (tot_depth + EPS)
    lf14 = b_dep.diff(1) / t_vol_safe
    lf15 = a_dep.diff(1) / t_vol_safe


    # 4. Market Impact
    t_vol_mean_n = t_vol.rolling(n, min_periods=n).mean()


    lf16 = dp / t_vol_safe
    lf17 = abs_dp / t_vol_safe
    lf18 = dp / (t_vol_mean_n + EPS)
    lf19 = abs_dp / (t_vol_mean_n + EPS)
    lf20 = dp * t_vol


    # 5. Execution Pressure
    if buy_volume is None or sell_volume is None:
        clv = ((c - l) / (hl_rng + EPS)).clip(lower=0.0, upper=1.0)
        b_vol = (t_vol * clv) if buy_volume is None else buy_volume.astype(np.float64)
        s_vol = (t_vol * (1.0 - clv)) if sell_volume is None else sell_volume.astype(np.float64)
    else:
        b_vol = buy_volume.astype(np.float64)
        s_vol = sell_volume.astype(np.float64)


    tot_vol = (b_vol + s_vol) if total_volume is None else total_volume.astype(np.float64)
    net_flow = b_vol - s_vol
    tot_vol_std_n = tot_vol.rolling(n, min_periods=n).std()


    lf21 = b_vol / (s_vol + EPS)
    lf22 = net_flow / ((b_vol + s_vol).abs() + EPS)
    lf23 = b_vol / (tot_vol + EPS)
    lf24 = s_vol / (tot_vol + EPS)
    lf25 = net_flow / (tot_vol_std_n + EPS)


    # 6. Liquidity Replenishment
    b_dep_lag1 = b_dep.shift(1)
    a_dep_lag1 = a_dep.shift(1)
    b_dep_diff = b_dep.diff(1)
    a_dep_diff = a_dep.diff(1)


    lf26 = b_dep / (b_dep_lag1 + EPS)
    lf27 = a_dep / (a_dep_lag1 + EPS)
    lf28 = b_dep_diff.rolling(n, min_periods=n).mean()
    lf29 = a_dep_diff.rolling(n, min_periods=n).mean()
    lf30 = b_dep_diff - a_dep_diff


    # 7. Volume Absorption
    abs_dp_safe = abs_dp + EPS
    hl_safe = hl_rng + EPS


    lf31 = t_vol / abs_dp_safe
    lf32 = abs_dp / t_vol_safe
    lf33 = b_vol / abs_dp_safe
    lf34 = s_vol / abs_dp_safe
    lf35 = (b_vol + s_vol) / hl_safe


    # 8. Liquidity Efficiency
    dp_std_n = dp.rolling(n, min_periods=n).std()
    abs_dp_mean_n = abs_dp.rolling(n, min_periods=n).mean()


    lf36 = abs_dp / (t_vol * dp_std_n + EPS)
    lf37 = t_vol / (abs_dp + EPS)
    lf38 = abs_dp_mean_n / (t_vol_mean_n + EPS)
    lf39 = dp / (tot_depth + EPS)
    lf40 = abs_dp / (tot_depth + EPS)


    # 9. Liquidity Imbalance Dynamics
    ba_imb = b_dep - a_dep
    tot_depth_mean_n = tot_depth.rolling(n, min_periods=n).mean()
    b_dep_pct = b_dep.pct_change(1)
    a_dep_pct = a_dep.pct_change(1)


    lf41 = ba_imb.diff(1)
    lf42 = ba_imb / (tot_depth_mean_n + EPS)
    lf43 = b_dep_pct
    lf44 = a_dep_pct
    lf45 = b_dep_pct - a_dep_pct


    # 10. Execution Flow Persistence
    nf_mean_n = net_flow.rolling(n, min_periods=n).mean()
    bs_sum_mean_n = (b_vol + s_vol).rolling(n, min_periods=n).mean()


    lf46 = net_flow.rolling(n, min_periods=n).sum()
    lf47 = nf_mean_n
    lf48 = net_flow.diff(1)
    lf49 = net_flow.rolling(n, min_periods=n).std()
    lf50 = nf_mean_n / (bs_sum_mean_n + EPS)


    data = {f"lf{i:02d}": locals()[f"lf{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


2. tests/test_cat_lf_50.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_lf_50 import build_cat_lf_50  # noqa: E402




def _make_liq_df(n: int = 300, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    high = close + rng.uniform(0.2, 2.0, size=n)
    low = close - rng.uniform(0.2, 2.0, size=n)
    half_sp = rng.uniform(0.1, 0.6, size=n)
    bid_p = close - half_sp
    ask_p = close + half_sp
    mid_p = 0.5 * (bid_p + ask_p)
    bid_d = rng.uniform(200.0, 3000.0, size=n)
    ask_d = rng.uniform(200.0, 3000.0, size=n)
    t_vol = rng.integers(500, 5000, size=n).astype(float)
    buy_r = rng.uniform(0.2, 0.8, size=n)
    b_vol = t_vol * buy_r
    s_vol = t_vol * (1.0 - buy_r)
    return pd.DataFrame(
        {
            "close": close,
            "high": high,
            "low": low,
            "bid_p": bid_p,
            "ask_p": ask_p,
            "mid_p": mid_p,
            "bid_d": bid_d,
            "ask_d": ask_d,
            "t_vol": t_vol,
            "b_vol": b_vol,
            "s_vol": s_vol,
            "tot_vol": b_vol + s_vol,
        }
    )