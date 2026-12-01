"""
Volume-Price Correlation
Category ID: L2_10
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_10(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Volume-Price Correlation features"""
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
    
    # L2_10_001: Volume-price correlation 1
    corr = close.pct_change(1).rolling(1).corr(volume.pct_change(1))
    out["L2_10_001"] = corr
    # L2_10_002: Volume-price correlation 2
    corr = close.pct_change(1).rolling(2).corr(volume.pct_change(1))
    out["L2_10_002"] = corr
    # L2_10_003: Volume-price correlation 3
    corr = close.pct_change(1).rolling(3).corr(volume.pct_change(1))
    out["L2_10_003"] = corr
    # L2_10_004: Volume-price correlation 4
    corr = close.pct_change(1).rolling(4).corr(volume.pct_change(1))
    out["L2_10_004"] = corr
    # L2_10_005: Volume-price correlation 5
    corr = close.pct_change(1).rolling(5).corr(volume.pct_change(1))
    out["L2_10_005"] = corr
    # L2_10_006: Volume-price correlation 6
    corr = close.pct_change(1).rolling(6).corr(volume.pct_change(1))
    out["L2_10_006"] = corr
    # L2_10_007: Volume-price correlation 7
    corr = close.pct_change(1).rolling(7).corr(volume.pct_change(1))
    out["L2_10_007"] = corr
    # L2_10_008: Volume-price correlation 8
    corr = close.pct_change(1).rolling(8).corr(volume.pct_change(1))
    out["L2_10_008"] = corr
    # L2_10_009: Volume-price correlation 9
    corr = close.pct_change(1).rolling(9).corr(volume.pct_change(1))
    out["L2_10_009"] = corr
    # L2_10_010: Volume-price correlation 10
    corr = close.pct_change(1).rolling(10).corr(volume.pct_change(1))
    out["L2_10_010"] = corr
    # L2_10_011: Volume-price correlation 11
    corr = close.pct_change(1).rolling(11).corr(volume.pct_change(1))
    out["L2_10_011"] = corr
    # L2_10_012: Volume-price correlation 12
    corr = close.pct_change(1).rolling(12).corr(volume.pct_change(1))
    out["L2_10_012"] = corr
    # L2_10_013: Volume-price correlation 13
    corr = close.pct_change(1).rolling(13).corr(volume.pct_change(1))
    out["L2_10_013"] = corr
    # L2_10_014: Volume-price correlation 14
    corr = close.pct_change(1).rolling(14).corr(volume.pct_change(1))
    out["L2_10_014"] = corr
    # L2_10_015: Volume-price correlation 15
    corr = close.pct_change(1).rolling(15).corr(volume.pct_change(1))
    out["L2_10_015"] = corr
    # L2_10_016: Volume-price correlation 16
    corr = close.pct_change(1).rolling(16).corr(volume.pct_change(1))
    out["L2_10_016"] = corr
    # L2_10_017: Volume-price correlation 17
    corr = close.pct_change(1).rolling(17).corr(volume.pct_change(1))
    out["L2_10_017"] = corr
    # L2_10_018: Volume-price correlation 18
    corr = close.pct_change(1).rolling(18).corr(volume.pct_change(1))
    out["L2_10_018"] = corr
    # L2_10_019: Volume-price correlation 19
    corr = close.pct_change(1).rolling(19).corr(volume.pct_change(1))
    out["L2_10_019"] = corr
    # L2_10_020: Volume-price correlation 20
    corr = close.pct_change(1).rolling(20).corr(volume.pct_change(1))
    out["L2_10_020"] = corr
    # L2_10_021: Volume-price correlation 21
    corr = close.pct_change(1).rolling(21).corr(volume.pct_change(1))
    out["L2_10_021"] = corr
    # L2_10_022: Volume-price correlation 22
    corr = close.pct_change(1).rolling(22).corr(volume.pct_change(1))
    out["L2_10_022"] = corr
    # L2_10_023: Volume-price correlation 23
    corr = close.pct_change(1).rolling(23).corr(volume.pct_change(1))
    out["L2_10_023"] = corr
    # L2_10_024: Volume-price correlation 24
    corr = close.pct_change(1).rolling(24).corr(volume.pct_change(1))
    out["L2_10_024"] = corr
    # L2_10_025: Volume-price correlation 25
    corr = close.pct_change(1).rolling(25).corr(volume.pct_change(1))
    out["L2_10_025"] = corr
    # L2_10_026: Volume-price correlation 26
    corr = close.pct_change(1).rolling(26).corr(volume.pct_change(1))
    out["L2_10_026"] = corr
    # L2_10_027: Volume-price correlation 27
    corr = close.pct_change(1).rolling(27).corr(volume.pct_change(1))
    out["L2_10_027"] = corr
    # L2_10_028: Volume-price correlation 28
    corr = close.pct_change(1).rolling(28).corr(volume.pct_change(1))
    out["L2_10_028"] = corr
    # L2_10_029: Volume-price correlation 29
    corr = close.pct_change(1).rolling(29).corr(volume.pct_change(1))
    out["L2_10_029"] = corr
    # L2_10_030: Volume-price correlation 30
    corr = close.pct_change(1).rolling(30).corr(volume.pct_change(1))
    out["L2_10_030"] = corr
    # L2_10_031: Volume-price correlation 31
    corr = close.pct_change(1).rolling(31).corr(volume.pct_change(1))
    out["L2_10_031"] = corr
    # L2_10_032: Volume-price correlation 32
    corr = close.pct_change(1).rolling(32).corr(volume.pct_change(1))
    out["L2_10_032"] = corr
    # L2_10_033: Volume-price correlation 33
    corr = close.pct_change(1).rolling(33).corr(volume.pct_change(1))
    out["L2_10_033"] = corr
    # L2_10_034: Volume-price correlation 34
    corr = close.pct_change(1).rolling(34).corr(volume.pct_change(1))
    out["L2_10_034"] = corr
    # L2_10_035: Volume-price correlation 35
    corr = close.pct_change(1).rolling(35).corr(volume.pct_change(1))
    out["L2_10_035"] = corr
    # L2_10_036: Volume-price correlation 36
    corr = close.pct_change(1).rolling(36).corr(volume.pct_change(1))
    out["L2_10_036"] = corr
    # L2_10_037: Volume-price correlation 37
    corr = close.pct_change(1).rolling(37).corr(volume.pct_change(1))
    out["L2_10_037"] = corr
    # L2_10_038: Volume-price correlation 38
    corr = close.pct_change(1).rolling(38).corr(volume.pct_change(1))
    out["L2_10_038"] = corr
    # L2_10_039: Volume-price correlation 39
    corr = close.pct_change(1).rolling(39).corr(volume.pct_change(1))
    out["L2_10_039"] = corr
    # L2_10_040: Volume-price correlation 40
    corr = close.pct_change(1).rolling(40).corr(volume.pct_change(1))
    out["L2_10_040"] = corr
    # L2_10_041: Volume-price correlation 41
    corr = close.pct_change(1).rolling(41).corr(volume.pct_change(1))
    out["L2_10_041"] = corr
    # L2_10_042: Volume-price correlation 42
    corr = close.pct_change(1).rolling(42).corr(volume.pct_change(1))
    out["L2_10_042"] = corr
    # L2_10_043: Volume-price correlation 43
    corr = close.pct_change(1).rolling(43).corr(volume.pct_change(1))
    out["L2_10_043"] = corr
    # L2_10_044: Volume-price correlation 44
    corr = close.pct_change(1).rolling(44).corr(volume.pct_change(1))
    out["L2_10_044"] = corr
    # L2_10_045: Volume-price correlation 45
    corr = close.pct_change(1).rolling(45).corr(volume.pct_change(1))
    out["L2_10_045"] = corr
    # L2_10_046: Volume-price correlation 46
    corr = close.pct_change(1).rolling(46).corr(volume.pct_change(1))
    out["L2_10_046"] = corr
    # L2_10_047: Volume-price correlation 47
    corr = close.pct_change(1).rolling(47).corr(volume.pct_change(1))
    out["L2_10_047"] = corr
    # L2_10_048: Volume-price correlation 48
    corr = close.pct_change(1).rolling(48).corr(volume.pct_change(1))
    out["L2_10_048"] = corr
    # L2_10_049: Volume-price correlation 49
    corr = close.pct_change(1).rolling(49).corr(volume.pct_change(1))
    out["L2_10_049"] = corr
    # L2_10_050: Volume-price correlation 50
    corr = close.pct_change(1).rolling(50).corr(volume.pct_change(1))
    out["L2_10_050"] = corr
    # L2_10_051: Volume-price correlation 51
    corr = close.pct_change(1).rolling(51).corr(volume.pct_change(1))
    out["L2_10_051"] = corr
    # L2_10_052: Volume-price correlation 52
    corr = close.pct_change(1).rolling(52).corr(volume.pct_change(1))
    out["L2_10_052"] = corr
    # L2_10_053: Volume-price correlation 53
    corr = close.pct_change(1).rolling(53).corr(volume.pct_change(1))
    out["L2_10_053"] = corr
    # L2_10_054: Volume-price correlation 54
    corr = close.pct_change(1).rolling(54).corr(volume.pct_change(1))
    out["L2_10_054"] = corr
    # L2_10_055: Volume-price correlation 55
    corr = close.pct_change(1).rolling(55).corr(volume.pct_change(1))
    out["L2_10_055"] = corr
    # L2_10_056: Volume-price correlation 56
    corr = close.pct_change(1).rolling(56).corr(volume.pct_change(1))
    out["L2_10_056"] = corr
    # L2_10_057: Volume-price correlation 57
    corr = close.pct_change(1).rolling(57).corr(volume.pct_change(1))
    out["L2_10_057"] = corr
    # L2_10_058: Volume-price correlation 58
    corr = close.pct_change(1).rolling(58).corr(volume.pct_change(1))
    out["L2_10_058"] = corr
    # L2_10_059: Volume-price correlation 59
    corr = close.pct_change(1).rolling(59).corr(volume.pct_change(1))
    out["L2_10_059"] = corr
    # L2_10_060: Volume-price correlation 60
    corr = close.pct_change(1).rolling(60).corr(volume.pct_change(1))
    out["L2_10_060"] = corr
    # L2_10_061: Volume-price correlation 61
    corr = close.pct_change(1).rolling(61).corr(volume.pct_change(1))
    out["L2_10_061"] = corr
    # L2_10_062: Volume-price correlation 62
    corr = close.pct_change(1).rolling(62).corr(volume.pct_change(1))
    out["L2_10_062"] = corr
    # L2_10_063: Volume-price correlation 63
    corr = close.pct_change(1).rolling(63).corr(volume.pct_change(1))
    out["L2_10_063"] = corr
    # L2_10_064: Volume-price correlation 64
    corr = close.pct_change(1).rolling(64).corr(volume.pct_change(1))
    out["L2_10_064"] = corr
    # L2_10_065: Volume-price correlation 65
    corr = close.pct_change(1).rolling(65).corr(volume.pct_change(1))
    out["L2_10_065"] = corr
    # L2_10_066: Volume-price correlation 66
    corr = close.pct_change(1).rolling(66).corr(volume.pct_change(1))
    out["L2_10_066"] = corr
    # L2_10_067: Volume-price correlation 67
    corr = close.pct_change(1).rolling(67).corr(volume.pct_change(1))
    out["L2_10_067"] = corr
    # L2_10_068: Volume-price correlation 68
    corr = close.pct_change(1).rolling(68).corr(volume.pct_change(1))
    out["L2_10_068"] = corr
    # L2_10_069: Volume-price correlation 69
    corr = close.pct_change(1).rolling(69).corr(volume.pct_change(1))
    out["L2_10_069"] = corr
    # L2_10_070: Volume-price correlation 70
    corr = close.pct_change(1).rolling(70).corr(volume.pct_change(1))
    out["L2_10_070"] = corr
    # L2_10_071: Volume-price correlation 71
    corr = close.pct_change(1).rolling(71).corr(volume.pct_change(1))
    out["L2_10_071"] = corr
    # L2_10_072: Volume-price correlation 72
    corr = close.pct_change(1).rolling(72).corr(volume.pct_change(1))
    out["L2_10_072"] = corr
    # L2_10_073: Volume-price correlation 73
    corr = close.pct_change(1).rolling(73).corr(volume.pct_change(1))
    out["L2_10_073"] = corr
    # L2_10_074: Volume-price correlation 74
    corr = close.pct_change(1).rolling(74).corr(volume.pct_change(1))
    out["L2_10_074"] = corr
    # L2_10_075: Volume-price correlation 75
    corr = close.pct_change(1).rolling(75).corr(volume.pct_change(1))
    out["L2_10_075"] = corr
    # L2_10_076: Volume-price correlation 76
    corr = close.pct_change(1).rolling(76).corr(volume.pct_change(1))
    out["L2_10_076"] = corr
    # L2_10_077: Volume-price correlation 77
    corr = close.pct_change(1).rolling(77).corr(volume.pct_change(1))
    out["L2_10_077"] = corr
    # L2_10_078: Volume-price correlation 78
    corr = close.pct_change(1).rolling(78).corr(volume.pct_change(1))
    out["L2_10_078"] = corr
    # L2_10_079: Volume-price correlation 79
    corr = close.pct_change(1).rolling(79).corr(volume.pct_change(1))
    out["L2_10_079"] = corr
    # L2_10_080: Volume-price correlation 80
    corr = close.pct_change(1).rolling(80).corr(volume.pct_change(1))
    out["L2_10_080"] = corr
    # L2_10_081: Volume-price correlation 81
    corr = close.pct_change(1).rolling(81).corr(volume.pct_change(1))
    out["L2_10_081"] = corr
    # L2_10_082: Volume-price correlation 82
    corr = close.pct_change(1).rolling(82).corr(volume.pct_change(1))
    out["L2_10_082"] = corr
    # L2_10_083: Volume-price correlation 83
    corr = close.pct_change(1).rolling(83).corr(volume.pct_change(1))
    out["L2_10_083"] = corr
    # L2_10_084: Volume-price correlation 84
    corr = close.pct_change(1).rolling(84).corr(volume.pct_change(1))
    out["L2_10_084"] = corr
    # L2_10_085: Volume-price correlation 85
    corr = close.pct_change(1).rolling(85).corr(volume.pct_change(1))
    out["L2_10_085"] = corr
    # L2_10_086: Volume-price correlation 86
    corr = close.pct_change(1).rolling(86).corr(volume.pct_change(1))
    out["L2_10_086"] = corr
    # L2_10_087: Volume-price correlation 87
    corr = close.pct_change(1).rolling(87).corr(volume.pct_change(1))
    out["L2_10_087"] = corr
    # L2_10_088: Volume-price correlation 88
    corr = close.pct_change(1).rolling(88).corr(volume.pct_change(1))
    out["L2_10_088"] = corr
    # L2_10_089: Volume-price correlation 89
    corr = close.pct_change(1).rolling(89).corr(volume.pct_change(1))
    out["L2_10_089"] = corr
    # L2_10_090: Volume-price correlation 90
    corr = close.pct_change(1).rolling(90).corr(volume.pct_change(1))
    out["L2_10_090"] = corr
    # L2_10_091: Volume-price correlation 91
    corr = close.pct_change(1).rolling(91).corr(volume.pct_change(1))
    out["L2_10_091"] = corr
    # L2_10_092: Volume-price correlation 92
    corr = close.pct_change(1).rolling(92).corr(volume.pct_change(1))
    out["L2_10_092"] = corr
    # L2_10_093: Volume-price correlation 93
    corr = close.pct_change(1).rolling(93).corr(volume.pct_change(1))
    out["L2_10_093"] = corr
    # L2_10_094: Volume-price correlation 94
    corr = close.pct_change(1).rolling(94).corr(volume.pct_change(1))
    out["L2_10_094"] = corr
    # L2_10_095: Volume-price correlation 95
    corr = close.pct_change(1).rolling(95).corr(volume.pct_change(1))
    out["L2_10_095"] = corr
    # L2_10_096: Volume-price correlation 96
    corr = close.pct_change(1).rolling(96).corr(volume.pct_change(1))
    out["L2_10_096"] = corr
    # L2_10_097: Volume-price correlation 97
    corr = close.pct_change(1).rolling(97).corr(volume.pct_change(1))
    out["L2_10_097"] = corr
    # L2_10_098: Volume-price correlation 98
    corr = close.pct_change(1).rolling(98).corr(volume.pct_change(1))
    out["L2_10_098"] = corr
    # L2_10_099: Volume-price correlation 99
    corr = close.pct_change(1).rolling(99).corr(volume.pct_change(1))
    out["L2_10_099"] = corr
    # L2_10_100: Volume-price correlation 100
    corr = close.pct_change(1).rolling(100).corr(volume.pct_change(1))
    out["L2_10_100"] = corr

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
