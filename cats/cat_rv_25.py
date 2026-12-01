from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_rv_25(
    close: pd.Series,
    returns: pd.Series | None = None,
    session_id: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Realized Volatility & Intraday Variance (25 equations: rv01 .. rv25).
    Không lookahead; EWM adjust=False; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    idx = index if index is not None else c.index


    if returns is None:
        c_safe = np.maximum(c, EPS)
        r = np.log(c_safe / np.maximum(c_safe.shift(1), EPS))
        if session_id is not None:
            same_sess = session_id.astype(str) == session_id.shift(1).astype(str)
            r = r.where(same_sess, np.nan)
    else:
        r = returns.astype(np.float64)


    r_sq = r.pow(2)
    r_abs = r.abs()


    # 1. Realized Variance
    rv01 = r_sq.rolling(n, min_periods=n).sum()
    rv02 = np.sqrt(rv01.clip(lower=0.0))
    rv03 = r_sq.rolling(n, min_periods=n).mean()
    rv04 = r_sq.ewm(span=n, adjust=False).mean()
    rv05 = rv01 / float(n)


    # 2. Realized Standard Deviation
    rv06 = np.sqrt(rv01.clip(lower=0.0))
    rv07 = np.sqrt(rv03.clip(lower=0.0))
    rv08 = np.sqrt(rv04.clip(lower=0.0))
    rv09 = rv06 / (c.abs() + EPS)
    rv10 = rv06 * np.sqrt(12.0)


    # 3. Bipower Variation
    rv11 = (r_abs * r_abs.shift(1)).rolling(n, min_periods=n).sum()
    rv12 = (np.pi / 2.0) * rv11
    rv13 = np.sqrt(rv12.clip(lower=0.0))
    rv14 = rv01 - rv12
    rv15 = (rv14 / (rv01 + EPS)).clip(lower=0.0)


    # 4. Realized Quarticity
    r4_sum = r.pow(4).rolling(n, min_periods=n).sum()
    rv16 = r4_sum
    rv17 = (float(n) / 3.0) * r4_sum
    rv18 = rv16 / (rv01.pow(2) + EPS)
    rv19 = np.sqrt(rv16.clip(lower=0.0))
    rv20 = rv16 / (rv01 + EPS)


    # 5. Intraday Variance Dynamics
    rv01_mean = rv01.rolling(n, min_periods=n).mean()
    rv01_std = rv01.rolling(n, min_periods=n).std()


    rv21 = rv01.diff(1)
    rv22 = rv01.pct_change(1)
    rv23 = rv01 / (rv01_mean + EPS)
    rv24 = (rv01 - rv01_mean) / (rv01_std + EPS)
    rv25 = rv01.ewm(span=n, adjust=False).mean()


    data = {f"rv{i:02d}": locals()[f"rv{i:02d}"] for i in range(1, 26)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)


3. cats/cat_rb_25.py
Python

from __future__ import annotations


import numpy as np
import pandas as pd


from helpers import EPS, sanitize_output