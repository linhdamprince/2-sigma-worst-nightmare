from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vc_50(
    close: pd.Series,
    volume: pd.Series,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    returns: pd.Series | None = None,
    buy_volume: pd.Series | None = None,
    sell_volume: pd.Series | None = None,
    n: int = 20,
    threshold: float = 0.5,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volume & Flow Confirmation (50 equations: vc01 .. vc50).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    v = volume.astype(np.float64)
    h = c.astype(np.float64) if high is None else high.astype(np.float64)
    l = c.astype(np.float64) if low is None else low.astype(np.float64)
    r = c.pct_change(1) if returns is None else returns.astype(np.float64)
    idx = index if index is not None else c.index


    if buy_volume is None or sell_volume is None:
        rng_hl = (h - l).abs()
        clv = ((c - l) / (rng_hl + EPS)).clip(lower=0.0, upper=1.0)
        b_vol = (v * clv) if buy_volume is None else buy_volume.astype(np.float64)
        s_vol = (v * (1.0 - clv)) if sell_volume is None else sell_volume.astype(np.float64)
    else:
        b_vol = buy_volume.astype(np.float64)
        s_vol = sell_volume.astype(np.float64)


    v_mean_n = v.rolling(n, min_periods=n).mean()
    v_std_n = v.rolling(n, min_periods=n).std()
    v_pct_n = v.rolling(n, min_periods=n).rank(pct=True)
    v_change = v.diff(1)


    rel_vol = v / (v_mean_n + EPS)
    vol_z = (v - v_mean_n) / (v_std_n + EPS)
    vol_ratio = v / (v.shift(1).abs() + EPS)


    delta = b_vol - s_vol
    signed_vol = delta
    cum_delta = delta.cumsum()
    vol_imb = delta / ((b_vol + s_vol).abs() + EPS)
    norm_signed_vol = delta / (v_mean_n + EPS)
    flow_mom = delta.diff(1)
    flow_strength = delta.rolling(n, min_periods=n).mean() / (
        delta.abs().rolling(n, min_periods=n).mean() + EPS
    )
    vol_intensity = v * r.abs()


    hh_prev = h.rolling(n, min_periods=n).max().shift(1)
    ll_prev = l.rolling(n, min_periods=n).min().shift(1)
    br_valid = c.notna() & hh_prev.notna() & ll_prev.notna()
    breakout_up = _causal_bool_float(c > hh_prev, br_valid)
    breakout_dn = _causal_bool_float(c < ll_prev, br_valid)
    breakout_sig = ((breakout_up > 0.0) | (breakout_dn > 0.0)).astype(np.float64)
    breakout_sig = breakout_sig.where(br_valid)


    p_dir = _causal_sign(r)
    v_dir = _causal_sign(v_change)


    # 1. Breakout Confirmation
    vc01 = breakout_sig * rel_vol
    vc02 = breakout_sig * vol_z
    vc03 = breakout_sig * vol_ratio
    vc04 = breakout_sig * v_pct_n
    vc05 = breakout_sig * signed_vol


    # 2. Directional Confirmation
    vc06 = p_dir * v_dir
    vc07 = p_dir * vol_imb
    vc08 = p_dir * cum_delta
    vc09 = p_dir * signed_vol
    vc10 = p_dir * flow_mom


    # 3. Volume Confirmation Strength
    vc11 = vol_z.abs() * r.abs()
    vc12 = rel_vol * r.abs()
    vc13 = vol_imb * p_dir
    vc14 = cum_delta * p_dir
    vc15 = flow_strength * vol_intensity


    # 4. Price-Volume Agreement
    vc16 = r.rolling(n, min_periods=n).corr(v_change)
    vc17 = r.rolling(n, min_periods=n).corr(signed_vol)
    vc18 = r.rolling(n, min_periods=n).corr(vol_imb)
    vc19 = r.rolling(n, min_periods=n).corr(cum_delta)
    vc20 = p_dir.rolling(n, min_periods=n).corr(flow_mom)


    # 5. False Breakout Detection
    vol_conf = (0.5 * (v_pct_n.clip(0.0, 1.0) + flow_strength.abs().clip(0.0, 1.0)))
    dir_agree = (0.5 * (1.0 + (p_dir * _causal_sign(delta)).fillna(0.0))).where(
        p_dir.notna() & delta.notna()
    )
    hl_safe = (h - l).abs() + EPS
    upper_wick = (h - np.maximum(c, c.shift(1).fillna(c))).clip(lower=0.0) / hl_safe
    lower_wick = (np.minimum(c, c.shift(1).fillna(c)) - l).clip(lower=0.0) / hl_safe
    price_rejection = np.where(breakout_up > 0.0, upper_wick, np.where(breakout_dn > 0.0, lower_wick, 0.0))
    price_rejection = pd.Series(price_rejection, index=c.index, dtype=np.float64).where(br_valid)


    low_vol_flag = _causal_bool_float(v < v_mean_n, v.notna() & v_mean_n.notna())


    vc21 = breakout_sig * (1.0 - vol_conf)
    vc22 = breakout_sig * (1.0 - v_pct_n)
    vc23 = breakout_sig * (1.0 - flow_strength)
    vc24 = breakout_sig * (1.0 - dir_agree)
    vc25 = breakout_sig * price_rejection * low_vol_flag


    # 6. Confirmation Persistence
    vc_valid = vol_conf.notna()
    da_valid = dir_agree.notna()


    vc26 = vol_conf.rolling(n, min_periods=n).mean()
    vc27 = dir_agree.rolling(n, min_periods=n).mean()
    vc28 = flow_strength.rolling(n, min_periods=n).mean()
    vc29 = _causal_bool_float(vol_conf > threshold, vc_valid).rolling(n, min_periods=n).mean()
    vc30 = _causal_bool_float(dir_agree > threshold, da_valid).rolling(n, min_periods=n).mean()


    # 7. Confirmation Acceleration
    vc31 = vol_conf.diff(1)
    vc32 = flow_strength.diff(1)
    vc33 = dir_agree.diff(1)
    vc34 = vol_conf.diff(1).rolling(n, min_periods=n).mean()
    vc35 = flow_strength.diff(1).rolling(n, min_periods=n).mean()


    # 8. Confirmation Divergence
    p_mom = c.diff(n)
    v_mom = v.diff(n)
    p_trend = r.rolling(n, min_periods=n).mean() / (r.rolling(n, min_periods=n).std() + EPS)
    f_trend = delta.rolling(n, min_periods=n).mean() / (delta.rolling(n, min_periods=n).std() + EPS)


    vc36 = p_mom - v_mom
    vc37 = p_mom - flow_mom
    vc38 = p_dir - v_dir
    vc39 = r - norm_signed_vol
    vc40 = p_trend - f_trend


    # 9. Composite Reliability
    flow_persist = _causal_bool_float(
        _causal_sign(delta) == _causal_sign(delta.shift(1)),
        delta.notna() & delta.shift(1).notna(),
    ).rolling(n, min_periods=n).mean()


    vc41 = (rel_vol + vol_imb + flow_strength) / 3.0
    vc42 = 0.5 * (vol_conf + dir_agree)
    vc43 = vol_conf * dir_agree
    vc44 = vol_conf * flow_persist
    vc45 = dir_agree * flow_persist


    # 10. Probabilistic Confirmation (nhân quả hoàn toàn trên cửa sổ quá khứ)
    bull_vol_sig = _causal_bool_float((delta > 0.0) & (rel_vol > 1.0), delta.notna() & rel_vol.notna())
    bear_vol_sig = _causal_bool_float((delta < 0.0) & (rel_vol > 1.0), delta.notna() & rel_vol.notna())
    hi_vol_sig = _causal_bool_float(rel_vol > 1.0, rel_vol.notna())
    vol_div_sig = _causal_bool_float(
        (p_dir * _causal_sign(delta)) < 0.0,
        p_dir.notna() & delta.notna(),
    )
    conf_sig = _causal_bool_float(vol_conf > threshold, vc_valid)


    r_next_gt0 = r > 0.0
    r_next_lt0 = r < 0.0
    breakout_win = (
        _causal_bool_float(c > hh_prev.shift(1), c.notna() & hh_prev.shift(1).notna())
        + _causal_bool_float(c < ll_prev.shift(1), c.notna() & ll_prev.shift(1).notna())
    ) > 0.0
    reversal_win = (_causal_sign(r) * _causal_sign(r.shift(1))) < 0.0
    same_dir_win = (_causal_sign(r) * _causal_sign(delta.shift(1))) > 0.0


    vc46 = _rolling_cond_prob_lagged(bull_vol_sig.shift(1), r_next_gt0, n)
    vc47 = _rolling_cond_prob_lagged(bear_vol_sig.shift(1), r_next_lt0, n)
    vc48 = _rolling_cond_prob_lagged(hi_vol_sig.shift(1), breakout_win, n)
    vc49 = _rolling_cond_prob_lagged(vol_div_sig.shift(1), reversal_win, n)
    vc50 = _rolling_cond_prob_lagged(conf_sig.shift(1), same_dir_win, n)


    data = {f"vc{i:02d}": locals()[f"vc{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


4. tests/test_cat_vc_50.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_vc_50 import build_cat_vc_50  # noqa: E402




def _make_vc_df(n: int = 350, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.4, size=n))
    high = close + rng.uniform(0.2, 2.0, size=n)
    low = close - rng.uniform(0.2, 2.0, size=n)
    volume = rng.integers(500, 5000, size=n).astype(float)
    buy_r = rng.uniform(0.2, 0.8, size=n)
    b_vol = volume * buy_r
    s_vol = volume * (1.0 - buy_r)
    return pd.DataFrame(
        {
            "close": close,
            "high": high,
            "low": low,
            "volume": volume,
            "b_vol": b_vol,
            "s_vol": s_vol,
        }
    )