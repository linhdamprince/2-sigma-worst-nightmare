"""
Median Filter
Category ID: L2_36
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_36(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Median Filter features"""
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
    
    # L2_36_001: Median filter 1
    median = close.rolling(1).median()
    out["L2_36_001"] = median
    # L2_36_002: Median filter 2
    median = close.rolling(2).median()
    out["L2_36_002"] = median
    # L2_36_003: Median filter 3
    median = close.rolling(3).median()
    out["L2_36_003"] = median
    # L2_36_004: Median filter 4
    median = close.rolling(4).median()
    out["L2_36_004"] = median
    # L2_36_005: Median filter 5
    median = close.rolling(5).median()
    out["L2_36_005"] = median
    # L2_36_006: Median filter 6
    median = close.rolling(6).median()
    out["L2_36_006"] = median
    # L2_36_007: Median filter 7
    median = close.rolling(7).median()
    out["L2_36_007"] = median
    # L2_36_008: Median filter 8
    median = close.rolling(8).median()
    out["L2_36_008"] = median
    # L2_36_009: Median filter 9
    median = close.rolling(9).median()
    out["L2_36_009"] = median
    # L2_36_010: Median filter 10
    median = close.rolling(10).median()
    out["L2_36_010"] = median
    # L2_36_011: Median filter 11
    median = close.rolling(11).median()
    out["L2_36_011"] = median
    # L2_36_012: Median filter 12
    median = close.rolling(12).median()
    out["L2_36_012"] = median
    # L2_36_013: Median filter 13
    median = close.rolling(13).median()
    out["L2_36_013"] = median
    # L2_36_014: Median filter 14
    median = close.rolling(14).median()
    out["L2_36_014"] = median
    # L2_36_015: Median filter 15
    median = close.rolling(15).median()
    out["L2_36_015"] = median
    # L2_36_016: Median filter 16
    median = close.rolling(16).median()
    out["L2_36_016"] = median
    # L2_36_017: Median filter 17
    median = close.rolling(17).median()
    out["L2_36_017"] = median
    # L2_36_018: Median filter 18
    median = close.rolling(18).median()
    out["L2_36_018"] = median
    # L2_36_019: Median filter 19
    median = close.rolling(19).median()
    out["L2_36_019"] = median
    # L2_36_020: Median filter 20
    median = close.rolling(20).median()
    out["L2_36_020"] = median
    # L2_36_021: Median filter 21
    median = close.rolling(21).median()
    out["L2_36_021"] = median
    # L2_36_022: Median filter 22
    median = close.rolling(22).median()
    out["L2_36_022"] = median
    # L2_36_023: Median filter 23
    median = close.rolling(23).median()
    out["L2_36_023"] = median
    # L2_36_024: Median filter 24
    median = close.rolling(24).median()
    out["L2_36_024"] = median
    # L2_36_025: Median filter 25
    median = close.rolling(25).median()
    out["L2_36_025"] = median
    # L2_36_026: Median filter 26
    median = close.rolling(26).median()
    out["L2_36_026"] = median
    # L2_36_027: Median filter 27
    median = close.rolling(27).median()
    out["L2_36_027"] = median
    # L2_36_028: Median filter 28
    median = close.rolling(28).median()
    out["L2_36_028"] = median
    # L2_36_029: Median filter 29
    median = close.rolling(29).median()
    out["L2_36_029"] = median
    # L2_36_030: Median filter 30
    median = close.rolling(30).median()
    out["L2_36_030"] = median
    # L2_36_031: Median filter 31
    median = close.rolling(31).median()
    out["L2_36_031"] = median
    # L2_36_032: Median filter 32
    median = close.rolling(32).median()
    out["L2_36_032"] = median
    # L2_36_033: Median filter 33
    median = close.rolling(33).median()
    out["L2_36_033"] = median
    # L2_36_034: Median filter 34
    median = close.rolling(34).median()
    out["L2_36_034"] = median
    # L2_36_035: Median filter 35
    median = close.rolling(35).median()
    out["L2_36_035"] = median
    # L2_36_036: Median filter 36
    median = close.rolling(36).median()
    out["L2_36_036"] = median
    # L2_36_037: Median filter 37
    median = close.rolling(37).median()
    out["L2_36_037"] = median
    # L2_36_038: Median filter 38
    median = close.rolling(38).median()
    out["L2_36_038"] = median
    # L2_36_039: Median filter 39
    median = close.rolling(39).median()
    out["L2_36_039"] = median
    # L2_36_040: Median filter 40
    median = close.rolling(40).median()
    out["L2_36_040"] = median
    # L2_36_041: Median filter 41
    median = close.rolling(41).median()
    out["L2_36_041"] = median
    # L2_36_042: Median filter 42
    median = close.rolling(42).median()
    out["L2_36_042"] = median
    # L2_36_043: Median filter 43
    median = close.rolling(43).median()
    out["L2_36_043"] = median
    # L2_36_044: Median filter 44
    median = close.rolling(44).median()
    out["L2_36_044"] = median
    # L2_36_045: Median filter 45
    median = close.rolling(45).median()
    out["L2_36_045"] = median
    # L2_36_046: Median filter 46
    median = close.rolling(46).median()
    out["L2_36_046"] = median
    # L2_36_047: Median filter 47
    median = close.rolling(47).median()
    out["L2_36_047"] = median
    # L2_36_048: Median filter 48
    median = close.rolling(48).median()
    out["L2_36_048"] = median
    # L2_36_049: Median filter 49
    median = close.rolling(49).median()
    out["L2_36_049"] = median
    # L2_36_050: Median filter 50
    median = close.rolling(50).median()
    out["L2_36_050"] = median
    # L2_36_051: Median filter 51
    median = close.rolling(51).median()
    out["L2_36_051"] = median
    # L2_36_052: Median filter 52
    median = close.rolling(52).median()
    out["L2_36_052"] = median
    # L2_36_053: Median filter 53
    median = close.rolling(53).median()
    out["L2_36_053"] = median
    # L2_36_054: Median filter 54
    median = close.rolling(54).median()
    out["L2_36_054"] = median
    # L2_36_055: Median filter 55
    median = close.rolling(55).median()
    out["L2_36_055"] = median
    # L2_36_056: Median filter 56
    median = close.rolling(56).median()
    out["L2_36_056"] = median
    # L2_36_057: Median filter 57
    median = close.rolling(57).median()
    out["L2_36_057"] = median
    # L2_36_058: Median filter 58
    median = close.rolling(58).median()
    out["L2_36_058"] = median
    # L2_36_059: Median filter 59
    median = close.rolling(59).median()
    out["L2_36_059"] = median
    # L2_36_060: Median filter 60
    median = close.rolling(60).median()
    out["L2_36_060"] = median
    # L2_36_061: Median filter 61
    median = close.rolling(61).median()
    out["L2_36_061"] = median
    # L2_36_062: Median filter 62
    median = close.rolling(62).median()
    out["L2_36_062"] = median
    # L2_36_063: Median filter 63
    median = close.rolling(63).median()
    out["L2_36_063"] = median
    # L2_36_064: Median filter 64
    median = close.rolling(64).median()
    out["L2_36_064"] = median
    # L2_36_065: Median filter 65
    median = close.rolling(65).median()
    out["L2_36_065"] = median
    # L2_36_066: Median filter 66
    median = close.rolling(66).median()
    out["L2_36_066"] = median
    # L2_36_067: Median filter 67
    median = close.rolling(67).median()
    out["L2_36_067"] = median
    # L2_36_068: Median filter 68
    median = close.rolling(68).median()
    out["L2_36_068"] = median
    # L2_36_069: Median filter 69
    median = close.rolling(69).median()
    out["L2_36_069"] = median
    # L2_36_070: Median filter 70
    median = close.rolling(70).median()
    out["L2_36_070"] = median
    # L2_36_071: Median filter 71
    median = close.rolling(71).median()
    out["L2_36_071"] = median
    # L2_36_072: Median filter 72
    median = close.rolling(72).median()
    out["L2_36_072"] = median
    # L2_36_073: Median filter 73
    median = close.rolling(73).median()
    out["L2_36_073"] = median
    # L2_36_074: Median filter 74
    median = close.rolling(74).median()
    out["L2_36_074"] = median
    # L2_36_075: Median filter 75
    median = close.rolling(75).median()
    out["L2_36_075"] = median
    # L2_36_076: Median filter 76
    median = close.rolling(76).median()
    out["L2_36_076"] = median
    # L2_36_077: Median filter 77
    median = close.rolling(77).median()
    out["L2_36_077"] = median
    # L2_36_078: Median filter 78
    median = close.rolling(78).median()
    out["L2_36_078"] = median
    # L2_36_079: Median filter 79
    median = close.rolling(79).median()
    out["L2_36_079"] = median
    # L2_36_080: Median filter 80
    median = close.rolling(80).median()
    out["L2_36_080"] = median
    # L2_36_081: Median filter 81
    median = close.rolling(81).median()
    out["L2_36_081"] = median
    # L2_36_082: Median filter 82
    median = close.rolling(82).median()
    out["L2_36_082"] = median
    # L2_36_083: Median filter 83
    median = close.rolling(83).median()
    out["L2_36_083"] = median
    # L2_36_084: Median filter 84
    median = close.rolling(84).median()
    out["L2_36_084"] = median
    # L2_36_085: Median filter 85
    median = close.rolling(85).median()
    out["L2_36_085"] = median
    # L2_36_086: Median filter 86
    median = close.rolling(86).median()
    out["L2_36_086"] = median
    # L2_36_087: Median filter 87
    median = close.rolling(87).median()
    out["L2_36_087"] = median
    # L2_36_088: Median filter 88
    median = close.rolling(88).median()
    out["L2_36_088"] = median
    # L2_36_089: Median filter 89
    median = close.rolling(89).median()
    out["L2_36_089"] = median
    # L2_36_090: Median filter 90
    median = close.rolling(90).median()
    out["L2_36_090"] = median
    # L2_36_091: Median filter 91
    median = close.rolling(91).median()
    out["L2_36_091"] = median
    # L2_36_092: Median filter 92
    median = close.rolling(92).median()
    out["L2_36_092"] = median
    # L2_36_093: Median filter 93
    median = close.rolling(93).median()
    out["L2_36_093"] = median
    # L2_36_094: Median filter 94
    median = close.rolling(94).median()
    out["L2_36_094"] = median
    # L2_36_095: Median filter 95
    median = close.rolling(95).median()
    out["L2_36_095"] = median
    # L2_36_096: Median filter 96
    median = close.rolling(96).median()
    out["L2_36_096"] = median
    # L2_36_097: Median filter 97
    median = close.rolling(97).median()
    out["L2_36_097"] = median
    # L2_36_098: Median filter 98
    median = close.rolling(98).median()
    out["L2_36_098"] = median
    # L2_36_099: Median filter 99
    median = close.rolling(99).median()
    out["L2_36_099"] = median
    # L2_36_100: Median filter 100
    median = close.rolling(100).median()
    out["L2_36_100"] = median

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
