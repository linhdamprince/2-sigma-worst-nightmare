"""
Average True Range
Category ID: L2_44
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_44(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Average True Range features"""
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
    
    # L2_44_001: ATR 1
    atr = high.rolling(1).max() - low.rolling(1).min()
    out["L2_44_001"] = atr
    # L2_44_002: ATR 2
    atr = high.rolling(2).max() - low.rolling(2).min()
    out["L2_44_002"] = atr
    # L2_44_003: ATR 3
    atr = high.rolling(3).max() - low.rolling(3).min()
    out["L2_44_003"] = atr
    # L2_44_004: ATR 4
    atr = high.rolling(4).max() - low.rolling(4).min()
    out["L2_44_004"] = atr
    # L2_44_005: ATR 5
    atr = high.rolling(5).max() - low.rolling(5).min()
    out["L2_44_005"] = atr
    # L2_44_006: ATR 6
    atr = high.rolling(6).max() - low.rolling(6).min()
    out["L2_44_006"] = atr
    # L2_44_007: ATR 7
    atr = high.rolling(7).max() - low.rolling(7).min()
    out["L2_44_007"] = atr
    # L2_44_008: ATR 8
    atr = high.rolling(8).max() - low.rolling(8).min()
    out["L2_44_008"] = atr
    # L2_44_009: ATR 9
    atr = high.rolling(9).max() - low.rolling(9).min()
    out["L2_44_009"] = atr
    # L2_44_010: ATR 10
    atr = high.rolling(10).max() - low.rolling(10).min()
    out["L2_44_010"] = atr
    # L2_44_011: ATR 11
    atr = high.rolling(11).max() - low.rolling(11).min()
    out["L2_44_011"] = atr
    # L2_44_012: ATR 12
    atr = high.rolling(12).max() - low.rolling(12).min()
    out["L2_44_012"] = atr
    # L2_44_013: ATR 13
    atr = high.rolling(13).max() - low.rolling(13).min()
    out["L2_44_013"] = atr
    # L2_44_014: ATR 14
    atr = high.rolling(14).max() - low.rolling(14).min()
    out["L2_44_014"] = atr
    # L2_44_015: ATR 15
    atr = high.rolling(15).max() - low.rolling(15).min()
    out["L2_44_015"] = atr
    # L2_44_016: ATR 16
    atr = high.rolling(16).max() - low.rolling(16).min()
    out["L2_44_016"] = atr
    # L2_44_017: ATR 17
    atr = high.rolling(17).max() - low.rolling(17).min()
    out["L2_44_017"] = atr
    # L2_44_018: ATR 18
    atr = high.rolling(18).max() - low.rolling(18).min()
    out["L2_44_018"] = atr
    # L2_44_019: ATR 19
    atr = high.rolling(19).max() - low.rolling(19).min()
    out["L2_44_019"] = atr
    # L2_44_020: ATR 20
    atr = high.rolling(20).max() - low.rolling(20).min()
    out["L2_44_020"] = atr
    # L2_44_021: ATR 21
    atr = high.rolling(21).max() - low.rolling(21).min()
    out["L2_44_021"] = atr
    # L2_44_022: ATR 22
    atr = high.rolling(22).max() - low.rolling(22).min()
    out["L2_44_022"] = atr
    # L2_44_023: ATR 23
    atr = high.rolling(23).max() - low.rolling(23).min()
    out["L2_44_023"] = atr
    # L2_44_024: ATR 24
    atr = high.rolling(24).max() - low.rolling(24).min()
    out["L2_44_024"] = atr
    # L2_44_025: ATR 25
    atr = high.rolling(25).max() - low.rolling(25).min()
    out["L2_44_025"] = atr
    # L2_44_026: ATR 26
    atr = high.rolling(26).max() - low.rolling(26).min()
    out["L2_44_026"] = atr
    # L2_44_027: ATR 27
    atr = high.rolling(27).max() - low.rolling(27).min()
    out["L2_44_027"] = atr
    # L2_44_028: ATR 28
    atr = high.rolling(28).max() - low.rolling(28).min()
    out["L2_44_028"] = atr
    # L2_44_029: ATR 29
    atr = high.rolling(29).max() - low.rolling(29).min()
    out["L2_44_029"] = atr
    # L2_44_030: ATR 30
    atr = high.rolling(30).max() - low.rolling(30).min()
    out["L2_44_030"] = atr
    # L2_44_031: ATR 31
    atr = high.rolling(31).max() - low.rolling(31).min()
    out["L2_44_031"] = atr
    # L2_44_032: ATR 32
    atr = high.rolling(32).max() - low.rolling(32).min()
    out["L2_44_032"] = atr
    # L2_44_033: ATR 33
    atr = high.rolling(33).max() - low.rolling(33).min()
    out["L2_44_033"] = atr
    # L2_44_034: ATR 34
    atr = high.rolling(34).max() - low.rolling(34).min()
    out["L2_44_034"] = atr
    # L2_44_035: ATR 35
    atr = high.rolling(35).max() - low.rolling(35).min()
    out["L2_44_035"] = atr
    # L2_44_036: ATR 36
    atr = high.rolling(36).max() - low.rolling(36).min()
    out["L2_44_036"] = atr
    # L2_44_037: ATR 37
    atr = high.rolling(37).max() - low.rolling(37).min()
    out["L2_44_037"] = atr
    # L2_44_038: ATR 38
    atr = high.rolling(38).max() - low.rolling(38).min()
    out["L2_44_038"] = atr
    # L2_44_039: ATR 39
    atr = high.rolling(39).max() - low.rolling(39).min()
    out["L2_44_039"] = atr
    # L2_44_040: ATR 40
    atr = high.rolling(40).max() - low.rolling(40).min()
    out["L2_44_040"] = atr
    # L2_44_041: ATR 41
    atr = high.rolling(41).max() - low.rolling(41).min()
    out["L2_44_041"] = atr
    # L2_44_042: ATR 42
    atr = high.rolling(42).max() - low.rolling(42).min()
    out["L2_44_042"] = atr
    # L2_44_043: ATR 43
    atr = high.rolling(43).max() - low.rolling(43).min()
    out["L2_44_043"] = atr
    # L2_44_044: ATR 44
    atr = high.rolling(44).max() - low.rolling(44).min()
    out["L2_44_044"] = atr
    # L2_44_045: ATR 45
    atr = high.rolling(45).max() - low.rolling(45).min()
    out["L2_44_045"] = atr
    # L2_44_046: ATR 46
    atr = high.rolling(46).max() - low.rolling(46).min()
    out["L2_44_046"] = atr
    # L2_44_047: ATR 47
    atr = high.rolling(47).max() - low.rolling(47).min()
    out["L2_44_047"] = atr
    # L2_44_048: ATR 48
    atr = high.rolling(48).max() - low.rolling(48).min()
    out["L2_44_048"] = atr
    # L2_44_049: ATR 49
    atr = high.rolling(49).max() - low.rolling(49).min()
    out["L2_44_049"] = atr
    # L2_44_050: ATR 50
    atr = high.rolling(50).max() - low.rolling(50).min()
    out["L2_44_050"] = atr
    # L2_44_051: ATR 51
    atr = high.rolling(51).max() - low.rolling(51).min()
    out["L2_44_051"] = atr
    # L2_44_052: ATR 52
    atr = high.rolling(52).max() - low.rolling(52).min()
    out["L2_44_052"] = atr
    # L2_44_053: ATR 53
    atr = high.rolling(53).max() - low.rolling(53).min()
    out["L2_44_053"] = atr
    # L2_44_054: ATR 54
    atr = high.rolling(54).max() - low.rolling(54).min()
    out["L2_44_054"] = atr
    # L2_44_055: ATR 55
    atr = high.rolling(55).max() - low.rolling(55).min()
    out["L2_44_055"] = atr
    # L2_44_056: ATR 56
    atr = high.rolling(56).max() - low.rolling(56).min()
    out["L2_44_056"] = atr
    # L2_44_057: ATR 57
    atr = high.rolling(57).max() - low.rolling(57).min()
    out["L2_44_057"] = atr
    # L2_44_058: ATR 58
    atr = high.rolling(58).max() - low.rolling(58).min()
    out["L2_44_058"] = atr
    # L2_44_059: ATR 59
    atr = high.rolling(59).max() - low.rolling(59).min()
    out["L2_44_059"] = atr
    # L2_44_060: ATR 60
    atr = high.rolling(60).max() - low.rolling(60).min()
    out["L2_44_060"] = atr
    # L2_44_061: ATR 61
    atr = high.rolling(61).max() - low.rolling(61).min()
    out["L2_44_061"] = atr
    # L2_44_062: ATR 62
    atr = high.rolling(62).max() - low.rolling(62).min()
    out["L2_44_062"] = atr
    # L2_44_063: ATR 63
    atr = high.rolling(63).max() - low.rolling(63).min()
    out["L2_44_063"] = atr
    # L2_44_064: ATR 64
    atr = high.rolling(64).max() - low.rolling(64).min()
    out["L2_44_064"] = atr
    # L2_44_065: ATR 65
    atr = high.rolling(65).max() - low.rolling(65).min()
    out["L2_44_065"] = atr
    # L2_44_066: ATR 66
    atr = high.rolling(66).max() - low.rolling(66).min()
    out["L2_44_066"] = atr
    # L2_44_067: ATR 67
    atr = high.rolling(67).max() - low.rolling(67).min()
    out["L2_44_067"] = atr
    # L2_44_068: ATR 68
    atr = high.rolling(68).max() - low.rolling(68).min()
    out["L2_44_068"] = atr
    # L2_44_069: ATR 69
    atr = high.rolling(69).max() - low.rolling(69).min()
    out["L2_44_069"] = atr
    # L2_44_070: ATR 70
    atr = high.rolling(70).max() - low.rolling(70).min()
    out["L2_44_070"] = atr
    # L2_44_071: ATR 71
    atr = high.rolling(71).max() - low.rolling(71).min()
    out["L2_44_071"] = atr
    # L2_44_072: ATR 72
    atr = high.rolling(72).max() - low.rolling(72).min()
    out["L2_44_072"] = atr
    # L2_44_073: ATR 73
    atr = high.rolling(73).max() - low.rolling(73).min()
    out["L2_44_073"] = atr
    # L2_44_074: ATR 74
    atr = high.rolling(74).max() - low.rolling(74).min()
    out["L2_44_074"] = atr
    # L2_44_075: ATR 75
    atr = high.rolling(75).max() - low.rolling(75).min()
    out["L2_44_075"] = atr
    # L2_44_076: ATR 76
    atr = high.rolling(76).max() - low.rolling(76).min()
    out["L2_44_076"] = atr
    # L2_44_077: ATR 77
    atr = high.rolling(77).max() - low.rolling(77).min()
    out["L2_44_077"] = atr
    # L2_44_078: ATR 78
    atr = high.rolling(78).max() - low.rolling(78).min()
    out["L2_44_078"] = atr
    # L2_44_079: ATR 79
    atr = high.rolling(79).max() - low.rolling(79).min()
    out["L2_44_079"] = atr
    # L2_44_080: ATR 80
    atr = high.rolling(80).max() - low.rolling(80).min()
    out["L2_44_080"] = atr
    # L2_44_081: ATR 81
    atr = high.rolling(81).max() - low.rolling(81).min()
    out["L2_44_081"] = atr
    # L2_44_082: ATR 82
    atr = high.rolling(82).max() - low.rolling(82).min()
    out["L2_44_082"] = atr
    # L2_44_083: ATR 83
    atr = high.rolling(83).max() - low.rolling(83).min()
    out["L2_44_083"] = atr
    # L2_44_084: ATR 84
    atr = high.rolling(84).max() - low.rolling(84).min()
    out["L2_44_084"] = atr
    # L2_44_085: ATR 85
    atr = high.rolling(85).max() - low.rolling(85).min()
    out["L2_44_085"] = atr
    # L2_44_086: ATR 86
    atr = high.rolling(86).max() - low.rolling(86).min()
    out["L2_44_086"] = atr
    # L2_44_087: ATR 87
    atr = high.rolling(87).max() - low.rolling(87).min()
    out["L2_44_087"] = atr
    # L2_44_088: ATR 88
    atr = high.rolling(88).max() - low.rolling(88).min()
    out["L2_44_088"] = atr
    # L2_44_089: ATR 89
    atr = high.rolling(89).max() - low.rolling(89).min()
    out["L2_44_089"] = atr
    # L2_44_090: ATR 90
    atr = high.rolling(90).max() - low.rolling(90).min()
    out["L2_44_090"] = atr
    # L2_44_091: ATR 91
    atr = high.rolling(91).max() - low.rolling(91).min()
    out["L2_44_091"] = atr
    # L2_44_092: ATR 92
    atr = high.rolling(92).max() - low.rolling(92).min()
    out["L2_44_092"] = atr
    # L2_44_093: ATR 93
    atr = high.rolling(93).max() - low.rolling(93).min()
    out["L2_44_093"] = atr
    # L2_44_094: ATR 94
    atr = high.rolling(94).max() - low.rolling(94).min()
    out["L2_44_094"] = atr
    # L2_44_095: ATR 95
    atr = high.rolling(95).max() - low.rolling(95).min()
    out["L2_44_095"] = atr
    # L2_44_096: ATR 96
    atr = high.rolling(96).max() - low.rolling(96).min()
    out["L2_44_096"] = atr
    # L2_44_097: ATR 97
    atr = high.rolling(97).max() - low.rolling(97).min()
    out["L2_44_097"] = atr
    # L2_44_098: ATR 98
    atr = high.rolling(98).max() - low.rolling(98).min()
    out["L2_44_098"] = atr
    # L2_44_099: ATR 99
    atr = high.rolling(99).max() - low.rolling(99).min()
    out["L2_44_099"] = atr
    # L2_44_100: ATR 100
    atr = high.rolling(100).max() - low.rolling(100).min()
    out["L2_44_100"] = atr

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
