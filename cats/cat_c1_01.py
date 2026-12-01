"""
C1-01 Volume Velocity - 25 equations for 5-minute prediction
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def clean_volume(volume):
    v = pd.to_numeric(volume, errors="coerce")
    if not isinstance(v, pd.Series):
        v = pd.Series(v)
    v = v.astype("float64")
    return v.where(np.isfinite(v) & (v >= 0))

def finite(series):
    return series.replace([np.inf, -np.inf], np.nan)

def mad_value(values):
    values = np.asarray(values, dtype=float)
    if not np.isfinite(values).all():
        return np.nan
    median = np.median(values)
    return np.median(np.abs(values - median))

def theil_sen_slope(values):
    values = np.asarray(values, dtype=float)
    if not np.isfinite(values).all():
        return np.nan
    n = len(values)
    slopes = []
    for i in range(n):
        for j in range(i + 1, n):
            slopes.append((values[j] - values[i]) / (j - i))
    return float(np.median(slopes))

def ols_slope(values):
    values = np.asarray(values, dtype=float)
    if not np.isfinite(values).all():
        return np.nan
    x = np.arange(len(values), dtype=float)
    xc = x - x.mean()
    yc = values - values.mean()
    denominator = np.dot(xc, xc)
    if denominator <= EPS:
        return np.nan
    return float(np.dot(xc, yc) / denominator)

def weighted_slope(values):
    values = np.asarray(values, dtype=float)
    if not np.isfinite(values).all():
        return np.nan
    x = np.arange(len(values), dtype=float)
    w = np.exp(-np.log(2) * (x[-1] - x) / 2.0)
    x_mean = np.average(x, weights=w)
    y_mean = np.average(values, weights=w)
    xc = x - x_mean
    yc = values - y_mean
    denominator = np.sum(w * xc ** 2)
    if denominator <= EPS:
        return np.nan
    return float(np.sum(w * xc * yc) / denominator)

def last_midrank(values):
    values = np.asarray(values, dtype=float)
    if not np.isfinite(values[-1]):
        return np.nan
    reference = values[:-1]
    reference = reference[np.isfinite(reference)]
    if len(reference) == 0:
        return np.nan
    current = values[-1]
    less = np.sum(reference < current)
    equal = np.sum(reference == current)
    percentile = (less + 0.5 * equal) / len(reference)
    return float(2.0 * percentile - 1.0)

def build_c1_01(frame: pd.DataFrame) -> pd.DataFrame:
    v = clean_volume(frame["volume"])
    
    out = pd.DataFrame(index=frame.index)
    
    # Family 1: Fundamental volume velocity
    out["c1_01_001"] = finite(v.diff(1))
    
    dv = v.diff(1)
    out["c1_01_002"] = finite(dv / v.shift(1).clip(lower=1.0))
    
    log_volume = np.log1p(v)
    out["c1_01_003"] = finite(log_volume.diff(1))
    
    previous = v.shift(1)
    out["c1_01_004"] = finite(2.0 * (v - previous) / (v + previous + EPS))
    
    baseline = v.shift(1).rolling(10, min_periods=5).median()
    out["c1_01_005"] = finite(dv / baseline.clip(lower=1.0))
    
    # Family 2: Statistical velocity estimation
    past = dv.shift(1)
    mean = past.rolling(20, min_periods=8).mean()
    std = past.rolling(20, min_periods=8).std(ddof=0)
    out["c1_01_006"] = finite((dv - mean) / std.clip(lower=1.0))
    
    median = past.rolling(20, min_periods=8).median()
    mad = past.rolling(20, min_periods=8).apply(mad_value, raw=True)
    robust_scale = (1.4826 * mad).clip(lower=1.0)
    out["c1_01_007"] = finite((dv - median) / robust_scale)
    
    x = np.log1p(v)
    out["c1_01_008"] = finite(x.rolling(5, min_periods=5).apply(theil_sen_slope, raw=True))
    out["c1_01_009"] = finite(x.rolling(5, min_periods=5).apply(ols_slope, raw=True))
    
    # Family 3: Adaptive and filtered
    out["c1_01_010"] = finite(dv.ewm(span=5, adjust=False, min_periods=3).mean())
    
    scale = dv.abs().shift(1).rolling(10, min_periods=5).median().clip(lower=1.0)
    gain = 0.05 + 0.75 * (1.0 - np.exp(-dv.abs() / scale))
    
    out_val = np.full(len(dv), np.nan)
    values = dv.to_numpy()
    gains = gain.to_numpy()
    state = np.nan
    for i in range(len(values)):
        x = values[i]
        a = gains[i]
        if not np.isfinite(x) or not np.isfinite(a):
            continue
        if not np.isfinite(state):
            state = x
        else:
            state = a * x + (1.0 - a) * state
        out_val[i] = state
    out["c1_01_011"] = pd.Series(out_val, index=v.index)
    
    ema = dv.ewm(span=10, adjust=False, min_periods=5).mean()
    expected = ema.shift(1)
    historical_error = (dv - ema.shift(1)).abs().shift(1)
    error_scale = historical_error.ewm(span=10, adjust=False, min_periods=5).mean()
    out["c1_01_012"] = finite((dv - expected) / error_scale.clip(lower=1.0))
    
    # Family 4: Nonlinear
    transformed = 2.0 * np.sqrt(v + 3.0 / 8.0)
    out["c1_01_013"] = finite(transformed.diff(1))
    
    scale = dv.abs().shift(1).rolling(10, min_periods=5).median().clip(lower=1.0)
    out["c1_01_014"] = finite(np.arcsinh(dv / scale))
    
    out["c1_01_015"] = finite(np.sign(dv) * np.sqrt(dv.abs() / scale))
    
    past = dv.shift(1)
    lower = past.rolling(20, min_periods=8).quantile(0.05)
    upper = past.rolling(20, min_periods=8).quantile(0.95)
    median = past.rolling(20, min_periods=8).median()
    mad = past.rolling(20, min_periods=8).apply(mad_value, raw=True)
    clipped = dv.clip(lower=lower, upper=upper)
    scale = (1.4826 * mad).clip(lower=1.0)
    out["c1_01_016"] = finite((clipped - median) / scale)
    
    out["c1_01_017"] = finite(dv.rolling(20, min_periods=9).apply(last_midrank, raw=True))
    
    # Family 5: Temporal persistence
    net_change = v - v.shift(5)
    total_path = dv.abs().rolling(5, min_periods=5).sum()
    out["c1_01_018"] = finite(net_change / (total_path + EPS))
    
    rho = dv.shift(1).rolling(10, min_periods=6).corr(dv.shift(2))
    scale = dv.abs().shift(1).rolling(10, min_periods=5).median().clip(lower=1.0)
    out["c1_01_019"] = finite(rho * dv / scale)
    
    short_velocity = dv
    long_velocity = (v - v.shift(5)) / 5.0
    scale = dv.abs().shift(1).rolling(10, min_periods=5).median().clip(lower=1.0)
    out["c1_01_020"] = finite((short_velocity - long_velocity) / scale)
    
    u1 = dv
    u10 = (v - v.shift(10)) / 10.0
    scale = dv.abs().shift(1).rolling(10, min_periods=5).median().clip(lower=1.0)
    z1 = np.tanh(u1 / scale)
    z10 = np.tanh(u10 / scale)
    out["c1_01_021"] = finite(z1 * z10)
    
    u1 = dv
    u3 = (v - v.shift(3)) / 3.0
    u5 = (v - v.shift(5)) / 5.0
    u10 = (v - v.shift(10)) / 10.0
    rates = pd.concat([u1, u3, u5, u10], axis=1)
    dispersion = rates.std(axis=1, ddof=0)
    mean_absolute = rates.abs().mean(axis=1)
    result = dispersion / mean_absolute.clip(lower=1.0)
    result = result.where(rates.notna().all(axis=1))
    out["c1_01_022"] = finite(result)
    
    total_movement = dv.abs().rolling(5, min_periods=5).sum()
    out["c1_01_023"] = finite(dv / (total_movement + EPS))
    
    x = np.log1p(v)
    out["c1_01_024"] = finite(x.rolling(5, min_periods=5).apply(weighted_slope, raw=True))
    
    scale = dv.abs().shift(1).rolling(10, min_periods=5).median().clip(lower=1.0)
    current_velocity = np.tanh(dv / scale)
    previous_net = v.shift(1) - v.shift(5)
    previous_path = dv.shift(1).abs().rolling(4, min_periods=4).sum()
    previous_efficiency = previous_net / (previous_path + EPS)
    out["c1_01_025"] = finite(current_velocity * previous_efficiency)
    
    out = out.replace([np.inf, -np.inf], np.nan)
    return out
