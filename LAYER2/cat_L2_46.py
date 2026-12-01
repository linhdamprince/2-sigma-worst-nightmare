"""
Keltner Channel
Category ID: L2_46
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_46(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Keltner Channel features"""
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
    
    # L2_46_001: Keltner upper 1
    kc = close.rolling(1).std() * 2
    upper = close + kc
    out["L2_46_001"] = (close - upper) / upper
    # L2_46_002: Keltner upper 2
    kc = close.rolling(2).std() * 2
    upper = close + kc
    out["L2_46_002"] = (close - upper) / upper
    # L2_46_003: Keltner upper 3
    kc = close.rolling(3).std() * 2
    upper = close + kc
    out["L2_46_003"] = (close - upper) / upper
    # L2_46_004: Keltner upper 4
    kc = close.rolling(4).std() * 2
    upper = close + kc
    out["L2_46_004"] = (close - upper) / upper
    # L2_46_005: Keltner upper 5
    kc = close.rolling(5).std() * 2
    upper = close + kc
    out["L2_46_005"] = (close - upper) / upper
    # L2_46_006: Keltner upper 6
    kc = close.rolling(6).std() * 2
    upper = close + kc
    out["L2_46_006"] = (close - upper) / upper
    # L2_46_007: Keltner upper 7
    kc = close.rolling(7).std() * 2
    upper = close + kc
    out["L2_46_007"] = (close - upper) / upper
    # L2_46_008: Keltner upper 8
    kc = close.rolling(8).std() * 2
    upper = close + kc
    out["L2_46_008"] = (close - upper) / upper
    # L2_46_009: Keltner upper 9
    kc = close.rolling(9).std() * 2
    upper = close + kc
    out["L2_46_009"] = (close - upper) / upper
    # L2_46_010: Keltner upper 10
    kc = close.rolling(10).std() * 2
    upper = close + kc
    out["L2_46_010"] = (close - upper) / upper
    # L2_46_011: Keltner upper 11
    kc = close.rolling(11).std() * 2
    upper = close + kc
    out["L2_46_011"] = (close - upper) / upper
    # L2_46_012: Keltner upper 12
    kc = close.rolling(12).std() * 2
    upper = close + kc
    out["L2_46_012"] = (close - upper) / upper
    # L2_46_013: Keltner upper 13
    kc = close.rolling(13).std() * 2
    upper = close + kc
    out["L2_46_013"] = (close - upper) / upper
    # L2_46_014: Keltner upper 14
    kc = close.rolling(14).std() * 2
    upper = close + kc
    out["L2_46_014"] = (close - upper) / upper
    # L2_46_015: Keltner upper 15
    kc = close.rolling(15).std() * 2
    upper = close + kc
    out["L2_46_015"] = (close - upper) / upper
    # L2_46_016: Keltner upper 16
    kc = close.rolling(16).std() * 2
    upper = close + kc
    out["L2_46_016"] = (close - upper) / upper
    # L2_46_017: Keltner upper 17
    kc = close.rolling(17).std() * 2
    upper = close + kc
    out["L2_46_017"] = (close - upper) / upper
    # L2_46_018: Keltner upper 18
    kc = close.rolling(18).std() * 2
    upper = close + kc
    out["L2_46_018"] = (close - upper) / upper
    # L2_46_019: Keltner upper 19
    kc = close.rolling(19).std() * 2
    upper = close + kc
    out["L2_46_019"] = (close - upper) / upper
    # L2_46_020: Keltner upper 20
    kc = close.rolling(20).std() * 2
    upper = close + kc
    out["L2_46_020"] = (close - upper) / upper
    # L2_46_021: Keltner upper 21
    kc = close.rolling(21).std() * 2
    upper = close + kc
    out["L2_46_021"] = (close - upper) / upper
    # L2_46_022: Keltner upper 22
    kc = close.rolling(22).std() * 2
    upper = close + kc
    out["L2_46_022"] = (close - upper) / upper
    # L2_46_023: Keltner upper 23
    kc = close.rolling(23).std() * 2
    upper = close + kc
    out["L2_46_023"] = (close - upper) / upper
    # L2_46_024: Keltner upper 24
    kc = close.rolling(24).std() * 2
    upper = close + kc
    out["L2_46_024"] = (close - upper) / upper
    # L2_46_025: Keltner upper 25
    kc = close.rolling(25).std() * 2
    upper = close + kc
    out["L2_46_025"] = (close - upper) / upper
    # L2_46_026: Keltner upper 26
    kc = close.rolling(26).std() * 2
    upper = close + kc
    out["L2_46_026"] = (close - upper) / upper
    # L2_46_027: Keltner upper 27
    kc = close.rolling(27).std() * 2
    upper = close + kc
    out["L2_46_027"] = (close - upper) / upper
    # L2_46_028: Keltner upper 28
    kc = close.rolling(28).std() * 2
    upper = close + kc
    out["L2_46_028"] = (close - upper) / upper
    # L2_46_029: Keltner upper 29
    kc = close.rolling(29).std() * 2
    upper = close + kc
    out["L2_46_029"] = (close - upper) / upper
    # L2_46_030: Keltner upper 30
    kc = close.rolling(30).std() * 2
    upper = close + kc
    out["L2_46_030"] = (close - upper) / upper
    # L2_46_031: Keltner upper 31
    kc = close.rolling(31).std() * 2
    upper = close + kc
    out["L2_46_031"] = (close - upper) / upper
    # L2_46_032: Keltner upper 32
    kc = close.rolling(32).std() * 2
    upper = close + kc
    out["L2_46_032"] = (close - upper) / upper
    # L2_46_033: Keltner upper 33
    kc = close.rolling(33).std() * 2
    upper = close + kc
    out["L2_46_033"] = (close - upper) / upper
    # L2_46_034: Keltner upper 34
    kc = close.rolling(34).std() * 2
    upper = close + kc
    out["L2_46_034"] = (close - upper) / upper
    # L2_46_035: Keltner upper 35
    kc = close.rolling(35).std() * 2
    upper = close + kc
    out["L2_46_035"] = (close - upper) / upper
    # L2_46_036: Keltner upper 36
    kc = close.rolling(36).std() * 2
    upper = close + kc
    out["L2_46_036"] = (close - upper) / upper
    # L2_46_037: Keltner upper 37
    kc = close.rolling(37).std() * 2
    upper = close + kc
    out["L2_46_037"] = (close - upper) / upper
    # L2_46_038: Keltner upper 38
    kc = close.rolling(38).std() * 2
    upper = close + kc
    out["L2_46_038"] = (close - upper) / upper
    # L2_46_039: Keltner upper 39
    kc = close.rolling(39).std() * 2
    upper = close + kc
    out["L2_46_039"] = (close - upper) / upper
    # L2_46_040: Keltner upper 40
    kc = close.rolling(40).std() * 2
    upper = close + kc
    out["L2_46_040"] = (close - upper) / upper
    # L2_46_041: Keltner upper 41
    kc = close.rolling(41).std() * 2
    upper = close + kc
    out["L2_46_041"] = (close - upper) / upper
    # L2_46_042: Keltner upper 42
    kc = close.rolling(42).std() * 2
    upper = close + kc
    out["L2_46_042"] = (close - upper) / upper
    # L2_46_043: Keltner upper 43
    kc = close.rolling(43).std() * 2
    upper = close + kc
    out["L2_46_043"] = (close - upper) / upper
    # L2_46_044: Keltner upper 44
    kc = close.rolling(44).std() * 2
    upper = close + kc
    out["L2_46_044"] = (close - upper) / upper
    # L2_46_045: Keltner upper 45
    kc = close.rolling(45).std() * 2
    upper = close + kc
    out["L2_46_045"] = (close - upper) / upper
    # L2_46_046: Keltner upper 46
    kc = close.rolling(46).std() * 2
    upper = close + kc
    out["L2_46_046"] = (close - upper) / upper
    # L2_46_047: Keltner upper 47
    kc = close.rolling(47).std() * 2
    upper = close + kc
    out["L2_46_047"] = (close - upper) / upper
    # L2_46_048: Keltner upper 48
    kc = close.rolling(48).std() * 2
    upper = close + kc
    out["L2_46_048"] = (close - upper) / upper
    # L2_46_049: Keltner upper 49
    kc = close.rolling(49).std() * 2
    upper = close + kc
    out["L2_46_049"] = (close - upper) / upper
    # L2_46_050: Keltner upper 50
    kc = close.rolling(50).std() * 2
    upper = close + kc
    out["L2_46_050"] = (close - upper) / upper
    # L2_46_051: Keltner upper 51
    kc = close.rolling(51).std() * 2
    upper = close + kc
    out["L2_46_051"] = (close - upper) / upper
    # L2_46_052: Keltner upper 52
    kc = close.rolling(52).std() * 2
    upper = close + kc
    out["L2_46_052"] = (close - upper) / upper
    # L2_46_053: Keltner upper 53
    kc = close.rolling(53).std() * 2
    upper = close + kc
    out["L2_46_053"] = (close - upper) / upper
    # L2_46_054: Keltner upper 54
    kc = close.rolling(54).std() * 2
    upper = close + kc
    out["L2_46_054"] = (close - upper) / upper
    # L2_46_055: Keltner upper 55
    kc = close.rolling(55).std() * 2
    upper = close + kc
    out["L2_46_055"] = (close - upper) / upper
    # L2_46_056: Keltner upper 56
    kc = close.rolling(56).std() * 2
    upper = close + kc
    out["L2_46_056"] = (close - upper) / upper
    # L2_46_057: Keltner upper 57
    kc = close.rolling(57).std() * 2
    upper = close + kc
    out["L2_46_057"] = (close - upper) / upper
    # L2_46_058: Keltner upper 58
    kc = close.rolling(58).std() * 2
    upper = close + kc
    out["L2_46_058"] = (close - upper) / upper
    # L2_46_059: Keltner upper 59
    kc = close.rolling(59).std() * 2
    upper = close + kc
    out["L2_46_059"] = (close - upper) / upper
    # L2_46_060: Keltner upper 60
    kc = close.rolling(60).std() * 2
    upper = close + kc
    out["L2_46_060"] = (close - upper) / upper
    # L2_46_061: Keltner upper 61
    kc = close.rolling(61).std() * 2
    upper = close + kc
    out["L2_46_061"] = (close - upper) / upper
    # L2_46_062: Keltner upper 62
    kc = close.rolling(62).std() * 2
    upper = close + kc
    out["L2_46_062"] = (close - upper) / upper
    # L2_46_063: Keltner upper 63
    kc = close.rolling(63).std() * 2
    upper = close + kc
    out["L2_46_063"] = (close - upper) / upper
    # L2_46_064: Keltner upper 64
    kc = close.rolling(64).std() * 2
    upper = close + kc
    out["L2_46_064"] = (close - upper) / upper
    # L2_46_065: Keltner upper 65
    kc = close.rolling(65).std() * 2
    upper = close + kc
    out["L2_46_065"] = (close - upper) / upper
    # L2_46_066: Keltner upper 66
    kc = close.rolling(66).std() * 2
    upper = close + kc
    out["L2_46_066"] = (close - upper) / upper
    # L2_46_067: Keltner upper 67
    kc = close.rolling(67).std() * 2
    upper = close + kc
    out["L2_46_067"] = (close - upper) / upper
    # L2_46_068: Keltner upper 68
    kc = close.rolling(68).std() * 2
    upper = close + kc
    out["L2_46_068"] = (close - upper) / upper
    # L2_46_069: Keltner upper 69
    kc = close.rolling(69).std() * 2
    upper = close + kc
    out["L2_46_069"] = (close - upper) / upper
    # L2_46_070: Keltner upper 70
    kc = close.rolling(70).std() * 2
    upper = close + kc
    out["L2_46_070"] = (close - upper) / upper
    # L2_46_071: Keltner upper 71
    kc = close.rolling(71).std() * 2
    upper = close + kc
    out["L2_46_071"] = (close - upper) / upper
    # L2_46_072: Keltner upper 72
    kc = close.rolling(72).std() * 2
    upper = close + kc
    out["L2_46_072"] = (close - upper) / upper
    # L2_46_073: Keltner upper 73
    kc = close.rolling(73).std() * 2
    upper = close + kc
    out["L2_46_073"] = (close - upper) / upper
    # L2_46_074: Keltner upper 74
    kc = close.rolling(74).std() * 2
    upper = close + kc
    out["L2_46_074"] = (close - upper) / upper
    # L2_46_075: Keltner upper 75
    kc = close.rolling(75).std() * 2
    upper = close + kc
    out["L2_46_075"] = (close - upper) / upper
    # L2_46_076: Keltner upper 76
    kc = close.rolling(76).std() * 2
    upper = close + kc
    out["L2_46_076"] = (close - upper) / upper
    # L2_46_077: Keltner upper 77
    kc = close.rolling(77).std() * 2
    upper = close + kc
    out["L2_46_077"] = (close - upper) / upper
    # L2_46_078: Keltner upper 78
    kc = close.rolling(78).std() * 2
    upper = close + kc
    out["L2_46_078"] = (close - upper) / upper
    # L2_46_079: Keltner upper 79
    kc = close.rolling(79).std() * 2
    upper = close + kc
    out["L2_46_079"] = (close - upper) / upper
    # L2_46_080: Keltner upper 80
    kc = close.rolling(80).std() * 2
    upper = close + kc
    out["L2_46_080"] = (close - upper) / upper
    # L2_46_081: Keltner upper 81
    kc = close.rolling(81).std() * 2
    upper = close + kc
    out["L2_46_081"] = (close - upper) / upper
    # L2_46_082: Keltner upper 82
    kc = close.rolling(82).std() * 2
    upper = close + kc
    out["L2_46_082"] = (close - upper) / upper
    # L2_46_083: Keltner upper 83
    kc = close.rolling(83).std() * 2
    upper = close + kc
    out["L2_46_083"] = (close - upper) / upper
    # L2_46_084: Keltner upper 84
    kc = close.rolling(84).std() * 2
    upper = close + kc
    out["L2_46_084"] = (close - upper) / upper
    # L2_46_085: Keltner upper 85
    kc = close.rolling(85).std() * 2
    upper = close + kc
    out["L2_46_085"] = (close - upper) / upper
    # L2_46_086: Keltner upper 86
    kc = close.rolling(86).std() * 2
    upper = close + kc
    out["L2_46_086"] = (close - upper) / upper
    # L2_46_087: Keltner upper 87
    kc = close.rolling(87).std() * 2
    upper = close + kc
    out["L2_46_087"] = (close - upper) / upper
    # L2_46_088: Keltner upper 88
    kc = close.rolling(88).std() * 2
    upper = close + kc
    out["L2_46_088"] = (close - upper) / upper
    # L2_46_089: Keltner upper 89
    kc = close.rolling(89).std() * 2
    upper = close + kc
    out["L2_46_089"] = (close - upper) / upper
    # L2_46_090: Keltner upper 90
    kc = close.rolling(90).std() * 2
    upper = close + kc
    out["L2_46_090"] = (close - upper) / upper
    # L2_46_091: Keltner upper 91
    kc = close.rolling(91).std() * 2
    upper = close + kc
    out["L2_46_091"] = (close - upper) / upper
    # L2_46_092: Keltner upper 92
    kc = close.rolling(92).std() * 2
    upper = close + kc
    out["L2_46_092"] = (close - upper) / upper
    # L2_46_093: Keltner upper 93
    kc = close.rolling(93).std() * 2
    upper = close + kc
    out["L2_46_093"] = (close - upper) / upper
    # L2_46_094: Keltner upper 94
    kc = close.rolling(94).std() * 2
    upper = close + kc
    out["L2_46_094"] = (close - upper) / upper
    # L2_46_095: Keltner upper 95
    kc = close.rolling(95).std() * 2
    upper = close + kc
    out["L2_46_095"] = (close - upper) / upper
    # L2_46_096: Keltner upper 96
    kc = close.rolling(96).std() * 2
    upper = close + kc
    out["L2_46_096"] = (close - upper) / upper
    # L2_46_097: Keltner upper 97
    kc = close.rolling(97).std() * 2
    upper = close + kc
    out["L2_46_097"] = (close - upper) / upper
    # L2_46_098: Keltner upper 98
    kc = close.rolling(98).std() * 2
    upper = close + kc
    out["L2_46_098"] = (close - upper) / upper
    # L2_46_099: Keltner upper 99
    kc = close.rolling(99).std() * 2
    upper = close + kc
    out["L2_46_099"] = (close - upper) / upper
    # L2_46_100: Keltner upper 100
    kc = close.rolling(100).std() * 2
    upper = close + kc
    out["L2_46_100"] = (close - upper) / upper

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
