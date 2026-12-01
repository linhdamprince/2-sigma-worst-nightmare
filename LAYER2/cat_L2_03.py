"""
Trade Intensity
Category ID: L2_03
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_03(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Trade Intensity features"""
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
    
    # L2_03_001: Trade intensity 1
    tps = volume.rolling(1).count()
    out["L2_03_001"] = tps / tps.rolling(20).mean()
    # L2_03_002: Trade intensity 2
    tps = volume.rolling(2).count()
    out["L2_03_002"] = tps / tps.rolling(20).mean()
    # L2_03_003: Trade intensity 3
    tps = volume.rolling(3).count()
    out["L2_03_003"] = tps / tps.rolling(20).mean()
    # L2_03_004: Trade intensity 4
    tps = volume.rolling(4).count()
    out["L2_03_004"] = tps / tps.rolling(20).mean()
    # L2_03_005: Trade intensity 5
    tps = volume.rolling(5).count()
    out["L2_03_005"] = tps / tps.rolling(20).mean()
    # L2_03_006: Trade intensity 6
    tps = volume.rolling(6).count()
    out["L2_03_006"] = tps / tps.rolling(20).mean()
    # L2_03_007: Trade intensity 7
    tps = volume.rolling(7).count()
    out["L2_03_007"] = tps / tps.rolling(20).mean()
    # L2_03_008: Trade intensity 8
    tps = volume.rolling(8).count()
    out["L2_03_008"] = tps / tps.rolling(20).mean()
    # L2_03_009: Trade intensity 9
    tps = volume.rolling(9).count()
    out["L2_03_009"] = tps / tps.rolling(20).mean()
    # L2_03_010: Trade intensity 10
    tps = volume.rolling(10).count()
    out["L2_03_010"] = tps / tps.rolling(20).mean()
    # L2_03_011: Trade intensity 11
    tps = volume.rolling(11).count()
    out["L2_03_011"] = tps / tps.rolling(20).mean()
    # L2_03_012: Trade intensity 12
    tps = volume.rolling(12).count()
    out["L2_03_012"] = tps / tps.rolling(20).mean()
    # L2_03_013: Trade intensity 13
    tps = volume.rolling(13).count()
    out["L2_03_013"] = tps / tps.rolling(20).mean()
    # L2_03_014: Trade intensity 14
    tps = volume.rolling(14).count()
    out["L2_03_014"] = tps / tps.rolling(20).mean()
    # L2_03_015: Trade intensity 15
    tps = volume.rolling(15).count()
    out["L2_03_015"] = tps / tps.rolling(20).mean()
    # L2_03_016: Trade intensity 16
    tps = volume.rolling(16).count()
    out["L2_03_016"] = tps / tps.rolling(20).mean()
    # L2_03_017: Trade intensity 17
    tps = volume.rolling(17).count()
    out["L2_03_017"] = tps / tps.rolling(20).mean()
    # L2_03_018: Trade intensity 18
    tps = volume.rolling(18).count()
    out["L2_03_018"] = tps / tps.rolling(20).mean()
    # L2_03_019: Trade intensity 19
    tps = volume.rolling(19).count()
    out["L2_03_019"] = tps / tps.rolling(20).mean()
    # L2_03_020: Trade intensity 20
    tps = volume.rolling(20).count()
    out["L2_03_020"] = tps / tps.rolling(20).mean()
    # L2_03_021: Trade intensity 21
    tps = volume.rolling(21).count()
    out["L2_03_021"] = tps / tps.rolling(20).mean()
    # L2_03_022: Trade intensity 22
    tps = volume.rolling(22).count()
    out["L2_03_022"] = tps / tps.rolling(20).mean()
    # L2_03_023: Trade intensity 23
    tps = volume.rolling(23).count()
    out["L2_03_023"] = tps / tps.rolling(20).mean()
    # L2_03_024: Trade intensity 24
    tps = volume.rolling(24).count()
    out["L2_03_024"] = tps / tps.rolling(20).mean()
    # L2_03_025: Trade intensity 25
    tps = volume.rolling(25).count()
    out["L2_03_025"] = tps / tps.rolling(20).mean()
    # L2_03_026: Trade intensity 26
    tps = volume.rolling(26).count()
    out["L2_03_026"] = tps / tps.rolling(20).mean()
    # L2_03_027: Trade intensity 27
    tps = volume.rolling(27).count()
    out["L2_03_027"] = tps / tps.rolling(20).mean()
    # L2_03_028: Trade intensity 28
    tps = volume.rolling(28).count()
    out["L2_03_028"] = tps / tps.rolling(20).mean()
    # L2_03_029: Trade intensity 29
    tps = volume.rolling(29).count()
    out["L2_03_029"] = tps / tps.rolling(20).mean()
    # L2_03_030: Trade intensity 30
    tps = volume.rolling(30).count()
    out["L2_03_030"] = tps / tps.rolling(20).mean()
    # L2_03_031: Trade intensity 31
    tps = volume.rolling(31).count()
    out["L2_03_031"] = tps / tps.rolling(20).mean()
    # L2_03_032: Trade intensity 32
    tps = volume.rolling(32).count()
    out["L2_03_032"] = tps / tps.rolling(20).mean()
    # L2_03_033: Trade intensity 33
    tps = volume.rolling(33).count()
    out["L2_03_033"] = tps / tps.rolling(20).mean()
    # L2_03_034: Trade intensity 34
    tps = volume.rolling(34).count()
    out["L2_03_034"] = tps / tps.rolling(20).mean()
    # L2_03_035: Trade intensity 35
    tps = volume.rolling(35).count()
    out["L2_03_035"] = tps / tps.rolling(20).mean()
    # L2_03_036: Trade intensity 36
    tps = volume.rolling(36).count()
    out["L2_03_036"] = tps / tps.rolling(20).mean()
    # L2_03_037: Trade intensity 37
    tps = volume.rolling(37).count()
    out["L2_03_037"] = tps / tps.rolling(20).mean()
    # L2_03_038: Trade intensity 38
    tps = volume.rolling(38).count()
    out["L2_03_038"] = tps / tps.rolling(20).mean()
    # L2_03_039: Trade intensity 39
    tps = volume.rolling(39).count()
    out["L2_03_039"] = tps / tps.rolling(20).mean()
    # L2_03_040: Trade intensity 40
    tps = volume.rolling(40).count()
    out["L2_03_040"] = tps / tps.rolling(20).mean()
    # L2_03_041: Trade intensity 41
    tps = volume.rolling(41).count()
    out["L2_03_041"] = tps / tps.rolling(20).mean()
    # L2_03_042: Trade intensity 42
    tps = volume.rolling(42).count()
    out["L2_03_042"] = tps / tps.rolling(20).mean()
    # L2_03_043: Trade intensity 43
    tps = volume.rolling(43).count()
    out["L2_03_043"] = tps / tps.rolling(20).mean()
    # L2_03_044: Trade intensity 44
    tps = volume.rolling(44).count()
    out["L2_03_044"] = tps / tps.rolling(20).mean()
    # L2_03_045: Trade intensity 45
    tps = volume.rolling(45).count()
    out["L2_03_045"] = tps / tps.rolling(20).mean()
    # L2_03_046: Trade intensity 46
    tps = volume.rolling(46).count()
    out["L2_03_046"] = tps / tps.rolling(20).mean()
    # L2_03_047: Trade intensity 47
    tps = volume.rolling(47).count()
    out["L2_03_047"] = tps / tps.rolling(20).mean()
    # L2_03_048: Trade intensity 48
    tps = volume.rolling(48).count()
    out["L2_03_048"] = tps / tps.rolling(20).mean()
    # L2_03_049: Trade intensity 49
    tps = volume.rolling(49).count()
    out["L2_03_049"] = tps / tps.rolling(20).mean()
    # L2_03_050: Trade intensity 50
    tps = volume.rolling(50).count()
    out["L2_03_050"] = tps / tps.rolling(20).mean()
    # L2_03_051: Trade intensity 51
    tps = volume.rolling(51).count()
    out["L2_03_051"] = tps / tps.rolling(20).mean()
    # L2_03_052: Trade intensity 52
    tps = volume.rolling(52).count()
    out["L2_03_052"] = tps / tps.rolling(20).mean()
    # L2_03_053: Trade intensity 53
    tps = volume.rolling(53).count()
    out["L2_03_053"] = tps / tps.rolling(20).mean()
    # L2_03_054: Trade intensity 54
    tps = volume.rolling(54).count()
    out["L2_03_054"] = tps / tps.rolling(20).mean()
    # L2_03_055: Trade intensity 55
    tps = volume.rolling(55).count()
    out["L2_03_055"] = tps / tps.rolling(20).mean()
    # L2_03_056: Trade intensity 56
    tps = volume.rolling(56).count()
    out["L2_03_056"] = tps / tps.rolling(20).mean()
    # L2_03_057: Trade intensity 57
    tps = volume.rolling(57).count()
    out["L2_03_057"] = tps / tps.rolling(20).mean()
    # L2_03_058: Trade intensity 58
    tps = volume.rolling(58).count()
    out["L2_03_058"] = tps / tps.rolling(20).mean()
    # L2_03_059: Trade intensity 59
    tps = volume.rolling(59).count()
    out["L2_03_059"] = tps / tps.rolling(20).mean()
    # L2_03_060: Trade intensity 60
    tps = volume.rolling(60).count()
    out["L2_03_060"] = tps / tps.rolling(20).mean()
    # L2_03_061: Trade intensity 61
    tps = volume.rolling(61).count()
    out["L2_03_061"] = tps / tps.rolling(20).mean()
    # L2_03_062: Trade intensity 62
    tps = volume.rolling(62).count()
    out["L2_03_062"] = tps / tps.rolling(20).mean()
    # L2_03_063: Trade intensity 63
    tps = volume.rolling(63).count()
    out["L2_03_063"] = tps / tps.rolling(20).mean()
    # L2_03_064: Trade intensity 64
    tps = volume.rolling(64).count()
    out["L2_03_064"] = tps / tps.rolling(20).mean()
    # L2_03_065: Trade intensity 65
    tps = volume.rolling(65).count()
    out["L2_03_065"] = tps / tps.rolling(20).mean()
    # L2_03_066: Trade intensity 66
    tps = volume.rolling(66).count()
    out["L2_03_066"] = tps / tps.rolling(20).mean()
    # L2_03_067: Trade intensity 67
    tps = volume.rolling(67).count()
    out["L2_03_067"] = tps / tps.rolling(20).mean()
    # L2_03_068: Trade intensity 68
    tps = volume.rolling(68).count()
    out["L2_03_068"] = tps / tps.rolling(20).mean()
    # L2_03_069: Trade intensity 69
    tps = volume.rolling(69).count()
    out["L2_03_069"] = tps / tps.rolling(20).mean()
    # L2_03_070: Trade intensity 70
    tps = volume.rolling(70).count()
    out["L2_03_070"] = tps / tps.rolling(20).mean()
    # L2_03_071: Trade intensity 71
    tps = volume.rolling(71).count()
    out["L2_03_071"] = tps / tps.rolling(20).mean()
    # L2_03_072: Trade intensity 72
    tps = volume.rolling(72).count()
    out["L2_03_072"] = tps / tps.rolling(20).mean()
    # L2_03_073: Trade intensity 73
    tps = volume.rolling(73).count()
    out["L2_03_073"] = tps / tps.rolling(20).mean()
    # L2_03_074: Trade intensity 74
    tps = volume.rolling(74).count()
    out["L2_03_074"] = tps / tps.rolling(20).mean()
    # L2_03_075: Trade intensity 75
    tps = volume.rolling(75).count()
    out["L2_03_075"] = tps / tps.rolling(20).mean()
    # L2_03_076: Trade intensity 76
    tps = volume.rolling(76).count()
    out["L2_03_076"] = tps / tps.rolling(20).mean()
    # L2_03_077: Trade intensity 77
    tps = volume.rolling(77).count()
    out["L2_03_077"] = tps / tps.rolling(20).mean()
    # L2_03_078: Trade intensity 78
    tps = volume.rolling(78).count()
    out["L2_03_078"] = tps / tps.rolling(20).mean()
    # L2_03_079: Trade intensity 79
    tps = volume.rolling(79).count()
    out["L2_03_079"] = tps / tps.rolling(20).mean()
    # L2_03_080: Trade intensity 80
    tps = volume.rolling(80).count()
    out["L2_03_080"] = tps / tps.rolling(20).mean()
    # L2_03_081: Trade intensity 81
    tps = volume.rolling(81).count()
    out["L2_03_081"] = tps / tps.rolling(20).mean()
    # L2_03_082: Trade intensity 82
    tps = volume.rolling(82).count()
    out["L2_03_082"] = tps / tps.rolling(20).mean()
    # L2_03_083: Trade intensity 83
    tps = volume.rolling(83).count()
    out["L2_03_083"] = tps / tps.rolling(20).mean()
    # L2_03_084: Trade intensity 84
    tps = volume.rolling(84).count()
    out["L2_03_084"] = tps / tps.rolling(20).mean()
    # L2_03_085: Trade intensity 85
    tps = volume.rolling(85).count()
    out["L2_03_085"] = tps / tps.rolling(20).mean()
    # L2_03_086: Trade intensity 86
    tps = volume.rolling(86).count()
    out["L2_03_086"] = tps / tps.rolling(20).mean()
    # L2_03_087: Trade intensity 87
    tps = volume.rolling(87).count()
    out["L2_03_087"] = tps / tps.rolling(20).mean()
    # L2_03_088: Trade intensity 88
    tps = volume.rolling(88).count()
    out["L2_03_088"] = tps / tps.rolling(20).mean()
    # L2_03_089: Trade intensity 89
    tps = volume.rolling(89).count()
    out["L2_03_089"] = tps / tps.rolling(20).mean()
    # L2_03_090: Trade intensity 90
    tps = volume.rolling(90).count()
    out["L2_03_090"] = tps / tps.rolling(20).mean()
    # L2_03_091: Trade intensity 91
    tps = volume.rolling(91).count()
    out["L2_03_091"] = tps / tps.rolling(20).mean()
    # L2_03_092: Trade intensity 92
    tps = volume.rolling(92).count()
    out["L2_03_092"] = tps / tps.rolling(20).mean()
    # L2_03_093: Trade intensity 93
    tps = volume.rolling(93).count()
    out["L2_03_093"] = tps / tps.rolling(20).mean()
    # L2_03_094: Trade intensity 94
    tps = volume.rolling(94).count()
    out["L2_03_094"] = tps / tps.rolling(20).mean()
    # L2_03_095: Trade intensity 95
    tps = volume.rolling(95).count()
    out["L2_03_095"] = tps / tps.rolling(20).mean()
    # L2_03_096: Trade intensity 96
    tps = volume.rolling(96).count()
    out["L2_03_096"] = tps / tps.rolling(20).mean()
    # L2_03_097: Trade intensity 97
    tps = volume.rolling(97).count()
    out["L2_03_097"] = tps / tps.rolling(20).mean()
    # L2_03_098: Trade intensity 98
    tps = volume.rolling(98).count()
    out["L2_03_098"] = tps / tps.rolling(20).mean()
    # L2_03_099: Trade intensity 99
    tps = volume.rolling(99).count()
    out["L2_03_099"] = tps / tps.rolling(20).mean()
    # L2_03_100: Trade intensity 100
    tps = volume.rolling(100).count()
    out["L2_03_100"] = tps / tps.rolling(20).mean()

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
