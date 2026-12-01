"""
Volume Weighted Average Price
Category ID: L2_25
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_25(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Volume Weighted Average Price features"""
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
    
    # L2_25_001: VWAP 1
    vwap = (close * volume).rolling(1).sum() / volume.rolling(1).sum()
    out["L2_25_001"] = vwap
    # L2_25_002: VWAP 2
    vwap = (close * volume).rolling(2).sum() / volume.rolling(2).sum()
    out["L2_25_002"] = vwap
    # L2_25_003: VWAP 3
    vwap = (close * volume).rolling(3).sum() / volume.rolling(3).sum()
    out["L2_25_003"] = vwap
    # L2_25_004: VWAP 4
    vwap = (close * volume).rolling(4).sum() / volume.rolling(4).sum()
    out["L2_25_004"] = vwap
    # L2_25_005: VWAP 5
    vwap = (close * volume).rolling(5).sum() / volume.rolling(5).sum()
    out["L2_25_005"] = vwap
    # L2_25_006: VWAP 6
    vwap = (close * volume).rolling(6).sum() / volume.rolling(6).sum()
    out["L2_25_006"] = vwap
    # L2_25_007: VWAP 7
    vwap = (close * volume).rolling(7).sum() / volume.rolling(7).sum()
    out["L2_25_007"] = vwap
    # L2_25_008: VWAP 8
    vwap = (close * volume).rolling(8).sum() / volume.rolling(8).sum()
    out["L2_25_008"] = vwap
    # L2_25_009: VWAP 9
    vwap = (close * volume).rolling(9).sum() / volume.rolling(9).sum()
    out["L2_25_009"] = vwap
    # L2_25_010: VWAP 10
    vwap = (close * volume).rolling(10).sum() / volume.rolling(10).sum()
    out["L2_25_010"] = vwap
    # L2_25_011: VWAP 11
    vwap = (close * volume).rolling(11).sum() / volume.rolling(11).sum()
    out["L2_25_011"] = vwap
    # L2_25_012: VWAP 12
    vwap = (close * volume).rolling(12).sum() / volume.rolling(12).sum()
    out["L2_25_012"] = vwap
    # L2_25_013: VWAP 13
    vwap = (close * volume).rolling(13).sum() / volume.rolling(13).sum()
    out["L2_25_013"] = vwap
    # L2_25_014: VWAP 14
    vwap = (close * volume).rolling(14).sum() / volume.rolling(14).sum()
    out["L2_25_014"] = vwap
    # L2_25_015: VWAP 15
    vwap = (close * volume).rolling(15).sum() / volume.rolling(15).sum()
    out["L2_25_015"] = vwap
    # L2_25_016: VWAP 16
    vwap = (close * volume).rolling(16).sum() / volume.rolling(16).sum()
    out["L2_25_016"] = vwap
    # L2_25_017: VWAP 17
    vwap = (close * volume).rolling(17).sum() / volume.rolling(17).sum()
    out["L2_25_017"] = vwap
    # L2_25_018: VWAP 18
    vwap = (close * volume).rolling(18).sum() / volume.rolling(18).sum()
    out["L2_25_018"] = vwap
    # L2_25_019: VWAP 19
    vwap = (close * volume).rolling(19).sum() / volume.rolling(19).sum()
    out["L2_25_019"] = vwap
    # L2_25_020: VWAP 20
    vwap = (close * volume).rolling(20).sum() / volume.rolling(20).sum()
    out["L2_25_020"] = vwap
    # L2_25_021: VWAP 21
    vwap = (close * volume).rolling(21).sum() / volume.rolling(21).sum()
    out["L2_25_021"] = vwap
    # L2_25_022: VWAP 22
    vwap = (close * volume).rolling(22).sum() / volume.rolling(22).sum()
    out["L2_25_022"] = vwap
    # L2_25_023: VWAP 23
    vwap = (close * volume).rolling(23).sum() / volume.rolling(23).sum()
    out["L2_25_023"] = vwap
    # L2_25_024: VWAP 24
    vwap = (close * volume).rolling(24).sum() / volume.rolling(24).sum()
    out["L2_25_024"] = vwap
    # L2_25_025: VWAP 25
    vwap = (close * volume).rolling(25).sum() / volume.rolling(25).sum()
    out["L2_25_025"] = vwap
    # L2_25_026: VWAP 26
    vwap = (close * volume).rolling(26).sum() / volume.rolling(26).sum()
    out["L2_25_026"] = vwap
    # L2_25_027: VWAP 27
    vwap = (close * volume).rolling(27).sum() / volume.rolling(27).sum()
    out["L2_25_027"] = vwap
    # L2_25_028: VWAP 28
    vwap = (close * volume).rolling(28).sum() / volume.rolling(28).sum()
    out["L2_25_028"] = vwap
    # L2_25_029: VWAP 29
    vwap = (close * volume).rolling(29).sum() / volume.rolling(29).sum()
    out["L2_25_029"] = vwap
    # L2_25_030: VWAP 30
    vwap = (close * volume).rolling(30).sum() / volume.rolling(30).sum()
    out["L2_25_030"] = vwap
    # L2_25_031: VWAP 31
    vwap = (close * volume).rolling(31).sum() / volume.rolling(31).sum()
    out["L2_25_031"] = vwap
    # L2_25_032: VWAP 32
    vwap = (close * volume).rolling(32).sum() / volume.rolling(32).sum()
    out["L2_25_032"] = vwap
    # L2_25_033: VWAP 33
    vwap = (close * volume).rolling(33).sum() / volume.rolling(33).sum()
    out["L2_25_033"] = vwap
    # L2_25_034: VWAP 34
    vwap = (close * volume).rolling(34).sum() / volume.rolling(34).sum()
    out["L2_25_034"] = vwap
    # L2_25_035: VWAP 35
    vwap = (close * volume).rolling(35).sum() / volume.rolling(35).sum()
    out["L2_25_035"] = vwap
    # L2_25_036: VWAP 36
    vwap = (close * volume).rolling(36).sum() / volume.rolling(36).sum()
    out["L2_25_036"] = vwap
    # L2_25_037: VWAP 37
    vwap = (close * volume).rolling(37).sum() / volume.rolling(37).sum()
    out["L2_25_037"] = vwap
    # L2_25_038: VWAP 38
    vwap = (close * volume).rolling(38).sum() / volume.rolling(38).sum()
    out["L2_25_038"] = vwap
    # L2_25_039: VWAP 39
    vwap = (close * volume).rolling(39).sum() / volume.rolling(39).sum()
    out["L2_25_039"] = vwap
    # L2_25_040: VWAP 40
    vwap = (close * volume).rolling(40).sum() / volume.rolling(40).sum()
    out["L2_25_040"] = vwap
    # L2_25_041: VWAP 41
    vwap = (close * volume).rolling(41).sum() / volume.rolling(41).sum()
    out["L2_25_041"] = vwap
    # L2_25_042: VWAP 42
    vwap = (close * volume).rolling(42).sum() / volume.rolling(42).sum()
    out["L2_25_042"] = vwap
    # L2_25_043: VWAP 43
    vwap = (close * volume).rolling(43).sum() / volume.rolling(43).sum()
    out["L2_25_043"] = vwap
    # L2_25_044: VWAP 44
    vwap = (close * volume).rolling(44).sum() / volume.rolling(44).sum()
    out["L2_25_044"] = vwap
    # L2_25_045: VWAP 45
    vwap = (close * volume).rolling(45).sum() / volume.rolling(45).sum()
    out["L2_25_045"] = vwap
    # L2_25_046: VWAP 46
    vwap = (close * volume).rolling(46).sum() / volume.rolling(46).sum()
    out["L2_25_046"] = vwap
    # L2_25_047: VWAP 47
    vwap = (close * volume).rolling(47).sum() / volume.rolling(47).sum()
    out["L2_25_047"] = vwap
    # L2_25_048: VWAP 48
    vwap = (close * volume).rolling(48).sum() / volume.rolling(48).sum()
    out["L2_25_048"] = vwap
    # L2_25_049: VWAP 49
    vwap = (close * volume).rolling(49).sum() / volume.rolling(49).sum()
    out["L2_25_049"] = vwap
    # L2_25_050: VWAP 50
    vwap = (close * volume).rolling(50).sum() / volume.rolling(50).sum()
    out["L2_25_050"] = vwap
    # L2_25_051: VWAP 51
    vwap = (close * volume).rolling(51).sum() / volume.rolling(51).sum()
    out["L2_25_051"] = vwap
    # L2_25_052: VWAP 52
    vwap = (close * volume).rolling(52).sum() / volume.rolling(52).sum()
    out["L2_25_052"] = vwap
    # L2_25_053: VWAP 53
    vwap = (close * volume).rolling(53).sum() / volume.rolling(53).sum()
    out["L2_25_053"] = vwap
    # L2_25_054: VWAP 54
    vwap = (close * volume).rolling(54).sum() / volume.rolling(54).sum()
    out["L2_25_054"] = vwap
    # L2_25_055: VWAP 55
    vwap = (close * volume).rolling(55).sum() / volume.rolling(55).sum()
    out["L2_25_055"] = vwap
    # L2_25_056: VWAP 56
    vwap = (close * volume).rolling(56).sum() / volume.rolling(56).sum()
    out["L2_25_056"] = vwap
    # L2_25_057: VWAP 57
    vwap = (close * volume).rolling(57).sum() / volume.rolling(57).sum()
    out["L2_25_057"] = vwap
    # L2_25_058: VWAP 58
    vwap = (close * volume).rolling(58).sum() / volume.rolling(58).sum()
    out["L2_25_058"] = vwap
    # L2_25_059: VWAP 59
    vwap = (close * volume).rolling(59).sum() / volume.rolling(59).sum()
    out["L2_25_059"] = vwap
    # L2_25_060: VWAP 60
    vwap = (close * volume).rolling(60).sum() / volume.rolling(60).sum()
    out["L2_25_060"] = vwap
    # L2_25_061: VWAP 61
    vwap = (close * volume).rolling(61).sum() / volume.rolling(61).sum()
    out["L2_25_061"] = vwap
    # L2_25_062: VWAP 62
    vwap = (close * volume).rolling(62).sum() / volume.rolling(62).sum()
    out["L2_25_062"] = vwap
    # L2_25_063: VWAP 63
    vwap = (close * volume).rolling(63).sum() / volume.rolling(63).sum()
    out["L2_25_063"] = vwap
    # L2_25_064: VWAP 64
    vwap = (close * volume).rolling(64).sum() / volume.rolling(64).sum()
    out["L2_25_064"] = vwap
    # L2_25_065: VWAP 65
    vwap = (close * volume).rolling(65).sum() / volume.rolling(65).sum()
    out["L2_25_065"] = vwap
    # L2_25_066: VWAP 66
    vwap = (close * volume).rolling(66).sum() / volume.rolling(66).sum()
    out["L2_25_066"] = vwap
    # L2_25_067: VWAP 67
    vwap = (close * volume).rolling(67).sum() / volume.rolling(67).sum()
    out["L2_25_067"] = vwap
    # L2_25_068: VWAP 68
    vwap = (close * volume).rolling(68).sum() / volume.rolling(68).sum()
    out["L2_25_068"] = vwap
    # L2_25_069: VWAP 69
    vwap = (close * volume).rolling(69).sum() / volume.rolling(69).sum()
    out["L2_25_069"] = vwap
    # L2_25_070: VWAP 70
    vwap = (close * volume).rolling(70).sum() / volume.rolling(70).sum()
    out["L2_25_070"] = vwap
    # L2_25_071: VWAP 71
    vwap = (close * volume).rolling(71).sum() / volume.rolling(71).sum()
    out["L2_25_071"] = vwap
    # L2_25_072: VWAP 72
    vwap = (close * volume).rolling(72).sum() / volume.rolling(72).sum()
    out["L2_25_072"] = vwap
    # L2_25_073: VWAP 73
    vwap = (close * volume).rolling(73).sum() / volume.rolling(73).sum()
    out["L2_25_073"] = vwap
    # L2_25_074: VWAP 74
    vwap = (close * volume).rolling(74).sum() / volume.rolling(74).sum()
    out["L2_25_074"] = vwap
    # L2_25_075: VWAP 75
    vwap = (close * volume).rolling(75).sum() / volume.rolling(75).sum()
    out["L2_25_075"] = vwap
    # L2_25_076: VWAP 76
    vwap = (close * volume).rolling(76).sum() / volume.rolling(76).sum()
    out["L2_25_076"] = vwap
    # L2_25_077: VWAP 77
    vwap = (close * volume).rolling(77).sum() / volume.rolling(77).sum()
    out["L2_25_077"] = vwap
    # L2_25_078: VWAP 78
    vwap = (close * volume).rolling(78).sum() / volume.rolling(78).sum()
    out["L2_25_078"] = vwap
    # L2_25_079: VWAP 79
    vwap = (close * volume).rolling(79).sum() / volume.rolling(79).sum()
    out["L2_25_079"] = vwap
    # L2_25_080: VWAP 80
    vwap = (close * volume).rolling(80).sum() / volume.rolling(80).sum()
    out["L2_25_080"] = vwap
    # L2_25_081: VWAP 81
    vwap = (close * volume).rolling(81).sum() / volume.rolling(81).sum()
    out["L2_25_081"] = vwap
    # L2_25_082: VWAP 82
    vwap = (close * volume).rolling(82).sum() / volume.rolling(82).sum()
    out["L2_25_082"] = vwap
    # L2_25_083: VWAP 83
    vwap = (close * volume).rolling(83).sum() / volume.rolling(83).sum()
    out["L2_25_083"] = vwap
    # L2_25_084: VWAP 84
    vwap = (close * volume).rolling(84).sum() / volume.rolling(84).sum()
    out["L2_25_084"] = vwap
    # L2_25_085: VWAP 85
    vwap = (close * volume).rolling(85).sum() / volume.rolling(85).sum()
    out["L2_25_085"] = vwap
    # L2_25_086: VWAP 86
    vwap = (close * volume).rolling(86).sum() / volume.rolling(86).sum()
    out["L2_25_086"] = vwap
    # L2_25_087: VWAP 87
    vwap = (close * volume).rolling(87).sum() / volume.rolling(87).sum()
    out["L2_25_087"] = vwap
    # L2_25_088: VWAP 88
    vwap = (close * volume).rolling(88).sum() / volume.rolling(88).sum()
    out["L2_25_088"] = vwap
    # L2_25_089: VWAP 89
    vwap = (close * volume).rolling(89).sum() / volume.rolling(89).sum()
    out["L2_25_089"] = vwap
    # L2_25_090: VWAP 90
    vwap = (close * volume).rolling(90).sum() / volume.rolling(90).sum()
    out["L2_25_090"] = vwap
    # L2_25_091: VWAP 91
    vwap = (close * volume).rolling(91).sum() / volume.rolling(91).sum()
    out["L2_25_091"] = vwap
    # L2_25_092: VWAP 92
    vwap = (close * volume).rolling(92).sum() / volume.rolling(92).sum()
    out["L2_25_092"] = vwap
    # L2_25_093: VWAP 93
    vwap = (close * volume).rolling(93).sum() / volume.rolling(93).sum()
    out["L2_25_093"] = vwap
    # L2_25_094: VWAP 94
    vwap = (close * volume).rolling(94).sum() / volume.rolling(94).sum()
    out["L2_25_094"] = vwap
    # L2_25_095: VWAP 95
    vwap = (close * volume).rolling(95).sum() / volume.rolling(95).sum()
    out["L2_25_095"] = vwap
    # L2_25_096: VWAP 96
    vwap = (close * volume).rolling(96).sum() / volume.rolling(96).sum()
    out["L2_25_096"] = vwap
    # L2_25_097: VWAP 97
    vwap = (close * volume).rolling(97).sum() / volume.rolling(97).sum()
    out["L2_25_097"] = vwap
    # L2_25_098: VWAP 98
    vwap = (close * volume).rolling(98).sum() / volume.rolling(98).sum()
    out["L2_25_098"] = vwap
    # L2_25_099: VWAP 99
    vwap = (close * volume).rolling(99).sum() / volume.rolling(99).sum()
    out["L2_25_099"] = vwap
    # L2_25_100: VWAP 100
    vwap = (close * volume).rolling(100).sum() / volume.rolling(100).sum()
    out["L2_25_100"] = vwap

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
