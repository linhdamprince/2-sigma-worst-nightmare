"""
Bid-Ask Spread Ratio
Category ID: L2_12
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_12(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Bid-Ask Spread Ratio features"""
    # Extract common fields
    close = frame["close"].astype(float)
    volume = frame["volume"].astype(float)
    high = frame["high"].astype(float)
    low = frame["low"].astype(float)
    open_price = frame["open"].astype(float)
    
    # Ask/Bid from tick data (if available)
    ask_price = frame.get("ask_price", pd.Series(np.nan))
    bid_price = frame.get("bid_price", pd.Series(np.nan))
    ask_volume = frame.get("ask_volume", pd.Series(np.nan))
    bid_volume = frame.get("bid_volume", pd.Series(np.nan))
    
    # Trade direction (if available)
    side = frame.get("side", pd.Series(np.nan))
    
    out = pd.DataFrame(index=frame.index)
    
    # L2_12_001: Spread ratio 1
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_001"] = spread_ratio
    # L2_12_002: Spread ratio 2
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_002"] = spread_ratio
    # L2_12_003: Spread ratio 3
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_003"] = spread_ratio
    # L2_12_004: Spread ratio 4
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_004"] = spread_ratio
    # L2_12_005: Spread ratio 5
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_005"] = spread_ratio
    # L2_12_006: Spread ratio 6
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_006"] = spread_ratio
    # L2_12_007: Spread ratio 7
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_007"] = spread_ratio
    # L2_12_008: Spread ratio 8
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_008"] = spread_ratio
    # L2_12_009: Spread ratio 9
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_009"] = spread_ratio
    # L2_12_010: Spread ratio 10
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_010"] = spread_ratio
    # L2_12_011: Spread ratio 11
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_011"] = spread_ratio
    # L2_12_012: Spread ratio 12
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_012"] = spread_ratio
    # L2_12_013: Spread ratio 13
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_013"] = spread_ratio
    # L2_12_014: Spread ratio 14
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_014"] = spread_ratio
    # L2_12_015: Spread ratio 15
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_015"] = spread_ratio
    # L2_12_016: Spread ratio 16
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_016"] = spread_ratio
    # L2_12_017: Spread ratio 17
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_017"] = spread_ratio
    # L2_12_018: Spread ratio 18
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_018"] = spread_ratio
    # L2_12_019: Spread ratio 19
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_019"] = spread_ratio
    # L2_12_020: Spread ratio 20
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_020"] = spread_ratio
    # L2_12_021: Spread ratio 21
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_021"] = spread_ratio
    # L2_12_022: Spread ratio 22
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_022"] = spread_ratio
    # L2_12_023: Spread ratio 23
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_023"] = spread_ratio
    # L2_12_024: Spread ratio 24
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_024"] = spread_ratio
    # L2_12_025: Spread ratio 25
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_025"] = spread_ratio
    # L2_12_026: Spread ratio 26
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_026"] = spread_ratio
    # L2_12_027: Spread ratio 27
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_027"] = spread_ratio
    # L2_12_028: Spread ratio 28
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_028"] = spread_ratio
    # L2_12_029: Spread ratio 29
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_029"] = spread_ratio
    # L2_12_030: Spread ratio 30
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_030"] = spread_ratio
    # L2_12_031: Spread ratio 31
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_031"] = spread_ratio
    # L2_12_032: Spread ratio 32
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_032"] = spread_ratio
    # L2_12_033: Spread ratio 33
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_033"] = spread_ratio
    # L2_12_034: Spread ratio 34
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_034"] = spread_ratio
    # L2_12_035: Spread ratio 35
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_035"] = spread_ratio
    # L2_12_036: Spread ratio 36
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_036"] = spread_ratio
    # L2_12_037: Spread ratio 37
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_037"] = spread_ratio
    # L2_12_038: Spread ratio 38
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_038"] = spread_ratio
    # L2_12_039: Spread ratio 39
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_039"] = spread_ratio
    # L2_12_040: Spread ratio 40
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_040"] = spread_ratio
    # L2_12_041: Spread ratio 41
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_041"] = spread_ratio
    # L2_12_042: Spread ratio 42
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_042"] = spread_ratio
    # L2_12_043: Spread ratio 43
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_043"] = spread_ratio
    # L2_12_044: Spread ratio 44
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_044"] = spread_ratio
    # L2_12_045: Spread ratio 45
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_045"] = spread_ratio
    # L2_12_046: Spread ratio 46
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_046"] = spread_ratio
    # L2_12_047: Spread ratio 47
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_047"] = spread_ratio
    # L2_12_048: Spread ratio 48
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_048"] = spread_ratio
    # L2_12_049: Spread ratio 49
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_049"] = spread_ratio
    # L2_12_050: Spread ratio 50
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_050"] = spread_ratio
    # L2_12_051: Spread ratio 51
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_051"] = spread_ratio
    # L2_12_052: Spread ratio 52
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_052"] = spread_ratio
    # L2_12_053: Spread ratio 53
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_053"] = spread_ratio
    # L2_12_054: Spread ratio 54
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_054"] = spread_ratio
    # L2_12_055: Spread ratio 55
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_055"] = spread_ratio
    # L2_12_056: Spread ratio 56
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_056"] = spread_ratio
    # L2_12_057: Spread ratio 57
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_057"] = spread_ratio
    # L2_12_058: Spread ratio 58
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_058"] = spread_ratio
    # L2_12_059: Spread ratio 59
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_059"] = spread_ratio
    # L2_12_060: Spread ratio 60
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_060"] = spread_ratio
    # L2_12_061: Spread ratio 61
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_061"] = spread_ratio
    # L2_12_062: Spread ratio 62
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_062"] = spread_ratio
    # L2_12_063: Spread ratio 63
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_063"] = spread_ratio
    # L2_12_064: Spread ratio 64
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_064"] = spread_ratio
    # L2_12_065: Spread ratio 65
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_065"] = spread_ratio
    # L2_12_066: Spread ratio 66
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_066"] = spread_ratio
    # L2_12_067: Spread ratio 67
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_067"] = spread_ratio
    # L2_12_068: Spread ratio 68
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_068"] = spread_ratio
    # L2_12_069: Spread ratio 69
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_069"] = spread_ratio
    # L2_12_070: Spread ratio 70
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_070"] = spread_ratio
    # L2_12_071: Spread ratio 71
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_071"] = spread_ratio
    # L2_12_072: Spread ratio 72
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_072"] = spread_ratio
    # L2_12_073: Spread ratio 73
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_073"] = spread_ratio
    # L2_12_074: Spread ratio 74
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_074"] = spread_ratio
    # L2_12_075: Spread ratio 75
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_075"] = spread_ratio
    # L2_12_076: Spread ratio 76
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_076"] = spread_ratio
    # L2_12_077: Spread ratio 77
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_077"] = spread_ratio
    # L2_12_078: Spread ratio 78
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_078"] = spread_ratio
    # L2_12_079: Spread ratio 79
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_079"] = spread_ratio
    # L2_12_080: Spread ratio 80
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_080"] = spread_ratio
    # L2_12_081: Spread ratio 81
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_081"] = spread_ratio
    # L2_12_082: Spread ratio 82
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_082"] = spread_ratio
    # L2_12_083: Spread ratio 83
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_083"] = spread_ratio
    # L2_12_084: Spread ratio 84
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_084"] = spread_ratio
    # L2_12_085: Spread ratio 85
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_085"] = spread_ratio
    # L2_12_086: Spread ratio 86
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_086"] = spread_ratio
    # L2_12_087: Spread ratio 87
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_087"] = spread_ratio
    # L2_12_088: Spread ratio 88
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_088"] = spread_ratio
    # L2_12_089: Spread ratio 89
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_089"] = spread_ratio
    # L2_12_090: Spread ratio 90
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_090"] = spread_ratio
    # L2_12_091: Spread ratio 91
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_091"] = spread_ratio
    # L2_12_092: Spread ratio 92
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_092"] = spread_ratio
    # L2_12_093: Spread ratio 93
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_093"] = spread_ratio
    # L2_12_094: Spread ratio 94
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_094"] = spread_ratio
    # L2_12_095: Spread ratio 95
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_095"] = spread_ratio
    # L2_12_096: Spread ratio 96
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_096"] = spread_ratio
    # L2_12_097: Spread ratio 97
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_097"] = spread_ratio
    # L2_12_098: Spread ratio 98
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_098"] = spread_ratio
    # L2_12_099: Spread ratio 99
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_099"] = spread_ratio
    # L2_12_100: Spread ratio 100
    spread_ratio = (ask_price - bid_price) / ((ask_price + bid_price) / 2 + EPS)
    out["L2_12_100"] = spread_ratio

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
