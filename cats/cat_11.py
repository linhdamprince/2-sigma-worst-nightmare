from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_11(frame: pd.DataFrame) -> pd.DataFrame:
    """
    CAT 11 — MACD / trend (short) (20 equations: eq_221 .. eq_240).
    Không lookahead; EMA luôn adjust=False; dùng helper từ helpers.py; giữ NaN warmup; inf -> NaN.
    """
    h = frame["high"].astype(np.float64)
    l = frame["low"].astype(np.float64)
    c = frame["close"].astype(np.float64)


    ema3 = c.ewm(span=3, adjust=False).mean()
    ema5 = c.ewm(span=5, adjust=False).mean()
    ema7 = c.ewm(span=7, adjust=False).mean()
    ema8 = c.ewm(span=8, adjust=False).mean()
    ema13 = c.ewm(span=13, adjust=False).mean()
    ema21 = c.ewm(span=21, adjust=False).mean()
    ema12 = c.ewm(span=12, adjust=False).mean()
    ema26 = c.ewm(span=26, adjust=False).mean()


    macd_3_7_line = ema3 - ema7
    macd_3_7_signal = macd_3_7_line.ewm(span=3, adjust=False).mean()
    macd_3_7_hist = macd_3_7_line - macd_3_7_signal


    macd_5_13_line = ema5 - ema13
    macd_5_13_signal = macd_5_13_line.ewm(span=5, adjust=False).mean()
    macd_5_13_hist = macd_5_13_line - macd_5_13_signal


    macd_8_21_line = ema8 - ema21
    macd_8_21_signal = macd_8_21_line.ewm(span=5, adjust=False).mean()
    macd_8_21_hist = macd_8_21_line - macd_8_21_signal


    macd_12_26_line = ema12 - ema26
    macd_12_26_signal = macd_12_26_line.ewm(span=9, adjust=False).mean()
    macd_12_26_hist = macd_12_26_line - macd_12_26_signal


    adx_14, plus_di_14, minus_di_14 = _adx_di(h, l, c, 14)
    adx_5, plus_di_5, minus_di_5 = _adx_di(h, l, c, 5)
    _ = (plus_di_5, minus_di_5)


    hist37_mean20 = macd_3_7_hist.rolling(20, min_periods=20).mean()
    hist37_std20 = macd_3_7_hist.rolling(20, min_periods=20).std()


    hist37_mean60 = macd_3_7_hist.rolling(60, min_periods=60).mean()
    hist37_std60 = macd_3_7_hist.rolling(60, min_periods=60).std()


    aroon_up_5 = _aroon_up(h, 5)
    aroon_dn_5 = _aroon_dn(l, 5)
    aroon_osc_5 = aroon_up_5 - aroon_dn_5


    eq_221 = macd_3_7_line
    eq_222 = macd_3_7_signal
    eq_223 = macd_3_7_hist
    eq_224 = macd_5_13_line
    eq_225 = macd_5_13_hist
    eq_226 = macd_8_21_line
    eq_227 = macd_8_21_hist
    eq_228 = macd_12_26_hist
    eq_229 = (macd_3_7_hist - hist37_mean20) / (hist37_std20 + EPS)
    eq_230 = (macd_3_7_hist - hist37_mean60) / (hist37_std60 + EPS)
    eq_231 = np.sign(macd_5_13_hist).diff()
    eq_232 = adx_14
    eq_233 = adx_5
    eq_234 = plus_di_14
    eq_235 = minus_di_14
    eq_236 = plus_di_14 - minus_di_14
    eq_237 = aroon_osc_5
    eq_238 = _aroon_up(h, 14)
    eq_239 = aroon_osc_5
    eq_240 = _choppiness(h, l, c, 14)


    out = pd.DataFrame(
        {
            "eq_221": eq_221,
            "eq_222": eq_222,
            "eq_223": eq_223,
            "eq_224": eq_224,
            "eq_225": eq_225,
            "eq_226": eq_226,
            "eq_227": eq_227,
            "eq_228": eq_228,
            "eq_229": eq_229,
            "eq_230": eq_230,
            "eq_231": eq_231,
            "eq_232": eq_232,
            "eq_233": eq_233,
            "eq_234": eq_234,
            "eq_235": eq_235,
            "eq_236": eq_236,
            "eq_237": eq_237,
            "eq_238": eq_238,
            "eq_239": eq_239,
            "eq_240": eq_240,
        },
        index=frame.index,
    )
    return sanitize_output(out, frame.index)
2. tests/test_cat_11.py
Python
from __future__ import annotations


from pathlib import Path
import sys


import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from cats.cat_11 import build_cat_11  # noqa: E402


FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "golden_ohlcv.csv"




def _make_synthetic_vn30f(n_bars: int = 1000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2026-01-05", periods=(n_bars // 51) + 2)
    timestamps = []
    for d in dates:
        morning = pd.date_range(f"{d.date()} 09:00:00", periods=30, freq="5min")
        afternoon = pd.date_range(f"{d.date()} 13:00:00", periods=21, freq="5min")
        timestamps.extend(morning)
        timestamps.extend(afternoon)
    timestamps = timestamps[:n_bars]


    steps = rng.normal(loc=0.0, scale=1.5, size=n_bars)
    close = 1300.0 + np.cumsum(steps)
    open_ = np.roll(close, 1)
    open_[0] = 1300.0
    spread_up = rng.uniform(0.2, 2.5, size=n_bars)
    spread_dn = rng.uniform(0.2, 2.5, size=n_bars)
    high = np.maximum(open_, close) + spread_up
    low = np.minimum(open_, close) - spread_dn
    volume = rng.integers(500, 5000, size=n_bars).astype(float)


    return pd.DataFrame(
        {
            "datetime": timestamps,
            "open": open_,
            "high": high,
            "low": low,
            "close": close,
            "volume": volume,
        }
    )