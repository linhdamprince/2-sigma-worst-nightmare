"""
Money Flow Index
Category ID: L2_23
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_23(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Money Flow Index features"""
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
    
    # L2_23_001: MFI 1
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_001"] = mf
    # L2_23_002: MFI 2
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_002"] = mf
    # L2_23_003: MFI 3
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_003"] = mf
    # L2_23_004: MFI 4
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_004"] = mf
    # L2_23_005: MFI 5
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_005"] = mf
    # L2_23_006: MFI 6
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_006"] = mf
    # L2_23_007: MFI 7
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_007"] = mf
    # L2_23_008: MFI 8
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_008"] = mf
    # L2_23_009: MFI 9
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_009"] = mf
    # L2_23_010: MFI 10
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_010"] = mf
    # L2_23_011: MFI 11
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_011"] = mf
    # L2_23_012: MFI 12
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_012"] = mf
    # L2_23_013: MFI 13
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_013"] = mf
    # L2_23_014: MFI 14
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_014"] = mf
    # L2_23_015: MFI 15
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_015"] = mf
    # L2_23_016: MFI 16
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_016"] = mf
    # L2_23_017: MFI 17
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_017"] = mf
    # L2_23_018: MFI 18
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_018"] = mf
    # L2_23_019: MFI 19
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_019"] = mf
    # L2_23_020: MFI 20
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_020"] = mf
    # L2_23_021: MFI 21
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_021"] = mf
    # L2_23_022: MFI 22
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_022"] = mf
    # L2_23_023: MFI 23
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_023"] = mf
    # L2_23_024: MFI 24
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_024"] = mf
    # L2_23_025: MFI 25
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_025"] = mf
    # L2_23_026: MFI 26
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_026"] = mf
    # L2_23_027: MFI 27
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_027"] = mf
    # L2_23_028: MFI 28
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_028"] = mf
    # L2_23_029: MFI 29
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_029"] = mf
    # L2_23_030: MFI 30
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_030"] = mf
    # L2_23_031: MFI 31
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_031"] = mf
    # L2_23_032: MFI 32
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_032"] = mf
    # L2_23_033: MFI 33
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_033"] = mf
    # L2_23_034: MFI 34
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_034"] = mf
    # L2_23_035: MFI 35
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_035"] = mf
    # L2_23_036: MFI 36
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_036"] = mf
    # L2_23_037: MFI 37
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_037"] = mf
    # L2_23_038: MFI 38
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_038"] = mf
    # L2_23_039: MFI 39
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_039"] = mf
    # L2_23_040: MFI 40
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_040"] = mf
    # L2_23_041: MFI 41
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_041"] = mf
    # L2_23_042: MFI 42
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_042"] = mf
    # L2_23_043: MFI 43
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_043"] = mf
    # L2_23_044: MFI 44
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_044"] = mf
    # L2_23_045: MFI 45
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_045"] = mf
    # L2_23_046: MFI 46
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_046"] = mf
    # L2_23_047: MFI 47
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_047"] = mf
    # L2_23_048: MFI 48
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_048"] = mf
    # L2_23_049: MFI 49
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_049"] = mf
    # L2_23_050: MFI 50
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_050"] = mf
    # L2_23_051: MFI 51
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_051"] = mf
    # L2_23_052: MFI 52
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_052"] = mf
    # L2_23_053: MFI 53
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_053"] = mf
    # L2_23_054: MFI 54
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_054"] = mf
    # L2_23_055: MFI 55
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_055"] = mf
    # L2_23_056: MFI 56
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_056"] = mf
    # L2_23_057: MFI 57
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_057"] = mf
    # L2_23_058: MFI 58
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_058"] = mf
    # L2_23_059: MFI 59
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_059"] = mf
    # L2_23_060: MFI 60
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_060"] = mf
    # L2_23_061: MFI 61
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_061"] = mf
    # L2_23_062: MFI 62
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_062"] = mf
    # L2_23_063: MFI 63
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_063"] = mf
    # L2_23_064: MFI 64
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_064"] = mf
    # L2_23_065: MFI 65
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_065"] = mf
    # L2_23_066: MFI 66
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_066"] = mf
    # L2_23_067: MFI 67
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_067"] = mf
    # L2_23_068: MFI 68
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_068"] = mf
    # L2_23_069: MFI 69
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_069"] = mf
    # L2_23_070: MFI 70
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_070"] = mf
    # L2_23_071: MFI 71
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_071"] = mf
    # L2_23_072: MFI 72
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_072"] = mf
    # L2_23_073: MFI 73
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_073"] = mf
    # L2_23_074: MFI 74
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_074"] = mf
    # L2_23_075: MFI 75
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_075"] = mf
    # L2_23_076: MFI 76
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_076"] = mf
    # L2_23_077: MFI 77
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_077"] = mf
    # L2_23_078: MFI 78
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_078"] = mf
    # L2_23_079: MFI 79
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_079"] = mf
    # L2_23_080: MFI 80
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_080"] = mf
    # L2_23_081: MFI 81
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_081"] = mf
    # L2_23_082: MFI 82
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_082"] = mf
    # L2_23_083: MFI 83
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_083"] = mf
    # L2_23_084: MFI 84
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_084"] = mf
    # L2_23_085: MFI 85
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_085"] = mf
    # L2_23_086: MFI 86
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_086"] = mf
    # L2_23_087: MFI 87
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_087"] = mf
    # L2_23_088: MFI 88
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_088"] = mf
    # L2_23_089: MFI 89
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_089"] = mf
    # L2_23_090: MFI 90
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_090"] = mf
    # L2_23_091: MFI 91
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_091"] = mf
    # L2_23_092: MFI 92
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_092"] = mf
    # L2_23_093: MFI 93
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_093"] = mf
    # L2_23_094: MFI 94
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_094"] = mf
    # L2_23_095: MFI 95
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_095"] = mf
    # L2_23_096: MFI 96
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_096"] = mf
    # L2_23_097: MFI 97
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_097"] = mf
    # L2_23_098: MFI 98
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_098"] = mf
    # L2_23_099: MFI 99
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_099"] = mf
    # L2_23_100: MFI 100
    typical = (high + low + close) / 3
    mf = volume * (typical - typical.shift(1)) / (abs(typical - typical.shift(1)) + EPS)
    out["L2_23_100"] = mf

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
