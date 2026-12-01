"""
Percentile Rank
Category ID: L2_38
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_38(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Percentile Rank features"""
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
    
    # L2_38_001: Percentile rank 1
    rank = close.rolling(1).rank(pct=True)
    out["L2_38_001"] = rank
    # L2_38_002: Percentile rank 2
    rank = close.rolling(2).rank(pct=True)
    out["L2_38_002"] = rank
    # L2_38_003: Percentile rank 3
    rank = close.rolling(3).rank(pct=True)
    out["L2_38_003"] = rank
    # L2_38_004: Percentile rank 4
    rank = close.rolling(4).rank(pct=True)
    out["L2_38_004"] = rank
    # L2_38_005: Percentile rank 5
    rank = close.rolling(5).rank(pct=True)
    out["L2_38_005"] = rank
    # L2_38_006: Percentile rank 6
    rank = close.rolling(6).rank(pct=True)
    out["L2_38_006"] = rank
    # L2_38_007: Percentile rank 7
    rank = close.rolling(7).rank(pct=True)
    out["L2_38_007"] = rank
    # L2_38_008: Percentile rank 8
    rank = close.rolling(8).rank(pct=True)
    out["L2_38_008"] = rank
    # L2_38_009: Percentile rank 9
    rank = close.rolling(9).rank(pct=True)
    out["L2_38_009"] = rank
    # L2_38_010: Percentile rank 10
    rank = close.rolling(10).rank(pct=True)
    out["L2_38_010"] = rank
    # L2_38_011: Percentile rank 11
    rank = close.rolling(11).rank(pct=True)
    out["L2_38_011"] = rank
    # L2_38_012: Percentile rank 12
    rank = close.rolling(12).rank(pct=True)
    out["L2_38_012"] = rank
    # L2_38_013: Percentile rank 13
    rank = close.rolling(13).rank(pct=True)
    out["L2_38_013"] = rank
    # L2_38_014: Percentile rank 14
    rank = close.rolling(14).rank(pct=True)
    out["L2_38_014"] = rank
    # L2_38_015: Percentile rank 15
    rank = close.rolling(15).rank(pct=True)
    out["L2_38_015"] = rank
    # L2_38_016: Percentile rank 16
    rank = close.rolling(16).rank(pct=True)
    out["L2_38_016"] = rank
    # L2_38_017: Percentile rank 17
    rank = close.rolling(17).rank(pct=True)
    out["L2_38_017"] = rank
    # L2_38_018: Percentile rank 18
    rank = close.rolling(18).rank(pct=True)
    out["L2_38_018"] = rank
    # L2_38_019: Percentile rank 19
    rank = close.rolling(19).rank(pct=True)
    out["L2_38_019"] = rank
    # L2_38_020: Percentile rank 20
    rank = close.rolling(20).rank(pct=True)
    out["L2_38_020"] = rank
    # L2_38_021: Percentile rank 21
    rank = close.rolling(21).rank(pct=True)
    out["L2_38_021"] = rank
    # L2_38_022: Percentile rank 22
    rank = close.rolling(22).rank(pct=True)
    out["L2_38_022"] = rank
    # L2_38_023: Percentile rank 23
    rank = close.rolling(23).rank(pct=True)
    out["L2_38_023"] = rank
    # L2_38_024: Percentile rank 24
    rank = close.rolling(24).rank(pct=True)
    out["L2_38_024"] = rank
    # L2_38_025: Percentile rank 25
    rank = close.rolling(25).rank(pct=True)
    out["L2_38_025"] = rank
    # L2_38_026: Percentile rank 26
    rank = close.rolling(26).rank(pct=True)
    out["L2_38_026"] = rank
    # L2_38_027: Percentile rank 27
    rank = close.rolling(27).rank(pct=True)
    out["L2_38_027"] = rank
    # L2_38_028: Percentile rank 28
    rank = close.rolling(28).rank(pct=True)
    out["L2_38_028"] = rank
    # L2_38_029: Percentile rank 29
    rank = close.rolling(29).rank(pct=True)
    out["L2_38_029"] = rank
    # L2_38_030: Percentile rank 30
    rank = close.rolling(30).rank(pct=True)
    out["L2_38_030"] = rank
    # L2_38_031: Percentile rank 31
    rank = close.rolling(31).rank(pct=True)
    out["L2_38_031"] = rank
    # L2_38_032: Percentile rank 32
    rank = close.rolling(32).rank(pct=True)
    out["L2_38_032"] = rank
    # L2_38_033: Percentile rank 33
    rank = close.rolling(33).rank(pct=True)
    out["L2_38_033"] = rank
    # L2_38_034: Percentile rank 34
    rank = close.rolling(34).rank(pct=True)
    out["L2_38_034"] = rank
    # L2_38_035: Percentile rank 35
    rank = close.rolling(35).rank(pct=True)
    out["L2_38_035"] = rank
    # L2_38_036: Percentile rank 36
    rank = close.rolling(36).rank(pct=True)
    out["L2_38_036"] = rank
    # L2_38_037: Percentile rank 37
    rank = close.rolling(37).rank(pct=True)
    out["L2_38_037"] = rank
    # L2_38_038: Percentile rank 38
    rank = close.rolling(38).rank(pct=True)
    out["L2_38_038"] = rank
    # L2_38_039: Percentile rank 39
    rank = close.rolling(39).rank(pct=True)
    out["L2_38_039"] = rank
    # L2_38_040: Percentile rank 40
    rank = close.rolling(40).rank(pct=True)
    out["L2_38_040"] = rank
    # L2_38_041: Percentile rank 41
    rank = close.rolling(41).rank(pct=True)
    out["L2_38_041"] = rank
    # L2_38_042: Percentile rank 42
    rank = close.rolling(42).rank(pct=True)
    out["L2_38_042"] = rank
    # L2_38_043: Percentile rank 43
    rank = close.rolling(43).rank(pct=True)
    out["L2_38_043"] = rank
    # L2_38_044: Percentile rank 44
    rank = close.rolling(44).rank(pct=True)
    out["L2_38_044"] = rank
    # L2_38_045: Percentile rank 45
    rank = close.rolling(45).rank(pct=True)
    out["L2_38_045"] = rank
    # L2_38_046: Percentile rank 46
    rank = close.rolling(46).rank(pct=True)
    out["L2_38_046"] = rank
    # L2_38_047: Percentile rank 47
    rank = close.rolling(47).rank(pct=True)
    out["L2_38_047"] = rank
    # L2_38_048: Percentile rank 48
    rank = close.rolling(48).rank(pct=True)
    out["L2_38_048"] = rank
    # L2_38_049: Percentile rank 49
    rank = close.rolling(49).rank(pct=True)
    out["L2_38_049"] = rank
    # L2_38_050: Percentile rank 50
    rank = close.rolling(50).rank(pct=True)
    out["L2_38_050"] = rank
    # L2_38_051: Percentile rank 51
    rank = close.rolling(51).rank(pct=True)
    out["L2_38_051"] = rank
    # L2_38_052: Percentile rank 52
    rank = close.rolling(52).rank(pct=True)
    out["L2_38_052"] = rank
    # L2_38_053: Percentile rank 53
    rank = close.rolling(53).rank(pct=True)
    out["L2_38_053"] = rank
    # L2_38_054: Percentile rank 54
    rank = close.rolling(54).rank(pct=True)
    out["L2_38_054"] = rank
    # L2_38_055: Percentile rank 55
    rank = close.rolling(55).rank(pct=True)
    out["L2_38_055"] = rank
    # L2_38_056: Percentile rank 56
    rank = close.rolling(56).rank(pct=True)
    out["L2_38_056"] = rank
    # L2_38_057: Percentile rank 57
    rank = close.rolling(57).rank(pct=True)
    out["L2_38_057"] = rank
    # L2_38_058: Percentile rank 58
    rank = close.rolling(58).rank(pct=True)
    out["L2_38_058"] = rank
    # L2_38_059: Percentile rank 59
    rank = close.rolling(59).rank(pct=True)
    out["L2_38_059"] = rank
    # L2_38_060: Percentile rank 60
    rank = close.rolling(60).rank(pct=True)
    out["L2_38_060"] = rank
    # L2_38_061: Percentile rank 61
    rank = close.rolling(61).rank(pct=True)
    out["L2_38_061"] = rank
    # L2_38_062: Percentile rank 62
    rank = close.rolling(62).rank(pct=True)
    out["L2_38_062"] = rank
    # L2_38_063: Percentile rank 63
    rank = close.rolling(63).rank(pct=True)
    out["L2_38_063"] = rank
    # L2_38_064: Percentile rank 64
    rank = close.rolling(64).rank(pct=True)
    out["L2_38_064"] = rank
    # L2_38_065: Percentile rank 65
    rank = close.rolling(65).rank(pct=True)
    out["L2_38_065"] = rank
    # L2_38_066: Percentile rank 66
    rank = close.rolling(66).rank(pct=True)
    out["L2_38_066"] = rank
    # L2_38_067: Percentile rank 67
    rank = close.rolling(67).rank(pct=True)
    out["L2_38_067"] = rank
    # L2_38_068: Percentile rank 68
    rank = close.rolling(68).rank(pct=True)
    out["L2_38_068"] = rank
    # L2_38_069: Percentile rank 69
    rank = close.rolling(69).rank(pct=True)
    out["L2_38_069"] = rank
    # L2_38_070: Percentile rank 70
    rank = close.rolling(70).rank(pct=True)
    out["L2_38_070"] = rank
    # L2_38_071: Percentile rank 71
    rank = close.rolling(71).rank(pct=True)
    out["L2_38_071"] = rank
    # L2_38_072: Percentile rank 72
    rank = close.rolling(72).rank(pct=True)
    out["L2_38_072"] = rank
    # L2_38_073: Percentile rank 73
    rank = close.rolling(73).rank(pct=True)
    out["L2_38_073"] = rank
    # L2_38_074: Percentile rank 74
    rank = close.rolling(74).rank(pct=True)
    out["L2_38_074"] = rank
    # L2_38_075: Percentile rank 75
    rank = close.rolling(75).rank(pct=True)
    out["L2_38_075"] = rank
    # L2_38_076: Percentile rank 76
    rank = close.rolling(76).rank(pct=True)
    out["L2_38_076"] = rank
    # L2_38_077: Percentile rank 77
    rank = close.rolling(77).rank(pct=True)
    out["L2_38_077"] = rank
    # L2_38_078: Percentile rank 78
    rank = close.rolling(78).rank(pct=True)
    out["L2_38_078"] = rank
    # L2_38_079: Percentile rank 79
    rank = close.rolling(79).rank(pct=True)
    out["L2_38_079"] = rank
    # L2_38_080: Percentile rank 80
    rank = close.rolling(80).rank(pct=True)
    out["L2_38_080"] = rank
    # L2_38_081: Percentile rank 81
    rank = close.rolling(81).rank(pct=True)
    out["L2_38_081"] = rank
    # L2_38_082: Percentile rank 82
    rank = close.rolling(82).rank(pct=True)
    out["L2_38_082"] = rank
    # L2_38_083: Percentile rank 83
    rank = close.rolling(83).rank(pct=True)
    out["L2_38_083"] = rank
    # L2_38_084: Percentile rank 84
    rank = close.rolling(84).rank(pct=True)
    out["L2_38_084"] = rank
    # L2_38_085: Percentile rank 85
    rank = close.rolling(85).rank(pct=True)
    out["L2_38_085"] = rank
    # L2_38_086: Percentile rank 86
    rank = close.rolling(86).rank(pct=True)
    out["L2_38_086"] = rank
    # L2_38_087: Percentile rank 87
    rank = close.rolling(87).rank(pct=True)
    out["L2_38_087"] = rank
    # L2_38_088: Percentile rank 88
    rank = close.rolling(88).rank(pct=True)
    out["L2_38_088"] = rank
    # L2_38_089: Percentile rank 89
    rank = close.rolling(89).rank(pct=True)
    out["L2_38_089"] = rank
    # L2_38_090: Percentile rank 90
    rank = close.rolling(90).rank(pct=True)
    out["L2_38_090"] = rank
    # L2_38_091: Percentile rank 91
    rank = close.rolling(91).rank(pct=True)
    out["L2_38_091"] = rank
    # L2_38_092: Percentile rank 92
    rank = close.rolling(92).rank(pct=True)
    out["L2_38_092"] = rank
    # L2_38_093: Percentile rank 93
    rank = close.rolling(93).rank(pct=True)
    out["L2_38_093"] = rank
    # L2_38_094: Percentile rank 94
    rank = close.rolling(94).rank(pct=True)
    out["L2_38_094"] = rank
    # L2_38_095: Percentile rank 95
    rank = close.rolling(95).rank(pct=True)
    out["L2_38_095"] = rank
    # L2_38_096: Percentile rank 96
    rank = close.rolling(96).rank(pct=True)
    out["L2_38_096"] = rank
    # L2_38_097: Percentile rank 97
    rank = close.rolling(97).rank(pct=True)
    out["L2_38_097"] = rank
    # L2_38_098: Percentile rank 98
    rank = close.rolling(98).rank(pct=True)
    out["L2_38_098"] = rank
    # L2_38_099: Percentile rank 99
    rank = close.rolling(99).rank(pct=True)
    out["L2_38_099"] = rank
    # L2_38_100: Percentile rank 100
    rank = close.rolling(100).rank(pct=True)
    out["L2_38_100"] = rank

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
