"""
Bollinger Band Width
Category ID: L2_17
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_17(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Bollinger Band Width features"""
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
    
    # L2_17_001: BB width 1
    std = close.rolling(1).std()
    bb_width = std / close
    out["L2_17_001"] = bb_width
    # L2_17_002: BB width 2
    std = close.rolling(2).std()
    bb_width = std / close
    out["L2_17_002"] = bb_width
    # L2_17_003: BB width 3
    std = close.rolling(3).std()
    bb_width = std / close
    out["L2_17_003"] = bb_width
    # L2_17_004: BB width 4
    std = close.rolling(4).std()
    bb_width = std / close
    out["L2_17_004"] = bb_width
    # L2_17_005: BB width 5
    std = close.rolling(5).std()
    bb_width = std / close
    out["L2_17_005"] = bb_width
    # L2_17_006: BB width 6
    std = close.rolling(6).std()
    bb_width = std / close
    out["L2_17_006"] = bb_width
    # L2_17_007: BB width 7
    std = close.rolling(7).std()
    bb_width = std / close
    out["L2_17_007"] = bb_width
    # L2_17_008: BB width 8
    std = close.rolling(8).std()
    bb_width = std / close
    out["L2_17_008"] = bb_width
    # L2_17_009: BB width 9
    std = close.rolling(9).std()
    bb_width = std / close
    out["L2_17_009"] = bb_width
    # L2_17_010: BB width 10
    std = close.rolling(10).std()
    bb_width = std / close
    out["L2_17_010"] = bb_width
    # L2_17_011: BB width 11
    std = close.rolling(11).std()
    bb_width = std / close
    out["L2_17_011"] = bb_width
    # L2_17_012: BB width 12
    std = close.rolling(12).std()
    bb_width = std / close
    out["L2_17_012"] = bb_width
    # L2_17_013: BB width 13
    std = close.rolling(13).std()
    bb_width = std / close
    out["L2_17_013"] = bb_width
    # L2_17_014: BB width 14
    std = close.rolling(14).std()
    bb_width = std / close
    out["L2_17_014"] = bb_width
    # L2_17_015: BB width 15
    std = close.rolling(15).std()
    bb_width = std / close
    out["L2_17_015"] = bb_width
    # L2_17_016: BB width 16
    std = close.rolling(16).std()
    bb_width = std / close
    out["L2_17_016"] = bb_width
    # L2_17_017: BB width 17
    std = close.rolling(17).std()
    bb_width = std / close
    out["L2_17_017"] = bb_width
    # L2_17_018: BB width 18
    std = close.rolling(18).std()
    bb_width = std / close
    out["L2_17_018"] = bb_width
    # L2_17_019: BB width 19
    std = close.rolling(19).std()
    bb_width = std / close
    out["L2_17_019"] = bb_width
    # L2_17_020: BB width 20
    std = close.rolling(20).std()
    bb_width = std / close
    out["L2_17_020"] = bb_width
    # L2_17_021: BB width 21
    std = close.rolling(21).std()
    bb_width = std / close
    out["L2_17_021"] = bb_width
    # L2_17_022: BB width 22
    std = close.rolling(22).std()
    bb_width = std / close
    out["L2_17_022"] = bb_width
    # L2_17_023: BB width 23
    std = close.rolling(23).std()
    bb_width = std / close
    out["L2_17_023"] = bb_width
    # L2_17_024: BB width 24
    std = close.rolling(24).std()
    bb_width = std / close
    out["L2_17_024"] = bb_width
    # L2_17_025: BB width 25
    std = close.rolling(25).std()
    bb_width = std / close
    out["L2_17_025"] = bb_width
    # L2_17_026: BB width 26
    std = close.rolling(26).std()
    bb_width = std / close
    out["L2_17_026"] = bb_width
    # L2_17_027: BB width 27
    std = close.rolling(27).std()
    bb_width = std / close
    out["L2_17_027"] = bb_width
    # L2_17_028: BB width 28
    std = close.rolling(28).std()
    bb_width = std / close
    out["L2_17_028"] = bb_width
    # L2_17_029: BB width 29
    std = close.rolling(29).std()
    bb_width = std / close
    out["L2_17_029"] = bb_width
    # L2_17_030: BB width 30
    std = close.rolling(30).std()
    bb_width = std / close
    out["L2_17_030"] = bb_width
    # L2_17_031: BB width 31
    std = close.rolling(31).std()
    bb_width = std / close
    out["L2_17_031"] = bb_width
    # L2_17_032: BB width 32
    std = close.rolling(32).std()
    bb_width = std / close
    out["L2_17_032"] = bb_width
    # L2_17_033: BB width 33
    std = close.rolling(33).std()
    bb_width = std / close
    out["L2_17_033"] = bb_width
    # L2_17_034: BB width 34
    std = close.rolling(34).std()
    bb_width = std / close
    out["L2_17_034"] = bb_width
    # L2_17_035: BB width 35
    std = close.rolling(35).std()
    bb_width = std / close
    out["L2_17_035"] = bb_width
    # L2_17_036: BB width 36
    std = close.rolling(36).std()
    bb_width = std / close
    out["L2_17_036"] = bb_width
    # L2_17_037: BB width 37
    std = close.rolling(37).std()
    bb_width = std / close
    out["L2_17_037"] = bb_width
    # L2_17_038: BB width 38
    std = close.rolling(38).std()
    bb_width = std / close
    out["L2_17_038"] = bb_width
    # L2_17_039: BB width 39
    std = close.rolling(39).std()
    bb_width = std / close
    out["L2_17_039"] = bb_width
    # L2_17_040: BB width 40
    std = close.rolling(40).std()
    bb_width = std / close
    out["L2_17_040"] = bb_width
    # L2_17_041: BB width 41
    std = close.rolling(41).std()
    bb_width = std / close
    out["L2_17_041"] = bb_width
    # L2_17_042: BB width 42
    std = close.rolling(42).std()
    bb_width = std / close
    out["L2_17_042"] = bb_width
    # L2_17_043: BB width 43
    std = close.rolling(43).std()
    bb_width = std / close
    out["L2_17_043"] = bb_width
    # L2_17_044: BB width 44
    std = close.rolling(44).std()
    bb_width = std / close
    out["L2_17_044"] = bb_width
    # L2_17_045: BB width 45
    std = close.rolling(45).std()
    bb_width = std / close
    out["L2_17_045"] = bb_width
    # L2_17_046: BB width 46
    std = close.rolling(46).std()
    bb_width = std / close
    out["L2_17_046"] = bb_width
    # L2_17_047: BB width 47
    std = close.rolling(47).std()
    bb_width = std / close
    out["L2_17_047"] = bb_width
    # L2_17_048: BB width 48
    std = close.rolling(48).std()
    bb_width = std / close
    out["L2_17_048"] = bb_width
    # L2_17_049: BB width 49
    std = close.rolling(49).std()
    bb_width = std / close
    out["L2_17_049"] = bb_width
    # L2_17_050: BB width 50
    std = close.rolling(50).std()
    bb_width = std / close
    out["L2_17_050"] = bb_width
    # L2_17_051: BB width 51
    std = close.rolling(51).std()
    bb_width = std / close
    out["L2_17_051"] = bb_width
    # L2_17_052: BB width 52
    std = close.rolling(52).std()
    bb_width = std / close
    out["L2_17_052"] = bb_width
    # L2_17_053: BB width 53
    std = close.rolling(53).std()
    bb_width = std / close
    out["L2_17_053"] = bb_width
    # L2_17_054: BB width 54
    std = close.rolling(54).std()
    bb_width = std / close
    out["L2_17_054"] = bb_width
    # L2_17_055: BB width 55
    std = close.rolling(55).std()
    bb_width = std / close
    out["L2_17_055"] = bb_width
    # L2_17_056: BB width 56
    std = close.rolling(56).std()
    bb_width = std / close
    out["L2_17_056"] = bb_width
    # L2_17_057: BB width 57
    std = close.rolling(57).std()
    bb_width = std / close
    out["L2_17_057"] = bb_width
    # L2_17_058: BB width 58
    std = close.rolling(58).std()
    bb_width = std / close
    out["L2_17_058"] = bb_width
    # L2_17_059: BB width 59
    std = close.rolling(59).std()
    bb_width = std / close
    out["L2_17_059"] = bb_width
    # L2_17_060: BB width 60
    std = close.rolling(60).std()
    bb_width = std / close
    out["L2_17_060"] = bb_width
    # L2_17_061: BB width 61
    std = close.rolling(61).std()
    bb_width = std / close
    out["L2_17_061"] = bb_width
    # L2_17_062: BB width 62
    std = close.rolling(62).std()
    bb_width = std / close
    out["L2_17_062"] = bb_width
    # L2_17_063: BB width 63
    std = close.rolling(63).std()
    bb_width = std / close
    out["L2_17_063"] = bb_width
    # L2_17_064: BB width 64
    std = close.rolling(64).std()
    bb_width = std / close
    out["L2_17_064"] = bb_width
    # L2_17_065: BB width 65
    std = close.rolling(65).std()
    bb_width = std / close
    out["L2_17_065"] = bb_width
    # L2_17_066: BB width 66
    std = close.rolling(66).std()
    bb_width = std / close
    out["L2_17_066"] = bb_width
    # L2_17_067: BB width 67
    std = close.rolling(67).std()
    bb_width = std / close
    out["L2_17_067"] = bb_width
    # L2_17_068: BB width 68
    std = close.rolling(68).std()
    bb_width = std / close
    out["L2_17_068"] = bb_width
    # L2_17_069: BB width 69
    std = close.rolling(69).std()
    bb_width = std / close
    out["L2_17_069"] = bb_width
    # L2_17_070: BB width 70
    std = close.rolling(70).std()
    bb_width = std / close
    out["L2_17_070"] = bb_width
    # L2_17_071: BB width 71
    std = close.rolling(71).std()
    bb_width = std / close
    out["L2_17_071"] = bb_width
    # L2_17_072: BB width 72
    std = close.rolling(72).std()
    bb_width = std / close
    out["L2_17_072"] = bb_width
    # L2_17_073: BB width 73
    std = close.rolling(73).std()
    bb_width = std / close
    out["L2_17_073"] = bb_width
    # L2_17_074: BB width 74
    std = close.rolling(74).std()
    bb_width = std / close
    out["L2_17_074"] = bb_width
    # L2_17_075: BB width 75
    std = close.rolling(75).std()
    bb_width = std / close
    out["L2_17_075"] = bb_width
    # L2_17_076: BB width 76
    std = close.rolling(76).std()
    bb_width = std / close
    out["L2_17_076"] = bb_width
    # L2_17_077: BB width 77
    std = close.rolling(77).std()
    bb_width = std / close
    out["L2_17_077"] = bb_width
    # L2_17_078: BB width 78
    std = close.rolling(78).std()
    bb_width = std / close
    out["L2_17_078"] = bb_width
    # L2_17_079: BB width 79
    std = close.rolling(79).std()
    bb_width = std / close
    out["L2_17_079"] = bb_width
    # L2_17_080: BB width 80
    std = close.rolling(80).std()
    bb_width = std / close
    out["L2_17_080"] = bb_width
    # L2_17_081: BB width 81
    std = close.rolling(81).std()
    bb_width = std / close
    out["L2_17_081"] = bb_width
    # L2_17_082: BB width 82
    std = close.rolling(82).std()
    bb_width = std / close
    out["L2_17_082"] = bb_width
    # L2_17_083: BB width 83
    std = close.rolling(83).std()
    bb_width = std / close
    out["L2_17_083"] = bb_width
    # L2_17_084: BB width 84
    std = close.rolling(84).std()
    bb_width = std / close
    out["L2_17_084"] = bb_width
    # L2_17_085: BB width 85
    std = close.rolling(85).std()
    bb_width = std / close
    out["L2_17_085"] = bb_width
    # L2_17_086: BB width 86
    std = close.rolling(86).std()
    bb_width = std / close
    out["L2_17_086"] = bb_width
    # L2_17_087: BB width 87
    std = close.rolling(87).std()
    bb_width = std / close
    out["L2_17_087"] = bb_width
    # L2_17_088: BB width 88
    std = close.rolling(88).std()
    bb_width = std / close
    out["L2_17_088"] = bb_width
    # L2_17_089: BB width 89
    std = close.rolling(89).std()
    bb_width = std / close
    out["L2_17_089"] = bb_width
    # L2_17_090: BB width 90
    std = close.rolling(90).std()
    bb_width = std / close
    out["L2_17_090"] = bb_width
    # L2_17_091: BB width 91
    std = close.rolling(91).std()
    bb_width = std / close
    out["L2_17_091"] = bb_width
    # L2_17_092: BB width 92
    std = close.rolling(92).std()
    bb_width = std / close
    out["L2_17_092"] = bb_width
    # L2_17_093: BB width 93
    std = close.rolling(93).std()
    bb_width = std / close
    out["L2_17_093"] = bb_width
    # L2_17_094: BB width 94
    std = close.rolling(94).std()
    bb_width = std / close
    out["L2_17_094"] = bb_width
    # L2_17_095: BB width 95
    std = close.rolling(95).std()
    bb_width = std / close
    out["L2_17_095"] = bb_width
    # L2_17_096: BB width 96
    std = close.rolling(96).std()
    bb_width = std / close
    out["L2_17_096"] = bb_width
    # L2_17_097: BB width 97
    std = close.rolling(97).std()
    bb_width = std / close
    out["L2_17_097"] = bb_width
    # L2_17_098: BB width 98
    std = close.rolling(98).std()
    bb_width = std / close
    out["L2_17_098"] = bb_width
    # L2_17_099: BB width 99
    std = close.rolling(99).std()
    bb_width = std / close
    out["L2_17_099"] = bb_width
    # L2_17_100: BB width 100
    std = close.rolling(100).std()
    bb_width = std / close
    out["L2_17_100"] = bb_width

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
