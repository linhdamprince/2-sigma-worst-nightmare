"""
Close Location
Category ID: L2_09
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_09(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Close Location features"""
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
    
    # L2_09_001: Close location 1
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_001"] = close_loc
    # L2_09_002: Close location 2
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_002"] = close_loc
    # L2_09_003: Close location 3
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_003"] = close_loc
    # L2_09_004: Close location 4
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_004"] = close_loc
    # L2_09_005: Close location 5
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_005"] = close_loc
    # L2_09_006: Close location 6
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_006"] = close_loc
    # L2_09_007: Close location 7
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_007"] = close_loc
    # L2_09_008: Close location 8
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_008"] = close_loc
    # L2_09_009: Close location 9
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_009"] = close_loc
    # L2_09_010: Close location 10
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_010"] = close_loc
    # L2_09_011: Close location 11
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_011"] = close_loc
    # L2_09_012: Close location 12
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_012"] = close_loc
    # L2_09_013: Close location 13
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_013"] = close_loc
    # L2_09_014: Close location 14
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_014"] = close_loc
    # L2_09_015: Close location 15
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_015"] = close_loc
    # L2_09_016: Close location 16
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_016"] = close_loc
    # L2_09_017: Close location 17
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_017"] = close_loc
    # L2_09_018: Close location 18
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_018"] = close_loc
    # L2_09_019: Close location 19
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_019"] = close_loc
    # L2_09_020: Close location 20
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_020"] = close_loc
    # L2_09_021: Close location 21
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_021"] = close_loc
    # L2_09_022: Close location 22
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_022"] = close_loc
    # L2_09_023: Close location 23
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_023"] = close_loc
    # L2_09_024: Close location 24
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_024"] = close_loc
    # L2_09_025: Close location 25
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_025"] = close_loc
    # L2_09_026: Close location 26
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_026"] = close_loc
    # L2_09_027: Close location 27
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_027"] = close_loc
    # L2_09_028: Close location 28
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_028"] = close_loc
    # L2_09_029: Close location 29
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_029"] = close_loc
    # L2_09_030: Close location 30
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_030"] = close_loc
    # L2_09_031: Close location 31
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_031"] = close_loc
    # L2_09_032: Close location 32
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_032"] = close_loc
    # L2_09_033: Close location 33
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_033"] = close_loc
    # L2_09_034: Close location 34
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_034"] = close_loc
    # L2_09_035: Close location 35
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_035"] = close_loc
    # L2_09_036: Close location 36
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_036"] = close_loc
    # L2_09_037: Close location 37
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_037"] = close_loc
    # L2_09_038: Close location 38
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_038"] = close_loc
    # L2_09_039: Close location 39
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_039"] = close_loc
    # L2_09_040: Close location 40
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_040"] = close_loc
    # L2_09_041: Close location 41
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_041"] = close_loc
    # L2_09_042: Close location 42
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_042"] = close_loc
    # L2_09_043: Close location 43
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_043"] = close_loc
    # L2_09_044: Close location 44
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_044"] = close_loc
    # L2_09_045: Close location 45
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_045"] = close_loc
    # L2_09_046: Close location 46
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_046"] = close_loc
    # L2_09_047: Close location 47
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_047"] = close_loc
    # L2_09_048: Close location 48
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_048"] = close_loc
    # L2_09_049: Close location 49
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_049"] = close_loc
    # L2_09_050: Close location 50
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_050"] = close_loc
    # L2_09_051: Close location 51
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_051"] = close_loc
    # L2_09_052: Close location 52
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_052"] = close_loc
    # L2_09_053: Close location 53
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_053"] = close_loc
    # L2_09_054: Close location 54
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_054"] = close_loc
    # L2_09_055: Close location 55
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_055"] = close_loc
    # L2_09_056: Close location 56
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_056"] = close_loc
    # L2_09_057: Close location 57
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_057"] = close_loc
    # L2_09_058: Close location 58
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_058"] = close_loc
    # L2_09_059: Close location 59
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_059"] = close_loc
    # L2_09_060: Close location 60
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_060"] = close_loc
    # L2_09_061: Close location 61
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_061"] = close_loc
    # L2_09_062: Close location 62
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_062"] = close_loc
    # L2_09_063: Close location 63
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_063"] = close_loc
    # L2_09_064: Close location 64
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_064"] = close_loc
    # L2_09_065: Close location 65
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_065"] = close_loc
    # L2_09_066: Close location 66
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_066"] = close_loc
    # L2_09_067: Close location 67
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_067"] = close_loc
    # L2_09_068: Close location 68
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_068"] = close_loc
    # L2_09_069: Close location 69
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_069"] = close_loc
    # L2_09_070: Close location 70
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_070"] = close_loc
    # L2_09_071: Close location 71
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_071"] = close_loc
    # L2_09_072: Close location 72
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_072"] = close_loc
    # L2_09_073: Close location 73
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_073"] = close_loc
    # L2_09_074: Close location 74
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_074"] = close_loc
    # L2_09_075: Close location 75
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_075"] = close_loc
    # L2_09_076: Close location 76
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_076"] = close_loc
    # L2_09_077: Close location 77
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_077"] = close_loc
    # L2_09_078: Close location 78
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_078"] = close_loc
    # L2_09_079: Close location 79
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_079"] = close_loc
    # L2_09_080: Close location 80
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_080"] = close_loc
    # L2_09_081: Close location 81
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_081"] = close_loc
    # L2_09_082: Close location 82
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_082"] = close_loc
    # L2_09_083: Close location 83
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_083"] = close_loc
    # L2_09_084: Close location 84
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_084"] = close_loc
    # L2_09_085: Close location 85
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_085"] = close_loc
    # L2_09_086: Close location 86
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_086"] = close_loc
    # L2_09_087: Close location 87
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_087"] = close_loc
    # L2_09_088: Close location 88
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_088"] = close_loc
    # L2_09_089: Close location 89
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_089"] = close_loc
    # L2_09_090: Close location 90
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_090"] = close_loc
    # L2_09_091: Close location 91
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_091"] = close_loc
    # L2_09_092: Close location 92
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_092"] = close_loc
    # L2_09_093: Close location 93
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_093"] = close_loc
    # L2_09_094: Close location 94
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_094"] = close_loc
    # L2_09_095: Close location 95
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_095"] = close_loc
    # L2_09_096: Close location 96
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_096"] = close_loc
    # L2_09_097: Close location 97
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_097"] = close_loc
    # L2_09_098: Close location 98
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_098"] = close_loc
    # L2_09_099: Close location 99
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_099"] = close_loc
    # L2_09_100: Close location 100
    close_loc = (2 * close - high - low) / (high - low + EPS)
    out["L2_09_100"] = close_loc

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
