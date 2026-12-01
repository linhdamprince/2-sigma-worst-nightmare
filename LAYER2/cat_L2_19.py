"""
Stochastic Oscillator
Category ID: L2_19
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_19(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Stochastic Oscillator features"""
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
    
    # L2_19_001: Stochastic 1
    low_min = low.rolling(1).min()
    high_max = high.rolling(1).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_001"] = k
    # L2_19_002: Stochastic 2
    low_min = low.rolling(2).min()
    high_max = high.rolling(2).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_002"] = k
    # L2_19_003: Stochastic 3
    low_min = low.rolling(3).min()
    high_max = high.rolling(3).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_003"] = k
    # L2_19_004: Stochastic 4
    low_min = low.rolling(4).min()
    high_max = high.rolling(4).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_004"] = k
    # L2_19_005: Stochastic 5
    low_min = low.rolling(5).min()
    high_max = high.rolling(5).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_005"] = k
    # L2_19_006: Stochastic 6
    low_min = low.rolling(6).min()
    high_max = high.rolling(6).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_006"] = k
    # L2_19_007: Stochastic 7
    low_min = low.rolling(7).min()
    high_max = high.rolling(7).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_007"] = k
    # L2_19_008: Stochastic 8
    low_min = low.rolling(8).min()
    high_max = high.rolling(8).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_008"] = k
    # L2_19_009: Stochastic 9
    low_min = low.rolling(9).min()
    high_max = high.rolling(9).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_009"] = k
    # L2_19_010: Stochastic 10
    low_min = low.rolling(10).min()
    high_max = high.rolling(10).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_010"] = k
    # L2_19_011: Stochastic 11
    low_min = low.rolling(11).min()
    high_max = high.rolling(11).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_011"] = k
    # L2_19_012: Stochastic 12
    low_min = low.rolling(12).min()
    high_max = high.rolling(12).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_012"] = k
    # L2_19_013: Stochastic 13
    low_min = low.rolling(13).min()
    high_max = high.rolling(13).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_013"] = k
    # L2_19_014: Stochastic 14
    low_min = low.rolling(14).min()
    high_max = high.rolling(14).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_014"] = k
    # L2_19_015: Stochastic 15
    low_min = low.rolling(15).min()
    high_max = high.rolling(15).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_015"] = k
    # L2_19_016: Stochastic 16
    low_min = low.rolling(16).min()
    high_max = high.rolling(16).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_016"] = k
    # L2_19_017: Stochastic 17
    low_min = low.rolling(17).min()
    high_max = high.rolling(17).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_017"] = k
    # L2_19_018: Stochastic 18
    low_min = low.rolling(18).min()
    high_max = high.rolling(18).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_018"] = k
    # L2_19_019: Stochastic 19
    low_min = low.rolling(19).min()
    high_max = high.rolling(19).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_019"] = k
    # L2_19_020: Stochastic 20
    low_min = low.rolling(20).min()
    high_max = high.rolling(20).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_020"] = k
    # L2_19_021: Stochastic 21
    low_min = low.rolling(21).min()
    high_max = high.rolling(21).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_021"] = k
    # L2_19_022: Stochastic 22
    low_min = low.rolling(22).min()
    high_max = high.rolling(22).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_022"] = k
    # L2_19_023: Stochastic 23
    low_min = low.rolling(23).min()
    high_max = high.rolling(23).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_023"] = k
    # L2_19_024: Stochastic 24
    low_min = low.rolling(24).min()
    high_max = high.rolling(24).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_024"] = k
    # L2_19_025: Stochastic 25
    low_min = low.rolling(25).min()
    high_max = high.rolling(25).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_025"] = k
    # L2_19_026: Stochastic 26
    low_min = low.rolling(26).min()
    high_max = high.rolling(26).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_026"] = k
    # L2_19_027: Stochastic 27
    low_min = low.rolling(27).min()
    high_max = high.rolling(27).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_027"] = k
    # L2_19_028: Stochastic 28
    low_min = low.rolling(28).min()
    high_max = high.rolling(28).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_028"] = k
    # L2_19_029: Stochastic 29
    low_min = low.rolling(29).min()
    high_max = high.rolling(29).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_029"] = k
    # L2_19_030: Stochastic 30
    low_min = low.rolling(30).min()
    high_max = high.rolling(30).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_030"] = k
    # L2_19_031: Stochastic 31
    low_min = low.rolling(31).min()
    high_max = high.rolling(31).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_031"] = k
    # L2_19_032: Stochastic 32
    low_min = low.rolling(32).min()
    high_max = high.rolling(32).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_032"] = k
    # L2_19_033: Stochastic 33
    low_min = low.rolling(33).min()
    high_max = high.rolling(33).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_033"] = k
    # L2_19_034: Stochastic 34
    low_min = low.rolling(34).min()
    high_max = high.rolling(34).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_034"] = k
    # L2_19_035: Stochastic 35
    low_min = low.rolling(35).min()
    high_max = high.rolling(35).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_035"] = k
    # L2_19_036: Stochastic 36
    low_min = low.rolling(36).min()
    high_max = high.rolling(36).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_036"] = k
    # L2_19_037: Stochastic 37
    low_min = low.rolling(37).min()
    high_max = high.rolling(37).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_037"] = k
    # L2_19_038: Stochastic 38
    low_min = low.rolling(38).min()
    high_max = high.rolling(38).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_038"] = k
    # L2_19_039: Stochastic 39
    low_min = low.rolling(39).min()
    high_max = high.rolling(39).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_039"] = k
    # L2_19_040: Stochastic 40
    low_min = low.rolling(40).min()
    high_max = high.rolling(40).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_040"] = k
    # L2_19_041: Stochastic 41
    low_min = low.rolling(41).min()
    high_max = high.rolling(41).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_041"] = k
    # L2_19_042: Stochastic 42
    low_min = low.rolling(42).min()
    high_max = high.rolling(42).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_042"] = k
    # L2_19_043: Stochastic 43
    low_min = low.rolling(43).min()
    high_max = high.rolling(43).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_043"] = k
    # L2_19_044: Stochastic 44
    low_min = low.rolling(44).min()
    high_max = high.rolling(44).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_044"] = k
    # L2_19_045: Stochastic 45
    low_min = low.rolling(45).min()
    high_max = high.rolling(45).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_045"] = k
    # L2_19_046: Stochastic 46
    low_min = low.rolling(46).min()
    high_max = high.rolling(46).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_046"] = k
    # L2_19_047: Stochastic 47
    low_min = low.rolling(47).min()
    high_max = high.rolling(47).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_047"] = k
    # L2_19_048: Stochastic 48
    low_min = low.rolling(48).min()
    high_max = high.rolling(48).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_048"] = k
    # L2_19_049: Stochastic 49
    low_min = low.rolling(49).min()
    high_max = high.rolling(49).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_049"] = k
    # L2_19_050: Stochastic 50
    low_min = low.rolling(50).min()
    high_max = high.rolling(50).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_050"] = k
    # L2_19_051: Stochastic 51
    low_min = low.rolling(51).min()
    high_max = high.rolling(51).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_051"] = k
    # L2_19_052: Stochastic 52
    low_min = low.rolling(52).min()
    high_max = high.rolling(52).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_052"] = k
    # L2_19_053: Stochastic 53
    low_min = low.rolling(53).min()
    high_max = high.rolling(53).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_053"] = k
    # L2_19_054: Stochastic 54
    low_min = low.rolling(54).min()
    high_max = high.rolling(54).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_054"] = k
    # L2_19_055: Stochastic 55
    low_min = low.rolling(55).min()
    high_max = high.rolling(55).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_055"] = k
    # L2_19_056: Stochastic 56
    low_min = low.rolling(56).min()
    high_max = high.rolling(56).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_056"] = k
    # L2_19_057: Stochastic 57
    low_min = low.rolling(57).min()
    high_max = high.rolling(57).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_057"] = k
    # L2_19_058: Stochastic 58
    low_min = low.rolling(58).min()
    high_max = high.rolling(58).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_058"] = k
    # L2_19_059: Stochastic 59
    low_min = low.rolling(59).min()
    high_max = high.rolling(59).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_059"] = k
    # L2_19_060: Stochastic 60
    low_min = low.rolling(60).min()
    high_max = high.rolling(60).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_060"] = k
    # L2_19_061: Stochastic 61
    low_min = low.rolling(61).min()
    high_max = high.rolling(61).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_061"] = k
    # L2_19_062: Stochastic 62
    low_min = low.rolling(62).min()
    high_max = high.rolling(62).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_062"] = k
    # L2_19_063: Stochastic 63
    low_min = low.rolling(63).min()
    high_max = high.rolling(63).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_063"] = k
    # L2_19_064: Stochastic 64
    low_min = low.rolling(64).min()
    high_max = high.rolling(64).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_064"] = k
    # L2_19_065: Stochastic 65
    low_min = low.rolling(65).min()
    high_max = high.rolling(65).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_065"] = k
    # L2_19_066: Stochastic 66
    low_min = low.rolling(66).min()
    high_max = high.rolling(66).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_066"] = k
    # L2_19_067: Stochastic 67
    low_min = low.rolling(67).min()
    high_max = high.rolling(67).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_067"] = k
    # L2_19_068: Stochastic 68
    low_min = low.rolling(68).min()
    high_max = high.rolling(68).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_068"] = k
    # L2_19_069: Stochastic 69
    low_min = low.rolling(69).min()
    high_max = high.rolling(69).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_069"] = k
    # L2_19_070: Stochastic 70
    low_min = low.rolling(70).min()
    high_max = high.rolling(70).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_070"] = k
    # L2_19_071: Stochastic 71
    low_min = low.rolling(71).min()
    high_max = high.rolling(71).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_071"] = k
    # L2_19_072: Stochastic 72
    low_min = low.rolling(72).min()
    high_max = high.rolling(72).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_072"] = k
    # L2_19_073: Stochastic 73
    low_min = low.rolling(73).min()
    high_max = high.rolling(73).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_073"] = k
    # L2_19_074: Stochastic 74
    low_min = low.rolling(74).min()
    high_max = high.rolling(74).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_074"] = k
    # L2_19_075: Stochastic 75
    low_min = low.rolling(75).min()
    high_max = high.rolling(75).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_075"] = k
    # L2_19_076: Stochastic 76
    low_min = low.rolling(76).min()
    high_max = high.rolling(76).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_076"] = k
    # L2_19_077: Stochastic 77
    low_min = low.rolling(77).min()
    high_max = high.rolling(77).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_077"] = k
    # L2_19_078: Stochastic 78
    low_min = low.rolling(78).min()
    high_max = high.rolling(78).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_078"] = k
    # L2_19_079: Stochastic 79
    low_min = low.rolling(79).min()
    high_max = high.rolling(79).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_079"] = k
    # L2_19_080: Stochastic 80
    low_min = low.rolling(80).min()
    high_max = high.rolling(80).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_080"] = k
    # L2_19_081: Stochastic 81
    low_min = low.rolling(81).min()
    high_max = high.rolling(81).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_081"] = k
    # L2_19_082: Stochastic 82
    low_min = low.rolling(82).min()
    high_max = high.rolling(82).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_082"] = k
    # L2_19_083: Stochastic 83
    low_min = low.rolling(83).min()
    high_max = high.rolling(83).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_083"] = k
    # L2_19_084: Stochastic 84
    low_min = low.rolling(84).min()
    high_max = high.rolling(84).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_084"] = k
    # L2_19_085: Stochastic 85
    low_min = low.rolling(85).min()
    high_max = high.rolling(85).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_085"] = k
    # L2_19_086: Stochastic 86
    low_min = low.rolling(86).min()
    high_max = high.rolling(86).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_086"] = k
    # L2_19_087: Stochastic 87
    low_min = low.rolling(87).min()
    high_max = high.rolling(87).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_087"] = k
    # L2_19_088: Stochastic 88
    low_min = low.rolling(88).min()
    high_max = high.rolling(88).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_088"] = k
    # L2_19_089: Stochastic 89
    low_min = low.rolling(89).min()
    high_max = high.rolling(89).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_089"] = k
    # L2_19_090: Stochastic 90
    low_min = low.rolling(90).min()
    high_max = high.rolling(90).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_090"] = k
    # L2_19_091: Stochastic 91
    low_min = low.rolling(91).min()
    high_max = high.rolling(91).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_091"] = k
    # L2_19_092: Stochastic 92
    low_min = low.rolling(92).min()
    high_max = high.rolling(92).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_092"] = k
    # L2_19_093: Stochastic 93
    low_min = low.rolling(93).min()
    high_max = high.rolling(93).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_093"] = k
    # L2_19_094: Stochastic 94
    low_min = low.rolling(94).min()
    high_max = high.rolling(94).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_094"] = k
    # L2_19_095: Stochastic 95
    low_min = low.rolling(95).min()
    high_max = high.rolling(95).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_095"] = k
    # L2_19_096: Stochastic 96
    low_min = low.rolling(96).min()
    high_max = high.rolling(96).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_096"] = k
    # L2_19_097: Stochastic 97
    low_min = low.rolling(97).min()
    high_max = high.rolling(97).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_097"] = k
    # L2_19_098: Stochastic 98
    low_min = low.rolling(98).min()
    high_max = high.rolling(98).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_098"] = k
    # L2_19_099: Stochastic 99
    low_min = low.rolling(99).min()
    high_max = high.rolling(99).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_099"] = k
    # L2_19_100: Stochastic 100
    low_min = low.rolling(100).min()
    high_max = high.rolling(100).max()
    k = 100 * (close - low_min) / (high_max - low_min + EPS)
    out["L2_19_100"] = k

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
