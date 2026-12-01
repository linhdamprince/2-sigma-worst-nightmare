"""
Donchian Channel
Category ID: L2_45
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_45(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Donchian Channel features"""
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
    
    # L2_45_001: Donchian upper 1
    upper = high.rolling(1).max()
    out["L2_45_001"] = (close - upper) / upper
    # L2_45_002: Donchian upper 2
    upper = high.rolling(2).max()
    out["L2_45_002"] = (close - upper) / upper
    # L2_45_003: Donchian upper 3
    upper = high.rolling(3).max()
    out["L2_45_003"] = (close - upper) / upper
    # L2_45_004: Donchian upper 4
    upper = high.rolling(4).max()
    out["L2_45_004"] = (close - upper) / upper
    # L2_45_005: Donchian upper 5
    upper = high.rolling(5).max()
    out["L2_45_005"] = (close - upper) / upper
    # L2_45_006: Donchian upper 6
    upper = high.rolling(6).max()
    out["L2_45_006"] = (close - upper) / upper
    # L2_45_007: Donchian upper 7
    upper = high.rolling(7).max()
    out["L2_45_007"] = (close - upper) / upper
    # L2_45_008: Donchian upper 8
    upper = high.rolling(8).max()
    out["L2_45_008"] = (close - upper) / upper
    # L2_45_009: Donchian upper 9
    upper = high.rolling(9).max()
    out["L2_45_009"] = (close - upper) / upper
    # L2_45_010: Donchian upper 10
    upper = high.rolling(10).max()
    out["L2_45_010"] = (close - upper) / upper
    # L2_45_011: Donchian upper 11
    upper = high.rolling(11).max()
    out["L2_45_011"] = (close - upper) / upper
    # L2_45_012: Donchian upper 12
    upper = high.rolling(12).max()
    out["L2_45_012"] = (close - upper) / upper
    # L2_45_013: Donchian upper 13
    upper = high.rolling(13).max()
    out["L2_45_013"] = (close - upper) / upper
    # L2_45_014: Donchian upper 14
    upper = high.rolling(14).max()
    out["L2_45_014"] = (close - upper) / upper
    # L2_45_015: Donchian upper 15
    upper = high.rolling(15).max()
    out["L2_45_015"] = (close - upper) / upper
    # L2_45_016: Donchian upper 16
    upper = high.rolling(16).max()
    out["L2_45_016"] = (close - upper) / upper
    # L2_45_017: Donchian upper 17
    upper = high.rolling(17).max()
    out["L2_45_017"] = (close - upper) / upper
    # L2_45_018: Donchian upper 18
    upper = high.rolling(18).max()
    out["L2_45_018"] = (close - upper) / upper
    # L2_45_019: Donchian upper 19
    upper = high.rolling(19).max()
    out["L2_45_019"] = (close - upper) / upper
    # L2_45_020: Donchian upper 20
    upper = high.rolling(20).max()
    out["L2_45_020"] = (close - upper) / upper
    # L2_45_021: Donchian upper 21
    upper = high.rolling(21).max()
    out["L2_45_021"] = (close - upper) / upper
    # L2_45_022: Donchian upper 22
    upper = high.rolling(22).max()
    out["L2_45_022"] = (close - upper) / upper
    # L2_45_023: Donchian upper 23
    upper = high.rolling(23).max()
    out["L2_45_023"] = (close - upper) / upper
    # L2_45_024: Donchian upper 24
    upper = high.rolling(24).max()
    out["L2_45_024"] = (close - upper) / upper
    # L2_45_025: Donchian upper 25
    upper = high.rolling(25).max()
    out["L2_45_025"] = (close - upper) / upper
    # L2_45_026: Donchian upper 26
    upper = high.rolling(26).max()
    out["L2_45_026"] = (close - upper) / upper
    # L2_45_027: Donchian upper 27
    upper = high.rolling(27).max()
    out["L2_45_027"] = (close - upper) / upper
    # L2_45_028: Donchian upper 28
    upper = high.rolling(28).max()
    out["L2_45_028"] = (close - upper) / upper
    # L2_45_029: Donchian upper 29
    upper = high.rolling(29).max()
    out["L2_45_029"] = (close - upper) / upper
    # L2_45_030: Donchian upper 30
    upper = high.rolling(30).max()
    out["L2_45_030"] = (close - upper) / upper
    # L2_45_031: Donchian upper 31
    upper = high.rolling(31).max()
    out["L2_45_031"] = (close - upper) / upper
    # L2_45_032: Donchian upper 32
    upper = high.rolling(32).max()
    out["L2_45_032"] = (close - upper) / upper
    # L2_45_033: Donchian upper 33
    upper = high.rolling(33).max()
    out["L2_45_033"] = (close - upper) / upper
    # L2_45_034: Donchian upper 34
    upper = high.rolling(34).max()
    out["L2_45_034"] = (close - upper) / upper
    # L2_45_035: Donchian upper 35
    upper = high.rolling(35).max()
    out["L2_45_035"] = (close - upper) / upper
    # L2_45_036: Donchian upper 36
    upper = high.rolling(36).max()
    out["L2_45_036"] = (close - upper) / upper
    # L2_45_037: Donchian upper 37
    upper = high.rolling(37).max()
    out["L2_45_037"] = (close - upper) / upper
    # L2_45_038: Donchian upper 38
    upper = high.rolling(38).max()
    out["L2_45_038"] = (close - upper) / upper
    # L2_45_039: Donchian upper 39
    upper = high.rolling(39).max()
    out["L2_45_039"] = (close - upper) / upper
    # L2_45_040: Donchian upper 40
    upper = high.rolling(40).max()
    out["L2_45_040"] = (close - upper) / upper
    # L2_45_041: Donchian upper 41
    upper = high.rolling(41).max()
    out["L2_45_041"] = (close - upper) / upper
    # L2_45_042: Donchian upper 42
    upper = high.rolling(42).max()
    out["L2_45_042"] = (close - upper) / upper
    # L2_45_043: Donchian upper 43
    upper = high.rolling(43).max()
    out["L2_45_043"] = (close - upper) / upper
    # L2_45_044: Donchian upper 44
    upper = high.rolling(44).max()
    out["L2_45_044"] = (close - upper) / upper
    # L2_45_045: Donchian upper 45
    upper = high.rolling(45).max()
    out["L2_45_045"] = (close - upper) / upper
    # L2_45_046: Donchian upper 46
    upper = high.rolling(46).max()
    out["L2_45_046"] = (close - upper) / upper
    # L2_45_047: Donchian upper 47
    upper = high.rolling(47).max()
    out["L2_45_047"] = (close - upper) / upper
    # L2_45_048: Donchian upper 48
    upper = high.rolling(48).max()
    out["L2_45_048"] = (close - upper) / upper
    # L2_45_049: Donchian upper 49
    upper = high.rolling(49).max()
    out["L2_45_049"] = (close - upper) / upper
    # L2_45_050: Donchian upper 50
    upper = high.rolling(50).max()
    out["L2_45_050"] = (close - upper) / upper
    # L2_45_051: Donchian upper 51
    upper = high.rolling(51).max()
    out["L2_45_051"] = (close - upper) / upper
    # L2_45_052: Donchian upper 52
    upper = high.rolling(52).max()
    out["L2_45_052"] = (close - upper) / upper
    # L2_45_053: Donchian upper 53
    upper = high.rolling(53).max()
    out["L2_45_053"] = (close - upper) / upper
    # L2_45_054: Donchian upper 54
    upper = high.rolling(54).max()
    out["L2_45_054"] = (close - upper) / upper
    # L2_45_055: Donchian upper 55
    upper = high.rolling(55).max()
    out["L2_45_055"] = (close - upper) / upper
    # L2_45_056: Donchian upper 56
    upper = high.rolling(56).max()
    out["L2_45_056"] = (close - upper) / upper
    # L2_45_057: Donchian upper 57
    upper = high.rolling(57).max()
    out["L2_45_057"] = (close - upper) / upper
    # L2_45_058: Donchian upper 58
    upper = high.rolling(58).max()
    out["L2_45_058"] = (close - upper) / upper
    # L2_45_059: Donchian upper 59
    upper = high.rolling(59).max()
    out["L2_45_059"] = (close - upper) / upper
    # L2_45_060: Donchian upper 60
    upper = high.rolling(60).max()
    out["L2_45_060"] = (close - upper) / upper
    # L2_45_061: Donchian upper 61
    upper = high.rolling(61).max()
    out["L2_45_061"] = (close - upper) / upper
    # L2_45_062: Donchian upper 62
    upper = high.rolling(62).max()
    out["L2_45_062"] = (close - upper) / upper
    # L2_45_063: Donchian upper 63
    upper = high.rolling(63).max()
    out["L2_45_063"] = (close - upper) / upper
    # L2_45_064: Donchian upper 64
    upper = high.rolling(64).max()
    out["L2_45_064"] = (close - upper) / upper
    # L2_45_065: Donchian upper 65
    upper = high.rolling(65).max()
    out["L2_45_065"] = (close - upper) / upper
    # L2_45_066: Donchian upper 66
    upper = high.rolling(66).max()
    out["L2_45_066"] = (close - upper) / upper
    # L2_45_067: Donchian upper 67
    upper = high.rolling(67).max()
    out["L2_45_067"] = (close - upper) / upper
    # L2_45_068: Donchian upper 68
    upper = high.rolling(68).max()
    out["L2_45_068"] = (close - upper) / upper
    # L2_45_069: Donchian upper 69
    upper = high.rolling(69).max()
    out["L2_45_069"] = (close - upper) / upper
    # L2_45_070: Donchian upper 70
    upper = high.rolling(70).max()
    out["L2_45_070"] = (close - upper) / upper
    # L2_45_071: Donchian upper 71
    upper = high.rolling(71).max()
    out["L2_45_071"] = (close - upper) / upper
    # L2_45_072: Donchian upper 72
    upper = high.rolling(72).max()
    out["L2_45_072"] = (close - upper) / upper
    # L2_45_073: Donchian upper 73
    upper = high.rolling(73).max()
    out["L2_45_073"] = (close - upper) / upper
    # L2_45_074: Donchian upper 74
    upper = high.rolling(74).max()
    out["L2_45_074"] = (close - upper) / upper
    # L2_45_075: Donchian upper 75
    upper = high.rolling(75).max()
    out["L2_45_075"] = (close - upper) / upper
    # L2_45_076: Donchian upper 76
    upper = high.rolling(76).max()
    out["L2_45_076"] = (close - upper) / upper
    # L2_45_077: Donchian upper 77
    upper = high.rolling(77).max()
    out["L2_45_077"] = (close - upper) / upper
    # L2_45_078: Donchian upper 78
    upper = high.rolling(78).max()
    out["L2_45_078"] = (close - upper) / upper
    # L2_45_079: Donchian upper 79
    upper = high.rolling(79).max()
    out["L2_45_079"] = (close - upper) / upper
    # L2_45_080: Donchian upper 80
    upper = high.rolling(80).max()
    out["L2_45_080"] = (close - upper) / upper
    # L2_45_081: Donchian upper 81
    upper = high.rolling(81).max()
    out["L2_45_081"] = (close - upper) / upper
    # L2_45_082: Donchian upper 82
    upper = high.rolling(82).max()
    out["L2_45_082"] = (close - upper) / upper
    # L2_45_083: Donchian upper 83
    upper = high.rolling(83).max()
    out["L2_45_083"] = (close - upper) / upper
    # L2_45_084: Donchian upper 84
    upper = high.rolling(84).max()
    out["L2_45_084"] = (close - upper) / upper
    # L2_45_085: Donchian upper 85
    upper = high.rolling(85).max()
    out["L2_45_085"] = (close - upper) / upper
    # L2_45_086: Donchian upper 86
    upper = high.rolling(86).max()
    out["L2_45_086"] = (close - upper) / upper
    # L2_45_087: Donchian upper 87
    upper = high.rolling(87).max()
    out["L2_45_087"] = (close - upper) / upper
    # L2_45_088: Donchian upper 88
    upper = high.rolling(88).max()
    out["L2_45_088"] = (close - upper) / upper
    # L2_45_089: Donchian upper 89
    upper = high.rolling(89).max()
    out["L2_45_089"] = (close - upper) / upper
    # L2_45_090: Donchian upper 90
    upper = high.rolling(90).max()
    out["L2_45_090"] = (close - upper) / upper
    # L2_45_091: Donchian upper 91
    upper = high.rolling(91).max()
    out["L2_45_091"] = (close - upper) / upper
    # L2_45_092: Donchian upper 92
    upper = high.rolling(92).max()
    out["L2_45_092"] = (close - upper) / upper
    # L2_45_093: Donchian upper 93
    upper = high.rolling(93).max()
    out["L2_45_093"] = (close - upper) / upper
    # L2_45_094: Donchian upper 94
    upper = high.rolling(94).max()
    out["L2_45_094"] = (close - upper) / upper
    # L2_45_095: Donchian upper 95
    upper = high.rolling(95).max()
    out["L2_45_095"] = (close - upper) / upper
    # L2_45_096: Donchian upper 96
    upper = high.rolling(96).max()
    out["L2_45_096"] = (close - upper) / upper
    # L2_45_097: Donchian upper 97
    upper = high.rolling(97).max()
    out["L2_45_097"] = (close - upper) / upper
    # L2_45_098: Donchian upper 98
    upper = high.rolling(98).max()
    out["L2_45_098"] = (close - upper) / upper
    # L2_45_099: Donchian upper 99
    upper = high.rolling(99).max()
    out["L2_45_099"] = (close - upper) / upper
    # L2_45_100: Donchian upper 100
    upper = high.rolling(100).max()
    out["L2_45_100"] = (close - upper) / upper

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
