"""
Exponential Moving Average
Category ID: L2_34
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_34(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Exponential Moving Average features"""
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
    
    # L2_34_001: EMA 1
    ema = close.ewm(span=1).mean()
    out["L2_34_001"] = ema
    # L2_34_002: EMA 2
    ema = close.ewm(span=2).mean()
    out["L2_34_002"] = ema
    # L2_34_003: EMA 3
    ema = close.ewm(span=3).mean()
    out["L2_34_003"] = ema
    # L2_34_004: EMA 4
    ema = close.ewm(span=4).mean()
    out["L2_34_004"] = ema
    # L2_34_005: EMA 5
    ema = close.ewm(span=5).mean()
    out["L2_34_005"] = ema
    # L2_34_006: EMA 6
    ema = close.ewm(span=6).mean()
    out["L2_34_006"] = ema
    # L2_34_007: EMA 7
    ema = close.ewm(span=7).mean()
    out["L2_34_007"] = ema
    # L2_34_008: EMA 8
    ema = close.ewm(span=8).mean()
    out["L2_34_008"] = ema
    # L2_34_009: EMA 9
    ema = close.ewm(span=9).mean()
    out["L2_34_009"] = ema
    # L2_34_010: EMA 10
    ema = close.ewm(span=10).mean()
    out["L2_34_010"] = ema
    # L2_34_011: EMA 11
    ema = close.ewm(span=11).mean()
    out["L2_34_011"] = ema
    # L2_34_012: EMA 12
    ema = close.ewm(span=12).mean()
    out["L2_34_012"] = ema
    # L2_34_013: EMA 13
    ema = close.ewm(span=13).mean()
    out["L2_34_013"] = ema
    # L2_34_014: EMA 14
    ema = close.ewm(span=14).mean()
    out["L2_34_014"] = ema
    # L2_34_015: EMA 15
    ema = close.ewm(span=15).mean()
    out["L2_34_015"] = ema
    # L2_34_016: EMA 16
    ema = close.ewm(span=16).mean()
    out["L2_34_016"] = ema
    # L2_34_017: EMA 17
    ema = close.ewm(span=17).mean()
    out["L2_34_017"] = ema
    # L2_34_018: EMA 18
    ema = close.ewm(span=18).mean()
    out["L2_34_018"] = ema
    # L2_34_019: EMA 19
    ema = close.ewm(span=19).mean()
    out["L2_34_019"] = ema
    # L2_34_020: EMA 20
    ema = close.ewm(span=20).mean()
    out["L2_34_020"] = ema
    # L2_34_021: EMA 21
    ema = close.ewm(span=21).mean()
    out["L2_34_021"] = ema
    # L2_34_022: EMA 22
    ema = close.ewm(span=22).mean()
    out["L2_34_022"] = ema
    # L2_34_023: EMA 23
    ema = close.ewm(span=23).mean()
    out["L2_34_023"] = ema
    # L2_34_024: EMA 24
    ema = close.ewm(span=24).mean()
    out["L2_34_024"] = ema
    # L2_34_025: EMA 25
    ema = close.ewm(span=25).mean()
    out["L2_34_025"] = ema
    # L2_34_026: EMA 26
    ema = close.ewm(span=26).mean()
    out["L2_34_026"] = ema
    # L2_34_027: EMA 27
    ema = close.ewm(span=27).mean()
    out["L2_34_027"] = ema
    # L2_34_028: EMA 28
    ema = close.ewm(span=28).mean()
    out["L2_34_028"] = ema
    # L2_34_029: EMA 29
    ema = close.ewm(span=29).mean()
    out["L2_34_029"] = ema
    # L2_34_030: EMA 30
    ema = close.ewm(span=30).mean()
    out["L2_34_030"] = ema
    # L2_34_031: EMA 31
    ema = close.ewm(span=31).mean()
    out["L2_34_031"] = ema
    # L2_34_032: EMA 32
    ema = close.ewm(span=32).mean()
    out["L2_34_032"] = ema
    # L2_34_033: EMA 33
    ema = close.ewm(span=33).mean()
    out["L2_34_033"] = ema
    # L2_34_034: EMA 34
    ema = close.ewm(span=34).mean()
    out["L2_34_034"] = ema
    # L2_34_035: EMA 35
    ema = close.ewm(span=35).mean()
    out["L2_34_035"] = ema
    # L2_34_036: EMA 36
    ema = close.ewm(span=36).mean()
    out["L2_34_036"] = ema
    # L2_34_037: EMA 37
    ema = close.ewm(span=37).mean()
    out["L2_34_037"] = ema
    # L2_34_038: EMA 38
    ema = close.ewm(span=38).mean()
    out["L2_34_038"] = ema
    # L2_34_039: EMA 39
    ema = close.ewm(span=39).mean()
    out["L2_34_039"] = ema
    # L2_34_040: EMA 40
    ema = close.ewm(span=40).mean()
    out["L2_34_040"] = ema
    # L2_34_041: EMA 41
    ema = close.ewm(span=41).mean()
    out["L2_34_041"] = ema
    # L2_34_042: EMA 42
    ema = close.ewm(span=42).mean()
    out["L2_34_042"] = ema
    # L2_34_043: EMA 43
    ema = close.ewm(span=43).mean()
    out["L2_34_043"] = ema
    # L2_34_044: EMA 44
    ema = close.ewm(span=44).mean()
    out["L2_34_044"] = ema
    # L2_34_045: EMA 45
    ema = close.ewm(span=45).mean()
    out["L2_34_045"] = ema
    # L2_34_046: EMA 46
    ema = close.ewm(span=46).mean()
    out["L2_34_046"] = ema
    # L2_34_047: EMA 47
    ema = close.ewm(span=47).mean()
    out["L2_34_047"] = ema
    # L2_34_048: EMA 48
    ema = close.ewm(span=48).mean()
    out["L2_34_048"] = ema
    # L2_34_049: EMA 49
    ema = close.ewm(span=49).mean()
    out["L2_34_049"] = ema
    # L2_34_050: EMA 50
    ema = close.ewm(span=50).mean()
    out["L2_34_050"] = ema
    # L2_34_051: EMA 51
    ema = close.ewm(span=51).mean()
    out["L2_34_051"] = ema
    # L2_34_052: EMA 52
    ema = close.ewm(span=52).mean()
    out["L2_34_052"] = ema
    # L2_34_053: EMA 53
    ema = close.ewm(span=53).mean()
    out["L2_34_053"] = ema
    # L2_34_054: EMA 54
    ema = close.ewm(span=54).mean()
    out["L2_34_054"] = ema
    # L2_34_055: EMA 55
    ema = close.ewm(span=55).mean()
    out["L2_34_055"] = ema
    # L2_34_056: EMA 56
    ema = close.ewm(span=56).mean()
    out["L2_34_056"] = ema
    # L2_34_057: EMA 57
    ema = close.ewm(span=57).mean()
    out["L2_34_057"] = ema
    # L2_34_058: EMA 58
    ema = close.ewm(span=58).mean()
    out["L2_34_058"] = ema
    # L2_34_059: EMA 59
    ema = close.ewm(span=59).mean()
    out["L2_34_059"] = ema
    # L2_34_060: EMA 60
    ema = close.ewm(span=60).mean()
    out["L2_34_060"] = ema
    # L2_34_061: EMA 61
    ema = close.ewm(span=61).mean()
    out["L2_34_061"] = ema
    # L2_34_062: EMA 62
    ema = close.ewm(span=62).mean()
    out["L2_34_062"] = ema
    # L2_34_063: EMA 63
    ema = close.ewm(span=63).mean()
    out["L2_34_063"] = ema
    # L2_34_064: EMA 64
    ema = close.ewm(span=64).mean()
    out["L2_34_064"] = ema
    # L2_34_065: EMA 65
    ema = close.ewm(span=65).mean()
    out["L2_34_065"] = ema
    # L2_34_066: EMA 66
    ema = close.ewm(span=66).mean()
    out["L2_34_066"] = ema
    # L2_34_067: EMA 67
    ema = close.ewm(span=67).mean()
    out["L2_34_067"] = ema
    # L2_34_068: EMA 68
    ema = close.ewm(span=68).mean()
    out["L2_34_068"] = ema
    # L2_34_069: EMA 69
    ema = close.ewm(span=69).mean()
    out["L2_34_069"] = ema
    # L2_34_070: EMA 70
    ema = close.ewm(span=70).mean()
    out["L2_34_070"] = ema
    # L2_34_071: EMA 71
    ema = close.ewm(span=71).mean()
    out["L2_34_071"] = ema
    # L2_34_072: EMA 72
    ema = close.ewm(span=72).mean()
    out["L2_34_072"] = ema
    # L2_34_073: EMA 73
    ema = close.ewm(span=73).mean()
    out["L2_34_073"] = ema
    # L2_34_074: EMA 74
    ema = close.ewm(span=74).mean()
    out["L2_34_074"] = ema
    # L2_34_075: EMA 75
    ema = close.ewm(span=75).mean()
    out["L2_34_075"] = ema
    # L2_34_076: EMA 76
    ema = close.ewm(span=76).mean()
    out["L2_34_076"] = ema
    # L2_34_077: EMA 77
    ema = close.ewm(span=77).mean()
    out["L2_34_077"] = ema
    # L2_34_078: EMA 78
    ema = close.ewm(span=78).mean()
    out["L2_34_078"] = ema
    # L2_34_079: EMA 79
    ema = close.ewm(span=79).mean()
    out["L2_34_079"] = ema
    # L2_34_080: EMA 80
    ema = close.ewm(span=80).mean()
    out["L2_34_080"] = ema
    # L2_34_081: EMA 81
    ema = close.ewm(span=81).mean()
    out["L2_34_081"] = ema
    # L2_34_082: EMA 82
    ema = close.ewm(span=82).mean()
    out["L2_34_082"] = ema
    # L2_34_083: EMA 83
    ema = close.ewm(span=83).mean()
    out["L2_34_083"] = ema
    # L2_34_084: EMA 84
    ema = close.ewm(span=84).mean()
    out["L2_34_084"] = ema
    # L2_34_085: EMA 85
    ema = close.ewm(span=85).mean()
    out["L2_34_085"] = ema
    # L2_34_086: EMA 86
    ema = close.ewm(span=86).mean()
    out["L2_34_086"] = ema
    # L2_34_087: EMA 87
    ema = close.ewm(span=87).mean()
    out["L2_34_087"] = ema
    # L2_34_088: EMA 88
    ema = close.ewm(span=88).mean()
    out["L2_34_088"] = ema
    # L2_34_089: EMA 89
    ema = close.ewm(span=89).mean()
    out["L2_34_089"] = ema
    # L2_34_090: EMA 90
    ema = close.ewm(span=90).mean()
    out["L2_34_090"] = ema
    # L2_34_091: EMA 91
    ema = close.ewm(span=91).mean()
    out["L2_34_091"] = ema
    # L2_34_092: EMA 92
    ema = close.ewm(span=92).mean()
    out["L2_34_092"] = ema
    # L2_34_093: EMA 93
    ema = close.ewm(span=93).mean()
    out["L2_34_093"] = ema
    # L2_34_094: EMA 94
    ema = close.ewm(span=94).mean()
    out["L2_34_094"] = ema
    # L2_34_095: EMA 95
    ema = close.ewm(span=95).mean()
    out["L2_34_095"] = ema
    # L2_34_096: EMA 96
    ema = close.ewm(span=96).mean()
    out["L2_34_096"] = ema
    # L2_34_097: EMA 97
    ema = close.ewm(span=97).mean()
    out["L2_34_097"] = ema
    # L2_34_098: EMA 98
    ema = close.ewm(span=98).mean()
    out["L2_34_098"] = ema
    # L2_34_099: EMA 99
    ema = close.ewm(span=99).mean()
    out["L2_34_099"] = ema
    # L2_34_100: EMA 100
    ema = close.ewm(span=100).mean()
    out["L2_34_100"] = ema

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
