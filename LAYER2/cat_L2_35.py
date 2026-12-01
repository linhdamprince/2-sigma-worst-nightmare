"""
Weighted Moving Average
Category ID: L2_35
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_35(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Weighted Moving Average features"""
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
    
    # L2_35_001: WMA 1
    wma = close.rolling(1).mean()
    out["L2_35_001"] = wma
    # L2_35_002: WMA 2
    wma = close.rolling(2).mean()
    out["L2_35_002"] = wma
    # L2_35_003: WMA 3
    wma = close.rolling(3).mean()
    out["L2_35_003"] = wma
    # L2_35_004: WMA 4
    wma = close.rolling(4).mean()
    out["L2_35_004"] = wma
    # L2_35_005: WMA 5
    wma = close.rolling(5).mean()
    out["L2_35_005"] = wma
    # L2_35_006: WMA 6
    wma = close.rolling(6).mean()
    out["L2_35_006"] = wma
    # L2_35_007: WMA 7
    wma = close.rolling(7).mean()
    out["L2_35_007"] = wma
    # L2_35_008: WMA 8
    wma = close.rolling(8).mean()
    out["L2_35_008"] = wma
    # L2_35_009: WMA 9
    wma = close.rolling(9).mean()
    out["L2_35_009"] = wma
    # L2_35_010: WMA 10
    wma = close.rolling(10).mean()
    out["L2_35_010"] = wma
    # L2_35_011: WMA 11
    wma = close.rolling(11).mean()
    out["L2_35_011"] = wma
    # L2_35_012: WMA 12
    wma = close.rolling(12).mean()
    out["L2_35_012"] = wma
    # L2_35_013: WMA 13
    wma = close.rolling(13).mean()
    out["L2_35_013"] = wma
    # L2_35_014: WMA 14
    wma = close.rolling(14).mean()
    out["L2_35_014"] = wma
    # L2_35_015: WMA 15
    wma = close.rolling(15).mean()
    out["L2_35_015"] = wma
    # L2_35_016: WMA 16
    wma = close.rolling(16).mean()
    out["L2_35_016"] = wma
    # L2_35_017: WMA 17
    wma = close.rolling(17).mean()
    out["L2_35_017"] = wma
    # L2_35_018: WMA 18
    wma = close.rolling(18).mean()
    out["L2_35_018"] = wma
    # L2_35_019: WMA 19
    wma = close.rolling(19).mean()
    out["L2_35_019"] = wma
    # L2_35_020: WMA 20
    wma = close.rolling(20).mean()
    out["L2_35_020"] = wma
    # L2_35_021: WMA 21
    wma = close.rolling(21).mean()
    out["L2_35_021"] = wma
    # L2_35_022: WMA 22
    wma = close.rolling(22).mean()
    out["L2_35_022"] = wma
    # L2_35_023: WMA 23
    wma = close.rolling(23).mean()
    out["L2_35_023"] = wma
    # L2_35_024: WMA 24
    wma = close.rolling(24).mean()
    out["L2_35_024"] = wma
    # L2_35_025: WMA 25
    wma = close.rolling(25).mean()
    out["L2_35_025"] = wma
    # L2_35_026: WMA 26
    wma = close.rolling(26).mean()
    out["L2_35_026"] = wma
    # L2_35_027: WMA 27
    wma = close.rolling(27).mean()
    out["L2_35_027"] = wma
    # L2_35_028: WMA 28
    wma = close.rolling(28).mean()
    out["L2_35_028"] = wma
    # L2_35_029: WMA 29
    wma = close.rolling(29).mean()
    out["L2_35_029"] = wma
    # L2_35_030: WMA 30
    wma = close.rolling(30).mean()
    out["L2_35_030"] = wma
    # L2_35_031: WMA 31
    wma = close.rolling(31).mean()
    out["L2_35_031"] = wma
    # L2_35_032: WMA 32
    wma = close.rolling(32).mean()
    out["L2_35_032"] = wma
    # L2_35_033: WMA 33
    wma = close.rolling(33).mean()
    out["L2_35_033"] = wma
    # L2_35_034: WMA 34
    wma = close.rolling(34).mean()
    out["L2_35_034"] = wma
    # L2_35_035: WMA 35
    wma = close.rolling(35).mean()
    out["L2_35_035"] = wma
    # L2_35_036: WMA 36
    wma = close.rolling(36).mean()
    out["L2_35_036"] = wma
    # L2_35_037: WMA 37
    wma = close.rolling(37).mean()
    out["L2_35_037"] = wma
    # L2_35_038: WMA 38
    wma = close.rolling(38).mean()
    out["L2_35_038"] = wma
    # L2_35_039: WMA 39
    wma = close.rolling(39).mean()
    out["L2_35_039"] = wma
    # L2_35_040: WMA 40
    wma = close.rolling(40).mean()
    out["L2_35_040"] = wma
    # L2_35_041: WMA 41
    wma = close.rolling(41).mean()
    out["L2_35_041"] = wma
    # L2_35_042: WMA 42
    wma = close.rolling(42).mean()
    out["L2_35_042"] = wma
    # L2_35_043: WMA 43
    wma = close.rolling(43).mean()
    out["L2_35_043"] = wma
    # L2_35_044: WMA 44
    wma = close.rolling(44).mean()
    out["L2_35_044"] = wma
    # L2_35_045: WMA 45
    wma = close.rolling(45).mean()
    out["L2_35_045"] = wma
    # L2_35_046: WMA 46
    wma = close.rolling(46).mean()
    out["L2_35_046"] = wma
    # L2_35_047: WMA 47
    wma = close.rolling(47).mean()
    out["L2_35_047"] = wma
    # L2_35_048: WMA 48
    wma = close.rolling(48).mean()
    out["L2_35_048"] = wma
    # L2_35_049: WMA 49
    wma = close.rolling(49).mean()
    out["L2_35_049"] = wma
    # L2_35_050: WMA 50
    wma = close.rolling(50).mean()
    out["L2_35_050"] = wma
    # L2_35_051: WMA 51
    wma = close.rolling(51).mean()
    out["L2_35_051"] = wma
    # L2_35_052: WMA 52
    wma = close.rolling(52).mean()
    out["L2_35_052"] = wma
    # L2_35_053: WMA 53
    wma = close.rolling(53).mean()
    out["L2_35_053"] = wma
    # L2_35_054: WMA 54
    wma = close.rolling(54).mean()
    out["L2_35_054"] = wma
    # L2_35_055: WMA 55
    wma = close.rolling(55).mean()
    out["L2_35_055"] = wma
    # L2_35_056: WMA 56
    wma = close.rolling(56).mean()
    out["L2_35_056"] = wma
    # L2_35_057: WMA 57
    wma = close.rolling(57).mean()
    out["L2_35_057"] = wma
    # L2_35_058: WMA 58
    wma = close.rolling(58).mean()
    out["L2_35_058"] = wma
    # L2_35_059: WMA 59
    wma = close.rolling(59).mean()
    out["L2_35_059"] = wma
    # L2_35_060: WMA 60
    wma = close.rolling(60).mean()
    out["L2_35_060"] = wma
    # L2_35_061: WMA 61
    wma = close.rolling(61).mean()
    out["L2_35_061"] = wma
    # L2_35_062: WMA 62
    wma = close.rolling(62).mean()
    out["L2_35_062"] = wma
    # L2_35_063: WMA 63
    wma = close.rolling(63).mean()
    out["L2_35_063"] = wma
    # L2_35_064: WMA 64
    wma = close.rolling(64).mean()
    out["L2_35_064"] = wma
    # L2_35_065: WMA 65
    wma = close.rolling(65).mean()
    out["L2_35_065"] = wma
    # L2_35_066: WMA 66
    wma = close.rolling(66).mean()
    out["L2_35_066"] = wma
    # L2_35_067: WMA 67
    wma = close.rolling(67).mean()
    out["L2_35_067"] = wma
    # L2_35_068: WMA 68
    wma = close.rolling(68).mean()
    out["L2_35_068"] = wma
    # L2_35_069: WMA 69
    wma = close.rolling(69).mean()
    out["L2_35_069"] = wma
    # L2_35_070: WMA 70
    wma = close.rolling(70).mean()
    out["L2_35_070"] = wma
    # L2_35_071: WMA 71
    wma = close.rolling(71).mean()
    out["L2_35_071"] = wma
    # L2_35_072: WMA 72
    wma = close.rolling(72).mean()
    out["L2_35_072"] = wma
    # L2_35_073: WMA 73
    wma = close.rolling(73).mean()
    out["L2_35_073"] = wma
    # L2_35_074: WMA 74
    wma = close.rolling(74).mean()
    out["L2_35_074"] = wma
    # L2_35_075: WMA 75
    wma = close.rolling(75).mean()
    out["L2_35_075"] = wma
    # L2_35_076: WMA 76
    wma = close.rolling(76).mean()
    out["L2_35_076"] = wma
    # L2_35_077: WMA 77
    wma = close.rolling(77).mean()
    out["L2_35_077"] = wma
    # L2_35_078: WMA 78
    wma = close.rolling(78).mean()
    out["L2_35_078"] = wma
    # L2_35_079: WMA 79
    wma = close.rolling(79).mean()
    out["L2_35_079"] = wma
    # L2_35_080: WMA 80
    wma = close.rolling(80).mean()
    out["L2_35_080"] = wma
    # L2_35_081: WMA 81
    wma = close.rolling(81).mean()
    out["L2_35_081"] = wma
    # L2_35_082: WMA 82
    wma = close.rolling(82).mean()
    out["L2_35_082"] = wma
    # L2_35_083: WMA 83
    wma = close.rolling(83).mean()
    out["L2_35_083"] = wma
    # L2_35_084: WMA 84
    wma = close.rolling(84).mean()
    out["L2_35_084"] = wma
    # L2_35_085: WMA 85
    wma = close.rolling(85).mean()
    out["L2_35_085"] = wma
    # L2_35_086: WMA 86
    wma = close.rolling(86).mean()
    out["L2_35_086"] = wma
    # L2_35_087: WMA 87
    wma = close.rolling(87).mean()
    out["L2_35_087"] = wma
    # L2_35_088: WMA 88
    wma = close.rolling(88).mean()
    out["L2_35_088"] = wma
    # L2_35_089: WMA 89
    wma = close.rolling(89).mean()
    out["L2_35_089"] = wma
    # L2_35_090: WMA 90
    wma = close.rolling(90).mean()
    out["L2_35_090"] = wma
    # L2_35_091: WMA 91
    wma = close.rolling(91).mean()
    out["L2_35_091"] = wma
    # L2_35_092: WMA 92
    wma = close.rolling(92).mean()
    out["L2_35_092"] = wma
    # L2_35_093: WMA 93
    wma = close.rolling(93).mean()
    out["L2_35_093"] = wma
    # L2_35_094: WMA 94
    wma = close.rolling(94).mean()
    out["L2_35_094"] = wma
    # L2_35_095: WMA 95
    wma = close.rolling(95).mean()
    out["L2_35_095"] = wma
    # L2_35_096: WMA 96
    wma = close.rolling(96).mean()
    out["L2_35_096"] = wma
    # L2_35_097: WMA 97
    wma = close.rolling(97).mean()
    out["L2_35_097"] = wma
    # L2_35_098: WMA 98
    wma = close.rolling(98).mean()
    out["L2_35_098"] = wma
    # L2_35_099: WMA 99
    wma = close.rolling(99).mean()
    out["L2_35_099"] = wma
    # L2_35_100: WMA 100
    wma = close.rolling(100).mean()
    out["L2_35_100"] = wma

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
