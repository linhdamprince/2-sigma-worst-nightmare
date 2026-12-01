"""
MACD-like Signals
Category ID: L2_18
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_18(frame: pd.DataFrame) -> pd.DataFrame:
    """Build MACD-like Signals features"""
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
    
    # L2_18_001: MACD-like 1
    ema_fast = close.ewm(span=1).mean()
    ema_slow = close.ewm(span=2).mean()
    macd = ema_fast - ema_slow
    out["L2_18_001"] = macd
    # L2_18_002: MACD-like 2
    ema_fast = close.ewm(span=2).mean()
    ema_slow = close.ewm(span=4).mean()
    macd = ema_fast - ema_slow
    out["L2_18_002"] = macd
    # L2_18_003: MACD-like 3
    ema_fast = close.ewm(span=3).mean()
    ema_slow = close.ewm(span=6).mean()
    macd = ema_fast - ema_slow
    out["L2_18_003"] = macd
    # L2_18_004: MACD-like 4
    ema_fast = close.ewm(span=4).mean()
    ema_slow = close.ewm(span=8).mean()
    macd = ema_fast - ema_slow
    out["L2_18_004"] = macd
    # L2_18_005: MACD-like 5
    ema_fast = close.ewm(span=5).mean()
    ema_slow = close.ewm(span=10).mean()
    macd = ema_fast - ema_slow
    out["L2_18_005"] = macd
    # L2_18_006: MACD-like 6
    ema_fast = close.ewm(span=6).mean()
    ema_slow = close.ewm(span=12).mean()
    macd = ema_fast - ema_slow
    out["L2_18_006"] = macd
    # L2_18_007: MACD-like 7
    ema_fast = close.ewm(span=7).mean()
    ema_slow = close.ewm(span=14).mean()
    macd = ema_fast - ema_slow
    out["L2_18_007"] = macd
    # L2_18_008: MACD-like 8
    ema_fast = close.ewm(span=8).mean()
    ema_slow = close.ewm(span=16).mean()
    macd = ema_fast - ema_slow
    out["L2_18_008"] = macd
    # L2_18_009: MACD-like 9
    ema_fast = close.ewm(span=9).mean()
    ema_slow = close.ewm(span=18).mean()
    macd = ema_fast - ema_slow
    out["L2_18_009"] = macd
    # L2_18_010: MACD-like 10
    ema_fast = close.ewm(span=10).mean()
    ema_slow = close.ewm(span=20).mean()
    macd = ema_fast - ema_slow
    out["L2_18_010"] = macd
    # L2_18_011: MACD-like 11
    ema_fast = close.ewm(span=11).mean()
    ema_slow = close.ewm(span=22).mean()
    macd = ema_fast - ema_slow
    out["L2_18_011"] = macd
    # L2_18_012: MACD-like 12
    ema_fast = close.ewm(span=12).mean()
    ema_slow = close.ewm(span=24).mean()
    macd = ema_fast - ema_slow
    out["L2_18_012"] = macd
    # L2_18_013: MACD-like 13
    ema_fast = close.ewm(span=13).mean()
    ema_slow = close.ewm(span=26).mean()
    macd = ema_fast - ema_slow
    out["L2_18_013"] = macd
    # L2_18_014: MACD-like 14
    ema_fast = close.ewm(span=14).mean()
    ema_slow = close.ewm(span=28).mean()
    macd = ema_fast - ema_slow
    out["L2_18_014"] = macd
    # L2_18_015: MACD-like 15
    ema_fast = close.ewm(span=15).mean()
    ema_slow = close.ewm(span=30).mean()
    macd = ema_fast - ema_slow
    out["L2_18_015"] = macd
    # L2_18_016: MACD-like 16
    ema_fast = close.ewm(span=16).mean()
    ema_slow = close.ewm(span=32).mean()
    macd = ema_fast - ema_slow
    out["L2_18_016"] = macd
    # L2_18_017: MACD-like 17
    ema_fast = close.ewm(span=17).mean()
    ema_slow = close.ewm(span=34).mean()
    macd = ema_fast - ema_slow
    out["L2_18_017"] = macd
    # L2_18_018: MACD-like 18
    ema_fast = close.ewm(span=18).mean()
    ema_slow = close.ewm(span=36).mean()
    macd = ema_fast - ema_slow
    out["L2_18_018"] = macd
    # L2_18_019: MACD-like 19
    ema_fast = close.ewm(span=19).mean()
    ema_slow = close.ewm(span=38).mean()
    macd = ema_fast - ema_slow
    out["L2_18_019"] = macd
    # L2_18_020: MACD-like 20
    ema_fast = close.ewm(span=20).mean()
    ema_slow = close.ewm(span=40).mean()
    macd = ema_fast - ema_slow
    out["L2_18_020"] = macd
    # L2_18_021: MACD-like 21
    ema_fast = close.ewm(span=21).mean()
    ema_slow = close.ewm(span=42).mean()
    macd = ema_fast - ema_slow
    out["L2_18_021"] = macd
    # L2_18_022: MACD-like 22
    ema_fast = close.ewm(span=22).mean()
    ema_slow = close.ewm(span=44).mean()
    macd = ema_fast - ema_slow
    out["L2_18_022"] = macd
    # L2_18_023: MACD-like 23
    ema_fast = close.ewm(span=23).mean()
    ema_slow = close.ewm(span=46).mean()
    macd = ema_fast - ema_slow
    out["L2_18_023"] = macd
    # L2_18_024: MACD-like 24
    ema_fast = close.ewm(span=24).mean()
    ema_slow = close.ewm(span=48).mean()
    macd = ema_fast - ema_slow
    out["L2_18_024"] = macd
    # L2_18_025: MACD-like 25
    ema_fast = close.ewm(span=25).mean()
    ema_slow = close.ewm(span=50).mean()
    macd = ema_fast - ema_slow
    out["L2_18_025"] = macd
    # L2_18_026: MACD-like 26
    ema_fast = close.ewm(span=26).mean()
    ema_slow = close.ewm(span=52).mean()
    macd = ema_fast - ema_slow
    out["L2_18_026"] = macd
    # L2_18_027: MACD-like 27
    ema_fast = close.ewm(span=27).mean()
    ema_slow = close.ewm(span=54).mean()
    macd = ema_fast - ema_slow
    out["L2_18_027"] = macd
    # L2_18_028: MACD-like 28
    ema_fast = close.ewm(span=28).mean()
    ema_slow = close.ewm(span=56).mean()
    macd = ema_fast - ema_slow
    out["L2_18_028"] = macd
    # L2_18_029: MACD-like 29
    ema_fast = close.ewm(span=29).mean()
    ema_slow = close.ewm(span=58).mean()
    macd = ema_fast - ema_slow
    out["L2_18_029"] = macd
    # L2_18_030: MACD-like 30
    ema_fast = close.ewm(span=30).mean()
    ema_slow = close.ewm(span=60).mean()
    macd = ema_fast - ema_slow
    out["L2_18_030"] = macd
    # L2_18_031: MACD-like 31
    ema_fast = close.ewm(span=31).mean()
    ema_slow = close.ewm(span=62).mean()
    macd = ema_fast - ema_slow
    out["L2_18_031"] = macd
    # L2_18_032: MACD-like 32
    ema_fast = close.ewm(span=32).mean()
    ema_slow = close.ewm(span=64).mean()
    macd = ema_fast - ema_slow
    out["L2_18_032"] = macd
    # L2_18_033: MACD-like 33
    ema_fast = close.ewm(span=33).mean()
    ema_slow = close.ewm(span=66).mean()
    macd = ema_fast - ema_slow
    out["L2_18_033"] = macd
    # L2_18_034: MACD-like 34
    ema_fast = close.ewm(span=34).mean()
    ema_slow = close.ewm(span=68).mean()
    macd = ema_fast - ema_slow
    out["L2_18_034"] = macd
    # L2_18_035: MACD-like 35
    ema_fast = close.ewm(span=35).mean()
    ema_slow = close.ewm(span=70).mean()
    macd = ema_fast - ema_slow
    out["L2_18_035"] = macd
    # L2_18_036: MACD-like 36
    ema_fast = close.ewm(span=36).mean()
    ema_slow = close.ewm(span=72).mean()
    macd = ema_fast - ema_slow
    out["L2_18_036"] = macd
    # L2_18_037: MACD-like 37
    ema_fast = close.ewm(span=37).mean()
    ema_slow = close.ewm(span=74).mean()
    macd = ema_fast - ema_slow
    out["L2_18_037"] = macd
    # L2_18_038: MACD-like 38
    ema_fast = close.ewm(span=38).mean()
    ema_slow = close.ewm(span=76).mean()
    macd = ema_fast - ema_slow
    out["L2_18_038"] = macd
    # L2_18_039: MACD-like 39
    ema_fast = close.ewm(span=39).mean()
    ema_slow = close.ewm(span=78).mean()
    macd = ema_fast - ema_slow
    out["L2_18_039"] = macd
    # L2_18_040: MACD-like 40
    ema_fast = close.ewm(span=40).mean()
    ema_slow = close.ewm(span=80).mean()
    macd = ema_fast - ema_slow
    out["L2_18_040"] = macd
    # L2_18_041: MACD-like 41
    ema_fast = close.ewm(span=41).mean()
    ema_slow = close.ewm(span=82).mean()
    macd = ema_fast - ema_slow
    out["L2_18_041"] = macd
    # L2_18_042: MACD-like 42
    ema_fast = close.ewm(span=42).mean()
    ema_slow = close.ewm(span=84).mean()
    macd = ema_fast - ema_slow
    out["L2_18_042"] = macd
    # L2_18_043: MACD-like 43
    ema_fast = close.ewm(span=43).mean()
    ema_slow = close.ewm(span=86).mean()
    macd = ema_fast - ema_slow
    out["L2_18_043"] = macd
    # L2_18_044: MACD-like 44
    ema_fast = close.ewm(span=44).mean()
    ema_slow = close.ewm(span=88).mean()
    macd = ema_fast - ema_slow
    out["L2_18_044"] = macd
    # L2_18_045: MACD-like 45
    ema_fast = close.ewm(span=45).mean()
    ema_slow = close.ewm(span=90).mean()
    macd = ema_fast - ema_slow
    out["L2_18_045"] = macd
    # L2_18_046: MACD-like 46
    ema_fast = close.ewm(span=46).mean()
    ema_slow = close.ewm(span=92).mean()
    macd = ema_fast - ema_slow
    out["L2_18_046"] = macd
    # L2_18_047: MACD-like 47
    ema_fast = close.ewm(span=47).mean()
    ema_slow = close.ewm(span=94).mean()
    macd = ema_fast - ema_slow
    out["L2_18_047"] = macd
    # L2_18_048: MACD-like 48
    ema_fast = close.ewm(span=48).mean()
    ema_slow = close.ewm(span=96).mean()
    macd = ema_fast - ema_slow
    out["L2_18_048"] = macd
    # L2_18_049: MACD-like 49
    ema_fast = close.ewm(span=49).mean()
    ema_slow = close.ewm(span=98).mean()
    macd = ema_fast - ema_slow
    out["L2_18_049"] = macd
    # L2_18_050: MACD-like 50
    ema_fast = close.ewm(span=50).mean()
    ema_slow = close.ewm(span=100).mean()
    macd = ema_fast - ema_slow
    out["L2_18_050"] = macd
    # L2_18_051: MACD-like 51
    ema_fast = close.ewm(span=51).mean()
    ema_slow = close.ewm(span=102).mean()
    macd = ema_fast - ema_slow
    out["L2_18_051"] = macd
    # L2_18_052: MACD-like 52
    ema_fast = close.ewm(span=52).mean()
    ema_slow = close.ewm(span=104).mean()
    macd = ema_fast - ema_slow
    out["L2_18_052"] = macd
    # L2_18_053: MACD-like 53
    ema_fast = close.ewm(span=53).mean()
    ema_slow = close.ewm(span=106).mean()
    macd = ema_fast - ema_slow
    out["L2_18_053"] = macd
    # L2_18_054: MACD-like 54
    ema_fast = close.ewm(span=54).mean()
    ema_slow = close.ewm(span=108).mean()
    macd = ema_fast - ema_slow
    out["L2_18_054"] = macd
    # L2_18_055: MACD-like 55
    ema_fast = close.ewm(span=55).mean()
    ema_slow = close.ewm(span=110).mean()
    macd = ema_fast - ema_slow
    out["L2_18_055"] = macd
    # L2_18_056: MACD-like 56
    ema_fast = close.ewm(span=56).mean()
    ema_slow = close.ewm(span=112).mean()
    macd = ema_fast - ema_slow
    out["L2_18_056"] = macd
    # L2_18_057: MACD-like 57
    ema_fast = close.ewm(span=57).mean()
    ema_slow = close.ewm(span=114).mean()
    macd = ema_fast - ema_slow
    out["L2_18_057"] = macd
    # L2_18_058: MACD-like 58
    ema_fast = close.ewm(span=58).mean()
    ema_slow = close.ewm(span=116).mean()
    macd = ema_fast - ema_slow
    out["L2_18_058"] = macd
    # L2_18_059: MACD-like 59
    ema_fast = close.ewm(span=59).mean()
    ema_slow = close.ewm(span=118).mean()
    macd = ema_fast - ema_slow
    out["L2_18_059"] = macd
    # L2_18_060: MACD-like 60
    ema_fast = close.ewm(span=60).mean()
    ema_slow = close.ewm(span=120).mean()
    macd = ema_fast - ema_slow
    out["L2_18_060"] = macd
    # L2_18_061: MACD-like 61
    ema_fast = close.ewm(span=61).mean()
    ema_slow = close.ewm(span=122).mean()
    macd = ema_fast - ema_slow
    out["L2_18_061"] = macd
    # L2_18_062: MACD-like 62
    ema_fast = close.ewm(span=62).mean()
    ema_slow = close.ewm(span=124).mean()
    macd = ema_fast - ema_slow
    out["L2_18_062"] = macd
    # L2_18_063: MACD-like 63
    ema_fast = close.ewm(span=63).mean()
    ema_slow = close.ewm(span=126).mean()
    macd = ema_fast - ema_slow
    out["L2_18_063"] = macd
    # L2_18_064: MACD-like 64
    ema_fast = close.ewm(span=64).mean()
    ema_slow = close.ewm(span=128).mean()
    macd = ema_fast - ema_slow
    out["L2_18_064"] = macd
    # L2_18_065: MACD-like 65
    ema_fast = close.ewm(span=65).mean()
    ema_slow = close.ewm(span=130).mean()
    macd = ema_fast - ema_slow
    out["L2_18_065"] = macd
    # L2_18_066: MACD-like 66
    ema_fast = close.ewm(span=66).mean()
    ema_slow = close.ewm(span=132).mean()
    macd = ema_fast - ema_slow
    out["L2_18_066"] = macd
    # L2_18_067: MACD-like 67
    ema_fast = close.ewm(span=67).mean()
    ema_slow = close.ewm(span=134).mean()
    macd = ema_fast - ema_slow
    out["L2_18_067"] = macd
    # L2_18_068: MACD-like 68
    ema_fast = close.ewm(span=68).mean()
    ema_slow = close.ewm(span=136).mean()
    macd = ema_fast - ema_slow
    out["L2_18_068"] = macd
    # L2_18_069: MACD-like 69
    ema_fast = close.ewm(span=69).mean()
    ema_slow = close.ewm(span=138).mean()
    macd = ema_fast - ema_slow
    out["L2_18_069"] = macd
    # L2_18_070: MACD-like 70
    ema_fast = close.ewm(span=70).mean()
    ema_slow = close.ewm(span=140).mean()
    macd = ema_fast - ema_slow
    out["L2_18_070"] = macd
    # L2_18_071: MACD-like 71
    ema_fast = close.ewm(span=71).mean()
    ema_slow = close.ewm(span=142).mean()
    macd = ema_fast - ema_slow
    out["L2_18_071"] = macd
    # L2_18_072: MACD-like 72
    ema_fast = close.ewm(span=72).mean()
    ema_slow = close.ewm(span=144).mean()
    macd = ema_fast - ema_slow
    out["L2_18_072"] = macd
    # L2_18_073: MACD-like 73
    ema_fast = close.ewm(span=73).mean()
    ema_slow = close.ewm(span=146).mean()
    macd = ema_fast - ema_slow
    out["L2_18_073"] = macd
    # L2_18_074: MACD-like 74
    ema_fast = close.ewm(span=74).mean()
    ema_slow = close.ewm(span=148).mean()
    macd = ema_fast - ema_slow
    out["L2_18_074"] = macd
    # L2_18_075: MACD-like 75
    ema_fast = close.ewm(span=75).mean()
    ema_slow = close.ewm(span=150).mean()
    macd = ema_fast - ema_slow
    out["L2_18_075"] = macd
    # L2_18_076: MACD-like 76
    ema_fast = close.ewm(span=76).mean()
    ema_slow = close.ewm(span=152).mean()
    macd = ema_fast - ema_slow
    out["L2_18_076"] = macd
    # L2_18_077: MACD-like 77
    ema_fast = close.ewm(span=77).mean()
    ema_slow = close.ewm(span=154).mean()
    macd = ema_fast - ema_slow
    out["L2_18_077"] = macd
    # L2_18_078: MACD-like 78
    ema_fast = close.ewm(span=78).mean()
    ema_slow = close.ewm(span=156).mean()
    macd = ema_fast - ema_slow
    out["L2_18_078"] = macd
    # L2_18_079: MACD-like 79
    ema_fast = close.ewm(span=79).mean()
    ema_slow = close.ewm(span=158).mean()
    macd = ema_fast - ema_slow
    out["L2_18_079"] = macd
    # L2_18_080: MACD-like 80
    ema_fast = close.ewm(span=80).mean()
    ema_slow = close.ewm(span=160).mean()
    macd = ema_fast - ema_slow
    out["L2_18_080"] = macd
    # L2_18_081: MACD-like 81
    ema_fast = close.ewm(span=81).mean()
    ema_slow = close.ewm(span=162).mean()
    macd = ema_fast - ema_slow
    out["L2_18_081"] = macd
    # L2_18_082: MACD-like 82
    ema_fast = close.ewm(span=82).mean()
    ema_slow = close.ewm(span=164).mean()
    macd = ema_fast - ema_slow
    out["L2_18_082"] = macd
    # L2_18_083: MACD-like 83
    ema_fast = close.ewm(span=83).mean()
    ema_slow = close.ewm(span=166).mean()
    macd = ema_fast - ema_slow
    out["L2_18_083"] = macd
    # L2_18_084: MACD-like 84
    ema_fast = close.ewm(span=84).mean()
    ema_slow = close.ewm(span=168).mean()
    macd = ema_fast - ema_slow
    out["L2_18_084"] = macd
    # L2_18_085: MACD-like 85
    ema_fast = close.ewm(span=85).mean()
    ema_slow = close.ewm(span=170).mean()
    macd = ema_fast - ema_slow
    out["L2_18_085"] = macd
    # L2_18_086: MACD-like 86
    ema_fast = close.ewm(span=86).mean()
    ema_slow = close.ewm(span=172).mean()
    macd = ema_fast - ema_slow
    out["L2_18_086"] = macd
    # L2_18_087: MACD-like 87
    ema_fast = close.ewm(span=87).mean()
    ema_slow = close.ewm(span=174).mean()
    macd = ema_fast - ema_slow
    out["L2_18_087"] = macd
    # L2_18_088: MACD-like 88
    ema_fast = close.ewm(span=88).mean()
    ema_slow = close.ewm(span=176).mean()
    macd = ema_fast - ema_slow
    out["L2_18_088"] = macd
    # L2_18_089: MACD-like 89
    ema_fast = close.ewm(span=89).mean()
    ema_slow = close.ewm(span=178).mean()
    macd = ema_fast - ema_slow
    out["L2_18_089"] = macd
    # L2_18_090: MACD-like 90
    ema_fast = close.ewm(span=90).mean()
    ema_slow = close.ewm(span=180).mean()
    macd = ema_fast - ema_slow
    out["L2_18_090"] = macd
    # L2_18_091: MACD-like 91
    ema_fast = close.ewm(span=91).mean()
    ema_slow = close.ewm(span=182).mean()
    macd = ema_fast - ema_slow
    out["L2_18_091"] = macd
    # L2_18_092: MACD-like 92
    ema_fast = close.ewm(span=92).mean()
    ema_slow = close.ewm(span=184).mean()
    macd = ema_fast - ema_slow
    out["L2_18_092"] = macd
    # L2_18_093: MACD-like 93
    ema_fast = close.ewm(span=93).mean()
    ema_slow = close.ewm(span=186).mean()
    macd = ema_fast - ema_slow
    out["L2_18_093"] = macd
    # L2_18_094: MACD-like 94
    ema_fast = close.ewm(span=94).mean()
    ema_slow = close.ewm(span=188).mean()
    macd = ema_fast - ema_slow
    out["L2_18_094"] = macd
    # L2_18_095: MACD-like 95
    ema_fast = close.ewm(span=95).mean()
    ema_slow = close.ewm(span=190).mean()
    macd = ema_fast - ema_slow
    out["L2_18_095"] = macd
    # L2_18_096: MACD-like 96
    ema_fast = close.ewm(span=96).mean()
    ema_slow = close.ewm(span=192).mean()
    macd = ema_fast - ema_slow
    out["L2_18_096"] = macd
    # L2_18_097: MACD-like 97
    ema_fast = close.ewm(span=97).mean()
    ema_slow = close.ewm(span=194).mean()
    macd = ema_fast - ema_slow
    out["L2_18_097"] = macd
    # L2_18_098: MACD-like 98
    ema_fast = close.ewm(span=98).mean()
    ema_slow = close.ewm(span=196).mean()
    macd = ema_fast - ema_slow
    out["L2_18_098"] = macd
    # L2_18_099: MACD-like 99
    ema_fast = close.ewm(span=99).mean()
    ema_slow = close.ewm(span=198).mean()
    macd = ema_fast - ema_slow
    out["L2_18_099"] = macd
    # L2_18_100: MACD-like 100
    ema_fast = close.ewm(span=100).mean()
    ema_slow = close.ewm(span=200).mean()
    macd = ema_fast - ema_slow
    out["L2_18_100"] = macd

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
