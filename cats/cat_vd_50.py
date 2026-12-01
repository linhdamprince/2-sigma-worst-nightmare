from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vd_50(
    close: pd.Series,
    volume: pd.Series,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    returns: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volume Divergence (50 equations: vd01 .. vd50).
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


    v_pct1 = v.pct_change(1)
    price_change = c.diff(1)
    volume_change = v.diff(1)


    price_momentum = c.diff(n)
    volume_momentum = v.diff(n)


    r_mean_n = r.rolling(n, min_periods=n).mean()
    r_std_n = r.rolling(n, min_periods=n).std()
    v_pct_mean_n = v_pct1.rolling(n, min_periods=n).mean()
    v_pct_std_n = v_pct1.rolling(n, min_periods=n).std()


    price_trend_strength = r_mean_n / (r_std_n + EPS)
    volume_trend_strength = v_pct_mean_n / (v_pct_std_n + EPS)


    price_direction = _causal_sign(price_change)
    volume_direction = _causal_sign(volume_change)


    # 1. Basic Price-Volume Divergence
    vd01 = r - v_pct1
    vd02 = r_mean_n - v_pct_mean_n
    vd03 = r / (v_pct1.abs() + EPS)
    vd04 = r.rolling(n, min_periods=n).sum() - v_pct1.rolling(n, min_periods=n).sum()
    vd05 = price_change - volume_change
    vd06 = price_momentum - volume_momentum
    vd07 = price_trend_strength - volume_trend_strength
    vd08 = price_direction * (-volume_direction)
    vd09 = r.rolling(n, min_periods=n).corr(v_pct1)
    vd10 = r.rolling(n, min_periods=n).cov(v_pct1)


    # 2. Bullish Volume Divergence
    l_lag_n = l.shift(n)
    v_lag_n = v.shift(n)
    ll_n_prev = l.rolling(n, min_periods=n).min().shift(1)
    v_mean_n = v.rolling(n, min_periods=n).mean()


    hh_c_n = c.rolling(n, min_periods=n).max()
    price_drawdown = (c - hh_c_n) / (hh_c_n.abs() + EPS)
    hh_v_n = v.rolling(n, min_periods=n).max()
    volume_drawdown = (v - hh_v_n) / (hh_v_n.abs() + EPS)


    downside_returns = r.clip(upper=0.0)
    upside_returns = r.clip(lower=0.0)
    downside_volume = v.where(r < 0.0, 0.0)
    upside_volume = v.where(r > 0.0, 0.0)


    c_lag_n = c.shift(n)


    bullish_reversal_strength = downside_returns.abs() / (r_std_n + EPS)
    downside_volume_pressure = downside_volume / (v_mean_n + EPS)


    price_low_pos = (c - ll_n_prev) / ((hh_c_n - ll_n_prev).abs() + EPS)
    volume_low_pos = v / (v_mean_n + EPS)
    price_low_divergence_score = -price_low_pos
    volume_low_divergence_score = -volume_low_pos


    vd11 = _causal_bool_float(l < l_lag_n, l.notna() & l_lag_n.notna()) * _causal_bool_float(
        v < v_lag_n, v.notna() & v_lag_n.notna()
    )
    vd12 = _causal_bool_float(l < ll_n_prev, l.notna() & ll_n_prev.notna()) * _causal_bool_float(
        v < v_mean_n, v.notna() & v_mean_n.notna()
    )
    vd13 = _causal_bool_float(price_momentum < 0.0, price_momentum.notna()) * _causal_bool_float(
        volume_momentum > 0.0, volume_momentum.notna()
    )
    vd14 = _causal_bool_float(r < 0.0, r.notna()) * _causal_bool_float(
        v_pct1 > 0.0, v_pct1.notna()
    )
    vd15 = _causal_bool_float(
        price_drawdown < price_drawdown.shift(n),
        price_drawdown.notna() & price_drawdown.shift(n).notna(),
    ) * _causal_bool_float(
        volume_drawdown > volume_drawdown.shift(n),
        volume_drawdown.notna() & volume_drawdown.shift(n).notna(),
    )
    vd16 = downside_returns.abs() / (downside_volume + EPS)
    vd17 = downside_volume.rolling(n, min_periods=n).mean() / (v_mean_n + EPS)
    vd18 = _causal_bool_float(c < c_lag_n, c.notna() & c_lag_n.notna()) * _causal_bool_float(
        v > v_lag_n, v.notna() & v_lag_n.notna()
    )
    vd19 = bullish_reversal_strength - downside_volume_pressure
    vd20 = price_low_divergence_score - volume_low_divergence_score


    # 3. Bearish Volume Divergence
    h_lag_n = h.shift(n)
    hh_n_prev = h.rolling(n, min_periods=n).max().shift(1)
    ll_c_n = c.rolling(n, min_periods=n).min()
    price_rally = (c - ll_c_n) / (ll_c_n.abs() + EPS)
    ll_v_n = v.rolling(n, min_periods=n).min()
    volume_rally = (v - ll_v_n) / (ll_v_n.abs() + EPS)


    bearish_reversal_strength = upside_returns.abs() / (r_std_n + EPS)
    upside_volume_pressure = upside_volume / (v_mean_n + EPS)


    price_high_pos = (hh_n_prev - c) / ((hh_n_prev - ll_c_n).abs() + EPS)
    volume_high_pos = v / (v_mean_n + EPS)
    price_high_divergence_score = price_high_pos
    volume_high_divergence_score = -volume_high_pos


    vd21 = _causal_bool_float(h > h_lag_n, h.notna() & h_lag_n.notna()) * _causal_bool_float(
        v < v_lag_n, v.notna() & v_lag_n.notna()
    )
    vd22 = _causal_bool_float(h > hh_n_prev, h.notna() & hh_n_prev.notna()) * _causal_bool_float(
        v < v_mean_n, v.notna() & v_mean_n.notna()
    )
    vd23 = _causal_bool_float(price_momentum > 0.0, price_momentum.notna()) * _causal_bool_float(
        volume_momentum < 0.0, volume_momentum.notna()
    )
    vd24 = _causal_bool_float(r > 0.0, r.notna()) * _causal_bool_float(
        v_pct1 < 0.0, v_pct1.notna()
    )
    vd25 = _causal_bool_float(
        price_rally > price_rally.shift(n),
        price_rally.notna() & price_rally.shift(n).notna(),
    ) * _causal_bool_float(
        volume_rally < volume_rally.shift(n),
        volume_rally.notna() & volume_rally.shift(n).notna(),
    )
    vd26 = upside_returns / (upside_volume + EPS)
    vd27 = upside_volume.rolling(n, min_periods=n).mean() / (v_mean_n + EPS)
    vd28 = _causal_bool_float(c > c_lag_n, c.notna() & c_lag_n.notna()) * _causal_bool_float(
        v < v_lag_n, v.notna() & v_lag_n.notna()
    )
    vd29 = bearish_reversal_strength - upside_volume_pressure
    vd30 = price_high_divergence_score - volume_high_divergence_score


    # 4. Volume Exhaustion Divergence
    v_max_n = v.rolling(n, min_periods=n).max()
    v_std_n = v.rolling(n, min_periods=n).std()
    relative_volume = v / (v_mean_n + EPS)


    price_acceleration = price_momentum.diff(1)
    volume_acceleration = volume_momentum.diff(1)


    price_efficiency = price_change.abs() / ((h - l).abs() + EPS)
    volume_efficiency = volume_change.abs() / (v_mean_n + EPS)


    price_extension = (c - c.rolling(n, min_periods=n).mean()) / (c.rolling(n, min_periods=n).std() + EPS)


    vd31 = v_max_n / (v_mean_n + EPS)
    vd32 = r.abs() / (v + EPS)
    vd33 = price_momentum / (volume_momentum.abs() + EPS)
    vd34 = v_std_n / (v_mean_n + EPS)
    vd35 = price_trend_strength / (volume_trend_strength.abs() + EPS)
    vd36 = downside_volume / (downside_returns.abs() + EPS)
    vd37 = upside_volume / (upside_returns.abs() + EPS)
    vd38 = volume_acceleration - price_acceleration
    vd39 = price_efficiency - volume_efficiency
    vd40 = price_extension * (1.0 - relative_volume)


    # 5. Advanced Divergence & Statistical Signals
    rank_pm = price_momentum.rolling(n, min_periods=n).rank(pct=True)
    rank_vm = volume_momentum.rolling(n, min_periods=n).rank(pct=True)


    z_pm = _rolling_zscore(price_momentum, n)
    z_vm = _rolling_zscore(volume_momentum, n)


    q_pc = price_change.rolling(n, min_periods=n).quantile(0.5)
    q_vc = volume_change.rolling(n, min_periods=n).quantile(0.5)


    abs_pc = price_change.abs()
    sgn_pc = _causal_sign(price_change)


    divergence_strength = (z_pm - z_vm).abs()
    divergence_persistence = _causal_bool_float(
        _causal_sign(z_pm - z_vm) == _causal_sign((z_pm - z_vm).shift(1)),
        (z_pm - z_vm).notna() & (z_pm - z_vm).shift(1).notna(),
    ).rolling(n, min_periods=n).mean()


    vd41 = price_momentum.rolling(n, min_periods=n).corr(volume_momentum)
    vd42 = price_change.rolling(n, min_periods=n).corr(volume_change)
    vd43 = _rolling_beta(price_change, volume_change, n)
    vd44 = rank_pm - rank_vm
    vd45 = z_pm - z_vm
    vd46 = q_pc - q_vc
    vd47 = price_change.rolling(n, min_periods=n).cov(volume_change)
    vd48 = abs_pc.rolling(n, min_periods=n).corr(volume_change)
    vd49 = sgn_pc.rolling(n, min_periods=n).corr(volume_change)
    vd50 = divergence_strength * divergence_persistence


    data = {f"vd{i:02d}": locals()[f"vd{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)
from __future__ import annotations


import numpy as np
import pandas as pd


from helpers import EPS, sanitize_output




def _causal_bool_float(cond: pd.Series, valid: pd.Series) -> pd.Series:
    """Trả về 1.0/0.0 khi valid=True, giữ NaN khi thiếu dữ liệu warmup."""
    out = pd.Series(np.nan, index=cond.index, dtype=np.float64)
    out.loc[valid] = cond.loc[valid].astype(np.float64)
    return out