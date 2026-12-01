"""
Skewness and Kurtosis
Category ID: L2_39
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_39(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Skewness and Kurtosis features"""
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
    
    # L2_39_001: Skewness 1
    skew = close.rolling(1).skew()
    out["L2_39_001"] = skew
    # L2_39_002: Skewness 2
    skew = close.rolling(2).skew()
    out["L2_39_002"] = skew
    # L2_39_003: Skewness 3
    skew = close.rolling(3).skew()
    out["L2_39_003"] = skew
    # L2_39_004: Skewness 4
    skew = close.rolling(4).skew()
    out["L2_39_004"] = skew
    # L2_39_005: Skewness 5
    skew = close.rolling(5).skew()
    out["L2_39_005"] = skew
    # L2_39_006: Skewness 6
    skew = close.rolling(6).skew()
    out["L2_39_006"] = skew
    # L2_39_007: Skewness 7
    skew = close.rolling(7).skew()
    out["L2_39_007"] = skew
    # L2_39_008: Skewness 8
    skew = close.rolling(8).skew()
    out["L2_39_008"] = skew
    # L2_39_009: Skewness 9
    skew = close.rolling(9).skew()
    out["L2_39_009"] = skew
    # L2_39_010: Skewness 10
    skew = close.rolling(10).skew()
    out["L2_39_010"] = skew
    # L2_39_011: Skewness 11
    skew = close.rolling(11).skew()
    out["L2_39_011"] = skew
    # L2_39_012: Skewness 12
    skew = close.rolling(12).skew()
    out["L2_39_012"] = skew
    # L2_39_013: Skewness 13
    skew = close.rolling(13).skew()
    out["L2_39_013"] = skew
    # L2_39_014: Skewness 14
    skew = close.rolling(14).skew()
    out["L2_39_014"] = skew
    # L2_39_015: Skewness 15
    skew = close.rolling(15).skew()
    out["L2_39_015"] = skew
    # L2_39_016: Skewness 16
    skew = close.rolling(16).skew()
    out["L2_39_016"] = skew
    # L2_39_017: Skewness 17
    skew = close.rolling(17).skew()
    out["L2_39_017"] = skew
    # L2_39_018: Skewness 18
    skew = close.rolling(18).skew()
    out["L2_39_018"] = skew
    # L2_39_019: Skewness 19
    skew = close.rolling(19).skew()
    out["L2_39_019"] = skew
    # L2_39_020: Skewness 20
    skew = close.rolling(20).skew()
    out["L2_39_020"] = skew
    # L2_39_021: Skewness 21
    skew = close.rolling(21).skew()
    out["L2_39_021"] = skew
    # L2_39_022: Skewness 22
    skew = close.rolling(22).skew()
    out["L2_39_022"] = skew
    # L2_39_023: Skewness 23
    skew = close.rolling(23).skew()
    out["L2_39_023"] = skew
    # L2_39_024: Skewness 24
    skew = close.rolling(24).skew()
    out["L2_39_024"] = skew
    # L2_39_025: Skewness 25
    skew = close.rolling(25).skew()
    out["L2_39_025"] = skew
    # L2_39_026: Skewness 26
    skew = close.rolling(26).skew()
    out["L2_39_026"] = skew
    # L2_39_027: Skewness 27
    skew = close.rolling(27).skew()
    out["L2_39_027"] = skew
    # L2_39_028: Skewness 28
    skew = close.rolling(28).skew()
    out["L2_39_028"] = skew
    # L2_39_029: Skewness 29
    skew = close.rolling(29).skew()
    out["L2_39_029"] = skew
    # L2_39_030: Skewness 30
    skew = close.rolling(30).skew()
    out["L2_39_030"] = skew
    # L2_39_031: Skewness 31
    skew = close.rolling(31).skew()
    out["L2_39_031"] = skew
    # L2_39_032: Skewness 32
    skew = close.rolling(32).skew()
    out["L2_39_032"] = skew
    # L2_39_033: Skewness 33
    skew = close.rolling(33).skew()
    out["L2_39_033"] = skew
    # L2_39_034: Skewness 34
    skew = close.rolling(34).skew()
    out["L2_39_034"] = skew
    # L2_39_035: Skewness 35
    skew = close.rolling(35).skew()
    out["L2_39_035"] = skew
    # L2_39_036: Skewness 36
    skew = close.rolling(36).skew()
    out["L2_39_036"] = skew
    # L2_39_037: Skewness 37
    skew = close.rolling(37).skew()
    out["L2_39_037"] = skew
    # L2_39_038: Skewness 38
    skew = close.rolling(38).skew()
    out["L2_39_038"] = skew
    # L2_39_039: Skewness 39
    skew = close.rolling(39).skew()
    out["L2_39_039"] = skew
    # L2_39_040: Skewness 40
    skew = close.rolling(40).skew()
    out["L2_39_040"] = skew
    # L2_39_041: Skewness 41
    skew = close.rolling(41).skew()
    out["L2_39_041"] = skew
    # L2_39_042: Skewness 42
    skew = close.rolling(42).skew()
    out["L2_39_042"] = skew
    # L2_39_043: Skewness 43
    skew = close.rolling(43).skew()
    out["L2_39_043"] = skew
    # L2_39_044: Skewness 44
    skew = close.rolling(44).skew()
    out["L2_39_044"] = skew
    # L2_39_045: Skewness 45
    skew = close.rolling(45).skew()
    out["L2_39_045"] = skew
    # L2_39_046: Skewness 46
    skew = close.rolling(46).skew()
    out["L2_39_046"] = skew
    # L2_39_047: Skewness 47
    skew = close.rolling(47).skew()
    out["L2_39_047"] = skew
    # L2_39_048: Skewness 48
    skew = close.rolling(48).skew()
    out["L2_39_048"] = skew
    # L2_39_049: Skewness 49
    skew = close.rolling(49).skew()
    out["L2_39_049"] = skew
    # L2_39_050: Skewness 50
    skew = close.rolling(50).skew()
    out["L2_39_050"] = skew
    # L2_39_051: Skewness 51
    skew = close.rolling(51).skew()
    out["L2_39_051"] = skew
    # L2_39_052: Skewness 52
    skew = close.rolling(52).skew()
    out["L2_39_052"] = skew
    # L2_39_053: Skewness 53
    skew = close.rolling(53).skew()
    out["L2_39_053"] = skew
    # L2_39_054: Skewness 54
    skew = close.rolling(54).skew()
    out["L2_39_054"] = skew
    # L2_39_055: Skewness 55
    skew = close.rolling(55).skew()
    out["L2_39_055"] = skew
    # L2_39_056: Skewness 56
    skew = close.rolling(56).skew()
    out["L2_39_056"] = skew
    # L2_39_057: Skewness 57
    skew = close.rolling(57).skew()
    out["L2_39_057"] = skew
    # L2_39_058: Skewness 58
    skew = close.rolling(58).skew()
    out["L2_39_058"] = skew
    # L2_39_059: Skewness 59
    skew = close.rolling(59).skew()
    out["L2_39_059"] = skew
    # L2_39_060: Skewness 60
    skew = close.rolling(60).skew()
    out["L2_39_060"] = skew
    # L2_39_061: Skewness 61
    skew = close.rolling(61).skew()
    out["L2_39_061"] = skew
    # L2_39_062: Skewness 62
    skew = close.rolling(62).skew()
    out["L2_39_062"] = skew
    # L2_39_063: Skewness 63
    skew = close.rolling(63).skew()
    out["L2_39_063"] = skew
    # L2_39_064: Skewness 64
    skew = close.rolling(64).skew()
    out["L2_39_064"] = skew
    # L2_39_065: Skewness 65
    skew = close.rolling(65).skew()
    out["L2_39_065"] = skew
    # L2_39_066: Skewness 66
    skew = close.rolling(66).skew()
    out["L2_39_066"] = skew
    # L2_39_067: Skewness 67
    skew = close.rolling(67).skew()
    out["L2_39_067"] = skew
    # L2_39_068: Skewness 68
    skew = close.rolling(68).skew()
    out["L2_39_068"] = skew
    # L2_39_069: Skewness 69
    skew = close.rolling(69).skew()
    out["L2_39_069"] = skew
    # L2_39_070: Skewness 70
    skew = close.rolling(70).skew()
    out["L2_39_070"] = skew
    # L2_39_071: Skewness 71
    skew = close.rolling(71).skew()
    out["L2_39_071"] = skew
    # L2_39_072: Skewness 72
    skew = close.rolling(72).skew()
    out["L2_39_072"] = skew
    # L2_39_073: Skewness 73
    skew = close.rolling(73).skew()
    out["L2_39_073"] = skew
    # L2_39_074: Skewness 74
    skew = close.rolling(74).skew()
    out["L2_39_074"] = skew
    # L2_39_075: Skewness 75
    skew = close.rolling(75).skew()
    out["L2_39_075"] = skew
    # L2_39_076: Skewness 76
    skew = close.rolling(76).skew()
    out["L2_39_076"] = skew
    # L2_39_077: Skewness 77
    skew = close.rolling(77).skew()
    out["L2_39_077"] = skew
    # L2_39_078: Skewness 78
    skew = close.rolling(78).skew()
    out["L2_39_078"] = skew
    # L2_39_079: Skewness 79
    skew = close.rolling(79).skew()
    out["L2_39_079"] = skew
    # L2_39_080: Skewness 80
    skew = close.rolling(80).skew()
    out["L2_39_080"] = skew
    # L2_39_081: Skewness 81
    skew = close.rolling(81).skew()
    out["L2_39_081"] = skew
    # L2_39_082: Skewness 82
    skew = close.rolling(82).skew()
    out["L2_39_082"] = skew
    # L2_39_083: Skewness 83
    skew = close.rolling(83).skew()
    out["L2_39_083"] = skew
    # L2_39_084: Skewness 84
    skew = close.rolling(84).skew()
    out["L2_39_084"] = skew
    # L2_39_085: Skewness 85
    skew = close.rolling(85).skew()
    out["L2_39_085"] = skew
    # L2_39_086: Skewness 86
    skew = close.rolling(86).skew()
    out["L2_39_086"] = skew
    # L2_39_087: Skewness 87
    skew = close.rolling(87).skew()
    out["L2_39_087"] = skew
    # L2_39_088: Skewness 88
    skew = close.rolling(88).skew()
    out["L2_39_088"] = skew
    # L2_39_089: Skewness 89
    skew = close.rolling(89).skew()
    out["L2_39_089"] = skew
    # L2_39_090: Skewness 90
    skew = close.rolling(90).skew()
    out["L2_39_090"] = skew
    # L2_39_091: Skewness 91
    skew = close.rolling(91).skew()
    out["L2_39_091"] = skew
    # L2_39_092: Skewness 92
    skew = close.rolling(92).skew()
    out["L2_39_092"] = skew
    # L2_39_093: Skewness 93
    skew = close.rolling(93).skew()
    out["L2_39_093"] = skew
    # L2_39_094: Skewness 94
    skew = close.rolling(94).skew()
    out["L2_39_094"] = skew
    # L2_39_095: Skewness 95
    skew = close.rolling(95).skew()
    out["L2_39_095"] = skew
    # L2_39_096: Skewness 96
    skew = close.rolling(96).skew()
    out["L2_39_096"] = skew
    # L2_39_097: Skewness 97
    skew = close.rolling(97).skew()
    out["L2_39_097"] = skew
    # L2_39_098: Skewness 98
    skew = close.rolling(98).skew()
    out["L2_39_098"] = skew
    # L2_39_099: Skewness 99
    skew = close.rolling(99).skew()
    out["L2_39_099"] = skew
    # L2_39_100: Skewness 100
    skew = close.rolling(100).skew()
    out["L2_39_100"] = skew

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
