from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_rb_25(
    open_: pd.Series,
    high: pd.Series,
    low: pd.Series,
    close: pd.Series,
    session_id: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Range-Based Volatility Estimators (25 equations: rb01 .. rb25).
    Không lookahead; EWM adjust=False; tách ranh giới phiên nếu có session_id; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    o = np.maximum(open_.astype(np.float64), EPS)
    h = np.maximum(high.astype(np.float64), EPS)
    l = np.maximum(low.astype(np.float64), EPS)
    c = np.maximum(close.astype(np.float64), EPS)
    idx = index if index is not None else c.index


    if session_id is not None:
        same_sess = session_id.astype(str) == session_id.shift(1).astype(str)
    else:
        same_sess = pd.Series(True, index=c.index, dtype=bool)


    log_hl = np.log(np.maximum(h / np.maximum(l, EPS), EPS))
    hl_diff = (h - l).abs()


    # 1. High-Low Range
    rb01 = log_hl
    rb02 = hl_diff / (c + EPS)
    rb03 = hl_diff.rolling(n, min_periods=n).mean()
    rb04 = hl_diff.rolling(n, min_periods=n).std()
    rb05 = hl_diff.rolling(n, min_periods=n).max()


    # 2. Parkinson Estimator
    rb06 = log_hl.pow(2) / (4.0 * np.log(2.0))
    rb07 = rb06.rolling(n, min_periods=n).mean()
    rb08 = np.sqrt(rb07.clip(lower=0.0))
    rb09 = rb07 * float(n)
    rb10 = rb07 / (rb07.rolling(n, min_periods=n).mean() + EPS)


    # 3. Garman-Klass Estimator
    log_co = np.log(np.maximum(c / o, EPS))
    gk_coeff = 2.0 * np.log(2.0) - 1.0
    rb11 = 0.5 * log_hl.pow(2) - gk_coeff * log_co.pow(2)
    rb12 = rb11.rolling(n, min_periods=n).mean()
    rb13 = np.sqrt(rb12.clip(lower=0.0))
    rb14 = rb12 / (rb12.rolling(n, min_periods=n).std() + EPS)
    rb15 = rb12.ewm(span=n, adjust=False).mean()


    # 4. Rogers-Satchell Estimator
    log_hc = np.log(np.maximum(h / c, EPS))
    log_ho = np.log(np.maximum(h / o, EPS))
    log_lc = np.log(np.maximum(l / c, EPS))
    log_lo = np.log(np.maximum(l / o, EPS))
    rs_inst = log_hc * log_ho + log_lc * log_lo


    rb16 = log_hc * log_ho
    rb17 = log_lc * log_lo
    rb18 = rs_inst.rolling(n, min_periods=n).mean()
    rb19 = np.sqrt(rb18.clip(lower=0.0))
    rb20 = rb18 / (rb18.rolling(n, min_periods=n).mean() + EPS)


    # 5. Opening Gap & Intraday Session Range (ngắt tại ranh giới phiên nếu có session_id)
    prev_c = c.shift(1).where(same_sess, np.nan)
    rb21 = np.log(np.maximum(o / np.maximum(prev_c, EPS), EPS))
    rb21 = rb21.where(prev_c.notna(), np.nan)
    rb22 = rb21.pow(2)
    rb23 = rb21.abs().rolling(n, min_periods=n).mean()
    rb24 = rb21.pow(2).rolling(n, min_periods=n).sum()
    rb25 = rb21.rolling(n, min_periods=n).std()


    data = {f"rb{i:02d}": locals()[f"rb{i:02d}"] for i in range(1, 26)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


4. tests/test_cat_vol_hv_rv_rb.py
Python

from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_hv_40 import build_cat_hv_40  # noqa: E402
from cats.cat_rb_25 import build_cat_rb_25  # noqa: E402
from cats.cat_rv_25 import build_cat_rv_25  # noqa: E402




def _make_ohlc_sessions(n: int = 300, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    close = 1300.0 + np.cumsum(rng.normal(0.0, 1.2, size=n))
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    high = np.maximum(open_, close) + rng.uniform(0.2, 2.0, size=n)
    low = np.maximum(np.minimum(open_, close) - rng.uniform(0.2, 2.0, size=n), 1.0)
    sessions = np.repeat(np.arange(1, 16), n // 15 + 1)[:n]
    return pd.DataFrame(
        {
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "session_id": sessions,
        }
    )