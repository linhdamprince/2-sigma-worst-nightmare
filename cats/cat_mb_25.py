from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_mb_25(
    close: pd.Series,
    open_: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    volume: pd.Series | None = None,
    spot_price: pd.Series | None = None,
    fair_value: pd.Series | None = None,
    ask_price: pd.Series | None = None,
    bid_price: pd.Series | None = None,
    ask_volume: pd.Series | None = None,
    bid_volume: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Market Microstructure & Basis (25 equations: mb01 .. mb25).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    f_px = close.astype(np.float64)
    o_px = f_px.astype(np.float64) if open_ is None else open_.astype(np.float64)
    h_px = f_px.astype(np.float64) if high is None else high.astype(np.float64)
    l_px = f_px.astype(np.float64) if low is None else low.astype(np.float64)
    vol = pd.Series(1.0, index=f_px.index, dtype=np.float64) if volume is None else volume.astype(np.float64)
    idx = index if index is not None else f_px.index


    s_px = f_px.shift(1) if spot_price is None else spot_price.astype(np.float64)
    fv_px = (0.5 * (h_px + l_px)) if fair_value is None else fair_value.astype(np.float64)


    rolling_std = f_px.rolling(n, min_periods=n).std()


    # 1. Futures Basis
    basis = f_px - s_px
    mb01 = basis
    mb02 = (f_px - s_px) / (s_px.abs() + EPS)
    mb03 = f_px - fv_px
    mb04 = (f_px - fv_px) / (fv_px.abs() + EPS)
    mb05 = (f_px - s_px) / (rolling_std + EPS)


    # 2. Basis Dynamics
    basis_lag1 = basis.shift(1)
    basis_mean = basis.rolling(n, min_periods=n).mean()
    basis_std = basis.rolling(n, min_periods=n).std()


    mb06 = basis - basis_lag1
    mb07 = basis / (basis_lag1.abs() + EPS) - 1.0
    mb08 = (basis - basis_mean) / (basis_std + EPS)
    mb09 = basis_mean - basis
    mb10 = basis.diff(1).rolling(n, min_periods=n).mean()


    # 3. Liquidity & Spread
    if ask_price is None or bid_price is None:
        half_rng = np.maximum(0.5 * (h_px - l_px).abs(), EPS)
        ask_px = (f_px + half_rng) if ask_price is None else ask_price.astype(np.float64)
        bid_px = (f_px - half_rng) if bid_price is None else bid_price.astype(np.float64)
    else:
        ask_px = ask_price.astype(np.float64)
        bid_px = bid_price.astype(np.float64)


    mid_px = 0.5 * (ask_px + bid_px)
    spread = ask_px - bid_px


    if ask_volume is None or bid_volume is None:
        dp_sgn = np.sign(f_px.diff(1).fillna(0.0))
        share_ask = (0.5 + 0.25 * dp_sgn).clip(lower=0.05, upper=0.95)
        a_vol = (vol * share_ask) if ask_volume is None else ask_volume.astype(np.float64)
        b_vol = (vol * (1.0 - share_ask)) if bid_volume is None else bid_volume.astype(np.float64)
    else:
        a_vol = ask_volume.astype(np.float64)
        b_vol = bid_volume.astype(np.float64)


    mb11 = spread
    mb12 = spread / (mid_px.abs() + EPS)
    mb13 = (a_vol - b_vol) / ((a_vol + b_vol).abs() + EPS)
    mb14 = mid_px
    mb15 = vol / (spread.abs() + EPS)


    # 4. Market Impact
    price_change = f_px.diff(1)
    rolling_vol_mean = vol.rolling(n, min_periods=n).mean()


    mb16 = price_change / (vol + EPS)
    mb17 = price_change.abs() / (vol + EPS)
    mb18 = price_change / (vol * rolling_std + EPS)
    mb19 = vol / (rolling_vol_mean + EPS)
    mb20 = price_change * vol


    # 5. Microstructure Signals
    hl_span = (h_px - l_px).abs() + EPS
    returns = f_px.pct_change(1)
    rolling_vol_std = vol.rolling(n, min_periods=n).std()


    mb21 = (f_px - o_px) / hl_span
    mb22 = (f_px - l_px) / hl_span
    mb23 = (h_px - f_px) / hl_span
    mb24 = returns * vol
    mb25 = returns / (rolling_vol_std + EPS)


    data = {f"mb{i:02d}": locals()[f"mb{i:02d}"] for i in range(1, 26)}
    out = pd.DataFrame(data, index=f_px.index)
    return sanitize_output(out, idx)


2. tests/test_cat_mb_25.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_mb_25 import build_cat_mb_25  # noqa: E402




def _make_micro_df(n: int = 300, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    spot = close - rng.normal(2.5, 0.8, size=n)
    fair = spot * (1.0 + 0.0002)
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n)
    tick_half = rng.uniform(0.1, 0.5, size=n)
    bid = close - tick_half
    ask = close + tick_half
    volume = rng.integers(500, 5000, size=n).astype(float)
    ratio = rng.uniform(0.2, 0.8, size=n)
    return pd.DataFrame(
        {
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "spot": spot,
            "fair": fair,
            "bid": bid,
            "ask": ask,
            "volume": volume,
            "bid_vol": volume * (1.0 - ratio),
            "ask_vol": volume * ratio,
        }
    )