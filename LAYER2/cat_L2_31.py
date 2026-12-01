"""
Z-Score Normalization
Category ID: L2_31
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_31(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Z-Score Normalization features"""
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
    
    # L2_31_001: Z-score 1
    z = (close - close.rolling(1).mean()) / (close.rolling(1).std() + EPS)
    out["L2_31_001"] = z
    # L2_31_002: Z-score 2
    z = (close - close.rolling(2).mean()) / (close.rolling(2).std() + EPS)
    out["L2_31_002"] = z
    # L2_31_003: Z-score 3
    z = (close - close.rolling(3).mean()) / (close.rolling(3).std() + EPS)
    out["L2_31_003"] = z
    # L2_31_004: Z-score 4
    z = (close - close.rolling(4).mean()) / (close.rolling(4).std() + EPS)
    out["L2_31_004"] = z
    # L2_31_005: Z-score 5
    z = (close - close.rolling(5).mean()) / (close.rolling(5).std() + EPS)
    out["L2_31_005"] = z
    # L2_31_006: Z-score 6
    z = (close - close.rolling(6).mean()) / (close.rolling(6).std() + EPS)
    out["L2_31_006"] = z
    # L2_31_007: Z-score 7
    z = (close - close.rolling(7).mean()) / (close.rolling(7).std() + EPS)
    out["L2_31_007"] = z
    # L2_31_008: Z-score 8
    z = (close - close.rolling(8).mean()) / (close.rolling(8).std() + EPS)
    out["L2_31_008"] = z
    # L2_31_009: Z-score 9
    z = (close - close.rolling(9).mean()) / (close.rolling(9).std() + EPS)
    out["L2_31_009"] = z
    # L2_31_010: Z-score 10
    z = (close - close.rolling(10).mean()) / (close.rolling(10).std() + EPS)
    out["L2_31_010"] = z
    # L2_31_011: Z-score 11
    z = (close - close.rolling(11).mean()) / (close.rolling(11).std() + EPS)
    out["L2_31_011"] = z
    # L2_31_012: Z-score 12
    z = (close - close.rolling(12).mean()) / (close.rolling(12).std() + EPS)
    out["L2_31_012"] = z
    # L2_31_013: Z-score 13
    z = (close - close.rolling(13).mean()) / (close.rolling(13).std() + EPS)
    out["L2_31_013"] = z
    # L2_31_014: Z-score 14
    z = (close - close.rolling(14).mean()) / (close.rolling(14).std() + EPS)
    out["L2_31_014"] = z
    # L2_31_015: Z-score 15
    z = (close - close.rolling(15).mean()) / (close.rolling(15).std() + EPS)
    out["L2_31_015"] = z
    # L2_31_016: Z-score 16
    z = (close - close.rolling(16).mean()) / (close.rolling(16).std() + EPS)
    out["L2_31_016"] = z
    # L2_31_017: Z-score 17
    z = (close - close.rolling(17).mean()) / (close.rolling(17).std() + EPS)
    out["L2_31_017"] = z
    # L2_31_018: Z-score 18
    z = (close - close.rolling(18).mean()) / (close.rolling(18).std() + EPS)
    out["L2_31_018"] = z
    # L2_31_019: Z-score 19
    z = (close - close.rolling(19).mean()) / (close.rolling(19).std() + EPS)
    out["L2_31_019"] = z
    # L2_31_020: Z-score 20
    z = (close - close.rolling(20).mean()) / (close.rolling(20).std() + EPS)
    out["L2_31_020"] = z
    # L2_31_021: Z-score 21
    z = (close - close.rolling(21).mean()) / (close.rolling(21).std() + EPS)
    out["L2_31_021"] = z
    # L2_31_022: Z-score 22
    z = (close - close.rolling(22).mean()) / (close.rolling(22).std() + EPS)
    out["L2_31_022"] = z
    # L2_31_023: Z-score 23
    z = (close - close.rolling(23).mean()) / (close.rolling(23).std() + EPS)
    out["L2_31_023"] = z
    # L2_31_024: Z-score 24
    z = (close - close.rolling(24).mean()) / (close.rolling(24).std() + EPS)
    out["L2_31_024"] = z
    # L2_31_025: Z-score 25
    z = (close - close.rolling(25).mean()) / (close.rolling(25).std() + EPS)
    out["L2_31_025"] = z
    # L2_31_026: Z-score 26
    z = (close - close.rolling(26).mean()) / (close.rolling(26).std() + EPS)
    out["L2_31_026"] = z
    # L2_31_027: Z-score 27
    z = (close - close.rolling(27).mean()) / (close.rolling(27).std() + EPS)
    out["L2_31_027"] = z
    # L2_31_028: Z-score 28
    z = (close - close.rolling(28).mean()) / (close.rolling(28).std() + EPS)
    out["L2_31_028"] = z
    # L2_31_029: Z-score 29
    z = (close - close.rolling(29).mean()) / (close.rolling(29).std() + EPS)
    out["L2_31_029"] = z
    # L2_31_030: Z-score 30
    z = (close - close.rolling(30).mean()) / (close.rolling(30).std() + EPS)
    out["L2_31_030"] = z
    # L2_31_031: Z-score 31
    z = (close - close.rolling(31).mean()) / (close.rolling(31).std() + EPS)
    out["L2_31_031"] = z
    # L2_31_032: Z-score 32
    z = (close - close.rolling(32).mean()) / (close.rolling(32).std() + EPS)
    out["L2_31_032"] = z
    # L2_31_033: Z-score 33
    z = (close - close.rolling(33).mean()) / (close.rolling(33).std() + EPS)
    out["L2_31_033"] = z
    # L2_31_034: Z-score 34
    z = (close - close.rolling(34).mean()) / (close.rolling(34).std() + EPS)
    out["L2_31_034"] = z
    # L2_31_035: Z-score 35
    z = (close - close.rolling(35).mean()) / (close.rolling(35).std() + EPS)
    out["L2_31_035"] = z
    # L2_31_036: Z-score 36
    z = (close - close.rolling(36).mean()) / (close.rolling(36).std() + EPS)
    out["L2_31_036"] = z
    # L2_31_037: Z-score 37
    z = (close - close.rolling(37).mean()) / (close.rolling(37).std() + EPS)
    out["L2_31_037"] = z
    # L2_31_038: Z-score 38
    z = (close - close.rolling(38).mean()) / (close.rolling(38).std() + EPS)
    out["L2_31_038"] = z
    # L2_31_039: Z-score 39
    z = (close - close.rolling(39).mean()) / (close.rolling(39).std() + EPS)
    out["L2_31_039"] = z
    # L2_31_040: Z-score 40
    z = (close - close.rolling(40).mean()) / (close.rolling(40).std() + EPS)
    out["L2_31_040"] = z
    # L2_31_041: Z-score 41
    z = (close - close.rolling(41).mean()) / (close.rolling(41).std() + EPS)
    out["L2_31_041"] = z
    # L2_31_042: Z-score 42
    z = (close - close.rolling(42).mean()) / (close.rolling(42).std() + EPS)
    out["L2_31_042"] = z
    # L2_31_043: Z-score 43
    z = (close - close.rolling(43).mean()) / (close.rolling(43).std() + EPS)
    out["L2_31_043"] = z
    # L2_31_044: Z-score 44
    z = (close - close.rolling(44).mean()) / (close.rolling(44).std() + EPS)
    out["L2_31_044"] = z
    # L2_31_045: Z-score 45
    z = (close - close.rolling(45).mean()) / (close.rolling(45).std() + EPS)
    out["L2_31_045"] = z
    # L2_31_046: Z-score 46
    z = (close - close.rolling(46).mean()) / (close.rolling(46).std() + EPS)
    out["L2_31_046"] = z
    # L2_31_047: Z-score 47
    z = (close - close.rolling(47).mean()) / (close.rolling(47).std() + EPS)
    out["L2_31_047"] = z
    # L2_31_048: Z-score 48
    z = (close - close.rolling(48).mean()) / (close.rolling(48).std() + EPS)
    out["L2_31_048"] = z
    # L2_31_049: Z-score 49
    z = (close - close.rolling(49).mean()) / (close.rolling(49).std() + EPS)
    out["L2_31_049"] = z
    # L2_31_050: Z-score 50
    z = (close - close.rolling(50).mean()) / (close.rolling(50).std() + EPS)
    out["L2_31_050"] = z
    # L2_31_051: Z-score 51
    z = (close - close.rolling(51).mean()) / (close.rolling(51).std() + EPS)
    out["L2_31_051"] = z
    # L2_31_052: Z-score 52
    z = (close - close.rolling(52).mean()) / (close.rolling(52).std() + EPS)
    out["L2_31_052"] = z
    # L2_31_053: Z-score 53
    z = (close - close.rolling(53).mean()) / (close.rolling(53).std() + EPS)
    out["L2_31_053"] = z
    # L2_31_054: Z-score 54
    z = (close - close.rolling(54).mean()) / (close.rolling(54).std() + EPS)
    out["L2_31_054"] = z
    # L2_31_055: Z-score 55
    z = (close - close.rolling(55).mean()) / (close.rolling(55).std() + EPS)
    out["L2_31_055"] = z
    # L2_31_056: Z-score 56
    z = (close - close.rolling(56).mean()) / (close.rolling(56).std() + EPS)
    out["L2_31_056"] = z
    # L2_31_057: Z-score 57
    z = (close - close.rolling(57).mean()) / (close.rolling(57).std() + EPS)
    out["L2_31_057"] = z
    # L2_31_058: Z-score 58
    z = (close - close.rolling(58).mean()) / (close.rolling(58).std() + EPS)
    out["L2_31_058"] = z
    # L2_31_059: Z-score 59
    z = (close - close.rolling(59).mean()) / (close.rolling(59).std() + EPS)
    out["L2_31_059"] = z
    # L2_31_060: Z-score 60
    z = (close - close.rolling(60).mean()) / (close.rolling(60).std() + EPS)
    out["L2_31_060"] = z
    # L2_31_061: Z-score 61
    z = (close - close.rolling(61).mean()) / (close.rolling(61).std() + EPS)
    out["L2_31_061"] = z
    # L2_31_062: Z-score 62
    z = (close - close.rolling(62).mean()) / (close.rolling(62).std() + EPS)
    out["L2_31_062"] = z
    # L2_31_063: Z-score 63
    z = (close - close.rolling(63).mean()) / (close.rolling(63).std() + EPS)
    out["L2_31_063"] = z
    # L2_31_064: Z-score 64
    z = (close - close.rolling(64).mean()) / (close.rolling(64).std() + EPS)
    out["L2_31_064"] = z
    # L2_31_065: Z-score 65
    z = (close - close.rolling(65).mean()) / (close.rolling(65).std() + EPS)
    out["L2_31_065"] = z
    # L2_31_066: Z-score 66
    z = (close - close.rolling(66).mean()) / (close.rolling(66).std() + EPS)
    out["L2_31_066"] = z
    # L2_31_067: Z-score 67
    z = (close - close.rolling(67).mean()) / (close.rolling(67).std() + EPS)
    out["L2_31_067"] = z
    # L2_31_068: Z-score 68
    z = (close - close.rolling(68).mean()) / (close.rolling(68).std() + EPS)
    out["L2_31_068"] = z
    # L2_31_069: Z-score 69
    z = (close - close.rolling(69).mean()) / (close.rolling(69).std() + EPS)
    out["L2_31_069"] = z
    # L2_31_070: Z-score 70
    z = (close - close.rolling(70).mean()) / (close.rolling(70).std() + EPS)
    out["L2_31_070"] = z
    # L2_31_071: Z-score 71
    z = (close - close.rolling(71).mean()) / (close.rolling(71).std() + EPS)
    out["L2_31_071"] = z
    # L2_31_072: Z-score 72
    z = (close - close.rolling(72).mean()) / (close.rolling(72).std() + EPS)
    out["L2_31_072"] = z
    # L2_31_073: Z-score 73
    z = (close - close.rolling(73).mean()) / (close.rolling(73).std() + EPS)
    out["L2_31_073"] = z
    # L2_31_074: Z-score 74
    z = (close - close.rolling(74).mean()) / (close.rolling(74).std() + EPS)
    out["L2_31_074"] = z
    # L2_31_075: Z-score 75
    z = (close - close.rolling(75).mean()) / (close.rolling(75).std() + EPS)
    out["L2_31_075"] = z
    # L2_31_076: Z-score 76
    z = (close - close.rolling(76).mean()) / (close.rolling(76).std() + EPS)
    out["L2_31_076"] = z
    # L2_31_077: Z-score 77
    z = (close - close.rolling(77).mean()) / (close.rolling(77).std() + EPS)
    out["L2_31_077"] = z
    # L2_31_078: Z-score 78
    z = (close - close.rolling(78).mean()) / (close.rolling(78).std() + EPS)
    out["L2_31_078"] = z
    # L2_31_079: Z-score 79
    z = (close - close.rolling(79).mean()) / (close.rolling(79).std() + EPS)
    out["L2_31_079"] = z
    # L2_31_080: Z-score 80
    z = (close - close.rolling(80).mean()) / (close.rolling(80).std() + EPS)
    out["L2_31_080"] = z
    # L2_31_081: Z-score 81
    z = (close - close.rolling(81).mean()) / (close.rolling(81).std() + EPS)
    out["L2_31_081"] = z
    # L2_31_082: Z-score 82
    z = (close - close.rolling(82).mean()) / (close.rolling(82).std() + EPS)
    out["L2_31_082"] = z
    # L2_31_083: Z-score 83
    z = (close - close.rolling(83).mean()) / (close.rolling(83).std() + EPS)
    out["L2_31_083"] = z
    # L2_31_084: Z-score 84
    z = (close - close.rolling(84).mean()) / (close.rolling(84).std() + EPS)
    out["L2_31_084"] = z
    # L2_31_085: Z-score 85
    z = (close - close.rolling(85).mean()) / (close.rolling(85).std() + EPS)
    out["L2_31_085"] = z
    # L2_31_086: Z-score 86
    z = (close - close.rolling(86).mean()) / (close.rolling(86).std() + EPS)
    out["L2_31_086"] = z
    # L2_31_087: Z-score 87
    z = (close - close.rolling(87).mean()) / (close.rolling(87).std() + EPS)
    out["L2_31_087"] = z
    # L2_31_088: Z-score 88
    z = (close - close.rolling(88).mean()) / (close.rolling(88).std() + EPS)
    out["L2_31_088"] = z
    # L2_31_089: Z-score 89
    z = (close - close.rolling(89).mean()) / (close.rolling(89).std() + EPS)
    out["L2_31_089"] = z
    # L2_31_090: Z-score 90
    z = (close - close.rolling(90).mean()) / (close.rolling(90).std() + EPS)
    out["L2_31_090"] = z
    # L2_31_091: Z-score 91
    z = (close - close.rolling(91).mean()) / (close.rolling(91).std() + EPS)
    out["L2_31_091"] = z
    # L2_31_092: Z-score 92
    z = (close - close.rolling(92).mean()) / (close.rolling(92).std() + EPS)
    out["L2_31_092"] = z
    # L2_31_093: Z-score 93
    z = (close - close.rolling(93).mean()) / (close.rolling(93).std() + EPS)
    out["L2_31_093"] = z
    # L2_31_094: Z-score 94
    z = (close - close.rolling(94).mean()) / (close.rolling(94).std() + EPS)
    out["L2_31_094"] = z
    # L2_31_095: Z-score 95
    z = (close - close.rolling(95).mean()) / (close.rolling(95).std() + EPS)
    out["L2_31_095"] = z
    # L2_31_096: Z-score 96
    z = (close - close.rolling(96).mean()) / (close.rolling(96).std() + EPS)
    out["L2_31_096"] = z
    # L2_31_097: Z-score 97
    z = (close - close.rolling(97).mean()) / (close.rolling(97).std() + EPS)
    out["L2_31_097"] = z
    # L2_31_098: Z-score 98
    z = (close - close.rolling(98).mean()) / (close.rolling(98).std() + EPS)
    out["L2_31_098"] = z
    # L2_31_099: Z-score 99
    z = (close - close.rolling(99).mean()) / (close.rolling(99).std() + EPS)
    out["L2_31_099"] = z
    # L2_31_100: Z-score 100
    z = (close - close.rolling(100).mean()) / (close.rolling(100).std() + EPS)
    out["L2_31_100"] = z

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
