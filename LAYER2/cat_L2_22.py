"""
Commodity Channel Index
Category ID: L2_22
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_22(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Commodity Channel Index features"""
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
    
    # L2_22_001: CCI 1
    tp = (high + low + close) / 3
    ma = tp.rolling(1).mean()
    smd = tp.rolling(1).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_001"] = cci
    # L2_22_002: CCI 2
    tp = (high + low + close) / 3
    ma = tp.rolling(2).mean()
    smd = tp.rolling(2).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_002"] = cci
    # L2_22_003: CCI 3
    tp = (high + low + close) / 3
    ma = tp.rolling(3).mean()
    smd = tp.rolling(3).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_003"] = cci
    # L2_22_004: CCI 4
    tp = (high + low + close) / 3
    ma = tp.rolling(4).mean()
    smd = tp.rolling(4).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_004"] = cci
    # L2_22_005: CCI 5
    tp = (high + low + close) / 3
    ma = tp.rolling(5).mean()
    smd = tp.rolling(5).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_005"] = cci
    # L2_22_006: CCI 6
    tp = (high + low + close) / 3
    ma = tp.rolling(6).mean()
    smd = tp.rolling(6).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_006"] = cci
    # L2_22_007: CCI 7
    tp = (high + low + close) / 3
    ma = tp.rolling(7).mean()
    smd = tp.rolling(7).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_007"] = cci
    # L2_22_008: CCI 8
    tp = (high + low + close) / 3
    ma = tp.rolling(8).mean()
    smd = tp.rolling(8).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_008"] = cci
    # L2_22_009: CCI 9
    tp = (high + low + close) / 3
    ma = tp.rolling(9).mean()
    smd = tp.rolling(9).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_009"] = cci
    # L2_22_010: CCI 10
    tp = (high + low + close) / 3
    ma = tp.rolling(10).mean()
    smd = tp.rolling(10).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_010"] = cci
    # L2_22_011: CCI 11
    tp = (high + low + close) / 3
    ma = tp.rolling(11).mean()
    smd = tp.rolling(11).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_011"] = cci
    # L2_22_012: CCI 12
    tp = (high + low + close) / 3
    ma = tp.rolling(12).mean()
    smd = tp.rolling(12).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_012"] = cci
    # L2_22_013: CCI 13
    tp = (high + low + close) / 3
    ma = tp.rolling(13).mean()
    smd = tp.rolling(13).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_013"] = cci
    # L2_22_014: CCI 14
    tp = (high + low + close) / 3
    ma = tp.rolling(14).mean()
    smd = tp.rolling(14).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_014"] = cci
    # L2_22_015: CCI 15
    tp = (high + low + close) / 3
    ma = tp.rolling(15).mean()
    smd = tp.rolling(15).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_015"] = cci
    # L2_22_016: CCI 16
    tp = (high + low + close) / 3
    ma = tp.rolling(16).mean()
    smd = tp.rolling(16).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_016"] = cci
    # L2_22_017: CCI 17
    tp = (high + low + close) / 3
    ma = tp.rolling(17).mean()
    smd = tp.rolling(17).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_017"] = cci
    # L2_22_018: CCI 18
    tp = (high + low + close) / 3
    ma = tp.rolling(18).mean()
    smd = tp.rolling(18).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_018"] = cci
    # L2_22_019: CCI 19
    tp = (high + low + close) / 3
    ma = tp.rolling(19).mean()
    smd = tp.rolling(19).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_019"] = cci
    # L2_22_020: CCI 20
    tp = (high + low + close) / 3
    ma = tp.rolling(20).mean()
    smd = tp.rolling(20).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_020"] = cci
    # L2_22_021: CCI 21
    tp = (high + low + close) / 3
    ma = tp.rolling(21).mean()
    smd = tp.rolling(21).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_021"] = cci
    # L2_22_022: CCI 22
    tp = (high + low + close) / 3
    ma = tp.rolling(22).mean()
    smd = tp.rolling(22).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_022"] = cci
    # L2_22_023: CCI 23
    tp = (high + low + close) / 3
    ma = tp.rolling(23).mean()
    smd = tp.rolling(23).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_023"] = cci
    # L2_22_024: CCI 24
    tp = (high + low + close) / 3
    ma = tp.rolling(24).mean()
    smd = tp.rolling(24).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_024"] = cci
    # L2_22_025: CCI 25
    tp = (high + low + close) / 3
    ma = tp.rolling(25).mean()
    smd = tp.rolling(25).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_025"] = cci
    # L2_22_026: CCI 26
    tp = (high + low + close) / 3
    ma = tp.rolling(26).mean()
    smd = tp.rolling(26).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_026"] = cci
    # L2_22_027: CCI 27
    tp = (high + low + close) / 3
    ma = tp.rolling(27).mean()
    smd = tp.rolling(27).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_027"] = cci
    # L2_22_028: CCI 28
    tp = (high + low + close) / 3
    ma = tp.rolling(28).mean()
    smd = tp.rolling(28).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_028"] = cci
    # L2_22_029: CCI 29
    tp = (high + low + close) / 3
    ma = tp.rolling(29).mean()
    smd = tp.rolling(29).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_029"] = cci
    # L2_22_030: CCI 30
    tp = (high + low + close) / 3
    ma = tp.rolling(30).mean()
    smd = tp.rolling(30).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_030"] = cci
    # L2_22_031: CCI 31
    tp = (high + low + close) / 3
    ma = tp.rolling(31).mean()
    smd = tp.rolling(31).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_031"] = cci
    # L2_22_032: CCI 32
    tp = (high + low + close) / 3
    ma = tp.rolling(32).mean()
    smd = tp.rolling(32).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_032"] = cci
    # L2_22_033: CCI 33
    tp = (high + low + close) / 3
    ma = tp.rolling(33).mean()
    smd = tp.rolling(33).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_033"] = cci
    # L2_22_034: CCI 34
    tp = (high + low + close) / 3
    ma = tp.rolling(34).mean()
    smd = tp.rolling(34).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_034"] = cci
    # L2_22_035: CCI 35
    tp = (high + low + close) / 3
    ma = tp.rolling(35).mean()
    smd = tp.rolling(35).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_035"] = cci
    # L2_22_036: CCI 36
    tp = (high + low + close) / 3
    ma = tp.rolling(36).mean()
    smd = tp.rolling(36).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_036"] = cci
    # L2_22_037: CCI 37
    tp = (high + low + close) / 3
    ma = tp.rolling(37).mean()
    smd = tp.rolling(37).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_037"] = cci
    # L2_22_038: CCI 38
    tp = (high + low + close) / 3
    ma = tp.rolling(38).mean()
    smd = tp.rolling(38).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_038"] = cci
    # L2_22_039: CCI 39
    tp = (high + low + close) / 3
    ma = tp.rolling(39).mean()
    smd = tp.rolling(39).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_039"] = cci
    # L2_22_040: CCI 40
    tp = (high + low + close) / 3
    ma = tp.rolling(40).mean()
    smd = tp.rolling(40).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_040"] = cci
    # L2_22_041: CCI 41
    tp = (high + low + close) / 3
    ma = tp.rolling(41).mean()
    smd = tp.rolling(41).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_041"] = cci
    # L2_22_042: CCI 42
    tp = (high + low + close) / 3
    ma = tp.rolling(42).mean()
    smd = tp.rolling(42).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_042"] = cci
    # L2_22_043: CCI 43
    tp = (high + low + close) / 3
    ma = tp.rolling(43).mean()
    smd = tp.rolling(43).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_043"] = cci
    # L2_22_044: CCI 44
    tp = (high + low + close) / 3
    ma = tp.rolling(44).mean()
    smd = tp.rolling(44).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_044"] = cci
    # L2_22_045: CCI 45
    tp = (high + low + close) / 3
    ma = tp.rolling(45).mean()
    smd = tp.rolling(45).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_045"] = cci
    # L2_22_046: CCI 46
    tp = (high + low + close) / 3
    ma = tp.rolling(46).mean()
    smd = tp.rolling(46).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_046"] = cci
    # L2_22_047: CCI 47
    tp = (high + low + close) / 3
    ma = tp.rolling(47).mean()
    smd = tp.rolling(47).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_047"] = cci
    # L2_22_048: CCI 48
    tp = (high + low + close) / 3
    ma = tp.rolling(48).mean()
    smd = tp.rolling(48).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_048"] = cci
    # L2_22_049: CCI 49
    tp = (high + low + close) / 3
    ma = tp.rolling(49).mean()
    smd = tp.rolling(49).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_049"] = cci
    # L2_22_050: CCI 50
    tp = (high + low + close) / 3
    ma = tp.rolling(50).mean()
    smd = tp.rolling(50).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_050"] = cci
    # L2_22_051: CCI 51
    tp = (high + low + close) / 3
    ma = tp.rolling(51).mean()
    smd = tp.rolling(51).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_051"] = cci
    # L2_22_052: CCI 52
    tp = (high + low + close) / 3
    ma = tp.rolling(52).mean()
    smd = tp.rolling(52).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_052"] = cci
    # L2_22_053: CCI 53
    tp = (high + low + close) / 3
    ma = tp.rolling(53).mean()
    smd = tp.rolling(53).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_053"] = cci
    # L2_22_054: CCI 54
    tp = (high + low + close) / 3
    ma = tp.rolling(54).mean()
    smd = tp.rolling(54).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_054"] = cci
    # L2_22_055: CCI 55
    tp = (high + low + close) / 3
    ma = tp.rolling(55).mean()
    smd = tp.rolling(55).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_055"] = cci
    # L2_22_056: CCI 56
    tp = (high + low + close) / 3
    ma = tp.rolling(56).mean()
    smd = tp.rolling(56).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_056"] = cci
    # L2_22_057: CCI 57
    tp = (high + low + close) / 3
    ma = tp.rolling(57).mean()
    smd = tp.rolling(57).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_057"] = cci
    # L2_22_058: CCI 58
    tp = (high + low + close) / 3
    ma = tp.rolling(58).mean()
    smd = tp.rolling(58).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_058"] = cci
    # L2_22_059: CCI 59
    tp = (high + low + close) / 3
    ma = tp.rolling(59).mean()
    smd = tp.rolling(59).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_059"] = cci
    # L2_22_060: CCI 60
    tp = (high + low + close) / 3
    ma = tp.rolling(60).mean()
    smd = tp.rolling(60).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_060"] = cci
    # L2_22_061: CCI 61
    tp = (high + low + close) / 3
    ma = tp.rolling(61).mean()
    smd = tp.rolling(61).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_061"] = cci
    # L2_22_062: CCI 62
    tp = (high + low + close) / 3
    ma = tp.rolling(62).mean()
    smd = tp.rolling(62).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_062"] = cci
    # L2_22_063: CCI 63
    tp = (high + low + close) / 3
    ma = tp.rolling(63).mean()
    smd = tp.rolling(63).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_063"] = cci
    # L2_22_064: CCI 64
    tp = (high + low + close) / 3
    ma = tp.rolling(64).mean()
    smd = tp.rolling(64).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_064"] = cci
    # L2_22_065: CCI 65
    tp = (high + low + close) / 3
    ma = tp.rolling(65).mean()
    smd = tp.rolling(65).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_065"] = cci
    # L2_22_066: CCI 66
    tp = (high + low + close) / 3
    ma = tp.rolling(66).mean()
    smd = tp.rolling(66).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_066"] = cci
    # L2_22_067: CCI 67
    tp = (high + low + close) / 3
    ma = tp.rolling(67).mean()
    smd = tp.rolling(67).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_067"] = cci
    # L2_22_068: CCI 68
    tp = (high + low + close) / 3
    ma = tp.rolling(68).mean()
    smd = tp.rolling(68).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_068"] = cci
    # L2_22_069: CCI 69
    tp = (high + low + close) / 3
    ma = tp.rolling(69).mean()
    smd = tp.rolling(69).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_069"] = cci
    # L2_22_070: CCI 70
    tp = (high + low + close) / 3
    ma = tp.rolling(70).mean()
    smd = tp.rolling(70).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_070"] = cci
    # L2_22_071: CCI 71
    tp = (high + low + close) / 3
    ma = tp.rolling(71).mean()
    smd = tp.rolling(71).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_071"] = cci
    # L2_22_072: CCI 72
    tp = (high + low + close) / 3
    ma = tp.rolling(72).mean()
    smd = tp.rolling(72).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_072"] = cci
    # L2_22_073: CCI 73
    tp = (high + low + close) / 3
    ma = tp.rolling(73).mean()
    smd = tp.rolling(73).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_073"] = cci
    # L2_22_074: CCI 74
    tp = (high + low + close) / 3
    ma = tp.rolling(74).mean()
    smd = tp.rolling(74).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_074"] = cci
    # L2_22_075: CCI 75
    tp = (high + low + close) / 3
    ma = tp.rolling(75).mean()
    smd = tp.rolling(75).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_075"] = cci
    # L2_22_076: CCI 76
    tp = (high + low + close) / 3
    ma = tp.rolling(76).mean()
    smd = tp.rolling(76).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_076"] = cci
    # L2_22_077: CCI 77
    tp = (high + low + close) / 3
    ma = tp.rolling(77).mean()
    smd = tp.rolling(77).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_077"] = cci
    # L2_22_078: CCI 78
    tp = (high + low + close) / 3
    ma = tp.rolling(78).mean()
    smd = tp.rolling(78).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_078"] = cci
    # L2_22_079: CCI 79
    tp = (high + low + close) / 3
    ma = tp.rolling(79).mean()
    smd = tp.rolling(79).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_079"] = cci
    # L2_22_080: CCI 80
    tp = (high + low + close) / 3
    ma = tp.rolling(80).mean()
    smd = tp.rolling(80).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_080"] = cci
    # L2_22_081: CCI 81
    tp = (high + low + close) / 3
    ma = tp.rolling(81).mean()
    smd = tp.rolling(81).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_081"] = cci
    # L2_22_082: CCI 82
    tp = (high + low + close) / 3
    ma = tp.rolling(82).mean()
    smd = tp.rolling(82).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_082"] = cci
    # L2_22_083: CCI 83
    tp = (high + low + close) / 3
    ma = tp.rolling(83).mean()
    smd = tp.rolling(83).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_083"] = cci
    # L2_22_084: CCI 84
    tp = (high + low + close) / 3
    ma = tp.rolling(84).mean()
    smd = tp.rolling(84).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_084"] = cci
    # L2_22_085: CCI 85
    tp = (high + low + close) / 3
    ma = tp.rolling(85).mean()
    smd = tp.rolling(85).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_085"] = cci
    # L2_22_086: CCI 86
    tp = (high + low + close) / 3
    ma = tp.rolling(86).mean()
    smd = tp.rolling(86).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_086"] = cci
    # L2_22_087: CCI 87
    tp = (high + low + close) / 3
    ma = tp.rolling(87).mean()
    smd = tp.rolling(87).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_087"] = cci
    # L2_22_088: CCI 88
    tp = (high + low + close) / 3
    ma = tp.rolling(88).mean()
    smd = tp.rolling(88).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_088"] = cci
    # L2_22_089: CCI 89
    tp = (high + low + close) / 3
    ma = tp.rolling(89).mean()
    smd = tp.rolling(89).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_089"] = cci
    # L2_22_090: CCI 90
    tp = (high + low + close) / 3
    ma = tp.rolling(90).mean()
    smd = tp.rolling(90).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_090"] = cci
    # L2_22_091: CCI 91
    tp = (high + low + close) / 3
    ma = tp.rolling(91).mean()
    smd = tp.rolling(91).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_091"] = cci
    # L2_22_092: CCI 92
    tp = (high + low + close) / 3
    ma = tp.rolling(92).mean()
    smd = tp.rolling(92).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_092"] = cci
    # L2_22_093: CCI 93
    tp = (high + low + close) / 3
    ma = tp.rolling(93).mean()
    smd = tp.rolling(93).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_093"] = cci
    # L2_22_094: CCI 94
    tp = (high + low + close) / 3
    ma = tp.rolling(94).mean()
    smd = tp.rolling(94).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_094"] = cci
    # L2_22_095: CCI 95
    tp = (high + low + close) / 3
    ma = tp.rolling(95).mean()
    smd = tp.rolling(95).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_095"] = cci
    # L2_22_096: CCI 96
    tp = (high + low + close) / 3
    ma = tp.rolling(96).mean()
    smd = tp.rolling(96).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_096"] = cci
    # L2_22_097: CCI 97
    tp = (high + low + close) / 3
    ma = tp.rolling(97).mean()
    smd = tp.rolling(97).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_097"] = cci
    # L2_22_098: CCI 98
    tp = (high + low + close) / 3
    ma = tp.rolling(98).mean()
    smd = tp.rolling(98).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_098"] = cci
    # L2_22_099: CCI 99
    tp = (high + low + close) / 3
    ma = tp.rolling(99).mean()
    smd = tp.rolling(99).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_099"] = cci
    # L2_22_100: CCI 100
    tp = (high + low + close) / 3
    ma = tp.rolling(100).mean()
    smd = tp.rolling(100).std()
    cci = (tp - ma) / (0.015 * smd + EPS)
    out["L2_22_100"] = cci

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
