"""
Spread Dynamics
Category ID: L2_02
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_02(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Spread Dynamics features"""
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
    
    # L2_02_001: Spread velocity 1
    spread = ask_price - bid_price
    out["L2_02_001"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_002: Spread velocity 2
    spread = ask_price - bid_price
    out["L2_02_002"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_003: Spread velocity 3
    spread = ask_price - bid_price
    out["L2_02_003"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_004: Spread velocity 4
    spread = ask_price - bid_price
    out["L2_02_004"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_005: Spread velocity 5
    spread = ask_price - bid_price
    out["L2_02_005"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_006: Spread velocity 6
    spread = ask_price - bid_price
    out["L2_02_006"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_007: Spread velocity 7
    spread = ask_price - bid_price
    out["L2_02_007"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_008: Spread velocity 8
    spread = ask_price - bid_price
    out["L2_02_008"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_009: Spread velocity 9
    spread = ask_price - bid_price
    out["L2_02_009"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_010: Spread velocity 10
    spread = ask_price - bid_price
    out["L2_02_010"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_011: Spread velocity 11
    spread = ask_price - bid_price
    out["L2_02_011"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_012: Spread velocity 12
    spread = ask_price - bid_price
    out["L2_02_012"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_013: Spread velocity 13
    spread = ask_price - bid_price
    out["L2_02_013"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_014: Spread velocity 14
    spread = ask_price - bid_price
    out["L2_02_014"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_015: Spread velocity 15
    spread = ask_price - bid_price
    out["L2_02_015"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_016: Spread velocity 16
    spread = ask_price - bid_price
    out["L2_02_016"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_017: Spread velocity 17
    spread = ask_price - bid_price
    out["L2_02_017"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_018: Spread velocity 18
    spread = ask_price - bid_price
    out["L2_02_018"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_019: Spread velocity 19
    spread = ask_price - bid_price
    out["L2_02_019"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_020: Spread velocity 20
    spread = ask_price - bid_price
    out["L2_02_020"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_021: Spread velocity 21
    spread = ask_price - bid_price
    out["L2_02_021"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_022: Spread velocity 22
    spread = ask_price - bid_price
    out["L2_02_022"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_023: Spread velocity 23
    spread = ask_price - bid_price
    out["L2_02_023"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_024: Spread velocity 24
    spread = ask_price - bid_price
    out["L2_02_024"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_025: Spread velocity 25
    spread = ask_price - bid_price
    out["L2_02_025"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_026: Spread velocity 26
    spread = ask_price - bid_price
    out["L2_02_026"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_027: Spread velocity 27
    spread = ask_price - bid_price
    out["L2_02_027"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_028: Spread velocity 28
    spread = ask_price - bid_price
    out["L2_02_028"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_029: Spread velocity 29
    spread = ask_price - bid_price
    out["L2_02_029"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_030: Spread velocity 30
    spread = ask_price - bid_price
    out["L2_02_030"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_031: Spread velocity 31
    spread = ask_price - bid_price
    out["L2_02_031"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_032: Spread velocity 32
    spread = ask_price - bid_price
    out["L2_02_032"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_033: Spread velocity 33
    spread = ask_price - bid_price
    out["L2_02_033"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_034: Spread velocity 34
    spread = ask_price - bid_price
    out["L2_02_034"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_035: Spread velocity 35
    spread = ask_price - bid_price
    out["L2_02_035"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_036: Spread velocity 36
    spread = ask_price - bid_price
    out["L2_02_036"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_037: Spread velocity 37
    spread = ask_price - bid_price
    out["L2_02_037"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_038: Spread velocity 38
    spread = ask_price - bid_price
    out["L2_02_038"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_039: Spread velocity 39
    spread = ask_price - bid_price
    out["L2_02_039"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_040: Spread velocity 40
    spread = ask_price - bid_price
    out["L2_02_040"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_041: Spread velocity 41
    spread = ask_price - bid_price
    out["L2_02_041"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_042: Spread velocity 42
    spread = ask_price - bid_price
    out["L2_02_042"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_043: Spread velocity 43
    spread = ask_price - bid_price
    out["L2_02_043"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_044: Spread velocity 44
    spread = ask_price - bid_price
    out["L2_02_044"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_045: Spread velocity 45
    spread = ask_price - bid_price
    out["L2_02_045"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_046: Spread velocity 46
    spread = ask_price - bid_price
    out["L2_02_046"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_047: Spread velocity 47
    spread = ask_price - bid_price
    out["L2_02_047"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_048: Spread velocity 48
    spread = ask_price - bid_price
    out["L2_02_048"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_049: Spread velocity 49
    spread = ask_price - bid_price
    out["L2_02_049"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_050: Spread velocity 50
    spread = ask_price - bid_price
    out["L2_02_050"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_051: Spread velocity 51
    spread = ask_price - bid_price
    out["L2_02_051"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_052: Spread velocity 52
    spread = ask_price - bid_price
    out["L2_02_052"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_053: Spread velocity 53
    spread = ask_price - bid_price
    out["L2_02_053"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_054: Spread velocity 54
    spread = ask_price - bid_price
    out["L2_02_054"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_055: Spread velocity 55
    spread = ask_price - bid_price
    out["L2_02_055"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_056: Spread velocity 56
    spread = ask_price - bid_price
    out["L2_02_056"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_057: Spread velocity 57
    spread = ask_price - bid_price
    out["L2_02_057"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_058: Spread velocity 58
    spread = ask_price - bid_price
    out["L2_02_058"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_059: Spread velocity 59
    spread = ask_price - bid_price
    out["L2_02_059"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_060: Spread velocity 60
    spread = ask_price - bid_price
    out["L2_02_060"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_061: Spread velocity 61
    spread = ask_price - bid_price
    out["L2_02_061"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_062: Spread velocity 62
    spread = ask_price - bid_price
    out["L2_02_062"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_063: Spread velocity 63
    spread = ask_price - bid_price
    out["L2_02_063"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_064: Spread velocity 64
    spread = ask_price - bid_price
    out["L2_02_064"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_065: Spread velocity 65
    spread = ask_price - bid_price
    out["L2_02_065"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_066: Spread velocity 66
    spread = ask_price - bid_price
    out["L2_02_066"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_067: Spread velocity 67
    spread = ask_price - bid_price
    out["L2_02_067"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_068: Spread velocity 68
    spread = ask_price - bid_price
    out["L2_02_068"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_069: Spread velocity 69
    spread = ask_price - bid_price
    out["L2_02_069"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_070: Spread velocity 70
    spread = ask_price - bid_price
    out["L2_02_070"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_071: Spread velocity 71
    spread = ask_price - bid_price
    out["L2_02_071"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_072: Spread velocity 72
    spread = ask_price - bid_price
    out["L2_02_072"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_073: Spread velocity 73
    spread = ask_price - bid_price
    out["L2_02_073"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_074: Spread velocity 74
    spread = ask_price - bid_price
    out["L2_02_074"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_075: Spread velocity 75
    spread = ask_price - bid_price
    out["L2_02_075"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_076: Spread velocity 76
    spread = ask_price - bid_price
    out["L2_02_076"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_077: Spread velocity 77
    spread = ask_price - bid_price
    out["L2_02_077"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_078: Spread velocity 78
    spread = ask_price - bid_price
    out["L2_02_078"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_079: Spread velocity 79
    spread = ask_price - bid_price
    out["L2_02_079"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_080: Spread velocity 80
    spread = ask_price - bid_price
    out["L2_02_080"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_081: Spread velocity 81
    spread = ask_price - bid_price
    out["L2_02_081"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_082: Spread velocity 82
    spread = ask_price - bid_price
    out["L2_02_082"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_083: Spread velocity 83
    spread = ask_price - bid_price
    out["L2_02_083"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_084: Spread velocity 84
    spread = ask_price - bid_price
    out["L2_02_084"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_085: Spread velocity 85
    spread = ask_price - bid_price
    out["L2_02_085"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_086: Spread velocity 86
    spread = ask_price - bid_price
    out["L2_02_086"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_087: Spread velocity 87
    spread = ask_price - bid_price
    out["L2_02_087"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_088: Spread velocity 88
    spread = ask_price - bid_price
    out["L2_02_088"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_089: Spread velocity 89
    spread = ask_price - bid_price
    out["L2_02_089"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_090: Spread velocity 90
    spread = ask_price - bid_price
    out["L2_02_090"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_091: Spread velocity 91
    spread = ask_price - bid_price
    out["L2_02_091"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_092: Spread velocity 92
    spread = ask_price - bid_price
    out["L2_02_092"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_093: Spread velocity 93
    spread = ask_price - bid_price
    out["L2_02_093"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_094: Spread velocity 94
    spread = ask_price - bid_price
    out["L2_02_094"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_095: Spread velocity 95
    spread = ask_price - bid_price
    out["L2_02_095"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_096: Spread velocity 96
    spread = ask_price - bid_price
    out["L2_02_096"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_097: Spread velocity 97
    spread = ask_price - bid_price
    out["L2_02_097"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_098: Spread velocity 98
    spread = ask_price - bid_price
    out["L2_02_098"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_099: Spread velocity 99
    spread = ask_price - bid_price
    out["L2_02_099"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)
    # L2_02_100: Spread velocity 100
    spread = ask_price - bid_price
    out["L2_02_100"] = spread.diff(1) / (spread.rolling(5).mean() + EPS)

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
