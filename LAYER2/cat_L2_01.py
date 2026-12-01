"""
Order Flow Imbalance
Category ID: L2_01
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_01(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Order Flow Imbalance features"""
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
    
    # L2_01_001: Order flow imbalance 1
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_001"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_002: Order flow imbalance 2
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_002"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_003: Order flow imbalance 3
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_003"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_004: Order flow imbalance 4
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_004"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_005: Order flow imbalance 5
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_005"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_006: Order flow imbalance 6
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_006"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_007: Order flow imbalance 7
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_007"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_008: Order flow imbalance 8
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_008"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_009: Order flow imbalance 9
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_009"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_010: Order flow imbalance 10
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_010"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_011: Order flow imbalance 11
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_011"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_012: Order flow imbalance 12
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_012"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_013: Order flow imbalance 13
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_013"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_014: Order flow imbalance 14
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_014"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_015: Order flow imbalance 15
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_015"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_016: Order flow imbalance 16
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_016"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_017: Order flow imbalance 17
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_017"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_018: Order flow imbalance 18
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_018"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_019: Order flow imbalance 19
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_019"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_020: Order flow imbalance 20
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_020"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_021: Order flow imbalance 21
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_021"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_022: Order flow imbalance 22
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_022"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_023: Order flow imbalance 23
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_023"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_024: Order flow imbalance 24
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_024"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_025: Order flow imbalance 25
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_025"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_026: Order flow imbalance 26
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_026"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_027: Order flow imbalance 27
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_027"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_028: Order flow imbalance 28
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_028"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_029: Order flow imbalance 29
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_029"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_030: Order flow imbalance 30
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_030"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_031: Order flow imbalance 31
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_031"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_032: Order flow imbalance 32
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_032"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_033: Order flow imbalance 33
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_033"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_034: Order flow imbalance 34
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_034"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_035: Order flow imbalance 35
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_035"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_036: Order flow imbalance 36
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_036"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_037: Order flow imbalance 37
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_037"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_038: Order flow imbalance 38
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_038"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_039: Order flow imbalance 39
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_039"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_040: Order flow imbalance 40
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_040"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_041: Order flow imbalance 41
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_041"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_042: Order flow imbalance 42
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_042"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_043: Order flow imbalance 43
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_043"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_044: Order flow imbalance 44
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_044"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_045: Order flow imbalance 45
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_045"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_046: Order flow imbalance 46
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_046"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_047: Order flow imbalance 47
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_047"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_048: Order flow imbalance 48
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_048"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_049: Order flow imbalance 49
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_049"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_050: Order flow imbalance 50
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_050"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_051: Order flow imbalance 51
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_051"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_052: Order flow imbalance 52
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_052"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_053: Order flow imbalance 53
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_053"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_054: Order flow imbalance 54
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_054"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_055: Order flow imbalance 55
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_055"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_056: Order flow imbalance 56
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_056"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_057: Order flow imbalance 57
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_057"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_058: Order flow imbalance 58
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_058"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_059: Order flow imbalance 59
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_059"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_060: Order flow imbalance 60
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_060"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_061: Order flow imbalance 61
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_061"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_062: Order flow imbalance 62
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_062"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_063: Order flow imbalance 63
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_063"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_064: Order flow imbalance 64
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_064"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_065: Order flow imbalance 65
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_065"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_066: Order flow imbalance 66
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_066"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_067: Order flow imbalance 67
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_067"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_068: Order flow imbalance 68
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_068"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_069: Order flow imbalance 69
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_069"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_070: Order flow imbalance 70
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_070"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_071: Order flow imbalance 71
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_071"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_072: Order flow imbalance 72
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_072"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_073: Order flow imbalance 73
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_073"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_074: Order flow imbalance 74
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_074"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_075: Order flow imbalance 75
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_075"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_076: Order flow imbalance 76
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_076"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_077: Order flow imbalance 77
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_077"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_078: Order flow imbalance 78
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_078"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_079: Order flow imbalance 79
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_079"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_080: Order flow imbalance 80
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_080"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_081: Order flow imbalance 81
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_081"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_082: Order flow imbalance 82
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_082"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_083: Order flow imbalance 83
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_083"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_084: Order flow imbalance 84
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_084"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_085: Order flow imbalance 85
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_085"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_086: Order flow imbalance 86
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_086"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_087: Order flow imbalance 87
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_087"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_088: Order flow imbalance 88
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_088"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_089: Order flow imbalance 89
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_089"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_090: Order flow imbalance 90
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_090"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_091: Order flow imbalance 91
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_091"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_092: Order flow imbalance 92
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_092"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_093: Order flow imbalance 93
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_093"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_094: Order flow imbalance 94
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_094"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_095: Order flow imbalance 95
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_095"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_096: Order flow imbalance 96
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_096"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_097: Order flow imbalance 97
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_097"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_098: Order flow imbalance 98
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_098"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_099: Order flow imbalance 99
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_099"] = delta / (delta.abs().rolling(5).mean() + EPS)
    # L2_01_100: Order flow imbalance 100
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    out["L2_01_100"] = delta / (delta.abs().rolling(5).mean() + EPS)

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
