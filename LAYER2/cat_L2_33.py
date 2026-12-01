"""
Regression Slope
Category ID: L2_33
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_33(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Regression Slope features"""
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
    
    # L2_33_001: Regression slope 1
    slope = close.rolling(1).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_001"] = slope
    # L2_33_002: Regression slope 2
    slope = close.rolling(2).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_002"] = slope
    # L2_33_003: Regression slope 3
    slope = close.rolling(3).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_003"] = slope
    # L2_33_004: Regression slope 4
    slope = close.rolling(4).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_004"] = slope
    # L2_33_005: Regression slope 5
    slope = close.rolling(5).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_005"] = slope
    # L2_33_006: Regression slope 6
    slope = close.rolling(6).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_006"] = slope
    # L2_33_007: Regression slope 7
    slope = close.rolling(7).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_007"] = slope
    # L2_33_008: Regression slope 8
    slope = close.rolling(8).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_008"] = slope
    # L2_33_009: Regression slope 9
    slope = close.rolling(9).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_009"] = slope
    # L2_33_010: Regression slope 10
    slope = close.rolling(10).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_010"] = slope
    # L2_33_011: Regression slope 11
    slope = close.rolling(11).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_011"] = slope
    # L2_33_012: Regression slope 12
    slope = close.rolling(12).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_012"] = slope
    # L2_33_013: Regression slope 13
    slope = close.rolling(13).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_013"] = slope
    # L2_33_014: Regression slope 14
    slope = close.rolling(14).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_014"] = slope
    # L2_33_015: Regression slope 15
    slope = close.rolling(15).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_015"] = slope
    # L2_33_016: Regression slope 16
    slope = close.rolling(16).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_016"] = slope
    # L2_33_017: Regression slope 17
    slope = close.rolling(17).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_017"] = slope
    # L2_33_018: Regression slope 18
    slope = close.rolling(18).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_018"] = slope
    # L2_33_019: Regression slope 19
    slope = close.rolling(19).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_019"] = slope
    # L2_33_020: Regression slope 20
    slope = close.rolling(20).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_020"] = slope
    # L2_33_021: Regression slope 21
    slope = close.rolling(21).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_021"] = slope
    # L2_33_022: Regression slope 22
    slope = close.rolling(22).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_022"] = slope
    # L2_33_023: Regression slope 23
    slope = close.rolling(23).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_023"] = slope
    # L2_33_024: Regression slope 24
    slope = close.rolling(24).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_024"] = slope
    # L2_33_025: Regression slope 25
    slope = close.rolling(25).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_025"] = slope
    # L2_33_026: Regression slope 26
    slope = close.rolling(26).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_026"] = slope
    # L2_33_027: Regression slope 27
    slope = close.rolling(27).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_027"] = slope
    # L2_33_028: Regression slope 28
    slope = close.rolling(28).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_028"] = slope
    # L2_33_029: Regression slope 29
    slope = close.rolling(29).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_029"] = slope
    # L2_33_030: Regression slope 30
    slope = close.rolling(30).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_030"] = slope
    # L2_33_031: Regression slope 31
    slope = close.rolling(31).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_031"] = slope
    # L2_33_032: Regression slope 32
    slope = close.rolling(32).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_032"] = slope
    # L2_33_033: Regression slope 33
    slope = close.rolling(33).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_033"] = slope
    # L2_33_034: Regression slope 34
    slope = close.rolling(34).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_034"] = slope
    # L2_33_035: Regression slope 35
    slope = close.rolling(35).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_035"] = slope
    # L2_33_036: Regression slope 36
    slope = close.rolling(36).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_036"] = slope
    # L2_33_037: Regression slope 37
    slope = close.rolling(37).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_037"] = slope
    # L2_33_038: Regression slope 38
    slope = close.rolling(38).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_038"] = slope
    # L2_33_039: Regression slope 39
    slope = close.rolling(39).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_039"] = slope
    # L2_33_040: Regression slope 40
    slope = close.rolling(40).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_040"] = slope
    # L2_33_041: Regression slope 41
    slope = close.rolling(41).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_041"] = slope
    # L2_33_042: Regression slope 42
    slope = close.rolling(42).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_042"] = slope
    # L2_33_043: Regression slope 43
    slope = close.rolling(43).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_043"] = slope
    # L2_33_044: Regression slope 44
    slope = close.rolling(44).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_044"] = slope
    # L2_33_045: Regression slope 45
    slope = close.rolling(45).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_045"] = slope
    # L2_33_046: Regression slope 46
    slope = close.rolling(46).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_046"] = slope
    # L2_33_047: Regression slope 47
    slope = close.rolling(47).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_047"] = slope
    # L2_33_048: Regression slope 48
    slope = close.rolling(48).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_048"] = slope
    # L2_33_049: Regression slope 49
    slope = close.rolling(49).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_049"] = slope
    # L2_33_050: Regression slope 50
    slope = close.rolling(50).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_050"] = slope
    # L2_33_051: Regression slope 51
    slope = close.rolling(51).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_051"] = slope
    # L2_33_052: Regression slope 52
    slope = close.rolling(52).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_052"] = slope
    # L2_33_053: Regression slope 53
    slope = close.rolling(53).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_053"] = slope
    # L2_33_054: Regression slope 54
    slope = close.rolling(54).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_054"] = slope
    # L2_33_055: Regression slope 55
    slope = close.rolling(55).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_055"] = slope
    # L2_33_056: Regression slope 56
    slope = close.rolling(56).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_056"] = slope
    # L2_33_057: Regression slope 57
    slope = close.rolling(57).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_057"] = slope
    # L2_33_058: Regression slope 58
    slope = close.rolling(58).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_058"] = slope
    # L2_33_059: Regression slope 59
    slope = close.rolling(59).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_059"] = slope
    # L2_33_060: Regression slope 60
    slope = close.rolling(60).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_060"] = slope
    # L2_33_061: Regression slope 61
    slope = close.rolling(61).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_061"] = slope
    # L2_33_062: Regression slope 62
    slope = close.rolling(62).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_062"] = slope
    # L2_33_063: Regression slope 63
    slope = close.rolling(63).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_063"] = slope
    # L2_33_064: Regression slope 64
    slope = close.rolling(64).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_064"] = slope
    # L2_33_065: Regression slope 65
    slope = close.rolling(65).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_065"] = slope
    # L2_33_066: Regression slope 66
    slope = close.rolling(66).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_066"] = slope
    # L2_33_067: Regression slope 67
    slope = close.rolling(67).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_067"] = slope
    # L2_33_068: Regression slope 68
    slope = close.rolling(68).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_068"] = slope
    # L2_33_069: Regression slope 69
    slope = close.rolling(69).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_069"] = slope
    # L2_33_070: Regression slope 70
    slope = close.rolling(70).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_070"] = slope
    # L2_33_071: Regression slope 71
    slope = close.rolling(71).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_071"] = slope
    # L2_33_072: Regression slope 72
    slope = close.rolling(72).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_072"] = slope
    # L2_33_073: Regression slope 73
    slope = close.rolling(73).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_073"] = slope
    # L2_33_074: Regression slope 74
    slope = close.rolling(74).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_074"] = slope
    # L2_33_075: Regression slope 75
    slope = close.rolling(75).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_075"] = slope
    # L2_33_076: Regression slope 76
    slope = close.rolling(76).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_076"] = slope
    # L2_33_077: Regression slope 77
    slope = close.rolling(77).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_077"] = slope
    # L2_33_078: Regression slope 78
    slope = close.rolling(78).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_078"] = slope
    # L2_33_079: Regression slope 79
    slope = close.rolling(79).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_079"] = slope
    # L2_33_080: Regression slope 80
    slope = close.rolling(80).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_080"] = slope
    # L2_33_081: Regression slope 81
    slope = close.rolling(81).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_081"] = slope
    # L2_33_082: Regression slope 82
    slope = close.rolling(82).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_082"] = slope
    # L2_33_083: Regression slope 83
    slope = close.rolling(83).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_083"] = slope
    # L2_33_084: Regression slope 84
    slope = close.rolling(84).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_084"] = slope
    # L2_33_085: Regression slope 85
    slope = close.rolling(85).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_085"] = slope
    # L2_33_086: Regression slope 86
    slope = close.rolling(86).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_086"] = slope
    # L2_33_087: Regression slope 87
    slope = close.rolling(87).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_087"] = slope
    # L2_33_088: Regression slope 88
    slope = close.rolling(88).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_088"] = slope
    # L2_33_089: Regression slope 89
    slope = close.rolling(89).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_089"] = slope
    # L2_33_090: Regression slope 90
    slope = close.rolling(90).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_090"] = slope
    # L2_33_091: Regression slope 91
    slope = close.rolling(91).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_091"] = slope
    # L2_33_092: Regression slope 92
    slope = close.rolling(92).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_092"] = slope
    # L2_33_093: Regression slope 93
    slope = close.rolling(93).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_093"] = slope
    # L2_33_094: Regression slope 94
    slope = close.rolling(94).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_094"] = slope
    # L2_33_095: Regression slope 95
    slope = close.rolling(95).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_095"] = slope
    # L2_33_096: Regression slope 96
    slope = close.rolling(96).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_096"] = slope
    # L2_33_097: Regression slope 97
    slope = close.rolling(97).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_097"] = slope
    # L2_33_098: Regression slope 98
    slope = close.rolling(98).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_098"] = slope
    # L2_33_099: Regression slope 99
    slope = close.rolling(99).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_099"] = slope
    # L2_33_100: Regression slope 100
    slope = close.rolling(100).apply(lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else np.nan)
    out["L2_33_100"] = slope

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
