"""
Cumulative Volume Delta
Category ID: L2_26
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_26(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Cumulative Volume Delta features"""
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
    
    # L2_26_001: Cumulative delta 1
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(1).sum()
    out["L2_26_001"] = cum_delta
    # L2_26_002: Cumulative delta 2
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(2).sum()
    out["L2_26_002"] = cum_delta
    # L2_26_003: Cumulative delta 3
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(3).sum()
    out["L2_26_003"] = cum_delta
    # L2_26_004: Cumulative delta 4
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(4).sum()
    out["L2_26_004"] = cum_delta
    # L2_26_005: Cumulative delta 5
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(5).sum()
    out["L2_26_005"] = cum_delta
    # L2_26_006: Cumulative delta 6
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(6).sum()
    out["L2_26_006"] = cum_delta
    # L2_26_007: Cumulative delta 7
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(7).sum()
    out["L2_26_007"] = cum_delta
    # L2_26_008: Cumulative delta 8
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(8).sum()
    out["L2_26_008"] = cum_delta
    # L2_26_009: Cumulative delta 9
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(9).sum()
    out["L2_26_009"] = cum_delta
    # L2_26_010: Cumulative delta 10
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(10).sum()
    out["L2_26_010"] = cum_delta
    # L2_26_011: Cumulative delta 11
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(11).sum()
    out["L2_26_011"] = cum_delta
    # L2_26_012: Cumulative delta 12
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(12).sum()
    out["L2_26_012"] = cum_delta
    # L2_26_013: Cumulative delta 13
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(13).sum()
    out["L2_26_013"] = cum_delta
    # L2_26_014: Cumulative delta 14
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(14).sum()
    out["L2_26_014"] = cum_delta
    # L2_26_015: Cumulative delta 15
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(15).sum()
    out["L2_26_015"] = cum_delta
    # L2_26_016: Cumulative delta 16
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(16).sum()
    out["L2_26_016"] = cum_delta
    # L2_26_017: Cumulative delta 17
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(17).sum()
    out["L2_26_017"] = cum_delta
    # L2_26_018: Cumulative delta 18
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(18).sum()
    out["L2_26_018"] = cum_delta
    # L2_26_019: Cumulative delta 19
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(19).sum()
    out["L2_26_019"] = cum_delta
    # L2_26_020: Cumulative delta 20
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(20).sum()
    out["L2_26_020"] = cum_delta
    # L2_26_021: Cumulative delta 21
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(21).sum()
    out["L2_26_021"] = cum_delta
    # L2_26_022: Cumulative delta 22
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(22).sum()
    out["L2_26_022"] = cum_delta
    # L2_26_023: Cumulative delta 23
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(23).sum()
    out["L2_26_023"] = cum_delta
    # L2_26_024: Cumulative delta 24
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(24).sum()
    out["L2_26_024"] = cum_delta
    # L2_26_025: Cumulative delta 25
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(25).sum()
    out["L2_26_025"] = cum_delta
    # L2_26_026: Cumulative delta 26
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(26).sum()
    out["L2_26_026"] = cum_delta
    # L2_26_027: Cumulative delta 27
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(27).sum()
    out["L2_26_027"] = cum_delta
    # L2_26_028: Cumulative delta 28
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(28).sum()
    out["L2_26_028"] = cum_delta
    # L2_26_029: Cumulative delta 29
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(29).sum()
    out["L2_26_029"] = cum_delta
    # L2_26_030: Cumulative delta 30
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(30).sum()
    out["L2_26_030"] = cum_delta
    # L2_26_031: Cumulative delta 31
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(31).sum()
    out["L2_26_031"] = cum_delta
    # L2_26_032: Cumulative delta 32
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(32).sum()
    out["L2_26_032"] = cum_delta
    # L2_26_033: Cumulative delta 33
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(33).sum()
    out["L2_26_033"] = cum_delta
    # L2_26_034: Cumulative delta 34
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(34).sum()
    out["L2_26_034"] = cum_delta
    # L2_26_035: Cumulative delta 35
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(35).sum()
    out["L2_26_035"] = cum_delta
    # L2_26_036: Cumulative delta 36
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(36).sum()
    out["L2_26_036"] = cum_delta
    # L2_26_037: Cumulative delta 37
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(37).sum()
    out["L2_26_037"] = cum_delta
    # L2_26_038: Cumulative delta 38
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(38).sum()
    out["L2_26_038"] = cum_delta
    # L2_26_039: Cumulative delta 39
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(39).sum()
    out["L2_26_039"] = cum_delta
    # L2_26_040: Cumulative delta 40
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(40).sum()
    out["L2_26_040"] = cum_delta
    # L2_26_041: Cumulative delta 41
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(41).sum()
    out["L2_26_041"] = cum_delta
    # L2_26_042: Cumulative delta 42
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(42).sum()
    out["L2_26_042"] = cum_delta
    # L2_26_043: Cumulative delta 43
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(43).sum()
    out["L2_26_043"] = cum_delta
    # L2_26_044: Cumulative delta 44
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(44).sum()
    out["L2_26_044"] = cum_delta
    # L2_26_045: Cumulative delta 45
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(45).sum()
    out["L2_26_045"] = cum_delta
    # L2_26_046: Cumulative delta 46
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(46).sum()
    out["L2_26_046"] = cum_delta
    # L2_26_047: Cumulative delta 47
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(47).sum()
    out["L2_26_047"] = cum_delta
    # L2_26_048: Cumulative delta 48
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(48).sum()
    out["L2_26_048"] = cum_delta
    # L2_26_049: Cumulative delta 49
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(49).sum()
    out["L2_26_049"] = cum_delta
    # L2_26_050: Cumulative delta 50
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(50).sum()
    out["L2_26_050"] = cum_delta
    # L2_26_051: Cumulative delta 51
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(51).sum()
    out["L2_26_051"] = cum_delta
    # L2_26_052: Cumulative delta 52
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(52).sum()
    out["L2_26_052"] = cum_delta
    # L2_26_053: Cumulative delta 53
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(53).sum()
    out["L2_26_053"] = cum_delta
    # L2_26_054: Cumulative delta 54
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(54).sum()
    out["L2_26_054"] = cum_delta
    # L2_26_055: Cumulative delta 55
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(55).sum()
    out["L2_26_055"] = cum_delta
    # L2_26_056: Cumulative delta 56
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(56).sum()
    out["L2_26_056"] = cum_delta
    # L2_26_057: Cumulative delta 57
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(57).sum()
    out["L2_26_057"] = cum_delta
    # L2_26_058: Cumulative delta 58
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(58).sum()
    out["L2_26_058"] = cum_delta
    # L2_26_059: Cumulative delta 59
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(59).sum()
    out["L2_26_059"] = cum_delta
    # L2_26_060: Cumulative delta 60
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(60).sum()
    out["L2_26_060"] = cum_delta
    # L2_26_061: Cumulative delta 61
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(61).sum()
    out["L2_26_061"] = cum_delta
    # L2_26_062: Cumulative delta 62
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(62).sum()
    out["L2_26_062"] = cum_delta
    # L2_26_063: Cumulative delta 63
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(63).sum()
    out["L2_26_063"] = cum_delta
    # L2_26_064: Cumulative delta 64
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(64).sum()
    out["L2_26_064"] = cum_delta
    # L2_26_065: Cumulative delta 65
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(65).sum()
    out["L2_26_065"] = cum_delta
    # L2_26_066: Cumulative delta 66
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(66).sum()
    out["L2_26_066"] = cum_delta
    # L2_26_067: Cumulative delta 67
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(67).sum()
    out["L2_26_067"] = cum_delta
    # L2_26_068: Cumulative delta 68
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(68).sum()
    out["L2_26_068"] = cum_delta
    # L2_26_069: Cumulative delta 69
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(69).sum()
    out["L2_26_069"] = cum_delta
    # L2_26_070: Cumulative delta 70
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(70).sum()
    out["L2_26_070"] = cum_delta
    # L2_26_071: Cumulative delta 71
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(71).sum()
    out["L2_26_071"] = cum_delta
    # L2_26_072: Cumulative delta 72
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(72).sum()
    out["L2_26_072"] = cum_delta
    # L2_26_073: Cumulative delta 73
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(73).sum()
    out["L2_26_073"] = cum_delta
    # L2_26_074: Cumulative delta 74
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(74).sum()
    out["L2_26_074"] = cum_delta
    # L2_26_075: Cumulative delta 75
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(75).sum()
    out["L2_26_075"] = cum_delta
    # L2_26_076: Cumulative delta 76
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(76).sum()
    out["L2_26_076"] = cum_delta
    # L2_26_077: Cumulative delta 77
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(77).sum()
    out["L2_26_077"] = cum_delta
    # L2_26_078: Cumulative delta 78
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(78).sum()
    out["L2_26_078"] = cum_delta
    # L2_26_079: Cumulative delta 79
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(79).sum()
    out["L2_26_079"] = cum_delta
    # L2_26_080: Cumulative delta 80
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(80).sum()
    out["L2_26_080"] = cum_delta
    # L2_26_081: Cumulative delta 81
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(81).sum()
    out["L2_26_081"] = cum_delta
    # L2_26_082: Cumulative delta 82
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(82).sum()
    out["L2_26_082"] = cum_delta
    # L2_26_083: Cumulative delta 83
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(83).sum()
    out["L2_26_083"] = cum_delta
    # L2_26_084: Cumulative delta 84
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(84).sum()
    out["L2_26_084"] = cum_delta
    # L2_26_085: Cumulative delta 85
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(85).sum()
    out["L2_26_085"] = cum_delta
    # L2_26_086: Cumulative delta 86
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(86).sum()
    out["L2_26_086"] = cum_delta
    # L2_26_087: Cumulative delta 87
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(87).sum()
    out["L2_26_087"] = cum_delta
    # L2_26_088: Cumulative delta 88
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(88).sum()
    out["L2_26_088"] = cum_delta
    # L2_26_089: Cumulative delta 89
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(89).sum()
    out["L2_26_089"] = cum_delta
    # L2_26_090: Cumulative delta 90
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(90).sum()
    out["L2_26_090"] = cum_delta
    # L2_26_091: Cumulative delta 91
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(91).sum()
    out["L2_26_091"] = cum_delta
    # L2_26_092: Cumulative delta 92
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(92).sum()
    out["L2_26_092"] = cum_delta
    # L2_26_093: Cumulative delta 93
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(93).sum()
    out["L2_26_093"] = cum_delta
    # L2_26_094: Cumulative delta 94
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(94).sum()
    out["L2_26_094"] = cum_delta
    # L2_26_095: Cumulative delta 95
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(95).sum()
    out["L2_26_095"] = cum_delta
    # L2_26_096: Cumulative delta 96
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(96).sum()
    out["L2_26_096"] = cum_delta
    # L2_26_097: Cumulative delta 97
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(97).sum()
    out["L2_26_097"] = cum_delta
    # L2_26_098: Cumulative delta 98
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(98).sum()
    out["L2_26_098"] = cum_delta
    # L2_26_099: Cumulative delta 99
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(99).sum()
    out["L2_26_099"] = cum_delta
    # L2_26_100: Cumulative delta 100
    delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
    cum_delta = delta.rolling(100).sum()
    out["L2_26_100"] = cum_delta

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
