"""
Quantile Based
Category ID: L2_37
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_37(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Quantile Based features"""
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
    
    # L2_37_001: Quantile 1
    q = close.rolling(1).quantile(0.01)
    out["L2_37_001"] = close / q
    # L2_37_002: Quantile 2
    q = close.rolling(2).quantile(0.02)
    out["L2_37_002"] = close / q
    # L2_37_003: Quantile 3
    q = close.rolling(3).quantile(0.03)
    out["L2_37_003"] = close / q
    # L2_37_004: Quantile 4
    q = close.rolling(4).quantile(0.04)
    out["L2_37_004"] = close / q
    # L2_37_005: Quantile 5
    q = close.rolling(5).quantile(0.05)
    out["L2_37_005"] = close / q
    # L2_37_006: Quantile 6
    q = close.rolling(6).quantile(0.06)
    out["L2_37_006"] = close / q
    # L2_37_007: Quantile 7
    q = close.rolling(7).quantile(0.07)
    out["L2_37_007"] = close / q
    # L2_37_008: Quantile 8
    q = close.rolling(8).quantile(0.08)
    out["L2_37_008"] = close / q
    # L2_37_009: Quantile 9
    q = close.rolling(9).quantile(0.09)
    out["L2_37_009"] = close / q
    # L2_37_010: Quantile 10
    q = close.rolling(10).quantile(0.1)
    out["L2_37_010"] = close / q
    # L2_37_011: Quantile 11
    q = close.rolling(11).quantile(0.11)
    out["L2_37_011"] = close / q
    # L2_37_012: Quantile 12
    q = close.rolling(12).quantile(0.12)
    out["L2_37_012"] = close / q
    # L2_37_013: Quantile 13
    q = close.rolling(13).quantile(0.13)
    out["L2_37_013"] = close / q
    # L2_37_014: Quantile 14
    q = close.rolling(14).quantile(0.14)
    out["L2_37_014"] = close / q
    # L2_37_015: Quantile 15
    q = close.rolling(15).quantile(0.15)
    out["L2_37_015"] = close / q
    # L2_37_016: Quantile 16
    q = close.rolling(16).quantile(0.16)
    out["L2_37_016"] = close / q
    # L2_37_017: Quantile 17
    q = close.rolling(17).quantile(0.17)
    out["L2_37_017"] = close / q
    # L2_37_018: Quantile 18
    q = close.rolling(18).quantile(0.18)
    out["L2_37_018"] = close / q
    # L2_37_019: Quantile 19
    q = close.rolling(19).quantile(0.19)
    out["L2_37_019"] = close / q
    # L2_37_020: Quantile 20
    q = close.rolling(20).quantile(0.2)
    out["L2_37_020"] = close / q
    # L2_37_021: Quantile 21
    q = close.rolling(21).quantile(0.21)
    out["L2_37_021"] = close / q
    # L2_37_022: Quantile 22
    q = close.rolling(22).quantile(0.22)
    out["L2_37_022"] = close / q
    # L2_37_023: Quantile 23
    q = close.rolling(23).quantile(0.23)
    out["L2_37_023"] = close / q
    # L2_37_024: Quantile 24
    q = close.rolling(24).quantile(0.24)
    out["L2_37_024"] = close / q
    # L2_37_025: Quantile 25
    q = close.rolling(25).quantile(0.25)
    out["L2_37_025"] = close / q
    # L2_37_026: Quantile 26
    q = close.rolling(26).quantile(0.26)
    out["L2_37_026"] = close / q
    # L2_37_027: Quantile 27
    q = close.rolling(27).quantile(0.27)
    out["L2_37_027"] = close / q
    # L2_37_028: Quantile 28
    q = close.rolling(28).quantile(0.28)
    out["L2_37_028"] = close / q
    # L2_37_029: Quantile 29
    q = close.rolling(29).quantile(0.29)
    out["L2_37_029"] = close / q
    # L2_37_030: Quantile 30
    q = close.rolling(30).quantile(0.3)
    out["L2_37_030"] = close / q
    # L2_37_031: Quantile 31
    q = close.rolling(31).quantile(0.31)
    out["L2_37_031"] = close / q
    # L2_37_032: Quantile 32
    q = close.rolling(32).quantile(0.32)
    out["L2_37_032"] = close / q
    # L2_37_033: Quantile 33
    q = close.rolling(33).quantile(0.33)
    out["L2_37_033"] = close / q
    # L2_37_034: Quantile 34
    q = close.rolling(34).quantile(0.34)
    out["L2_37_034"] = close / q
    # L2_37_035: Quantile 35
    q = close.rolling(35).quantile(0.35)
    out["L2_37_035"] = close / q
    # L2_37_036: Quantile 36
    q = close.rolling(36).quantile(0.36)
    out["L2_37_036"] = close / q
    # L2_37_037: Quantile 37
    q = close.rolling(37).quantile(0.37)
    out["L2_37_037"] = close / q
    # L2_37_038: Quantile 38
    q = close.rolling(38).quantile(0.38)
    out["L2_37_038"] = close / q
    # L2_37_039: Quantile 39
    q = close.rolling(39).quantile(0.39)
    out["L2_37_039"] = close / q
    # L2_37_040: Quantile 40
    q = close.rolling(40).quantile(0.4)
    out["L2_37_040"] = close / q
    # L2_37_041: Quantile 41
    q = close.rolling(41).quantile(0.41)
    out["L2_37_041"] = close / q
    # L2_37_042: Quantile 42
    q = close.rolling(42).quantile(0.42)
    out["L2_37_042"] = close / q
    # L2_37_043: Quantile 43
    q = close.rolling(43).quantile(0.43)
    out["L2_37_043"] = close / q
    # L2_37_044: Quantile 44
    q = close.rolling(44).quantile(0.44)
    out["L2_37_044"] = close / q
    # L2_37_045: Quantile 45
    q = close.rolling(45).quantile(0.45)
    out["L2_37_045"] = close / q
    # L2_37_046: Quantile 46
    q = close.rolling(46).quantile(0.46)
    out["L2_37_046"] = close / q
    # L2_37_047: Quantile 47
    q = close.rolling(47).quantile(0.47)
    out["L2_37_047"] = close / q
    # L2_37_048: Quantile 48
    q = close.rolling(48).quantile(0.48)
    out["L2_37_048"] = close / q
    # L2_37_049: Quantile 49
    q = close.rolling(49).quantile(0.49)
    out["L2_37_049"] = close / q
    # L2_37_050: Quantile 50
    q = close.rolling(50).quantile(0.5)
    out["L2_37_050"] = close / q
    # L2_37_051: Quantile 51
    q = close.rolling(51).quantile(0.51)
    out["L2_37_051"] = close / q
    # L2_37_052: Quantile 52
    q = close.rolling(52).quantile(0.52)
    out["L2_37_052"] = close / q
    # L2_37_053: Quantile 53
    q = close.rolling(53).quantile(0.53)
    out["L2_37_053"] = close / q
    # L2_37_054: Quantile 54
    q = close.rolling(54).quantile(0.54)
    out["L2_37_054"] = close / q
    # L2_37_055: Quantile 55
    q = close.rolling(55).quantile(0.55)
    out["L2_37_055"] = close / q
    # L2_37_056: Quantile 56
    q = close.rolling(56).quantile(0.56)
    out["L2_37_056"] = close / q
    # L2_37_057: Quantile 57
    q = close.rolling(57).quantile(0.57)
    out["L2_37_057"] = close / q
    # L2_37_058: Quantile 58
    q = close.rolling(58).quantile(0.58)
    out["L2_37_058"] = close / q
    # L2_37_059: Quantile 59
    q = close.rolling(59).quantile(0.59)
    out["L2_37_059"] = close / q
    # L2_37_060: Quantile 60
    q = close.rolling(60).quantile(0.6)
    out["L2_37_060"] = close / q
    # L2_37_061: Quantile 61
    q = close.rolling(61).quantile(0.61)
    out["L2_37_061"] = close / q
    # L2_37_062: Quantile 62
    q = close.rolling(62).quantile(0.62)
    out["L2_37_062"] = close / q
    # L2_37_063: Quantile 63
    q = close.rolling(63).quantile(0.63)
    out["L2_37_063"] = close / q
    # L2_37_064: Quantile 64
    q = close.rolling(64).quantile(0.64)
    out["L2_37_064"] = close / q
    # L2_37_065: Quantile 65
    q = close.rolling(65).quantile(0.65)
    out["L2_37_065"] = close / q
    # L2_37_066: Quantile 66
    q = close.rolling(66).quantile(0.66)
    out["L2_37_066"] = close / q
    # L2_37_067: Quantile 67
    q = close.rolling(67).quantile(0.67)
    out["L2_37_067"] = close / q
    # L2_37_068: Quantile 68
    q = close.rolling(68).quantile(0.68)
    out["L2_37_068"] = close / q
    # L2_37_069: Quantile 69
    q = close.rolling(69).quantile(0.69)
    out["L2_37_069"] = close / q
    # L2_37_070: Quantile 70
    q = close.rolling(70).quantile(0.7)
    out["L2_37_070"] = close / q
    # L2_37_071: Quantile 71
    q = close.rolling(71).quantile(0.71)
    out["L2_37_071"] = close / q
    # L2_37_072: Quantile 72
    q = close.rolling(72).quantile(0.72)
    out["L2_37_072"] = close / q
    # L2_37_073: Quantile 73
    q = close.rolling(73).quantile(0.73)
    out["L2_37_073"] = close / q
    # L2_37_074: Quantile 74
    q = close.rolling(74).quantile(0.74)
    out["L2_37_074"] = close / q
    # L2_37_075: Quantile 75
    q = close.rolling(75).quantile(0.75)
    out["L2_37_075"] = close / q
    # L2_37_076: Quantile 76
    q = close.rolling(76).quantile(0.76)
    out["L2_37_076"] = close / q
    # L2_37_077: Quantile 77
    q = close.rolling(77).quantile(0.77)
    out["L2_37_077"] = close / q
    # L2_37_078: Quantile 78
    q = close.rolling(78).quantile(0.78)
    out["L2_37_078"] = close / q
    # L2_37_079: Quantile 79
    q = close.rolling(79).quantile(0.79)
    out["L2_37_079"] = close / q
    # L2_37_080: Quantile 80
    q = close.rolling(80).quantile(0.8)
    out["L2_37_080"] = close / q
    # L2_37_081: Quantile 81
    q = close.rolling(81).quantile(0.81)
    out["L2_37_081"] = close / q
    # L2_37_082: Quantile 82
    q = close.rolling(82).quantile(0.82)
    out["L2_37_082"] = close / q
    # L2_37_083: Quantile 83
    q = close.rolling(83).quantile(0.83)
    out["L2_37_083"] = close / q
    # L2_37_084: Quantile 84
    q = close.rolling(84).quantile(0.84)
    out["L2_37_084"] = close / q
    # L2_37_085: Quantile 85
    q = close.rolling(85).quantile(0.85)
    out["L2_37_085"] = close / q
    # L2_37_086: Quantile 86
    q = close.rolling(86).quantile(0.86)
    out["L2_37_086"] = close / q
    # L2_37_087: Quantile 87
    q = close.rolling(87).quantile(0.87)
    out["L2_37_087"] = close / q
    # L2_37_088: Quantile 88
    q = close.rolling(88).quantile(0.88)
    out["L2_37_088"] = close / q
    # L2_37_089: Quantile 89
    q = close.rolling(89).quantile(0.89)
    out["L2_37_089"] = close / q
    # L2_37_090: Quantile 90
    q = close.rolling(90).quantile(0.9)
    out["L2_37_090"] = close / q
    # L2_37_091: Quantile 91
    q = close.rolling(91).quantile(0.91)
    out["L2_37_091"] = close / q
    # L2_37_092: Quantile 92
    q = close.rolling(92).quantile(0.92)
    out["L2_37_092"] = close / q
    # L2_37_093: Quantile 93
    q = close.rolling(93).quantile(0.93)
    out["L2_37_093"] = close / q
    # L2_37_094: Quantile 94
    q = close.rolling(94).quantile(0.94)
    out["L2_37_094"] = close / q
    # L2_37_095: Quantile 95
    q = close.rolling(95).quantile(0.95)
    out["L2_37_095"] = close / q
    # L2_37_096: Quantile 96
    q = close.rolling(96).quantile(0.96)
    out["L2_37_096"] = close / q
    # L2_37_097: Quantile 97
    q = close.rolling(97).quantile(0.97)
    out["L2_37_097"] = close / q
    # L2_37_098: Quantile 98
    q = close.rolling(98).quantile(0.98)
    out["L2_37_098"] = close / q
    # L2_37_099: Quantile 99
    q = close.rolling(99).quantile(0.99)
    out["L2_37_099"] = close / q
    # L2_37_100: Quantile 100
    q = close.rolling(100).quantile(0.5)
    out["L2_37_100"] = close / q

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
