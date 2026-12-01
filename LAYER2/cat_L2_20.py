"""
ATR-Based Features
Category ID: L2_20
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_20(frame: pd.DataFrame) -> pd.DataFrame:
    """Build ATR-Based Features features"""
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
    
    # L2_20_001: ATR ratio 1
    tr = high.rolling(1).max() - low.rolling(1).min()
    atr_ratio = tr / close
    out["L2_20_001"] = atr_ratio
    # L2_20_002: ATR ratio 2
    tr = high.rolling(2).max() - low.rolling(2).min()
    atr_ratio = tr / close
    out["L2_20_002"] = atr_ratio
    # L2_20_003: ATR ratio 3
    tr = high.rolling(3).max() - low.rolling(3).min()
    atr_ratio = tr / close
    out["L2_20_003"] = atr_ratio
    # L2_20_004: ATR ratio 4
    tr = high.rolling(4).max() - low.rolling(4).min()
    atr_ratio = tr / close
    out["L2_20_004"] = atr_ratio
    # L2_20_005: ATR ratio 5
    tr = high.rolling(5).max() - low.rolling(5).min()
    atr_ratio = tr / close
    out["L2_20_005"] = atr_ratio
    # L2_20_006: ATR ratio 6
    tr = high.rolling(6).max() - low.rolling(6).min()
    atr_ratio = tr / close
    out["L2_20_006"] = atr_ratio
    # L2_20_007: ATR ratio 7
    tr = high.rolling(7).max() - low.rolling(7).min()
    atr_ratio = tr / close
    out["L2_20_007"] = atr_ratio
    # L2_20_008: ATR ratio 8
    tr = high.rolling(8).max() - low.rolling(8).min()
    atr_ratio = tr / close
    out["L2_20_008"] = atr_ratio
    # L2_20_009: ATR ratio 9
    tr = high.rolling(9).max() - low.rolling(9).min()
    atr_ratio = tr / close
    out["L2_20_009"] = atr_ratio
    # L2_20_010: ATR ratio 10
    tr = high.rolling(10).max() - low.rolling(10).min()
    atr_ratio = tr / close
    out["L2_20_010"] = atr_ratio
    # L2_20_011: ATR ratio 11
    tr = high.rolling(11).max() - low.rolling(11).min()
    atr_ratio = tr / close
    out["L2_20_011"] = atr_ratio
    # L2_20_012: ATR ratio 12
    tr = high.rolling(12).max() - low.rolling(12).min()
    atr_ratio = tr / close
    out["L2_20_012"] = atr_ratio
    # L2_20_013: ATR ratio 13
    tr = high.rolling(13).max() - low.rolling(13).min()
    atr_ratio = tr / close
    out["L2_20_013"] = atr_ratio
    # L2_20_014: ATR ratio 14
    tr = high.rolling(14).max() - low.rolling(14).min()
    atr_ratio = tr / close
    out["L2_20_014"] = atr_ratio
    # L2_20_015: ATR ratio 15
    tr = high.rolling(15).max() - low.rolling(15).min()
    atr_ratio = tr / close
    out["L2_20_015"] = atr_ratio
    # L2_20_016: ATR ratio 16
    tr = high.rolling(16).max() - low.rolling(16).min()
    atr_ratio = tr / close
    out["L2_20_016"] = atr_ratio
    # L2_20_017: ATR ratio 17
    tr = high.rolling(17).max() - low.rolling(17).min()
    atr_ratio = tr / close
    out["L2_20_017"] = atr_ratio
    # L2_20_018: ATR ratio 18
    tr = high.rolling(18).max() - low.rolling(18).min()
    atr_ratio = tr / close
    out["L2_20_018"] = atr_ratio
    # L2_20_019: ATR ratio 19
    tr = high.rolling(19).max() - low.rolling(19).min()
    atr_ratio = tr / close
    out["L2_20_019"] = atr_ratio
    # L2_20_020: ATR ratio 20
    tr = high.rolling(20).max() - low.rolling(20).min()
    atr_ratio = tr / close
    out["L2_20_020"] = atr_ratio
    # L2_20_021: ATR ratio 21
    tr = high.rolling(21).max() - low.rolling(21).min()
    atr_ratio = tr / close
    out["L2_20_021"] = atr_ratio
    # L2_20_022: ATR ratio 22
    tr = high.rolling(22).max() - low.rolling(22).min()
    atr_ratio = tr / close
    out["L2_20_022"] = atr_ratio
    # L2_20_023: ATR ratio 23
    tr = high.rolling(23).max() - low.rolling(23).min()
    atr_ratio = tr / close
    out["L2_20_023"] = atr_ratio
    # L2_20_024: ATR ratio 24
    tr = high.rolling(24).max() - low.rolling(24).min()
    atr_ratio = tr / close
    out["L2_20_024"] = atr_ratio
    # L2_20_025: ATR ratio 25
    tr = high.rolling(25).max() - low.rolling(25).min()
    atr_ratio = tr / close
    out["L2_20_025"] = atr_ratio
    # L2_20_026: ATR ratio 26
    tr = high.rolling(26).max() - low.rolling(26).min()
    atr_ratio = tr / close
    out["L2_20_026"] = atr_ratio
    # L2_20_027: ATR ratio 27
    tr = high.rolling(27).max() - low.rolling(27).min()
    atr_ratio = tr / close
    out["L2_20_027"] = atr_ratio
    # L2_20_028: ATR ratio 28
    tr = high.rolling(28).max() - low.rolling(28).min()
    atr_ratio = tr / close
    out["L2_20_028"] = atr_ratio
    # L2_20_029: ATR ratio 29
    tr = high.rolling(29).max() - low.rolling(29).min()
    atr_ratio = tr / close
    out["L2_20_029"] = atr_ratio
    # L2_20_030: ATR ratio 30
    tr = high.rolling(30).max() - low.rolling(30).min()
    atr_ratio = tr / close
    out["L2_20_030"] = atr_ratio
    # L2_20_031: ATR ratio 31
    tr = high.rolling(31).max() - low.rolling(31).min()
    atr_ratio = tr / close
    out["L2_20_031"] = atr_ratio
    # L2_20_032: ATR ratio 32
    tr = high.rolling(32).max() - low.rolling(32).min()
    atr_ratio = tr / close
    out["L2_20_032"] = atr_ratio
    # L2_20_033: ATR ratio 33
    tr = high.rolling(33).max() - low.rolling(33).min()
    atr_ratio = tr / close
    out["L2_20_033"] = atr_ratio
    # L2_20_034: ATR ratio 34
    tr = high.rolling(34).max() - low.rolling(34).min()
    atr_ratio = tr / close
    out["L2_20_034"] = atr_ratio
    # L2_20_035: ATR ratio 35
    tr = high.rolling(35).max() - low.rolling(35).min()
    atr_ratio = tr / close
    out["L2_20_035"] = atr_ratio
    # L2_20_036: ATR ratio 36
    tr = high.rolling(36).max() - low.rolling(36).min()
    atr_ratio = tr / close
    out["L2_20_036"] = atr_ratio
    # L2_20_037: ATR ratio 37
    tr = high.rolling(37).max() - low.rolling(37).min()
    atr_ratio = tr / close
    out["L2_20_037"] = atr_ratio
    # L2_20_038: ATR ratio 38
    tr = high.rolling(38).max() - low.rolling(38).min()
    atr_ratio = tr / close
    out["L2_20_038"] = atr_ratio
    # L2_20_039: ATR ratio 39
    tr = high.rolling(39).max() - low.rolling(39).min()
    atr_ratio = tr / close
    out["L2_20_039"] = atr_ratio
    # L2_20_040: ATR ratio 40
    tr = high.rolling(40).max() - low.rolling(40).min()
    atr_ratio = tr / close
    out["L2_20_040"] = atr_ratio
    # L2_20_041: ATR ratio 41
    tr = high.rolling(41).max() - low.rolling(41).min()
    atr_ratio = tr / close
    out["L2_20_041"] = atr_ratio
    # L2_20_042: ATR ratio 42
    tr = high.rolling(42).max() - low.rolling(42).min()
    atr_ratio = tr / close
    out["L2_20_042"] = atr_ratio
    # L2_20_043: ATR ratio 43
    tr = high.rolling(43).max() - low.rolling(43).min()
    atr_ratio = tr / close
    out["L2_20_043"] = atr_ratio
    # L2_20_044: ATR ratio 44
    tr = high.rolling(44).max() - low.rolling(44).min()
    atr_ratio = tr / close
    out["L2_20_044"] = atr_ratio
    # L2_20_045: ATR ratio 45
    tr = high.rolling(45).max() - low.rolling(45).min()
    atr_ratio = tr / close
    out["L2_20_045"] = atr_ratio
    # L2_20_046: ATR ratio 46
    tr = high.rolling(46).max() - low.rolling(46).min()
    atr_ratio = tr / close
    out["L2_20_046"] = atr_ratio
    # L2_20_047: ATR ratio 47
    tr = high.rolling(47).max() - low.rolling(47).min()
    atr_ratio = tr / close
    out["L2_20_047"] = atr_ratio
    # L2_20_048: ATR ratio 48
    tr = high.rolling(48).max() - low.rolling(48).min()
    atr_ratio = tr / close
    out["L2_20_048"] = atr_ratio
    # L2_20_049: ATR ratio 49
    tr = high.rolling(49).max() - low.rolling(49).min()
    atr_ratio = tr / close
    out["L2_20_049"] = atr_ratio
    # L2_20_050: ATR ratio 50
    tr = high.rolling(50).max() - low.rolling(50).min()
    atr_ratio = tr / close
    out["L2_20_050"] = atr_ratio
    # L2_20_051: ATR ratio 51
    tr = high.rolling(51).max() - low.rolling(51).min()
    atr_ratio = tr / close
    out["L2_20_051"] = atr_ratio
    # L2_20_052: ATR ratio 52
    tr = high.rolling(52).max() - low.rolling(52).min()
    atr_ratio = tr / close
    out["L2_20_052"] = atr_ratio
    # L2_20_053: ATR ratio 53
    tr = high.rolling(53).max() - low.rolling(53).min()
    atr_ratio = tr / close
    out["L2_20_053"] = atr_ratio
    # L2_20_054: ATR ratio 54
    tr = high.rolling(54).max() - low.rolling(54).min()
    atr_ratio = tr / close
    out["L2_20_054"] = atr_ratio
    # L2_20_055: ATR ratio 55
    tr = high.rolling(55).max() - low.rolling(55).min()
    atr_ratio = tr / close
    out["L2_20_055"] = atr_ratio
    # L2_20_056: ATR ratio 56
    tr = high.rolling(56).max() - low.rolling(56).min()
    atr_ratio = tr / close
    out["L2_20_056"] = atr_ratio
    # L2_20_057: ATR ratio 57
    tr = high.rolling(57).max() - low.rolling(57).min()
    atr_ratio = tr / close
    out["L2_20_057"] = atr_ratio
    # L2_20_058: ATR ratio 58
    tr = high.rolling(58).max() - low.rolling(58).min()
    atr_ratio = tr / close
    out["L2_20_058"] = atr_ratio
    # L2_20_059: ATR ratio 59
    tr = high.rolling(59).max() - low.rolling(59).min()
    atr_ratio = tr / close
    out["L2_20_059"] = atr_ratio
    # L2_20_060: ATR ratio 60
    tr = high.rolling(60).max() - low.rolling(60).min()
    atr_ratio = tr / close
    out["L2_20_060"] = atr_ratio
    # L2_20_061: ATR ratio 61
    tr = high.rolling(61).max() - low.rolling(61).min()
    atr_ratio = tr / close
    out["L2_20_061"] = atr_ratio
    # L2_20_062: ATR ratio 62
    tr = high.rolling(62).max() - low.rolling(62).min()
    atr_ratio = tr / close
    out["L2_20_062"] = atr_ratio
    # L2_20_063: ATR ratio 63
    tr = high.rolling(63).max() - low.rolling(63).min()
    atr_ratio = tr / close
    out["L2_20_063"] = atr_ratio
    # L2_20_064: ATR ratio 64
    tr = high.rolling(64).max() - low.rolling(64).min()
    atr_ratio = tr / close
    out["L2_20_064"] = atr_ratio
    # L2_20_065: ATR ratio 65
    tr = high.rolling(65).max() - low.rolling(65).min()
    atr_ratio = tr / close
    out["L2_20_065"] = atr_ratio
    # L2_20_066: ATR ratio 66
    tr = high.rolling(66).max() - low.rolling(66).min()
    atr_ratio = tr / close
    out["L2_20_066"] = atr_ratio
    # L2_20_067: ATR ratio 67
    tr = high.rolling(67).max() - low.rolling(67).min()
    atr_ratio = tr / close
    out["L2_20_067"] = atr_ratio
    # L2_20_068: ATR ratio 68
    tr = high.rolling(68).max() - low.rolling(68).min()
    atr_ratio = tr / close
    out["L2_20_068"] = atr_ratio
    # L2_20_069: ATR ratio 69
    tr = high.rolling(69).max() - low.rolling(69).min()
    atr_ratio = tr / close
    out["L2_20_069"] = atr_ratio
    # L2_20_070: ATR ratio 70
    tr = high.rolling(70).max() - low.rolling(70).min()
    atr_ratio = tr / close
    out["L2_20_070"] = atr_ratio
    # L2_20_071: ATR ratio 71
    tr = high.rolling(71).max() - low.rolling(71).min()
    atr_ratio = tr / close
    out["L2_20_071"] = atr_ratio
    # L2_20_072: ATR ratio 72
    tr = high.rolling(72).max() - low.rolling(72).min()
    atr_ratio = tr / close
    out["L2_20_072"] = atr_ratio
    # L2_20_073: ATR ratio 73
    tr = high.rolling(73).max() - low.rolling(73).min()
    atr_ratio = tr / close
    out["L2_20_073"] = atr_ratio
    # L2_20_074: ATR ratio 74
    tr = high.rolling(74).max() - low.rolling(74).min()
    atr_ratio = tr / close
    out["L2_20_074"] = atr_ratio
    # L2_20_075: ATR ratio 75
    tr = high.rolling(75).max() - low.rolling(75).min()
    atr_ratio = tr / close
    out["L2_20_075"] = atr_ratio
    # L2_20_076: ATR ratio 76
    tr = high.rolling(76).max() - low.rolling(76).min()
    atr_ratio = tr / close
    out["L2_20_076"] = atr_ratio
    # L2_20_077: ATR ratio 77
    tr = high.rolling(77).max() - low.rolling(77).min()
    atr_ratio = tr / close
    out["L2_20_077"] = atr_ratio
    # L2_20_078: ATR ratio 78
    tr = high.rolling(78).max() - low.rolling(78).min()
    atr_ratio = tr / close
    out["L2_20_078"] = atr_ratio
    # L2_20_079: ATR ratio 79
    tr = high.rolling(79).max() - low.rolling(79).min()
    atr_ratio = tr / close
    out["L2_20_079"] = atr_ratio
    # L2_20_080: ATR ratio 80
    tr = high.rolling(80).max() - low.rolling(80).min()
    atr_ratio = tr / close
    out["L2_20_080"] = atr_ratio
    # L2_20_081: ATR ratio 81
    tr = high.rolling(81).max() - low.rolling(81).min()
    atr_ratio = tr / close
    out["L2_20_081"] = atr_ratio
    # L2_20_082: ATR ratio 82
    tr = high.rolling(82).max() - low.rolling(82).min()
    atr_ratio = tr / close
    out["L2_20_082"] = atr_ratio
    # L2_20_083: ATR ratio 83
    tr = high.rolling(83).max() - low.rolling(83).min()
    atr_ratio = tr / close
    out["L2_20_083"] = atr_ratio
    # L2_20_084: ATR ratio 84
    tr = high.rolling(84).max() - low.rolling(84).min()
    atr_ratio = tr / close
    out["L2_20_084"] = atr_ratio
    # L2_20_085: ATR ratio 85
    tr = high.rolling(85).max() - low.rolling(85).min()
    atr_ratio = tr / close
    out["L2_20_085"] = atr_ratio
    # L2_20_086: ATR ratio 86
    tr = high.rolling(86).max() - low.rolling(86).min()
    atr_ratio = tr / close
    out["L2_20_086"] = atr_ratio
    # L2_20_087: ATR ratio 87
    tr = high.rolling(87).max() - low.rolling(87).min()
    atr_ratio = tr / close
    out["L2_20_087"] = atr_ratio
    # L2_20_088: ATR ratio 88
    tr = high.rolling(88).max() - low.rolling(88).min()
    atr_ratio = tr / close
    out["L2_20_088"] = atr_ratio
    # L2_20_089: ATR ratio 89
    tr = high.rolling(89).max() - low.rolling(89).min()
    atr_ratio = tr / close
    out["L2_20_089"] = atr_ratio
    # L2_20_090: ATR ratio 90
    tr = high.rolling(90).max() - low.rolling(90).min()
    atr_ratio = tr / close
    out["L2_20_090"] = atr_ratio
    # L2_20_091: ATR ratio 91
    tr = high.rolling(91).max() - low.rolling(91).min()
    atr_ratio = tr / close
    out["L2_20_091"] = atr_ratio
    # L2_20_092: ATR ratio 92
    tr = high.rolling(92).max() - low.rolling(92).min()
    atr_ratio = tr / close
    out["L2_20_092"] = atr_ratio
    # L2_20_093: ATR ratio 93
    tr = high.rolling(93).max() - low.rolling(93).min()
    atr_ratio = tr / close
    out["L2_20_093"] = atr_ratio
    # L2_20_094: ATR ratio 94
    tr = high.rolling(94).max() - low.rolling(94).min()
    atr_ratio = tr / close
    out["L2_20_094"] = atr_ratio
    # L2_20_095: ATR ratio 95
    tr = high.rolling(95).max() - low.rolling(95).min()
    atr_ratio = tr / close
    out["L2_20_095"] = atr_ratio
    # L2_20_096: ATR ratio 96
    tr = high.rolling(96).max() - low.rolling(96).min()
    atr_ratio = tr / close
    out["L2_20_096"] = atr_ratio
    # L2_20_097: ATR ratio 97
    tr = high.rolling(97).max() - low.rolling(97).min()
    atr_ratio = tr / close
    out["L2_20_097"] = atr_ratio
    # L2_20_098: ATR ratio 98
    tr = high.rolling(98).max() - low.rolling(98).min()
    atr_ratio = tr / close
    out["L2_20_098"] = atr_ratio
    # L2_20_099: ATR ratio 99
    tr = high.rolling(99).max() - low.rolling(99).min()
    atr_ratio = tr / close
    out["L2_20_099"] = atr_ratio
    # L2_20_100: ATR ratio 100
    tr = high.rolling(100).max() - low.rolling(100).min()
    atr_ratio = tr / close
    out["L2_20_100"] = atr_ratio

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
