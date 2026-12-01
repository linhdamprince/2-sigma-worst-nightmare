from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_of_50(
    close: pd.Series,
    volume: pd.Series,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    buy_volume: pd.Series | None = None,
    sell_volume: pd.Series | None = None,
    total_volume: pd.Series | None = None,
    delta: pd.Series | None = None,
    returns: pd.Series | None = None,
    bid_volume: pd.Series | None = None,
    ask_volume: pd.Series | None = None,
    bid_volume_l1: pd.Series | None = None,
    ask_volume_l1: pd.Series | None = None,
    bid_volume_l2: pd.Series | None = None,
    ask_volume_l2: pd.Series | None = None,
    bid_volume_l3: pd.Series | None = None,
    ask_volume_l3: pd.Series | None = None,
    buy_trade_count: pd.Series | None = None,
    sell_trade_count: pd.Series | None = None,
    total_trade_count: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Order Flow & Microstructure Imbalance (50 equations: of01 .. of50).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    v = volume.astype(np.float64)
    h = c.astype(np.float64) if high is None else high.astype(np.float64)
    l = c.astype(np.float64) if low is None else low.astype(np.float64)
    idx = index if index is not None else c.index


    r = c.pct_change(1) if returns is None else returns.astype(np.float64)
    dp = c.diff(1)


    if buy_volume is None or sell_volume is None:
        rng_hl = (h - l).abs()
        has_rng = rng_hl > 0.0
        clv = pd.Series(
            np.where(
                has_rng,
                (c - l) / (rng_hl + EPS),
                np.where(dp > 0.0, 1.0, np.where(dp < 0.0, 0.0, 0.5)),
            ),
            index=c.index,
            dtype=np.float64,
        ).clip(lower=0.0, upper=1.0)
        b_vol = (v * clv) if buy_volume is None else buy_volume.astype(np.float64)
        s_vol = (v * (1.0 - clv)) if sell_volume is None else sell_volume.astype(np.float64)
    else:
        b_vol = buy_volume.astype(np.float64)
        s_vol = sell_volume.astype(np.float64)


    t_vol = (b_vol + s_vol) if total_volume is None else total_volume.astype(np.float64)
    dlt = (b_vol - s_vol) if delta is None else delta.astype(np.float64)


    # 1. Basic Order Flow Imbalance
    bs_sum_inst = b_vol + s_vol
    of01 = (b_vol - s_vol) / (bs_sum_inst.abs() + EPS)
    of02 = b_vol - s_vol
    of03 = b_vol / (s_vol + EPS)
    of04 = s_vol / (b_vol + EPS)
    of05 = (b_vol - s_vol).abs() / (t_vol + EPS)


    # 2. Volume Delta
    t_vol_mean_n = t_vol.rolling(n, min_periods=n).mean()
    dlt_sum_n = dlt.rolling(n, min_periods=n).sum()
    dlt_mean_n = dlt.rolling(n, min_periods=n).mean()
    dlt_std_n = dlt.rolling(n, min_periods=n).std()


    of06 = b_vol - s_vol
    of07 = (b_vol - s_vol) / (t_vol + EPS)
    of08 = dlt_sum_n
    of09 = dlt_mean_n
    of10 = dlt / (t_vol_mean_n + EPS)


    # 3. Directional Flow
    b_sum_n = b_vol.rolling(n, min_periods=n).sum()
    s_sum_n = s_vol.rolling(n, min_periods=n).sum()
    t_sum_n = t_vol.rolling(n, min_periods=n).sum()


    of11 = b_sum_n
    of12 = s_sum_n
    of13 = (b_sum_n - s_sum_n) / (t_sum_n + EPS)
    of14 = b_vol.pct_change(n)
    of15 = s_vol.pct_change(n)


    # 4. Flow Acceleration
    dlt_diff1 = dlt.diff(1)
    of16 = dlt_diff1
    of17 = dlt_diff1.diff(1)
    of18 = dlt_mean_n.diff(1)
    of19 = dlt_std_n
    of20 = dlt / (dlt_std_n + EPS)


    # 5. Bid-Ask Imbalance
    bid_v = b_vol if bid_volume is None else bid_volume.astype(np.float64)
    ask_v = s_vol if ask_volume is None else ask_volume.astype(np.float64)
    ba_diff = bid_v - ask_v


    of21 = ba_diff / ((bid_v + ask_v).abs() + EPS)
    of22 = bid_v / (ask_v + EPS)
    of23 = ask_v / (bid_v + EPS)
    of24 = ba_diff
    of25 = ba_diff.rolling(n, min_periods=n).sum()


    # 6. Multi-Level Order Book Imbalance
    b_l1 = bid_v if bid_volume_l1 is None else bid_volume_l1.astype(np.float64)
    a_l1 = ask_v if ask_volume_l1 is None else ask_volume_l1.astype(np.float64)
    b_l2 = (0.7 * b_l1) if bid_volume_l2 is None else bid_volume_l2.astype(np.float64)
    a_l2 = (0.7 * a_l1) if ask_volume_l2 is None else ask_volume_l2.astype(np.float64)
    b_l3 = (0.5 * b_l1) if bid_volume_l3 is None else bid_volume_l3.astype(np.float64)
    a_l3 = (0.5 * a_l1) if ask_volume_l3 is None else ask_volume_l3.astype(np.float64)


    sum_bid_depth = b_l1 + b_l2 + b_l3
    sum_ask_depth = a_l1 + a_l2 + a_l3


    of26 = (b_l1 - a_l1) / ((b_l1 + a_l1).abs() + EPS)
    of27 = (b_l2 - a_l2) / ((b_l2 + a_l2).abs() + EPS)
    of28 = (b_l3 - a_l3) / ((b_l3 + a_l3).abs() + EPS)
    of29 = sum_bid_depth / (sum_ask_depth + EPS)
    of30 = (sum_bid_depth - sum_ask_depth) / ((sum_bid_depth + sum_ask_depth).abs() + EPS)


    # 7. Trade Intensity
    v_ratio_b = (b_vol / (t_vol + EPS)).clip(lower=0.0, upper=1.0)
    v_ratio_s = (s_vol / (t_vol + EPS)).clip(lower=0.0, upper=1.0)
    base_trades = np.maximum(t_vol / 10.0, 1.0)


    b_tc = (base_trades * v_ratio_b * 2.0) if buy_trade_count is None else buy_trade_count.astype(np.float64)
    s_tc = (base_trades * v_ratio_s * 2.0) if sell_trade_count is None else sell_trade_count.astype(np.float64)
    t_tc = (b_tc + s_tc) if total_trade_count is None else total_trade_count.astype(np.float64)


    of31 = b_tc / (s_tc + EPS)
    of32 = (b_tc - s_tc) / (t_tc + EPS)
    of33 = b_vol / (b_tc + EPS)
    of34 = s_vol / (s_tc + EPS)
    of35 = t_vol / (t_tc + EPS)


    # 8. Order Flow Persistence
    dlt_abs_sum_n = dlt.abs().rolling(n, min_periods=n).sum()
    dlt_ewm_n = dlt.ewm(span=n, adjust=False).mean()
    dlt_ewm_2n = dlt.ewm(span=2 * n, adjust=False).mean()


    of36 = dlt.rolling(n, min_periods=n).apply(_rolling_gt_zero_mean, raw=True)
    of37 = dlt.rolling(n, min_periods=n).apply(_rolling_lt_zero_mean, raw=True)
    of38 = dlt_sum_n / (dlt_abs_sum_n + EPS)
    of39 = dlt.rolling(n, min_periods=n).apply(_rolling_autocorr_lag1, raw=False)
    of40 = dlt_ewm_n


    # 9. Flow-Price Interaction
    sgn_r = _causal_sign(r)
    valid_fp = dlt.notna() & r.notna()


    of41 = r * dlt
    of42 = r / (dlt.abs() + EPS)
    of43 = dlt * sgn_r
    of44 = _causal_bool_float((dlt > 0.0) & (r < 0.0), valid_fp)
    of45 = _causal_bool_float((dlt < 0.0) & (r > 0.0), valid_fp)


    # 10. Advanced Flow Signals
    dlt_std_2n = dlt.rolling(2 * n, min_periods=2 * n).std()
    dlt_sum_2n = dlt.rolling(2 * n, min_periods=2 * n).sum()
    dlt_abs_mean_n = dlt.abs().rolling(n, min_periods=n).mean()


    of46 = dlt_sum_n / (t_sum_n + EPS)
    of47 = dlt_ewm_n - dlt_ewm_2n
    of48 = dlt_sum_n / (dlt_std_2n + EPS)
    of49 = (dlt_sum_n - dlt_sum_2n) / (t_sum_n + EPS)
    of50 = dlt_mean_n / (dlt_abs_mean_n + EPS)


    data = {f"of{i:02d}": locals()[f"of{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


2. tests/test_cat_of_50.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_of_50 import build_cat_of_50  # noqa: E402




def _make_flow_df(n: int = 350, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n)
    total_vol = rng.integers(500, 5000, size=n).astype(float)
    buy_share = rng.uniform(0.2, 0.8, size=n)
    buy_vol = total_vol * buy_share
    sell_vol = total_vol * (1.0 - buy_share)
    delta = buy_vol - sell_vol
    bid_vol = total_vol * rng.uniform(0.25, 0.75, size=n)
    ask_vol = total_vol * rng.uniform(0.25, 0.75, size=n)
    buy_tc = rng.integers(10, 120, size=n).astype(float)
    sell_tc = rng.integers(10, 120, size=n).astype(float)
    return pd.DataFrame(
        {
            "close": close,
            "high": high,
            "low": low,
            "volume": total_vol,
            "buy_vol": buy_vol,
            "sell_vol": sell_vol,
            "total_vol": total_vol,
            "delta": delta,
            "bid_vol": bid_vol,
            "ask_vol": ask_vol,
            "buy_tc": buy_tc,
            "sell_tc": sell_tc,
            "total_tc": buy_tc + sell_tc,
        }
    )