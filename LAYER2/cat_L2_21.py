"""
Williams %R
Category ID: L2_21
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_21(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Williams %R features"""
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
    
    # L2_21_001: Williams %R 1
    high_max = high.rolling(1).max()
    low_min = low.rolling(1).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_001"] = williams
    # L2_21_002: Williams %R 2
    high_max = high.rolling(2).max()
    low_min = low.rolling(2).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_002"] = williams
    # L2_21_003: Williams %R 3
    high_max = high.rolling(3).max()
    low_min = low.rolling(3).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_003"] = williams
    # L2_21_004: Williams %R 4
    high_max = high.rolling(4).max()
    low_min = low.rolling(4).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_004"] = williams
    # L2_21_005: Williams %R 5
    high_max = high.rolling(5).max()
    low_min = low.rolling(5).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_005"] = williams
    # L2_21_006: Williams %R 6
    high_max = high.rolling(6).max()
    low_min = low.rolling(6).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_006"] = williams
    # L2_21_007: Williams %R 7
    high_max = high.rolling(7).max()
    low_min = low.rolling(7).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_007"] = williams
    # L2_21_008: Williams %R 8
    high_max = high.rolling(8).max()
    low_min = low.rolling(8).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_008"] = williams
    # L2_21_009: Williams %R 9
    high_max = high.rolling(9).max()
    low_min = low.rolling(9).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_009"] = williams
    # L2_21_010: Williams %R 10
    high_max = high.rolling(10).max()
    low_min = low.rolling(10).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_010"] = williams
    # L2_21_011: Williams %R 11
    high_max = high.rolling(11).max()
    low_min = low.rolling(11).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_011"] = williams
    # L2_21_012: Williams %R 12
    high_max = high.rolling(12).max()
    low_min = low.rolling(12).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_012"] = williams
    # L2_21_013: Williams %R 13
    high_max = high.rolling(13).max()
    low_min = low.rolling(13).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_013"] = williams
    # L2_21_014: Williams %R 14
    high_max = high.rolling(14).max()
    low_min = low.rolling(14).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_014"] = williams
    # L2_21_015: Williams %R 15
    high_max = high.rolling(15).max()
    low_min = low.rolling(15).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_015"] = williams
    # L2_21_016: Williams %R 16
    high_max = high.rolling(16).max()
    low_min = low.rolling(16).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_016"] = williams
    # L2_21_017: Williams %R 17
    high_max = high.rolling(17).max()
    low_min = low.rolling(17).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_017"] = williams
    # L2_21_018: Williams %R 18
    high_max = high.rolling(18).max()
    low_min = low.rolling(18).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_018"] = williams
    # L2_21_019: Williams %R 19
    high_max = high.rolling(19).max()
    low_min = low.rolling(19).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_019"] = williams
    # L2_21_020: Williams %R 20
    high_max = high.rolling(20).max()
    low_min = low.rolling(20).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_020"] = williams
    # L2_21_021: Williams %R 21
    high_max = high.rolling(21).max()
    low_min = low.rolling(21).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_021"] = williams
    # L2_21_022: Williams %R 22
    high_max = high.rolling(22).max()
    low_min = low.rolling(22).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_022"] = williams
    # L2_21_023: Williams %R 23
    high_max = high.rolling(23).max()
    low_min = low.rolling(23).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_023"] = williams
    # L2_21_024: Williams %R 24
    high_max = high.rolling(24).max()
    low_min = low.rolling(24).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_024"] = williams
    # L2_21_025: Williams %R 25
    high_max = high.rolling(25).max()
    low_min = low.rolling(25).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_025"] = williams
    # L2_21_026: Williams %R 26
    high_max = high.rolling(26).max()
    low_min = low.rolling(26).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_026"] = williams
    # L2_21_027: Williams %R 27
    high_max = high.rolling(27).max()
    low_min = low.rolling(27).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_027"] = williams
    # L2_21_028: Williams %R 28
    high_max = high.rolling(28).max()
    low_min = low.rolling(28).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_028"] = williams
    # L2_21_029: Williams %R 29
    high_max = high.rolling(29).max()
    low_min = low.rolling(29).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_029"] = williams
    # L2_21_030: Williams %R 30
    high_max = high.rolling(30).max()
    low_min = low.rolling(30).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_030"] = williams
    # L2_21_031: Williams %R 31
    high_max = high.rolling(31).max()
    low_min = low.rolling(31).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_031"] = williams
    # L2_21_032: Williams %R 32
    high_max = high.rolling(32).max()
    low_min = low.rolling(32).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_032"] = williams
    # L2_21_033: Williams %R 33
    high_max = high.rolling(33).max()
    low_min = low.rolling(33).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_033"] = williams
    # L2_21_034: Williams %R 34
    high_max = high.rolling(34).max()
    low_min = low.rolling(34).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_034"] = williams
    # L2_21_035: Williams %R 35
    high_max = high.rolling(35).max()
    low_min = low.rolling(35).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_035"] = williams
    # L2_21_036: Williams %R 36
    high_max = high.rolling(36).max()
    low_min = low.rolling(36).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_036"] = williams
    # L2_21_037: Williams %R 37
    high_max = high.rolling(37).max()
    low_min = low.rolling(37).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_037"] = williams
    # L2_21_038: Williams %R 38
    high_max = high.rolling(38).max()
    low_min = low.rolling(38).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_038"] = williams
    # L2_21_039: Williams %R 39
    high_max = high.rolling(39).max()
    low_min = low.rolling(39).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_039"] = williams
    # L2_21_040: Williams %R 40
    high_max = high.rolling(40).max()
    low_min = low.rolling(40).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_040"] = williams
    # L2_21_041: Williams %R 41
    high_max = high.rolling(41).max()
    low_min = low.rolling(41).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_041"] = williams
    # L2_21_042: Williams %R 42
    high_max = high.rolling(42).max()
    low_min = low.rolling(42).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_042"] = williams
    # L2_21_043: Williams %R 43
    high_max = high.rolling(43).max()
    low_min = low.rolling(43).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_043"] = williams
    # L2_21_044: Williams %R 44
    high_max = high.rolling(44).max()
    low_min = low.rolling(44).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_044"] = williams
    # L2_21_045: Williams %R 45
    high_max = high.rolling(45).max()
    low_min = low.rolling(45).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_045"] = williams
    # L2_21_046: Williams %R 46
    high_max = high.rolling(46).max()
    low_min = low.rolling(46).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_046"] = williams
    # L2_21_047: Williams %R 47
    high_max = high.rolling(47).max()
    low_min = low.rolling(47).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_047"] = williams
    # L2_21_048: Williams %R 48
    high_max = high.rolling(48).max()
    low_min = low.rolling(48).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_048"] = williams
    # L2_21_049: Williams %R 49
    high_max = high.rolling(49).max()
    low_min = low.rolling(49).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_049"] = williams
    # L2_21_050: Williams %R 50
    high_max = high.rolling(50).max()
    low_min = low.rolling(50).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_050"] = williams
    # L2_21_051: Williams %R 51
    high_max = high.rolling(51).max()
    low_min = low.rolling(51).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_051"] = williams
    # L2_21_052: Williams %R 52
    high_max = high.rolling(52).max()
    low_min = low.rolling(52).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_052"] = williams
    # L2_21_053: Williams %R 53
    high_max = high.rolling(53).max()
    low_min = low.rolling(53).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_053"] = williams
    # L2_21_054: Williams %R 54
    high_max = high.rolling(54).max()
    low_min = low.rolling(54).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_054"] = williams
    # L2_21_055: Williams %R 55
    high_max = high.rolling(55).max()
    low_min = low.rolling(55).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_055"] = williams
    # L2_21_056: Williams %R 56
    high_max = high.rolling(56).max()
    low_min = low.rolling(56).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_056"] = williams
    # L2_21_057: Williams %R 57
    high_max = high.rolling(57).max()
    low_min = low.rolling(57).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_057"] = williams
    # L2_21_058: Williams %R 58
    high_max = high.rolling(58).max()
    low_min = low.rolling(58).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_058"] = williams
    # L2_21_059: Williams %R 59
    high_max = high.rolling(59).max()
    low_min = low.rolling(59).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_059"] = williams
    # L2_21_060: Williams %R 60
    high_max = high.rolling(60).max()
    low_min = low.rolling(60).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_060"] = williams
    # L2_21_061: Williams %R 61
    high_max = high.rolling(61).max()
    low_min = low.rolling(61).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_061"] = williams
    # L2_21_062: Williams %R 62
    high_max = high.rolling(62).max()
    low_min = low.rolling(62).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_062"] = williams
    # L2_21_063: Williams %R 63
    high_max = high.rolling(63).max()
    low_min = low.rolling(63).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_063"] = williams
    # L2_21_064: Williams %R 64
    high_max = high.rolling(64).max()
    low_min = low.rolling(64).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_064"] = williams
    # L2_21_065: Williams %R 65
    high_max = high.rolling(65).max()
    low_min = low.rolling(65).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_065"] = williams
    # L2_21_066: Williams %R 66
    high_max = high.rolling(66).max()
    low_min = low.rolling(66).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_066"] = williams
    # L2_21_067: Williams %R 67
    high_max = high.rolling(67).max()
    low_min = low.rolling(67).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_067"] = williams
    # L2_21_068: Williams %R 68
    high_max = high.rolling(68).max()
    low_min = low.rolling(68).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_068"] = williams
    # L2_21_069: Williams %R 69
    high_max = high.rolling(69).max()
    low_min = low.rolling(69).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_069"] = williams
    # L2_21_070: Williams %R 70
    high_max = high.rolling(70).max()
    low_min = low.rolling(70).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_070"] = williams
    # L2_21_071: Williams %R 71
    high_max = high.rolling(71).max()
    low_min = low.rolling(71).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_071"] = williams
    # L2_21_072: Williams %R 72
    high_max = high.rolling(72).max()
    low_min = low.rolling(72).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_072"] = williams
    # L2_21_073: Williams %R 73
    high_max = high.rolling(73).max()
    low_min = low.rolling(73).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_073"] = williams
    # L2_21_074: Williams %R 74
    high_max = high.rolling(74).max()
    low_min = low.rolling(74).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_074"] = williams
    # L2_21_075: Williams %R 75
    high_max = high.rolling(75).max()
    low_min = low.rolling(75).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_075"] = williams
    # L2_21_076: Williams %R 76
    high_max = high.rolling(76).max()
    low_min = low.rolling(76).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_076"] = williams
    # L2_21_077: Williams %R 77
    high_max = high.rolling(77).max()
    low_min = low.rolling(77).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_077"] = williams
    # L2_21_078: Williams %R 78
    high_max = high.rolling(78).max()
    low_min = low.rolling(78).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_078"] = williams
    # L2_21_079: Williams %R 79
    high_max = high.rolling(79).max()
    low_min = low.rolling(79).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_079"] = williams
    # L2_21_080: Williams %R 80
    high_max = high.rolling(80).max()
    low_min = low.rolling(80).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_080"] = williams
    # L2_21_081: Williams %R 81
    high_max = high.rolling(81).max()
    low_min = low.rolling(81).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_081"] = williams
    # L2_21_082: Williams %R 82
    high_max = high.rolling(82).max()
    low_min = low.rolling(82).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_082"] = williams
    # L2_21_083: Williams %R 83
    high_max = high.rolling(83).max()
    low_min = low.rolling(83).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_083"] = williams
    # L2_21_084: Williams %R 84
    high_max = high.rolling(84).max()
    low_min = low.rolling(84).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_084"] = williams
    # L2_21_085: Williams %R 85
    high_max = high.rolling(85).max()
    low_min = low.rolling(85).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_085"] = williams
    # L2_21_086: Williams %R 86
    high_max = high.rolling(86).max()
    low_min = low.rolling(86).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_086"] = williams
    # L2_21_087: Williams %R 87
    high_max = high.rolling(87).max()
    low_min = low.rolling(87).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_087"] = williams
    # L2_21_088: Williams %R 88
    high_max = high.rolling(88).max()
    low_min = low.rolling(88).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_088"] = williams
    # L2_21_089: Williams %R 89
    high_max = high.rolling(89).max()
    low_min = low.rolling(89).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_089"] = williams
    # L2_21_090: Williams %R 90
    high_max = high.rolling(90).max()
    low_min = low.rolling(90).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_090"] = williams
    # L2_21_091: Williams %R 91
    high_max = high.rolling(91).max()
    low_min = low.rolling(91).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_091"] = williams
    # L2_21_092: Williams %R 92
    high_max = high.rolling(92).max()
    low_min = low.rolling(92).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_092"] = williams
    # L2_21_093: Williams %R 93
    high_max = high.rolling(93).max()
    low_min = low.rolling(93).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_093"] = williams
    # L2_21_094: Williams %R 94
    high_max = high.rolling(94).max()
    low_min = low.rolling(94).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_094"] = williams
    # L2_21_095: Williams %R 95
    high_max = high.rolling(95).max()
    low_min = low.rolling(95).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_095"] = williams
    # L2_21_096: Williams %R 96
    high_max = high.rolling(96).max()
    low_min = low.rolling(96).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_096"] = williams
    # L2_21_097: Williams %R 97
    high_max = high.rolling(97).max()
    low_min = low.rolling(97).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_097"] = williams
    # L2_21_098: Williams %R 98
    high_max = high.rolling(98).max()
    low_min = low.rolling(98).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_098"] = williams
    # L2_21_099: Williams %R 99
    high_max = high.rolling(99).max()
    low_min = low.rolling(99).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_099"] = williams
    # L2_21_100: Williams %R 100
    high_max = high.rolling(100).max()
    low_min = low.rolling(100).min()
    williams = -100 * (high_max - close) / (high_max - low_min + EPS)
    out["L2_21_100"] = williams

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
