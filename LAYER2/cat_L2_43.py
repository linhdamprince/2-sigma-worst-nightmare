"""
True Range
Category ID: L2_43
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_43(frame: pd.DataFrame) -> pd.DataFrame:
    """Build True Range features"""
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
    
    # L2_43_001: True range 1
    tr = high.rolling(1).max() - low.rolling(1).min()
    out["L2_43_001"] = tr
    # L2_43_002: True range 2
    tr = high.rolling(2).max() - low.rolling(2).min()
    out["L2_43_002"] = tr
    # L2_43_003: True range 3
    tr = high.rolling(3).max() - low.rolling(3).min()
    out["L2_43_003"] = tr
    # L2_43_004: True range 4
    tr = high.rolling(4).max() - low.rolling(4).min()
    out["L2_43_004"] = tr
    # L2_43_005: True range 5
    tr = high.rolling(5).max() - low.rolling(5).min()
    out["L2_43_005"] = tr
    # L2_43_006: True range 6
    tr = high.rolling(6).max() - low.rolling(6).min()
    out["L2_43_006"] = tr
    # L2_43_007: True range 7
    tr = high.rolling(7).max() - low.rolling(7).min()
    out["L2_43_007"] = tr
    # L2_43_008: True range 8
    tr = high.rolling(8).max() - low.rolling(8).min()
    out["L2_43_008"] = tr
    # L2_43_009: True range 9
    tr = high.rolling(9).max() - low.rolling(9).min()
    out["L2_43_009"] = tr
    # L2_43_010: True range 10
    tr = high.rolling(10).max() - low.rolling(10).min()
    out["L2_43_010"] = tr
    # L2_43_011: True range 11
    tr = high.rolling(11).max() - low.rolling(11).min()
    out["L2_43_011"] = tr
    # L2_43_012: True range 12
    tr = high.rolling(12).max() - low.rolling(12).min()
    out["L2_43_012"] = tr
    # L2_43_013: True range 13
    tr = high.rolling(13).max() - low.rolling(13).min()
    out["L2_43_013"] = tr
    # L2_43_014: True range 14
    tr = high.rolling(14).max() - low.rolling(14).min()
    out["L2_43_014"] = tr
    # L2_43_015: True range 15
    tr = high.rolling(15).max() - low.rolling(15).min()
    out["L2_43_015"] = tr
    # L2_43_016: True range 16
    tr = high.rolling(16).max() - low.rolling(16).min()
    out["L2_43_016"] = tr
    # L2_43_017: True range 17
    tr = high.rolling(17).max() - low.rolling(17).min()
    out["L2_43_017"] = tr
    # L2_43_018: True range 18
    tr = high.rolling(18).max() - low.rolling(18).min()
    out["L2_43_018"] = tr
    # L2_43_019: True range 19
    tr = high.rolling(19).max() - low.rolling(19).min()
    out["L2_43_019"] = tr
    # L2_43_020: True range 20
    tr = high.rolling(20).max() - low.rolling(20).min()
    out["L2_43_020"] = tr
    # L2_43_021: True range 21
    tr = high.rolling(21).max() - low.rolling(21).min()
    out["L2_43_021"] = tr
    # L2_43_022: True range 22
    tr = high.rolling(22).max() - low.rolling(22).min()
    out["L2_43_022"] = tr
    # L2_43_023: True range 23
    tr = high.rolling(23).max() - low.rolling(23).min()
    out["L2_43_023"] = tr
    # L2_43_024: True range 24
    tr = high.rolling(24).max() - low.rolling(24).min()
    out["L2_43_024"] = tr
    # L2_43_025: True range 25
    tr = high.rolling(25).max() - low.rolling(25).min()
    out["L2_43_025"] = tr
    # L2_43_026: True range 26
    tr = high.rolling(26).max() - low.rolling(26).min()
    out["L2_43_026"] = tr
    # L2_43_027: True range 27
    tr = high.rolling(27).max() - low.rolling(27).min()
    out["L2_43_027"] = tr
    # L2_43_028: True range 28
    tr = high.rolling(28).max() - low.rolling(28).min()
    out["L2_43_028"] = tr
    # L2_43_029: True range 29
    tr = high.rolling(29).max() - low.rolling(29).min()
    out["L2_43_029"] = tr
    # L2_43_030: True range 30
    tr = high.rolling(30).max() - low.rolling(30).min()
    out["L2_43_030"] = tr
    # L2_43_031: True range 31
    tr = high.rolling(31).max() - low.rolling(31).min()
    out["L2_43_031"] = tr
    # L2_43_032: True range 32
    tr = high.rolling(32).max() - low.rolling(32).min()
    out["L2_43_032"] = tr
    # L2_43_033: True range 33
    tr = high.rolling(33).max() - low.rolling(33).min()
    out["L2_43_033"] = tr
    # L2_43_034: True range 34
    tr = high.rolling(34).max() - low.rolling(34).min()
    out["L2_43_034"] = tr
    # L2_43_035: True range 35
    tr = high.rolling(35).max() - low.rolling(35).min()
    out["L2_43_035"] = tr
    # L2_43_036: True range 36
    tr = high.rolling(36).max() - low.rolling(36).min()
    out["L2_43_036"] = tr
    # L2_43_037: True range 37
    tr = high.rolling(37).max() - low.rolling(37).min()
    out["L2_43_037"] = tr
    # L2_43_038: True range 38
    tr = high.rolling(38).max() - low.rolling(38).min()
    out["L2_43_038"] = tr
    # L2_43_039: True range 39
    tr = high.rolling(39).max() - low.rolling(39).min()
    out["L2_43_039"] = tr
    # L2_43_040: True range 40
    tr = high.rolling(40).max() - low.rolling(40).min()
    out["L2_43_040"] = tr
    # L2_43_041: True range 41
    tr = high.rolling(41).max() - low.rolling(41).min()
    out["L2_43_041"] = tr
    # L2_43_042: True range 42
    tr = high.rolling(42).max() - low.rolling(42).min()
    out["L2_43_042"] = tr
    # L2_43_043: True range 43
    tr = high.rolling(43).max() - low.rolling(43).min()
    out["L2_43_043"] = tr
    # L2_43_044: True range 44
    tr = high.rolling(44).max() - low.rolling(44).min()
    out["L2_43_044"] = tr
    # L2_43_045: True range 45
    tr = high.rolling(45).max() - low.rolling(45).min()
    out["L2_43_045"] = tr
    # L2_43_046: True range 46
    tr = high.rolling(46).max() - low.rolling(46).min()
    out["L2_43_046"] = tr
    # L2_43_047: True range 47
    tr = high.rolling(47).max() - low.rolling(47).min()
    out["L2_43_047"] = tr
    # L2_43_048: True range 48
    tr = high.rolling(48).max() - low.rolling(48).min()
    out["L2_43_048"] = tr
    # L2_43_049: True range 49
    tr = high.rolling(49).max() - low.rolling(49).min()
    out["L2_43_049"] = tr
    # L2_43_050: True range 50
    tr = high.rolling(50).max() - low.rolling(50).min()
    out["L2_43_050"] = tr
    # L2_43_051: True range 51
    tr = high.rolling(51).max() - low.rolling(51).min()
    out["L2_43_051"] = tr
    # L2_43_052: True range 52
    tr = high.rolling(52).max() - low.rolling(52).min()
    out["L2_43_052"] = tr
    # L2_43_053: True range 53
    tr = high.rolling(53).max() - low.rolling(53).min()
    out["L2_43_053"] = tr
    # L2_43_054: True range 54
    tr = high.rolling(54).max() - low.rolling(54).min()
    out["L2_43_054"] = tr
    # L2_43_055: True range 55
    tr = high.rolling(55).max() - low.rolling(55).min()
    out["L2_43_055"] = tr
    # L2_43_056: True range 56
    tr = high.rolling(56).max() - low.rolling(56).min()
    out["L2_43_056"] = tr
    # L2_43_057: True range 57
    tr = high.rolling(57).max() - low.rolling(57).min()
    out["L2_43_057"] = tr
    # L2_43_058: True range 58
    tr = high.rolling(58).max() - low.rolling(58).min()
    out["L2_43_058"] = tr
    # L2_43_059: True range 59
    tr = high.rolling(59).max() - low.rolling(59).min()
    out["L2_43_059"] = tr
    # L2_43_060: True range 60
    tr = high.rolling(60).max() - low.rolling(60).min()
    out["L2_43_060"] = tr
    # L2_43_061: True range 61
    tr = high.rolling(61).max() - low.rolling(61).min()
    out["L2_43_061"] = tr
    # L2_43_062: True range 62
    tr = high.rolling(62).max() - low.rolling(62).min()
    out["L2_43_062"] = tr
    # L2_43_063: True range 63
    tr = high.rolling(63).max() - low.rolling(63).min()
    out["L2_43_063"] = tr
    # L2_43_064: True range 64
    tr = high.rolling(64).max() - low.rolling(64).min()
    out["L2_43_064"] = tr
    # L2_43_065: True range 65
    tr = high.rolling(65).max() - low.rolling(65).min()
    out["L2_43_065"] = tr
    # L2_43_066: True range 66
    tr = high.rolling(66).max() - low.rolling(66).min()
    out["L2_43_066"] = tr
    # L2_43_067: True range 67
    tr = high.rolling(67).max() - low.rolling(67).min()
    out["L2_43_067"] = tr
    # L2_43_068: True range 68
    tr = high.rolling(68).max() - low.rolling(68).min()
    out["L2_43_068"] = tr
    # L2_43_069: True range 69
    tr = high.rolling(69).max() - low.rolling(69).min()
    out["L2_43_069"] = tr
    # L2_43_070: True range 70
    tr = high.rolling(70).max() - low.rolling(70).min()
    out["L2_43_070"] = tr
    # L2_43_071: True range 71
    tr = high.rolling(71).max() - low.rolling(71).min()
    out["L2_43_071"] = tr
    # L2_43_072: True range 72
    tr = high.rolling(72).max() - low.rolling(72).min()
    out["L2_43_072"] = tr
    # L2_43_073: True range 73
    tr = high.rolling(73).max() - low.rolling(73).min()
    out["L2_43_073"] = tr
    # L2_43_074: True range 74
    tr = high.rolling(74).max() - low.rolling(74).min()
    out["L2_43_074"] = tr
    # L2_43_075: True range 75
    tr = high.rolling(75).max() - low.rolling(75).min()
    out["L2_43_075"] = tr
    # L2_43_076: True range 76
    tr = high.rolling(76).max() - low.rolling(76).min()
    out["L2_43_076"] = tr
    # L2_43_077: True range 77
    tr = high.rolling(77).max() - low.rolling(77).min()
    out["L2_43_077"] = tr
    # L2_43_078: True range 78
    tr = high.rolling(78).max() - low.rolling(78).min()
    out["L2_43_078"] = tr
    # L2_43_079: True range 79
    tr = high.rolling(79).max() - low.rolling(79).min()
    out["L2_43_079"] = tr
    # L2_43_080: True range 80
    tr = high.rolling(80).max() - low.rolling(80).min()
    out["L2_43_080"] = tr
    # L2_43_081: True range 81
    tr = high.rolling(81).max() - low.rolling(81).min()
    out["L2_43_081"] = tr
    # L2_43_082: True range 82
    tr = high.rolling(82).max() - low.rolling(82).min()
    out["L2_43_082"] = tr
    # L2_43_083: True range 83
    tr = high.rolling(83).max() - low.rolling(83).min()
    out["L2_43_083"] = tr
    # L2_43_084: True range 84
    tr = high.rolling(84).max() - low.rolling(84).min()
    out["L2_43_084"] = tr
    # L2_43_085: True range 85
    tr = high.rolling(85).max() - low.rolling(85).min()
    out["L2_43_085"] = tr
    # L2_43_086: True range 86
    tr = high.rolling(86).max() - low.rolling(86).min()
    out["L2_43_086"] = tr
    # L2_43_087: True range 87
    tr = high.rolling(87).max() - low.rolling(87).min()
    out["L2_43_087"] = tr
    # L2_43_088: True range 88
    tr = high.rolling(88).max() - low.rolling(88).min()
    out["L2_43_088"] = tr
    # L2_43_089: True range 89
    tr = high.rolling(89).max() - low.rolling(89).min()
    out["L2_43_089"] = tr
    # L2_43_090: True range 90
    tr = high.rolling(90).max() - low.rolling(90).min()
    out["L2_43_090"] = tr
    # L2_43_091: True range 91
    tr = high.rolling(91).max() - low.rolling(91).min()
    out["L2_43_091"] = tr
    # L2_43_092: True range 92
    tr = high.rolling(92).max() - low.rolling(92).min()
    out["L2_43_092"] = tr
    # L2_43_093: True range 93
    tr = high.rolling(93).max() - low.rolling(93).min()
    out["L2_43_093"] = tr
    # L2_43_094: True range 94
    tr = high.rolling(94).max() - low.rolling(94).min()
    out["L2_43_094"] = tr
    # L2_43_095: True range 95
    tr = high.rolling(95).max() - low.rolling(95).min()
    out["L2_43_095"] = tr
    # L2_43_096: True range 96
    tr = high.rolling(96).max() - low.rolling(96).min()
    out["L2_43_096"] = tr
    # L2_43_097: True range 97
    tr = high.rolling(97).max() - low.rolling(97).min()
    out["L2_43_097"] = tr
    # L2_43_098: True range 98
    tr = high.rolling(98).max() - low.rolling(98).min()
    out["L2_43_098"] = tr
    # L2_43_099: True range 99
    tr = high.rolling(99).max() - low.rolling(99).min()
    out["L2_43_099"] = tr
    # L2_43_100: True range 100
    tr = high.rolling(100).max() - low.rolling(100).min()
    out["L2_43_100"] = tr

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
