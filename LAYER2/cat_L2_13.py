"""
Volume Surges
Category ID: L2_13
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_13(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Volume Surges features"""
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
    
    # L2_13_001: Volume surge 1
    surge = volume / volume.rolling(1).mean()
    out["L2_13_001"] = surge
    # L2_13_002: Volume surge 2
    surge = volume / volume.rolling(2).mean()
    out["L2_13_002"] = surge
    # L2_13_003: Volume surge 3
    surge = volume / volume.rolling(3).mean()
    out["L2_13_003"] = surge
    # L2_13_004: Volume surge 4
    surge = volume / volume.rolling(4).mean()
    out["L2_13_004"] = surge
    # L2_13_005: Volume surge 5
    surge = volume / volume.rolling(5).mean()
    out["L2_13_005"] = surge
    # L2_13_006: Volume surge 6
    surge = volume / volume.rolling(6).mean()
    out["L2_13_006"] = surge
    # L2_13_007: Volume surge 7
    surge = volume / volume.rolling(7).mean()
    out["L2_13_007"] = surge
    # L2_13_008: Volume surge 8
    surge = volume / volume.rolling(8).mean()
    out["L2_13_008"] = surge
    # L2_13_009: Volume surge 9
    surge = volume / volume.rolling(9).mean()
    out["L2_13_009"] = surge
    # L2_13_010: Volume surge 10
    surge = volume / volume.rolling(10).mean()
    out["L2_13_010"] = surge
    # L2_13_011: Volume surge 11
    surge = volume / volume.rolling(11).mean()
    out["L2_13_011"] = surge
    # L2_13_012: Volume surge 12
    surge = volume / volume.rolling(12).mean()
    out["L2_13_012"] = surge
    # L2_13_013: Volume surge 13
    surge = volume / volume.rolling(13).mean()
    out["L2_13_013"] = surge
    # L2_13_014: Volume surge 14
    surge = volume / volume.rolling(14).mean()
    out["L2_13_014"] = surge
    # L2_13_015: Volume surge 15
    surge = volume / volume.rolling(15).mean()
    out["L2_13_015"] = surge
    # L2_13_016: Volume surge 16
    surge = volume / volume.rolling(16).mean()
    out["L2_13_016"] = surge
    # L2_13_017: Volume surge 17
    surge = volume / volume.rolling(17).mean()
    out["L2_13_017"] = surge
    # L2_13_018: Volume surge 18
    surge = volume / volume.rolling(18).mean()
    out["L2_13_018"] = surge
    # L2_13_019: Volume surge 19
    surge = volume / volume.rolling(19).mean()
    out["L2_13_019"] = surge
    # L2_13_020: Volume surge 20
    surge = volume / volume.rolling(20).mean()
    out["L2_13_020"] = surge
    # L2_13_021: Volume surge 21
    surge = volume / volume.rolling(21).mean()
    out["L2_13_021"] = surge
    # L2_13_022: Volume surge 22
    surge = volume / volume.rolling(22).mean()
    out["L2_13_022"] = surge
    # L2_13_023: Volume surge 23
    surge = volume / volume.rolling(23).mean()
    out["L2_13_023"] = surge
    # L2_13_024: Volume surge 24
    surge = volume / volume.rolling(24).mean()
    out["L2_13_024"] = surge
    # L2_13_025: Volume surge 25
    surge = volume / volume.rolling(25).mean()
    out["L2_13_025"] = surge
    # L2_13_026: Volume surge 26
    surge = volume / volume.rolling(26).mean()
    out["L2_13_026"] = surge
    # L2_13_027: Volume surge 27
    surge = volume / volume.rolling(27).mean()
    out["L2_13_027"] = surge
    # L2_13_028: Volume surge 28
    surge = volume / volume.rolling(28).mean()
    out["L2_13_028"] = surge
    # L2_13_029: Volume surge 29
    surge = volume / volume.rolling(29).mean()
    out["L2_13_029"] = surge
    # L2_13_030: Volume surge 30
    surge = volume / volume.rolling(30).mean()
    out["L2_13_030"] = surge
    # L2_13_031: Volume surge 31
    surge = volume / volume.rolling(31).mean()
    out["L2_13_031"] = surge
    # L2_13_032: Volume surge 32
    surge = volume / volume.rolling(32).mean()
    out["L2_13_032"] = surge
    # L2_13_033: Volume surge 33
    surge = volume / volume.rolling(33).mean()
    out["L2_13_033"] = surge
    # L2_13_034: Volume surge 34
    surge = volume / volume.rolling(34).mean()
    out["L2_13_034"] = surge
    # L2_13_035: Volume surge 35
    surge = volume / volume.rolling(35).mean()
    out["L2_13_035"] = surge
    # L2_13_036: Volume surge 36
    surge = volume / volume.rolling(36).mean()
    out["L2_13_036"] = surge
    # L2_13_037: Volume surge 37
    surge = volume / volume.rolling(37).mean()
    out["L2_13_037"] = surge
    # L2_13_038: Volume surge 38
    surge = volume / volume.rolling(38).mean()
    out["L2_13_038"] = surge
    # L2_13_039: Volume surge 39
    surge = volume / volume.rolling(39).mean()
    out["L2_13_039"] = surge
    # L2_13_040: Volume surge 40
    surge = volume / volume.rolling(40).mean()
    out["L2_13_040"] = surge
    # L2_13_041: Volume surge 41
    surge = volume / volume.rolling(41).mean()
    out["L2_13_041"] = surge
    # L2_13_042: Volume surge 42
    surge = volume / volume.rolling(42).mean()
    out["L2_13_042"] = surge
    # L2_13_043: Volume surge 43
    surge = volume / volume.rolling(43).mean()
    out["L2_13_043"] = surge
    # L2_13_044: Volume surge 44
    surge = volume / volume.rolling(44).mean()
    out["L2_13_044"] = surge
    # L2_13_045: Volume surge 45
    surge = volume / volume.rolling(45).mean()
    out["L2_13_045"] = surge
    # L2_13_046: Volume surge 46
    surge = volume / volume.rolling(46).mean()
    out["L2_13_046"] = surge
    # L2_13_047: Volume surge 47
    surge = volume / volume.rolling(47).mean()
    out["L2_13_047"] = surge
    # L2_13_048: Volume surge 48
    surge = volume / volume.rolling(48).mean()
    out["L2_13_048"] = surge
    # L2_13_049: Volume surge 49
    surge = volume / volume.rolling(49).mean()
    out["L2_13_049"] = surge
    # L2_13_050: Volume surge 50
    surge = volume / volume.rolling(50).mean()
    out["L2_13_050"] = surge
    # L2_13_051: Volume surge 51
    surge = volume / volume.rolling(51).mean()
    out["L2_13_051"] = surge
    # L2_13_052: Volume surge 52
    surge = volume / volume.rolling(52).mean()
    out["L2_13_052"] = surge
    # L2_13_053: Volume surge 53
    surge = volume / volume.rolling(53).mean()
    out["L2_13_053"] = surge
    # L2_13_054: Volume surge 54
    surge = volume / volume.rolling(54).mean()
    out["L2_13_054"] = surge
    # L2_13_055: Volume surge 55
    surge = volume / volume.rolling(55).mean()
    out["L2_13_055"] = surge
    # L2_13_056: Volume surge 56
    surge = volume / volume.rolling(56).mean()
    out["L2_13_056"] = surge
    # L2_13_057: Volume surge 57
    surge = volume / volume.rolling(57).mean()
    out["L2_13_057"] = surge
    # L2_13_058: Volume surge 58
    surge = volume / volume.rolling(58).mean()
    out["L2_13_058"] = surge
    # L2_13_059: Volume surge 59
    surge = volume / volume.rolling(59).mean()
    out["L2_13_059"] = surge
    # L2_13_060: Volume surge 60
    surge = volume / volume.rolling(60).mean()
    out["L2_13_060"] = surge
    # L2_13_061: Volume surge 61
    surge = volume / volume.rolling(61).mean()
    out["L2_13_061"] = surge
    # L2_13_062: Volume surge 62
    surge = volume / volume.rolling(62).mean()
    out["L2_13_062"] = surge
    # L2_13_063: Volume surge 63
    surge = volume / volume.rolling(63).mean()
    out["L2_13_063"] = surge
    # L2_13_064: Volume surge 64
    surge = volume / volume.rolling(64).mean()
    out["L2_13_064"] = surge
    # L2_13_065: Volume surge 65
    surge = volume / volume.rolling(65).mean()
    out["L2_13_065"] = surge
    # L2_13_066: Volume surge 66
    surge = volume / volume.rolling(66).mean()
    out["L2_13_066"] = surge
    # L2_13_067: Volume surge 67
    surge = volume / volume.rolling(67).mean()
    out["L2_13_067"] = surge
    # L2_13_068: Volume surge 68
    surge = volume / volume.rolling(68).mean()
    out["L2_13_068"] = surge
    # L2_13_069: Volume surge 69
    surge = volume / volume.rolling(69).mean()
    out["L2_13_069"] = surge
    # L2_13_070: Volume surge 70
    surge = volume / volume.rolling(70).mean()
    out["L2_13_070"] = surge
    # L2_13_071: Volume surge 71
    surge = volume / volume.rolling(71).mean()
    out["L2_13_071"] = surge
    # L2_13_072: Volume surge 72
    surge = volume / volume.rolling(72).mean()
    out["L2_13_072"] = surge
    # L2_13_073: Volume surge 73
    surge = volume / volume.rolling(73).mean()
    out["L2_13_073"] = surge
    # L2_13_074: Volume surge 74
    surge = volume / volume.rolling(74).mean()
    out["L2_13_074"] = surge
    # L2_13_075: Volume surge 75
    surge = volume / volume.rolling(75).mean()
    out["L2_13_075"] = surge
    # L2_13_076: Volume surge 76
    surge = volume / volume.rolling(76).mean()
    out["L2_13_076"] = surge
    # L2_13_077: Volume surge 77
    surge = volume / volume.rolling(77).mean()
    out["L2_13_077"] = surge
    # L2_13_078: Volume surge 78
    surge = volume / volume.rolling(78).mean()
    out["L2_13_078"] = surge
    # L2_13_079: Volume surge 79
    surge = volume / volume.rolling(79).mean()
    out["L2_13_079"] = surge
    # L2_13_080: Volume surge 80
    surge = volume / volume.rolling(80).mean()
    out["L2_13_080"] = surge
    # L2_13_081: Volume surge 81
    surge = volume / volume.rolling(81).mean()
    out["L2_13_081"] = surge
    # L2_13_082: Volume surge 82
    surge = volume / volume.rolling(82).mean()
    out["L2_13_082"] = surge
    # L2_13_083: Volume surge 83
    surge = volume / volume.rolling(83).mean()
    out["L2_13_083"] = surge
    # L2_13_084: Volume surge 84
    surge = volume / volume.rolling(84).mean()
    out["L2_13_084"] = surge
    # L2_13_085: Volume surge 85
    surge = volume / volume.rolling(85).mean()
    out["L2_13_085"] = surge
    # L2_13_086: Volume surge 86
    surge = volume / volume.rolling(86).mean()
    out["L2_13_086"] = surge
    # L2_13_087: Volume surge 87
    surge = volume / volume.rolling(87).mean()
    out["L2_13_087"] = surge
    # L2_13_088: Volume surge 88
    surge = volume / volume.rolling(88).mean()
    out["L2_13_088"] = surge
    # L2_13_089: Volume surge 89
    surge = volume / volume.rolling(89).mean()
    out["L2_13_089"] = surge
    # L2_13_090: Volume surge 90
    surge = volume / volume.rolling(90).mean()
    out["L2_13_090"] = surge
    # L2_13_091: Volume surge 91
    surge = volume / volume.rolling(91).mean()
    out["L2_13_091"] = surge
    # L2_13_092: Volume surge 92
    surge = volume / volume.rolling(92).mean()
    out["L2_13_092"] = surge
    # L2_13_093: Volume surge 93
    surge = volume / volume.rolling(93).mean()
    out["L2_13_093"] = surge
    # L2_13_094: Volume surge 94
    surge = volume / volume.rolling(94).mean()
    out["L2_13_094"] = surge
    # L2_13_095: Volume surge 95
    surge = volume / volume.rolling(95).mean()
    out["L2_13_095"] = surge
    # L2_13_096: Volume surge 96
    surge = volume / volume.rolling(96).mean()
    out["L2_13_096"] = surge
    # L2_13_097: Volume surge 97
    surge = volume / volume.rolling(97).mean()
    out["L2_13_097"] = surge
    # L2_13_098: Volume surge 98
    surge = volume / volume.rolling(98).mean()
    out["L2_13_098"] = surge
    # L2_13_099: Volume surge 99
    surge = volume / volume.rolling(99).mean()
    out["L2_13_099"] = surge
    # L2_13_100: Volume surge 100
    surge = volume / volume.rolling(100).mean()
    out["L2_13_100"] = surge

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
