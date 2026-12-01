from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output


def build_cat_ad_50(
    close: pd.Series,
    volume: pd.Series,
    open_: pd.Series | None = None,
    high: pd.Series | None = None,
    low: pd.Series | None = None,
    n: int = 20,
    index: pd.Index | None = None,
) -> pd.DataFrame:
    """
    Accumulation / Distribution & Money Flow (50 equations: ad01 .. ad50).
    Không lookahead; giữ nguyên NaN warmup; inf -> NaN.
    """
    if n < 2:
        raise ValueError("n phải >= 2")


    c = close.astype(np.float64)
    v = volume.astype(np.float64)
    o = c.shift(1).fillna(c) if open_ is None else open_.astype(np.float64)
    h = np.maximum(o, c) if high is None else high.astype(np.float64)
    l = np.minimum(o, c) if low is None else low.astype(np.float64)
    idx = index if index is not None else c.index


    hl_denom = (h - l).abs() + EPS
    v_sum_n = v.rolling(n, min_periods=n).sum()
    dp1 = c.diff(1)


    # 1. Accumulation / Distribution Line
    clv_mfm = ((c - l) - (h - c)) / hl_denom
    ad01 = clv_mfm * v
    ad02 = ad01.cumsum()
    ad03 = ad02.diff(1)
    ad04 = ad02.diff(1).rolling(n, min_periods=n).mean()
    ad05 = ad02 / (v_sum_n + EPS)


    # 2. Accumulation Intensity
    acc_ratio = (c - l) / hl_denom
    ad06 = acc_ratio
    ad07 = acc_ratio * v
    ad08 = ad07.rolling(n, min_periods=n).sum()
    ad09 = ad08 / (v_sum_n + EPS)
    ad10 = ad09 - ad09.shift(n)


    # 3. Distribution Intensity
    dist_ratio = (h - c) / hl_denom
    ad11 = dist_ratio
    ad12 = dist_ratio * v
    ad13 = ad12.rolling(n, min_periods=n).sum()
    ad14 = ad13 / (v_sum_n + EPS)
    ad15 = ad14 - ad14.shift(n)


    # 4. Price Absorption
    co_abs = (c - o).abs()
    dp1_abs = dp1.abs()
    hl_rng = (h - l).abs()
    v_safe = v + EPS


    ad16 = v / (co_abs + EPS)
    ad17 = v / (dp1_abs + EPS)
    ad18 = v / hl_denom
    ad19 = hl_rng / v_safe
    ad20 = dp1_abs / v_safe


    # 5. Directional Accumulation
    co_valid = c.notna() & o.notna()
    up_mask = pd.Series(False, index=c.index, dtype=bool)
    dn_mask = pd.Series(False, index=c.index, dtype=bool)
    up_mask.loc[co_valid] = (c.loc[co_valid] > o.loc[co_valid]).to_numpy()
    dn_mask.loc[co_valid] = (c.loc[co_valid] < o.loc[co_valid]).to_numpy()


    ad21 = v.where(up_mask, 0.0)
    ad22 = v.where(dn_mask, 0.0)
    ad23 = ad21.rolling(n, min_periods=n).sum()
    ad24 = ad22.rolling(n, min_periods=n).sum()
    ad25 = (ad23 - ad24) / ((ad23 + ad24).abs() + EPS)


    # 6. Cumulative Flow
    ad26 = ((c - o) / hl_denom) * v
    ad27 = ad26.cumsum()
    ad28 = ad27.diff(n)
    ad29 = ad28 / (v_sum_n + EPS)
    ad30 = ad27.diff(1) / v_safe


    # 7. Accumulation / Distribution Divergence
    ad02_lag_n = ad02.shift(n)
    ad31 = c.pct_change(n)
    ad32 = (ad02 - ad02_lag_n) / (ad02_lag_n.abs() + EPS)
    ad33 = ad32 - ad31
    ad34 = ad31 - ad32
    ad35 = ad31 * ad32


    # 8. Volume Concentration
    ad36 = ad21 / v_safe
    ad37 = ad22 / v_safe
    ad38 = ad36.rolling(n, min_periods=n).mean()
    ad39 = ad37.rolling(n, min_periods=n).mean()
    ad40 = ad38 - ad39


    # 9. Flow Persistence
    ad26_valid = ad26.notna()
    c_ad26_gt0 = _causal_bool_float(ad26 > 0.0, ad26_valid)
    c_ad26_lt0 = _causal_bool_float(ad26 < 0.0, ad26_valid)


    ad41 = c_ad26_gt0.rolling(n, min_periods=n).mean()
    ad42 = c_ad26_lt0.rolling(n, min_periods=n).mean()
    ad43 = ad26.rolling(n, min_periods=n).std()
    ad44 = ad26.rolling(n, min_periods=n).mean() / (ad43 + EPS)
    ad45 = ad26.rolling(n, min_periods=n).sum() / (ad26.abs().rolling(n, min_periods=n).sum() + EPS)


    # 10. Accumulation / Distribution Regime
    ad02_diff_n = ad02.diff(n)
    ad46 = ad02_diff_n / (ad02_diff_n.abs().rolling(n, min_periods=n).mean() + EPS)
    ad47 = ad08 / (ad08.abs().rolling(n, min_periods=n).mean() + EPS)
    ad48 = ad13 / (ad13.abs().rolling(n, min_periods=n).mean() + EPS)
    ad49 = (ad25 - ad25.rolling(n, min_periods=n).mean()) / (ad25.rolling(n, min_periods=n).std() + EPS)
    ad50 = (ad44 + ad45 + ad49) / 3.0


    data = {f"ad{i:02d}": locals()[f"ad{i:02d}"] for i in range(1, 51)}
    out = pd.DataFrame(data, index=c.index)
    return sanitize_output(out, idx)
Tự rà soát & chuẩn hóa bộ of01-of50 (Super Simplify)
1. Không lookahead & giữ nguyên NaN warmup: Mọi phép rolling(..., min_periods=...), .shift(), .pct_change(), .diff() giữ nguyên NaN khi chưa đủ cửa sổ; điều kiện logic (of44, of45) chỉ gán 1.0/0.0 tại các bar có dữ liệu hợp lệ (notna()); toàn bộ đầu ra đi qua sanitize_output để chuyển inf/-inf -> NaN.
2. An toàn chia cho 0 (EPS = 1e-9): Thêm EPS vào mọi mẫu số (buy_volume + sell_volume + EPS, sell_volume + EPS, buy_volume + EPS, total_volume + EPS, total_volume.rolling(n).mean() + EPS, total_volume.rolling(n).sum() + EPS, delta.rolling(n).std() + EPS, bid_volume + ask_volume + EPS, sum_ask_depth + EPS, sum_bid_depth + sum_ask_depth + EPS, sell_trade_count + EPS, total_trade_count + EPS, buy_trade_count + EPS, delta.abs() + EPS, delta.abs().rolling(n).sum() + EPS, delta.rolling(2*n).std() + EPS, delta.abs().rolling(n).mean() + EPS) và dùng adjust=False cho EWM.
3. Suy diễn nhân quả khi thiếu cột sổ lệnh / số lệnh / delta: Hàm build_cat_of_50 nhận đầy đủ các tham số tùy chọn (buy_volume, sell_volume, total_volume, delta, returns, bid_volume, ask_volume, bid_volume_l1..l3, ask_volume_l1..l3, buy_trade_count, sell_trade_count, total_trade_count); nếu không truyền cột nào, hàm tự suy diễn nhân quả từ dữ liệu có sẵn (close, high, low, volume) để vẫn chạy đủ 50 cột mà không rò rỉ tương lai.
1. cats/cat_of_50.py
Python

from __future__ import annotations


import numpy as np
import pandas as pd


from helpers import EPS, sanitize_output




def _causal_bool_float(cond: pd.Series, valid: pd.Series) -> pd.Series:
    """Trả về 1.0/0.0 khi valid=True, giữ NaN khi thiếu dữ liệu warmup."""
    out = pd.Series(np.nan, index=cond.index, dtype=np.float64)
    out.loc[valid] = cond.loc[valid].astype(np.float64)
    return out




def _causal_sign(s: pd.Series) -> pd.Series:
    out = pd.Series(np.nan, index=s.index, dtype=np.float64)
    valid = s.notna()
    out.loc[valid] = np.sign(s.loc[valid])
    return out




def _rolling_gt_zero_mean(x: np.ndarray) -> float:
    if np.isnan(x).any() or len(x) == 0:
        return np.nan
    return float(np.mean(x > 0.0))




def _rolling_lt_zero_mean(x: np.ndarray) -> float:
    if np.isnan(x).any() or len(x) == 0:
        return np.nan
    return float(np.mean(x < 0.0))




def _rolling_autocorr_lag1(x: np.ndarray) -> float:
    if np.isnan(x).any() or len(x) < 2:
        return np.nan
    s = pd.Series(x, dtype=np.float64)
    val = s.autocorr(lag=1)
    return 0.0 if np.isnan(val) else float(val)