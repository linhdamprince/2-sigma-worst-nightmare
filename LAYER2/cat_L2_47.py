"""
Ichimoku Cloud
Category ID: L2_47
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_47(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Ichimoku Cloud features"""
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
    
    # L2_47_001: Ichimoku cloud 1
    conv_line = (high.rolling(1).max() + low.rolling(1).min()) / 2
    out["L2_47_001"] = (close - conv_line) / conv_line
    # L2_47_002: Ichimoku cloud 2
    conv_line = (high.rolling(2).max() + low.rolling(2).min()) / 2
    out["L2_47_002"] = (close - conv_line) / conv_line
    # L2_47_003: Ichimoku cloud 3
    conv_line = (high.rolling(3).max() + low.rolling(3).min()) / 2
    out["L2_47_003"] = (close - conv_line) / conv_line
    # L2_47_004: Ichimoku cloud 4
    conv_line = (high.rolling(4).max() + low.rolling(4).min()) / 2
    out["L2_47_004"] = (close - conv_line) / conv_line
    # L2_47_005: Ichimoku cloud 5
    conv_line = (high.rolling(5).max() + low.rolling(5).min()) / 2
    out["L2_47_005"] = (close - conv_line) / conv_line
    # L2_47_006: Ichimoku cloud 6
    conv_line = (high.rolling(6).max() + low.rolling(6).min()) / 2
    out["L2_47_006"] = (close - conv_line) / conv_line
    # L2_47_007: Ichimoku cloud 7
    conv_line = (high.rolling(7).max() + low.rolling(7).min()) / 2
    out["L2_47_007"] = (close - conv_line) / conv_line
    # L2_47_008: Ichimoku cloud 8
    conv_line = (high.rolling(8).max() + low.rolling(8).min()) / 2
    out["L2_47_008"] = (close - conv_line) / conv_line
    # L2_47_009: Ichimoku cloud 9
    conv_line = (high.rolling(9).max() + low.rolling(9).min()) / 2
    out["L2_47_009"] = (close - conv_line) / conv_line
    # L2_47_010: Ichimoku cloud 10
    conv_line = (high.rolling(10).max() + low.rolling(10).min()) / 2
    out["L2_47_010"] = (close - conv_line) / conv_line
    # L2_47_011: Ichimoku cloud 11
    conv_line = (high.rolling(11).max() + low.rolling(11).min()) / 2
    out["L2_47_011"] = (close - conv_line) / conv_line
    # L2_47_012: Ichimoku cloud 12
    conv_line = (high.rolling(12).max() + low.rolling(12).min()) / 2
    out["L2_47_012"] = (close - conv_line) / conv_line
    # L2_47_013: Ichimoku cloud 13
    conv_line = (high.rolling(13).max() + low.rolling(13).min()) / 2
    out["L2_47_013"] = (close - conv_line) / conv_line
    # L2_47_014: Ichimoku cloud 14
    conv_line = (high.rolling(14).max() + low.rolling(14).min()) / 2
    out["L2_47_014"] = (close - conv_line) / conv_line
    # L2_47_015: Ichimoku cloud 15
    conv_line = (high.rolling(15).max() + low.rolling(15).min()) / 2
    out["L2_47_015"] = (close - conv_line) / conv_line
    # L2_47_016: Ichimoku cloud 16
    conv_line = (high.rolling(16).max() + low.rolling(16).min()) / 2
    out["L2_47_016"] = (close - conv_line) / conv_line
    # L2_47_017: Ichimoku cloud 17
    conv_line = (high.rolling(17).max() + low.rolling(17).min()) / 2
    out["L2_47_017"] = (close - conv_line) / conv_line
    # L2_47_018: Ichimoku cloud 18
    conv_line = (high.rolling(18).max() + low.rolling(18).min()) / 2
    out["L2_47_018"] = (close - conv_line) / conv_line
    # L2_47_019: Ichimoku cloud 19
    conv_line = (high.rolling(19).max() + low.rolling(19).min()) / 2
    out["L2_47_019"] = (close - conv_line) / conv_line
    # L2_47_020: Ichimoku cloud 20
    conv_line = (high.rolling(20).max() + low.rolling(20).min()) / 2
    out["L2_47_020"] = (close - conv_line) / conv_line
    # L2_47_021: Ichimoku cloud 21
    conv_line = (high.rolling(21).max() + low.rolling(21).min()) / 2
    out["L2_47_021"] = (close - conv_line) / conv_line
    # L2_47_022: Ichimoku cloud 22
    conv_line = (high.rolling(22).max() + low.rolling(22).min()) / 2
    out["L2_47_022"] = (close - conv_line) / conv_line
    # L2_47_023: Ichimoku cloud 23
    conv_line = (high.rolling(23).max() + low.rolling(23).min()) / 2
    out["L2_47_023"] = (close - conv_line) / conv_line
    # L2_47_024: Ichimoku cloud 24
    conv_line = (high.rolling(24).max() + low.rolling(24).min()) / 2
    out["L2_47_024"] = (close - conv_line) / conv_line
    # L2_47_025: Ichimoku cloud 25
    conv_line = (high.rolling(25).max() + low.rolling(25).min()) / 2
    out["L2_47_025"] = (close - conv_line) / conv_line
    # L2_47_026: Ichimoku cloud 26
    conv_line = (high.rolling(26).max() + low.rolling(26).min()) / 2
    out["L2_47_026"] = (close - conv_line) / conv_line
    # L2_47_027: Ichimoku cloud 27
    conv_line = (high.rolling(27).max() + low.rolling(27).min()) / 2
    out["L2_47_027"] = (close - conv_line) / conv_line
    # L2_47_028: Ichimoku cloud 28
    conv_line = (high.rolling(28).max() + low.rolling(28).min()) / 2
    out["L2_47_028"] = (close - conv_line) / conv_line
    # L2_47_029: Ichimoku cloud 29
    conv_line = (high.rolling(29).max() + low.rolling(29).min()) / 2
    out["L2_47_029"] = (close - conv_line) / conv_line
    # L2_47_030: Ichimoku cloud 30
    conv_line = (high.rolling(30).max() + low.rolling(30).min()) / 2
    out["L2_47_030"] = (close - conv_line) / conv_line
    # L2_47_031: Ichimoku cloud 31
    conv_line = (high.rolling(31).max() + low.rolling(31).min()) / 2
    out["L2_47_031"] = (close - conv_line) / conv_line
    # L2_47_032: Ichimoku cloud 32
    conv_line = (high.rolling(32).max() + low.rolling(32).min()) / 2
    out["L2_47_032"] = (close - conv_line) / conv_line
    # L2_47_033: Ichimoku cloud 33
    conv_line = (high.rolling(33).max() + low.rolling(33).min()) / 2
    out["L2_47_033"] = (close - conv_line) / conv_line
    # L2_47_034: Ichimoku cloud 34
    conv_line = (high.rolling(34).max() + low.rolling(34).min()) / 2
    out["L2_47_034"] = (close - conv_line) / conv_line
    # L2_47_035: Ichimoku cloud 35
    conv_line = (high.rolling(35).max() + low.rolling(35).min()) / 2
    out["L2_47_035"] = (close - conv_line) / conv_line
    # L2_47_036: Ichimoku cloud 36
    conv_line = (high.rolling(36).max() + low.rolling(36).min()) / 2
    out["L2_47_036"] = (close - conv_line) / conv_line
    # L2_47_037: Ichimoku cloud 37
    conv_line = (high.rolling(37).max() + low.rolling(37).min()) / 2
    out["L2_47_037"] = (close - conv_line) / conv_line
    # L2_47_038: Ichimoku cloud 38
    conv_line = (high.rolling(38).max() + low.rolling(38).min()) / 2
    out["L2_47_038"] = (close - conv_line) / conv_line
    # L2_47_039: Ichimoku cloud 39
    conv_line = (high.rolling(39).max() + low.rolling(39).min()) / 2
    out["L2_47_039"] = (close - conv_line) / conv_line
    # L2_47_040: Ichimoku cloud 40
    conv_line = (high.rolling(40).max() + low.rolling(40).min()) / 2
    out["L2_47_040"] = (close - conv_line) / conv_line
    # L2_47_041: Ichimoku cloud 41
    conv_line = (high.rolling(41).max() + low.rolling(41).min()) / 2
    out["L2_47_041"] = (close - conv_line) / conv_line
    # L2_47_042: Ichimoku cloud 42
    conv_line = (high.rolling(42).max() + low.rolling(42).min()) / 2
    out["L2_47_042"] = (close - conv_line) / conv_line
    # L2_47_043: Ichimoku cloud 43
    conv_line = (high.rolling(43).max() + low.rolling(43).min()) / 2
    out["L2_47_043"] = (close - conv_line) / conv_line
    # L2_47_044: Ichimoku cloud 44
    conv_line = (high.rolling(44).max() + low.rolling(44).min()) / 2
    out["L2_47_044"] = (close - conv_line) / conv_line
    # L2_47_045: Ichimoku cloud 45
    conv_line = (high.rolling(45).max() + low.rolling(45).min()) / 2
    out["L2_47_045"] = (close - conv_line) / conv_line
    # L2_47_046: Ichimoku cloud 46
    conv_line = (high.rolling(46).max() + low.rolling(46).min()) / 2
    out["L2_47_046"] = (close - conv_line) / conv_line
    # L2_47_047: Ichimoku cloud 47
    conv_line = (high.rolling(47).max() + low.rolling(47).min()) / 2
    out["L2_47_047"] = (close - conv_line) / conv_line
    # L2_47_048: Ichimoku cloud 48
    conv_line = (high.rolling(48).max() + low.rolling(48).min()) / 2
    out["L2_47_048"] = (close - conv_line) / conv_line
    # L2_47_049: Ichimoku cloud 49
    conv_line = (high.rolling(49).max() + low.rolling(49).min()) / 2
    out["L2_47_049"] = (close - conv_line) / conv_line
    # L2_47_050: Ichimoku cloud 50
    conv_line = (high.rolling(50).max() + low.rolling(50).min()) / 2
    out["L2_47_050"] = (close - conv_line) / conv_line
    # L2_47_051: Ichimoku cloud 51
    conv_line = (high.rolling(51).max() + low.rolling(51).min()) / 2
    out["L2_47_051"] = (close - conv_line) / conv_line
    # L2_47_052: Ichimoku cloud 52
    conv_line = (high.rolling(52).max() + low.rolling(52).min()) / 2
    out["L2_47_052"] = (close - conv_line) / conv_line
    # L2_47_053: Ichimoku cloud 53
    conv_line = (high.rolling(53).max() + low.rolling(53).min()) / 2
    out["L2_47_053"] = (close - conv_line) / conv_line
    # L2_47_054: Ichimoku cloud 54
    conv_line = (high.rolling(54).max() + low.rolling(54).min()) / 2
    out["L2_47_054"] = (close - conv_line) / conv_line
    # L2_47_055: Ichimoku cloud 55
    conv_line = (high.rolling(55).max() + low.rolling(55).min()) / 2
    out["L2_47_055"] = (close - conv_line) / conv_line
    # L2_47_056: Ichimoku cloud 56
    conv_line = (high.rolling(56).max() + low.rolling(56).min()) / 2
    out["L2_47_056"] = (close - conv_line) / conv_line
    # L2_47_057: Ichimoku cloud 57
    conv_line = (high.rolling(57).max() + low.rolling(57).min()) / 2
    out["L2_47_057"] = (close - conv_line) / conv_line
    # L2_47_058: Ichimoku cloud 58
    conv_line = (high.rolling(58).max() + low.rolling(58).min()) / 2
    out["L2_47_058"] = (close - conv_line) / conv_line
    # L2_47_059: Ichimoku cloud 59
    conv_line = (high.rolling(59).max() + low.rolling(59).min()) / 2
    out["L2_47_059"] = (close - conv_line) / conv_line
    # L2_47_060: Ichimoku cloud 60
    conv_line = (high.rolling(60).max() + low.rolling(60).min()) / 2
    out["L2_47_060"] = (close - conv_line) / conv_line
    # L2_47_061: Ichimoku cloud 61
    conv_line = (high.rolling(61).max() + low.rolling(61).min()) / 2
    out["L2_47_061"] = (close - conv_line) / conv_line
    # L2_47_062: Ichimoku cloud 62
    conv_line = (high.rolling(62).max() + low.rolling(62).min()) / 2
    out["L2_47_062"] = (close - conv_line) / conv_line
    # L2_47_063: Ichimoku cloud 63
    conv_line = (high.rolling(63).max() + low.rolling(63).min()) / 2
    out["L2_47_063"] = (close - conv_line) / conv_line
    # L2_47_064: Ichimoku cloud 64
    conv_line = (high.rolling(64).max() + low.rolling(64).min()) / 2
    out["L2_47_064"] = (close - conv_line) / conv_line
    # L2_47_065: Ichimoku cloud 65
    conv_line = (high.rolling(65).max() + low.rolling(65).min()) / 2
    out["L2_47_065"] = (close - conv_line) / conv_line
    # L2_47_066: Ichimoku cloud 66
    conv_line = (high.rolling(66).max() + low.rolling(66).min()) / 2
    out["L2_47_066"] = (close - conv_line) / conv_line
    # L2_47_067: Ichimoku cloud 67
    conv_line = (high.rolling(67).max() + low.rolling(67).min()) / 2
    out["L2_47_067"] = (close - conv_line) / conv_line
    # L2_47_068: Ichimoku cloud 68
    conv_line = (high.rolling(68).max() + low.rolling(68).min()) / 2
    out["L2_47_068"] = (close - conv_line) / conv_line
    # L2_47_069: Ichimoku cloud 69
    conv_line = (high.rolling(69).max() + low.rolling(69).min()) / 2
    out["L2_47_069"] = (close - conv_line) / conv_line
    # L2_47_070: Ichimoku cloud 70
    conv_line = (high.rolling(70).max() + low.rolling(70).min()) / 2
    out["L2_47_070"] = (close - conv_line) / conv_line
    # L2_47_071: Ichimoku cloud 71
    conv_line = (high.rolling(71).max() + low.rolling(71).min()) / 2
    out["L2_47_071"] = (close - conv_line) / conv_line
    # L2_47_072: Ichimoku cloud 72
    conv_line = (high.rolling(72).max() + low.rolling(72).min()) / 2
    out["L2_47_072"] = (close - conv_line) / conv_line
    # L2_47_073: Ichimoku cloud 73
    conv_line = (high.rolling(73).max() + low.rolling(73).min()) / 2
    out["L2_47_073"] = (close - conv_line) / conv_line
    # L2_47_074: Ichimoku cloud 74
    conv_line = (high.rolling(74).max() + low.rolling(74).min()) / 2
    out["L2_47_074"] = (close - conv_line) / conv_line
    # L2_47_075: Ichimoku cloud 75
    conv_line = (high.rolling(75).max() + low.rolling(75).min()) / 2
    out["L2_47_075"] = (close - conv_line) / conv_line
    # L2_47_076: Ichimoku cloud 76
    conv_line = (high.rolling(76).max() + low.rolling(76).min()) / 2
    out["L2_47_076"] = (close - conv_line) / conv_line
    # L2_47_077: Ichimoku cloud 77
    conv_line = (high.rolling(77).max() + low.rolling(77).min()) / 2
    out["L2_47_077"] = (close - conv_line) / conv_line
    # L2_47_078: Ichimoku cloud 78
    conv_line = (high.rolling(78).max() + low.rolling(78).min()) / 2
    out["L2_47_078"] = (close - conv_line) / conv_line
    # L2_47_079: Ichimoku cloud 79
    conv_line = (high.rolling(79).max() + low.rolling(79).min()) / 2
    out["L2_47_079"] = (close - conv_line) / conv_line
    # L2_47_080: Ichimoku cloud 80
    conv_line = (high.rolling(80).max() + low.rolling(80).min()) / 2
    out["L2_47_080"] = (close - conv_line) / conv_line
    # L2_47_081: Ichimoku cloud 81
    conv_line = (high.rolling(81).max() + low.rolling(81).min()) / 2
    out["L2_47_081"] = (close - conv_line) / conv_line
    # L2_47_082: Ichimoku cloud 82
    conv_line = (high.rolling(82).max() + low.rolling(82).min()) / 2
    out["L2_47_082"] = (close - conv_line) / conv_line
    # L2_47_083: Ichimoku cloud 83
    conv_line = (high.rolling(83).max() + low.rolling(83).min()) / 2
    out["L2_47_083"] = (close - conv_line) / conv_line
    # L2_47_084: Ichimoku cloud 84
    conv_line = (high.rolling(84).max() + low.rolling(84).min()) / 2
    out["L2_47_084"] = (close - conv_line) / conv_line
    # L2_47_085: Ichimoku cloud 85
    conv_line = (high.rolling(85).max() + low.rolling(85).min()) / 2
    out["L2_47_085"] = (close - conv_line) / conv_line
    # L2_47_086: Ichimoku cloud 86
    conv_line = (high.rolling(86).max() + low.rolling(86).min()) / 2
    out["L2_47_086"] = (close - conv_line) / conv_line
    # L2_47_087: Ichimoku cloud 87
    conv_line = (high.rolling(87).max() + low.rolling(87).min()) / 2
    out["L2_47_087"] = (close - conv_line) / conv_line
    # L2_47_088: Ichimoku cloud 88
    conv_line = (high.rolling(88).max() + low.rolling(88).min()) / 2
    out["L2_47_088"] = (close - conv_line) / conv_line
    # L2_47_089: Ichimoku cloud 89
    conv_line = (high.rolling(89).max() + low.rolling(89).min()) / 2
    out["L2_47_089"] = (close - conv_line) / conv_line
    # L2_47_090: Ichimoku cloud 90
    conv_line = (high.rolling(90).max() + low.rolling(90).min()) / 2
    out["L2_47_090"] = (close - conv_line) / conv_line
    # L2_47_091: Ichimoku cloud 91
    conv_line = (high.rolling(91).max() + low.rolling(91).min()) / 2
    out["L2_47_091"] = (close - conv_line) / conv_line
    # L2_47_092: Ichimoku cloud 92
    conv_line = (high.rolling(92).max() + low.rolling(92).min()) / 2
    out["L2_47_092"] = (close - conv_line) / conv_line
    # L2_47_093: Ichimoku cloud 93
    conv_line = (high.rolling(93).max() + low.rolling(93).min()) / 2
    out["L2_47_093"] = (close - conv_line) / conv_line
    # L2_47_094: Ichimoku cloud 94
    conv_line = (high.rolling(94).max() + low.rolling(94).min()) / 2
    out["L2_47_094"] = (close - conv_line) / conv_line
    # L2_47_095: Ichimoku cloud 95
    conv_line = (high.rolling(95).max() + low.rolling(95).min()) / 2
    out["L2_47_095"] = (close - conv_line) / conv_line
    # L2_47_096: Ichimoku cloud 96
    conv_line = (high.rolling(96).max() + low.rolling(96).min()) / 2
    out["L2_47_096"] = (close - conv_line) / conv_line
    # L2_47_097: Ichimoku cloud 97
    conv_line = (high.rolling(97).max() + low.rolling(97).min()) / 2
    out["L2_47_097"] = (close - conv_line) / conv_line
    # L2_47_098: Ichimoku cloud 98
    conv_line = (high.rolling(98).max() + low.rolling(98).min()) / 2
    out["L2_47_098"] = (close - conv_line) / conv_line
    # L2_47_099: Ichimoku cloud 99
    conv_line = (high.rolling(99).max() + low.rolling(99).min()) / 2
    out["L2_47_099"] = (close - conv_line) / conv_line
    # L2_47_100: Ichimoku cloud 100
    conv_line = (high.rolling(100).max() + low.rolling(100).min()) / 2
    out["L2_47_100"] = (close - conv_line) / conv_line

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
