from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_vt_50(
    returns: pd.Series,
    close: pd.Series | None = None,
    hv: pd.Series | None = None,
    vr06: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Volatility Tail Risk & Regime Transitions (50 equations: vt01 .. vt50).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    r = returns.astype(np.float64)
    idx = index if index is not None else r.index


    if close is None:
        c = (100.0 * (1.0 + r.fillna(0.0)).cumprod()).where(r.notna(), np.nan)
    else:
        c = np.maximum(close.astype(np.float64), EPS)


    hv_s = r.rolling(n, min_periods=n).std() if hv is None else hv.astype(np.float64)
    vr_pct = hv_s.rolling(n, min_periods=n).rank(pct=True) if vr06 is None else vr06.astype(np.float64)


    r_abs = r.abs()
    r_sq = r.pow(2)


    # 1. Extreme Return Risk
    r_abs_q95 = r_abs.rolling(n, min_periods=n).quantile(0.95)
    r_abs_q99 = r_abs.rolling(n, min_periods=n).quantile(0.99)
    r_q05 = r.rolling(n, min_periods=n).quantile(0.05)
    r_q01 = r.rolling(n, min_periods=n).quantile(0.01)
    r_q95 = r.rolling(n, min_periods=n).quantile(0.95)


    vt01 = r_abs_q95
    vt02 = r_abs_q99
    vt03 = r_q05
    vt04 = r_q01
    vt05 = r_q95


    # 2. Value at Risk Proxies
    vt06 = -r_q05
    vt07 = -r_q01
    vt08 = -r.rolling(n, min_periods=n).quantile(0.10)
    vt09 = vt06 / (hv_s.abs() + EPS)
    vt10 = vt07 / (hv_s.abs() + EPS)


    # 3. Expected Shortfall
    vt11 = r.rolling(n, min_periods=n).apply(lambda x: _rolling_es_lower(x, 0.05), raw=True)
    vt12 = r.rolling(n, min_periods=n).apply(lambda x: _rolling_es_lower(x, 0.01), raw=True)
    vt13 = vt11 / (vt06.abs() + EPS)
    vt14 = vt12 / (vt07.abs() + EPS)
    vt15 = vt11 - vt06


    # 4. Tail Shape & Concentration
    r_abs_q50 = r_abs.rolling(n, min_periods=n).quantile(0.50)
    r_abs_q75 = r_abs.rolling(n, min_periods=n).quantile(0.75)


    vt16 = r.rolling(n, min_periods=n).kurt()
    vt17 = r.rolling(n, min_periods=n).skew()
    vt18 = r_abs_q99 / (r_abs_q50 + EPS)
    vt19 = r_abs_q95 / (r_abs_q75 + EPS)
    vt20 = r.clip(upper=0.0).abs().rolling(n, min_periods=n).quantile(0.95)


    # 5. Jump-Risk Proxies
    hv_lag1 = hv_s.shift(1)
    jump_valid = r_abs.notna() & hv_lag1.notna()
    vt21 = _causal_bool_float(r_abs > (3.0 * hv_lag1), jump_valid)


    jump_mask = pd.Series(False, index=r.index, dtype=bool)
    jump_mask.loc[jump_valid] = (vt21.loc[jump_valid] == 1.0).to_numpy()


    vt22 = vt21.rolling(n, min_periods=n).mean()
    vt23 = r_sq.where(jump_mask, 0.0).where(jump_valid).rolling(n, min_periods=n).sum()
    vt24 = vt23 / (r_sq.rolling(n, min_periods=n).sum() + EPS)
    vt25 = (r_abs / (hv_lag1.abs() + EPS)).rolling(n, min_periods=n).max()


    # 6. Downside Tail Risk
    neg_abs = r.clip(upper=0.0).abs()
    neg_mean_n = neg_abs.rolling(n, min_periods=n).mean()
    neg_q95_n = neg_abs.rolling(n, min_periods=n).quantile(0.95)


    vt26 = r.clip(upper=0.0).pow(2).rolling(n, min_periods=n).sum()
    vt27 = np.sqrt((vt26 / float(n)).clip(lower=0.0))
    vt28 = neg_q95_n
    vt29 = neg_mean_n
    vt30 = vt28 / (vt29 + EPS)


    # 7. Drawdown-Conditioned Volatility
    c_max_n = c.rolling(n, min_periods=n).max()
    vt31 = c / (c_max_n + EPS) - 1.0
    vt32 = vt31.rolling(n, min_periods=n).min()


    dd1_valid = vt31.notna() & r.notna()
    dd2_valid = vt31.notna() & r.notna()
    dd1_mask = pd.Series(False, index=r.index, dtype=bool)
    dd2_mask = pd.Series(False, index=r.index, dtype=bool)
    dd1_mask.loc[dd1_valid] = (vt31.loc[dd1_valid] < -0.01).to_numpy()
    dd2_mask.loc[dd2_valid] = (vt31.loc[dd2_valid] < -0.02).to_numpy()


    vt33 = r.where(dd1_mask, 0.0).where(dd1_valid).pow(2).rolling(n, min_periods=n).mean()
    vt34 = r.where(dd2_mask, 0.0).where(dd2_valid).pow(2).rolling(n, min_periods=n).mean()
    vt35 = vt33 / (r_sq.rolling(n, min_periods=n).mean() + EPS)


    # 8. Regime Transition Intensity
    vr_valid = vr_pct.notna()
    hi_reg = _causal_bool_float(vr_pct > 0.80, vr_valid)
    lo_reg = _causal_bool_float(vr_pct < 0.20, vr_valid)


    vt36 = vr_pct.diff(1).abs()
    vt37 = hi_reg.diff(1).abs()
    vt38 = lo_reg.diff(1).abs()
    vt39 = vt36.rolling(n, min_periods=n).mean()
    vt40 = vt36.rolling(n, min_periods=n).sum()


    # 9. Regime Transition Probability Proxies
    vr_lag1 = vr_pct.shift(1)
    both_vr = vr_valid & vr_lag1.notna()


    vt41 = _causal_bool_float(vr_lag1 < 0.20, vr_lag1.notna()).rolling(n, min_periods=n).mean()
    vt42 = _causal_bool_float((vr_lag1 < 0.20) & (vr_pct >= 0.20), both_vr).rolling(
        n, min_periods=n
    ).mean()
    vt43 = _causal_bool_float(vr_lag1 > 0.80, vr_lag1.notna()).rolling(n, min_periods=n).mean()
    vt44 = _causal_bool_float((vr_lag1 > 0.80) & (vr_pct <= 0.80), both_vr).rolling(
        n, min_periods=n
    ).mean()
    vt45 = hi_reg.rolling(n, min_periods=n).mean()


    # 10. Composite Tail & Regime Risk
    vt46 = vt06 * hv_s
    vt47 = vt11 * hv_s
    vt48 = vt22 * vt06
    vt49 = vt24 * vt36
    vt50 = vt35 * vt39


    data = {f"vt{i:02d}": locals()[f"vt{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=r.index)
    return sanitize_output(out, idx)


5. tests/test_cat_vol_vv_av_vf_vt.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_av_50 import build_cat_av_50  # noqa: E402
from cats.cat_vf_50 import build_cat_vf_50  # noqa: E402
from cats.cat_vt_50 import build_cat_vt_50  # noqa: E402
from cats.cat_vv_50 import build_cat_vv_50  # noqa: E402




def _make_vol_suite_df(n: int = 360, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.3, size=n))
    close_s = pd.Series(np.maximum(close, 10.0), name="close")
    ret = np.log(close_s / close_s.shift(1))
    open_ = close_s.shift(1).fillna(close_s)
    high = np.maximum(open_, close_s) + rng.uniform(0.2, 2.0, size=n)
    low = np.maximum(np.minimum(open_, close_s) - rng.uniform(0.2, 2.0, size=n), 1.0)
    hv = ret.rolling(20, min_periods=20).std()
    vr06 = hv.rolling(20, min_periods=20).rank(pct=True)
    return pd.DataFrame(
        {
            "open": open_,
            "high": high,
            "low": low,
            "close": close_s,
            "ret": ret,
            "hv": hv,
            "vr06": vr06,
        }
    )