"""
Rolling Correlation
Category ID: L2_32
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_32(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Rolling Correlation features"""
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
    
    # L2_32_001: Rolling correlation 1
    corr = close.rolling(1).corr(volume)
    out["L2_32_001"] = corr
    # L2_32_002: Rolling correlation 2
    corr = close.rolling(2).corr(volume)
    out["L2_32_002"] = corr
    # L2_32_003: Rolling correlation 3
    corr = close.rolling(3).corr(volume)
    out["L2_32_003"] = corr
    # L2_32_004: Rolling correlation 4
    corr = close.rolling(4).corr(volume)
    out["L2_32_004"] = corr
    # L2_32_005: Rolling correlation 5
    corr = close.rolling(5).corr(volume)
    out["L2_32_005"] = corr
    # L2_32_006: Rolling correlation 6
    corr = close.rolling(6).corr(volume)
    out["L2_32_006"] = corr
    # L2_32_007: Rolling correlation 7
    corr = close.rolling(7).corr(volume)
    out["L2_32_007"] = corr
    # L2_32_008: Rolling correlation 8
    corr = close.rolling(8).corr(volume)
    out["L2_32_008"] = corr
    # L2_32_009: Rolling correlation 9
    corr = close.rolling(9).corr(volume)
    out["L2_32_009"] = corr
    # L2_32_010: Rolling correlation 10
    corr = close.rolling(10).corr(volume)
    out["L2_32_010"] = corr
    # L2_32_011: Rolling correlation 11
    corr = close.rolling(11).corr(volume)
    out["L2_32_011"] = corr
    # L2_32_012: Rolling correlation 12
    corr = close.rolling(12).corr(volume)
    out["L2_32_012"] = corr
    # L2_32_013: Rolling correlation 13
    corr = close.rolling(13).corr(volume)
    out["L2_32_013"] = corr
    # L2_32_014: Rolling correlation 14
    corr = close.rolling(14).corr(volume)
    out["L2_32_014"] = corr
    # L2_32_015: Rolling correlation 15
    corr = close.rolling(15).corr(volume)
    out["L2_32_015"] = corr
    # L2_32_016: Rolling correlation 16
    corr = close.rolling(16).corr(volume)
    out["L2_32_016"] = corr
    # L2_32_017: Rolling correlation 17
    corr = close.rolling(17).corr(volume)
    out["L2_32_017"] = corr
    # L2_32_018: Rolling correlation 18
    corr = close.rolling(18).corr(volume)
    out["L2_32_018"] = corr
    # L2_32_019: Rolling correlation 19
    corr = close.rolling(19).corr(volume)
    out["L2_32_019"] = corr
    # L2_32_020: Rolling correlation 20
    corr = close.rolling(20).corr(volume)
    out["L2_32_020"] = corr
    # L2_32_021: Rolling correlation 21
    corr = close.rolling(21).corr(volume)
    out["L2_32_021"] = corr
    # L2_32_022: Rolling correlation 22
    corr = close.rolling(22).corr(volume)
    out["L2_32_022"] = corr
    # L2_32_023: Rolling correlation 23
    corr = close.rolling(23).corr(volume)
    out["L2_32_023"] = corr
    # L2_32_024: Rolling correlation 24
    corr = close.rolling(24).corr(volume)
    out["L2_32_024"] = corr
    # L2_32_025: Rolling correlation 25
    corr = close.rolling(25).corr(volume)
    out["L2_32_025"] = corr
    # L2_32_026: Rolling correlation 26
    corr = close.rolling(26).corr(volume)
    out["L2_32_026"] = corr
    # L2_32_027: Rolling correlation 27
    corr = close.rolling(27).corr(volume)
    out["L2_32_027"] = corr
    # L2_32_028: Rolling correlation 28
    corr = close.rolling(28).corr(volume)
    out["L2_32_028"] = corr
    # L2_32_029: Rolling correlation 29
    corr = close.rolling(29).corr(volume)
    out["L2_32_029"] = corr
    # L2_32_030: Rolling correlation 30
    corr = close.rolling(30).corr(volume)
    out["L2_32_030"] = corr
    # L2_32_031: Rolling correlation 31
    corr = close.rolling(31).corr(volume)
    out["L2_32_031"] = corr
    # L2_32_032: Rolling correlation 32
    corr = close.rolling(32).corr(volume)
    out["L2_32_032"] = corr
    # L2_32_033: Rolling correlation 33
    corr = close.rolling(33).corr(volume)
    out["L2_32_033"] = corr
    # L2_32_034: Rolling correlation 34
    corr = close.rolling(34).corr(volume)
    out["L2_32_034"] = corr
    # L2_32_035: Rolling correlation 35
    corr = close.rolling(35).corr(volume)
    out["L2_32_035"] = corr
    # L2_32_036: Rolling correlation 36
    corr = close.rolling(36).corr(volume)
    out["L2_32_036"] = corr
    # L2_32_037: Rolling correlation 37
    corr = close.rolling(37).corr(volume)
    out["L2_32_037"] = corr
    # L2_32_038: Rolling correlation 38
    corr = close.rolling(38).corr(volume)
    out["L2_32_038"] = corr
    # L2_32_039: Rolling correlation 39
    corr = close.rolling(39).corr(volume)
    out["L2_32_039"] = corr
    # L2_32_040: Rolling correlation 40
    corr = close.rolling(40).corr(volume)
    out["L2_32_040"] = corr
    # L2_32_041: Rolling correlation 41
    corr = close.rolling(41).corr(volume)
    out["L2_32_041"] = corr
    # L2_32_042: Rolling correlation 42
    corr = close.rolling(42).corr(volume)
    out["L2_32_042"] = corr
    # L2_32_043: Rolling correlation 43
    corr = close.rolling(43).corr(volume)
    out["L2_32_043"] = corr
    # L2_32_044: Rolling correlation 44
    corr = close.rolling(44).corr(volume)
    out["L2_32_044"] = corr
    # L2_32_045: Rolling correlation 45
    corr = close.rolling(45).corr(volume)
    out["L2_32_045"] = corr
    # L2_32_046: Rolling correlation 46
    corr = close.rolling(46).corr(volume)
    out["L2_32_046"] = corr
    # L2_32_047: Rolling correlation 47
    corr = close.rolling(47).corr(volume)
    out["L2_32_047"] = corr
    # L2_32_048: Rolling correlation 48
    corr = close.rolling(48).corr(volume)
    out["L2_32_048"] = corr
    # L2_32_049: Rolling correlation 49
    corr = close.rolling(49).corr(volume)
    out["L2_32_049"] = corr
    # L2_32_050: Rolling correlation 50
    corr = close.rolling(50).corr(volume)
    out["L2_32_050"] = corr
    # L2_32_051: Rolling correlation 51
    corr = close.rolling(51).corr(volume)
    out["L2_32_051"] = corr
    # L2_32_052: Rolling correlation 52
    corr = close.rolling(52).corr(volume)
    out["L2_32_052"] = corr
    # L2_32_053: Rolling correlation 53
    corr = close.rolling(53).corr(volume)
    out["L2_32_053"] = corr
    # L2_32_054: Rolling correlation 54
    corr = close.rolling(54).corr(volume)
    out["L2_32_054"] = corr
    # L2_32_055: Rolling correlation 55
    corr = close.rolling(55).corr(volume)
    out["L2_32_055"] = corr
    # L2_32_056: Rolling correlation 56
    corr = close.rolling(56).corr(volume)
    out["L2_32_056"] = corr
    # L2_32_057: Rolling correlation 57
    corr = close.rolling(57).corr(volume)
    out["L2_32_057"] = corr
    # L2_32_058: Rolling correlation 58
    corr = close.rolling(58).corr(volume)
    out["L2_32_058"] = corr
    # L2_32_059: Rolling correlation 59
    corr = close.rolling(59).corr(volume)
    out["L2_32_059"] = corr
    # L2_32_060: Rolling correlation 60
    corr = close.rolling(60).corr(volume)
    out["L2_32_060"] = corr
    # L2_32_061: Rolling correlation 61
    corr = close.rolling(61).corr(volume)
    out["L2_32_061"] = corr
    # L2_32_062: Rolling correlation 62
    corr = close.rolling(62).corr(volume)
    out["L2_32_062"] = corr
    # L2_32_063: Rolling correlation 63
    corr = close.rolling(63).corr(volume)
    out["L2_32_063"] = corr
    # L2_32_064: Rolling correlation 64
    corr = close.rolling(64).corr(volume)
    out["L2_32_064"] = corr
    # L2_32_065: Rolling correlation 65
    corr = close.rolling(65).corr(volume)
    out["L2_32_065"] = corr
    # L2_32_066: Rolling correlation 66
    corr = close.rolling(66).corr(volume)
    out["L2_32_066"] = corr
    # L2_32_067: Rolling correlation 67
    corr = close.rolling(67).corr(volume)
    out["L2_32_067"] = corr
    # L2_32_068: Rolling correlation 68
    corr = close.rolling(68).corr(volume)
    out["L2_32_068"] = corr
    # L2_32_069: Rolling correlation 69
    corr = close.rolling(69).corr(volume)
    out["L2_32_069"] = corr
    # L2_32_070: Rolling correlation 70
    corr = close.rolling(70).corr(volume)
    out["L2_32_070"] = corr
    # L2_32_071: Rolling correlation 71
    corr = close.rolling(71).corr(volume)
    out["L2_32_071"] = corr
    # L2_32_072: Rolling correlation 72
    corr = close.rolling(72).corr(volume)
    out["L2_32_072"] = corr
    # L2_32_073: Rolling correlation 73
    corr = close.rolling(73).corr(volume)
    out["L2_32_073"] = corr
    # L2_32_074: Rolling correlation 74
    corr = close.rolling(74).corr(volume)
    out["L2_32_074"] = corr
    # L2_32_075: Rolling correlation 75
    corr = close.rolling(75).corr(volume)
    out["L2_32_075"] = corr
    # L2_32_076: Rolling correlation 76
    corr = close.rolling(76).corr(volume)
    out["L2_32_076"] = corr
    # L2_32_077: Rolling correlation 77
    corr = close.rolling(77).corr(volume)
    out["L2_32_077"] = corr
    # L2_32_078: Rolling correlation 78
    corr = close.rolling(78).corr(volume)
    out["L2_32_078"] = corr
    # L2_32_079: Rolling correlation 79
    corr = close.rolling(79).corr(volume)
    out["L2_32_079"] = corr
    # L2_32_080: Rolling correlation 80
    corr = close.rolling(80).corr(volume)
    out["L2_32_080"] = corr
    # L2_32_081: Rolling correlation 81
    corr = close.rolling(81).corr(volume)
    out["L2_32_081"] = corr
    # L2_32_082: Rolling correlation 82
    corr = close.rolling(82).corr(volume)
    out["L2_32_082"] = corr
    # L2_32_083: Rolling correlation 83
    corr = close.rolling(83).corr(volume)
    out["L2_32_083"] = corr
    # L2_32_084: Rolling correlation 84
    corr = close.rolling(84).corr(volume)
    out["L2_32_084"] = corr
    # L2_32_085: Rolling correlation 85
    corr = close.rolling(85).corr(volume)
    out["L2_32_085"] = corr
    # L2_32_086: Rolling correlation 86
    corr = close.rolling(86).corr(volume)
    out["L2_32_086"] = corr
    # L2_32_087: Rolling correlation 87
    corr = close.rolling(87).corr(volume)
    out["L2_32_087"] = corr
    # L2_32_088: Rolling correlation 88
    corr = close.rolling(88).corr(volume)
    out["L2_32_088"] = corr
    # L2_32_089: Rolling correlation 89
    corr = close.rolling(89).corr(volume)
    out["L2_32_089"] = corr
    # L2_32_090: Rolling correlation 90
    corr = close.rolling(90).corr(volume)
    out["L2_32_090"] = corr
    # L2_32_091: Rolling correlation 91
    corr = close.rolling(91).corr(volume)
    out["L2_32_091"] = corr
    # L2_32_092: Rolling correlation 92
    corr = close.rolling(92).corr(volume)
    out["L2_32_092"] = corr
    # L2_32_093: Rolling correlation 93
    corr = close.rolling(93).corr(volume)
    out["L2_32_093"] = corr
    # L2_32_094: Rolling correlation 94
    corr = close.rolling(94).corr(volume)
    out["L2_32_094"] = corr
    # L2_32_095: Rolling correlation 95
    corr = close.rolling(95).corr(volume)
    out["L2_32_095"] = corr
    # L2_32_096: Rolling correlation 96
    corr = close.rolling(96).corr(volume)
    out["L2_32_096"] = corr
    # L2_32_097: Rolling correlation 97
    corr = close.rolling(97).corr(volume)
    out["L2_32_097"] = corr
    # L2_32_098: Rolling correlation 98
    corr = close.rolling(98).corr(volume)
    out["L2_32_098"] = corr
    # L2_32_099: Rolling correlation 99
    corr = close.rolling(99).corr(volume)
    out["L2_32_099"] = corr
    # L2_32_100: Rolling correlation 100
    corr = close.rolling(100).corr(volume)
    out["L2_32_100"] = corr

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
