from __future__ import annotations

import numpy as np
import pandas as pd

EPS = 1e-9


def sanitize_output(df: pd.DataFrame, index: pd.Index) -> pd.DataFrame:
    """
    Chuyển inf/-inf thành NaN và đảm bảo index đúng.
    """
    df = df.replace([np.inf, -np.inf], np.nan)
    df.index = index
    return df


def _atr(h: pd.Series, l: pd.Series, c: pd.Series, n: int = 14) -> pd.Series:
    """Average True Range helper."""
    tr1 = h - l
    tr2 = (h - c.shift(1)).abs()
    tr3 = (l - c.shift(1)).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=n).mean()


def _rsi(p: pd.Series, n: int = 14) -> pd.Series:
    """RSI helper."""
    delta = p.diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(n, min_periods=n).mean()
    avg_loss = loss.rolling(n, min_periods=n).mean()
    rs = avg_gain / (avg_loss + EPS)
    return 100 - (100 / (1 + rs))


def _linreg_slope(s: pd.Series, n: int = 20) -> pd.Series:
    """Linear regression slope helper."""
    def slope_func(x):
        if len(x) < n:
            return np.nan
        y = x
        x_idx = np.arange(len(y))
        valid = ~np.isnan(y)
        if valid.sum() < 2:
            return np.nan
        xv = x_idx[valid]
        yv = y[valid]
        slope = np.polyfit(xv, yv, 1)[0]
        return slope
    return s.rolling(n, min_periods=n).apply(slope_func, raw=True)


def _adx_di(h: pd.Series, l: pd.Series, c: pd.Series, n: int = 14):
    """ADX DI helper - returns (adx, plus_di, minus_di)."""
    tr1 = h - l
    tr2 = (h - c.shift(1)).abs()
    tr3 = (l - c.shift(1)).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    atr = tr.rolling(n, min_periods=n).mean()
    
    high_diff = h - h.shift(1)
    low_diff = l.shift(1) - l
    plus_dm = pd.Series(np.where((high_diff > low_diff) & (high_diff > 0), high_diff, 0), index=h.index)
    minus_dm = pd.Series(np.where((low_diff > high_diff) & (low_diff > 0), low_diff, 0), index=h.index)
    
    plus_di = 100 * (plus_dm.rolling(n, min_periods=n).mean() / (atr + EPS))
    minus_di = 100 * (minus_dm.rolling(n, min_periods=n).mean() / (atr + EPS))
    
    dx = 100 * (plus_di - minus_di).abs() / (plus_di + minus_di + EPS)
    adx = dx.rolling(n, min_periods=n).mean()
    
    return adx, plus_di, minus_di


def _aroon_up(h: pd.Series, n: int = 14) -> pd.Series:
    """Aroon Up helper."""
    def aroon_up_func(x):
        if len(x) < n:
            return np.nan
        highest_idx = np.argmax(x)
        return 100 * (n - highest_idx) / n
    return h.rolling(n, min_periods=n).apply(aroon_up_func, raw=True)


def _aroon_dn(l: pd.Series, n: int = 14) -> pd.Series:
    """Aroon Down helper."""
    def aroon_dn_func(x):
        if len(x) < n:
            return np.nan
        lowest_idx = np.argmin(x)
        return 100 * (n - lowest_idx) / n
    return l.rolling(n, min_periods=n).apply(aroon_dn_func, raw=True)


def _choppiness(h: pd.Series, l: pd.Series, c: pd.Series, n: int = 14) -> pd.Series:
    """Choppiness index helper."""
    atr = _atr(h, l, c, n)
    sum_hl = (h - l).rolling(n, min_periods=n).sum()
    n_val = 14 if not isinstance(n, int) else n
    log_val = np.log10(sum_hl / (atr * n_val + EPS))
    choppiness = 100 * log_val / np.log10(n_val)
    return choppiness


def _linreg_r2(s: pd.Series, n: int = 20) -> pd.Series:
    """Linear regression R2 helper (stub)."""
    return pd.Series(np.nan, index=s.index)


def _linreg_value(s: pd.Series, n: int = 20) -> pd.Series:
    """Linear regression value helper (stub)."""
    return pd.Series(np.nan, index=s.index)
