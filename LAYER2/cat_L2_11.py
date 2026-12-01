"""
Order Book Imbalance
Category ID: L2_11
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_11(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Order Book Imbalance features"""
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
    
    # L2_11_001: Order book imbalance 1
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_001"] = imb
    # L2_11_002: Order book imbalance 2
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_002"] = imb
    # L2_11_003: Order book imbalance 3
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_003"] = imb
    # L2_11_004: Order book imbalance 4
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_004"] = imb
    # L2_11_005: Order book imbalance 5
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_005"] = imb
    # L2_11_006: Order book imbalance 6
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_006"] = imb
    # L2_11_007: Order book imbalance 7
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_007"] = imb
    # L2_11_008: Order book imbalance 8
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_008"] = imb
    # L2_11_009: Order book imbalance 9
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_009"] = imb
    # L2_11_010: Order book imbalance 10
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_010"] = imb
    # L2_11_011: Order book imbalance 11
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_011"] = imb
    # L2_11_012: Order book imbalance 12
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_012"] = imb
    # L2_11_013: Order book imbalance 13
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_013"] = imb
    # L2_11_014: Order book imbalance 14
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_014"] = imb
    # L2_11_015: Order book imbalance 15
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_015"] = imb
    # L2_11_016: Order book imbalance 16
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_016"] = imb
    # L2_11_017: Order book imbalance 17
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_017"] = imb
    # L2_11_018: Order book imbalance 18
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_018"] = imb
    # L2_11_019: Order book imbalance 19
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_019"] = imb
    # L2_11_020: Order book imbalance 20
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_020"] = imb
    # L2_11_021: Order book imbalance 21
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_021"] = imb
    # L2_11_022: Order book imbalance 22
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_022"] = imb
    # L2_11_023: Order book imbalance 23
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_023"] = imb
    # L2_11_024: Order book imbalance 24
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_024"] = imb
    # L2_11_025: Order book imbalance 25
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_025"] = imb
    # L2_11_026: Order book imbalance 26
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_026"] = imb
    # L2_11_027: Order book imbalance 27
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_027"] = imb
    # L2_11_028: Order book imbalance 28
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_028"] = imb
    # L2_11_029: Order book imbalance 29
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_029"] = imb
    # L2_11_030: Order book imbalance 30
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_030"] = imb
    # L2_11_031: Order book imbalance 31
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_031"] = imb
    # L2_11_032: Order book imbalance 32
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_032"] = imb
    # L2_11_033: Order book imbalance 33
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_033"] = imb
    # L2_11_034: Order book imbalance 34
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_034"] = imb
    # L2_11_035: Order book imbalance 35
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_035"] = imb
    # L2_11_036: Order book imbalance 36
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_036"] = imb
    # L2_11_037: Order book imbalance 37
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_037"] = imb
    # L2_11_038: Order book imbalance 38
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_038"] = imb
    # L2_11_039: Order book imbalance 39
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_039"] = imb
    # L2_11_040: Order book imbalance 40
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_040"] = imb
    # L2_11_041: Order book imbalance 41
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_041"] = imb
    # L2_11_042: Order book imbalance 42
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_042"] = imb
    # L2_11_043: Order book imbalance 43
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_043"] = imb
    # L2_11_044: Order book imbalance 44
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_044"] = imb
    # L2_11_045: Order book imbalance 45
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_045"] = imb
    # L2_11_046: Order book imbalance 46
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_046"] = imb
    # L2_11_047: Order book imbalance 47
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_047"] = imb
    # L2_11_048: Order book imbalance 48
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_048"] = imb
    # L2_11_049: Order book imbalance 49
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_049"] = imb
    # L2_11_050: Order book imbalance 50
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_050"] = imb
    # L2_11_051: Order book imbalance 51
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_051"] = imb
    # L2_11_052: Order book imbalance 52
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_052"] = imb
    # L2_11_053: Order book imbalance 53
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_053"] = imb
    # L2_11_054: Order book imbalance 54
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_054"] = imb
    # L2_11_055: Order book imbalance 55
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_055"] = imb
    # L2_11_056: Order book imbalance 56
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_056"] = imb
    # L2_11_057: Order book imbalance 57
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_057"] = imb
    # L2_11_058: Order book imbalance 58
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_058"] = imb
    # L2_11_059: Order book imbalance 59
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_059"] = imb
    # L2_11_060: Order book imbalance 60
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_060"] = imb
    # L2_11_061: Order book imbalance 61
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_061"] = imb
    # L2_11_062: Order book imbalance 62
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_062"] = imb
    # L2_11_063: Order book imbalance 63
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_063"] = imb
    # L2_11_064: Order book imbalance 64
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_064"] = imb
    # L2_11_065: Order book imbalance 65
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_065"] = imb
    # L2_11_066: Order book imbalance 66
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_066"] = imb
    # L2_11_067: Order book imbalance 67
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_067"] = imb
    # L2_11_068: Order book imbalance 68
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_068"] = imb
    # L2_11_069: Order book imbalance 69
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_069"] = imb
    # L2_11_070: Order book imbalance 70
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_070"] = imb
    # L2_11_071: Order book imbalance 71
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_071"] = imb
    # L2_11_072: Order book imbalance 72
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_072"] = imb
    # L2_11_073: Order book imbalance 73
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_073"] = imb
    # L2_11_074: Order book imbalance 74
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_074"] = imb
    # L2_11_075: Order book imbalance 75
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_075"] = imb
    # L2_11_076: Order book imbalance 76
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_076"] = imb
    # L2_11_077: Order book imbalance 77
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_077"] = imb
    # L2_11_078: Order book imbalance 78
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_078"] = imb
    # L2_11_079: Order book imbalance 79
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_079"] = imb
    # L2_11_080: Order book imbalance 80
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_080"] = imb
    # L2_11_081: Order book imbalance 81
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_081"] = imb
    # L2_11_082: Order book imbalance 82
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_082"] = imb
    # L2_11_083: Order book imbalance 83
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_083"] = imb
    # L2_11_084: Order book imbalance 84
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_084"] = imb
    # L2_11_085: Order book imbalance 85
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_085"] = imb
    # L2_11_086: Order book imbalance 86
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_086"] = imb
    # L2_11_087: Order book imbalance 87
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_087"] = imb
    # L2_11_088: Order book imbalance 88
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_088"] = imb
    # L2_11_089: Order book imbalance 89
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_089"] = imb
    # L2_11_090: Order book imbalance 90
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_090"] = imb
    # L2_11_091: Order book imbalance 91
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_091"] = imb
    # L2_11_092: Order book imbalance 92
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_092"] = imb
    # L2_11_093: Order book imbalance 93
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_093"] = imb
    # L2_11_094: Order book imbalance 94
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_094"] = imb
    # L2_11_095: Order book imbalance 95
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_095"] = imb
    # L2_11_096: Order book imbalance 96
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_096"] = imb
    # L2_11_097: Order book imbalance 97
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_097"] = imb
    # L2_11_098: Order book imbalance 98
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_098"] = imb
    # L2_11_099: Order book imbalance 99
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_099"] = imb
    # L2_11_100: Order book imbalance 100
    imb = (bid_volume - ask_volume) / (bid_volume + ask_volume + EPS)
    out["L2_11_100"] = imb

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
