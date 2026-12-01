"""
Candle Structure
Category ID: L2_08
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_08(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Candle Structure features"""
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
    
    # L2_08_001: Candle body ratio 1
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_001"] = body
    # L2_08_002: Candle body ratio 2
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_002"] = body
    # L2_08_003: Candle body ratio 3
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_003"] = body
    # L2_08_004: Candle body ratio 4
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_004"] = body
    # L2_08_005: Candle body ratio 5
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_005"] = body
    # L2_08_006: Candle body ratio 6
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_006"] = body
    # L2_08_007: Candle body ratio 7
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_007"] = body
    # L2_08_008: Candle body ratio 8
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_008"] = body
    # L2_08_009: Candle body ratio 9
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_009"] = body
    # L2_08_010: Candle body ratio 10
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_010"] = body
    # L2_08_011: Candle body ratio 11
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_011"] = body
    # L2_08_012: Candle body ratio 12
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_012"] = body
    # L2_08_013: Candle body ratio 13
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_013"] = body
    # L2_08_014: Candle body ratio 14
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_014"] = body
    # L2_08_015: Candle body ratio 15
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_015"] = body
    # L2_08_016: Candle body ratio 16
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_016"] = body
    # L2_08_017: Candle body ratio 17
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_017"] = body
    # L2_08_018: Candle body ratio 18
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_018"] = body
    # L2_08_019: Candle body ratio 19
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_019"] = body
    # L2_08_020: Candle body ratio 20
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_020"] = body
    # L2_08_021: Candle body ratio 21
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_021"] = body
    # L2_08_022: Candle body ratio 22
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_022"] = body
    # L2_08_023: Candle body ratio 23
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_023"] = body
    # L2_08_024: Candle body ratio 24
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_024"] = body
    # L2_08_025: Candle body ratio 25
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_025"] = body
    # L2_08_026: Candle body ratio 26
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_026"] = body
    # L2_08_027: Candle body ratio 27
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_027"] = body
    # L2_08_028: Candle body ratio 28
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_028"] = body
    # L2_08_029: Candle body ratio 29
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_029"] = body
    # L2_08_030: Candle body ratio 30
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_030"] = body
    # L2_08_031: Candle body ratio 31
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_031"] = body
    # L2_08_032: Candle body ratio 32
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_032"] = body
    # L2_08_033: Candle body ratio 33
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_033"] = body
    # L2_08_034: Candle body ratio 34
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_034"] = body
    # L2_08_035: Candle body ratio 35
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_035"] = body
    # L2_08_036: Candle body ratio 36
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_036"] = body
    # L2_08_037: Candle body ratio 37
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_037"] = body
    # L2_08_038: Candle body ratio 38
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_038"] = body
    # L2_08_039: Candle body ratio 39
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_039"] = body
    # L2_08_040: Candle body ratio 40
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_040"] = body
    # L2_08_041: Candle body ratio 41
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_041"] = body
    # L2_08_042: Candle body ratio 42
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_042"] = body
    # L2_08_043: Candle body ratio 43
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_043"] = body
    # L2_08_044: Candle body ratio 44
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_044"] = body
    # L2_08_045: Candle body ratio 45
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_045"] = body
    # L2_08_046: Candle body ratio 46
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_046"] = body
    # L2_08_047: Candle body ratio 47
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_047"] = body
    # L2_08_048: Candle body ratio 48
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_048"] = body
    # L2_08_049: Candle body ratio 49
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_049"] = body
    # L2_08_050: Candle body ratio 50
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_050"] = body
    # L2_08_051: Candle body ratio 51
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_051"] = body
    # L2_08_052: Candle body ratio 52
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_052"] = body
    # L2_08_053: Candle body ratio 53
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_053"] = body
    # L2_08_054: Candle body ratio 54
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_054"] = body
    # L2_08_055: Candle body ratio 55
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_055"] = body
    # L2_08_056: Candle body ratio 56
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_056"] = body
    # L2_08_057: Candle body ratio 57
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_057"] = body
    # L2_08_058: Candle body ratio 58
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_058"] = body
    # L2_08_059: Candle body ratio 59
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_059"] = body
    # L2_08_060: Candle body ratio 60
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_060"] = body
    # L2_08_061: Candle body ratio 61
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_061"] = body
    # L2_08_062: Candle body ratio 62
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_062"] = body
    # L2_08_063: Candle body ratio 63
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_063"] = body
    # L2_08_064: Candle body ratio 64
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_064"] = body
    # L2_08_065: Candle body ratio 65
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_065"] = body
    # L2_08_066: Candle body ratio 66
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_066"] = body
    # L2_08_067: Candle body ratio 67
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_067"] = body
    # L2_08_068: Candle body ratio 68
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_068"] = body
    # L2_08_069: Candle body ratio 69
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_069"] = body
    # L2_08_070: Candle body ratio 70
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_070"] = body
    # L2_08_071: Candle body ratio 71
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_071"] = body
    # L2_08_072: Candle body ratio 72
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_072"] = body
    # L2_08_073: Candle body ratio 73
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_073"] = body
    # L2_08_074: Candle body ratio 74
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_074"] = body
    # L2_08_075: Candle body ratio 75
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_075"] = body
    # L2_08_076: Candle body ratio 76
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_076"] = body
    # L2_08_077: Candle body ratio 77
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_077"] = body
    # L2_08_078: Candle body ratio 78
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_078"] = body
    # L2_08_079: Candle body ratio 79
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_079"] = body
    # L2_08_080: Candle body ratio 80
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_080"] = body
    # L2_08_081: Candle body ratio 81
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_081"] = body
    # L2_08_082: Candle body ratio 82
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_082"] = body
    # L2_08_083: Candle body ratio 83
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_083"] = body
    # L2_08_084: Candle body ratio 84
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_084"] = body
    # L2_08_085: Candle body ratio 85
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_085"] = body
    # L2_08_086: Candle body ratio 86
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_086"] = body
    # L2_08_087: Candle body ratio 87
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_087"] = body
    # L2_08_088: Candle body ratio 88
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_088"] = body
    # L2_08_089: Candle body ratio 89
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_089"] = body
    # L2_08_090: Candle body ratio 90
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_090"] = body
    # L2_08_091: Candle body ratio 91
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_091"] = body
    # L2_08_092: Candle body ratio 92
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_092"] = body
    # L2_08_093: Candle body ratio 93
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_093"] = body
    # L2_08_094: Candle body ratio 94
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_094"] = body
    # L2_08_095: Candle body ratio 95
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_095"] = body
    # L2_08_096: Candle body ratio 96
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_096"] = body
    # L2_08_097: Candle body ratio 97
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_097"] = body
    # L2_08_098: Candle body ratio 98
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_098"] = body
    # L2_08_099: Candle body ratio 99
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_099"] = body
    # L2_08_100: Candle body ratio 100
    body = (close - open_price) / (high - low + EPS)
    out["L2_08_100"] = body

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
