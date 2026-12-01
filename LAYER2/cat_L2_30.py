"""
Price-Volume Rank
Category ID: L2_30
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_30(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Price-Volume Rank features"""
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
    
    # L2_30_001: Price-volume rank 1
    price_rank = close.rolling(1).rank(pct=True)
    vol_rank = volume.rolling(1).rank(pct=True)
    out["L2_30_001"] = price_rank * vol_rank
    # L2_30_002: Price-volume rank 2
    price_rank = close.rolling(2).rank(pct=True)
    vol_rank = volume.rolling(2).rank(pct=True)
    out["L2_30_002"] = price_rank * vol_rank
    # L2_30_003: Price-volume rank 3
    price_rank = close.rolling(3).rank(pct=True)
    vol_rank = volume.rolling(3).rank(pct=True)
    out["L2_30_003"] = price_rank * vol_rank
    # L2_30_004: Price-volume rank 4
    price_rank = close.rolling(4).rank(pct=True)
    vol_rank = volume.rolling(4).rank(pct=True)
    out["L2_30_004"] = price_rank * vol_rank
    # L2_30_005: Price-volume rank 5
    price_rank = close.rolling(5).rank(pct=True)
    vol_rank = volume.rolling(5).rank(pct=True)
    out["L2_30_005"] = price_rank * vol_rank
    # L2_30_006: Price-volume rank 6
    price_rank = close.rolling(6).rank(pct=True)
    vol_rank = volume.rolling(6).rank(pct=True)
    out["L2_30_006"] = price_rank * vol_rank
    # L2_30_007: Price-volume rank 7
    price_rank = close.rolling(7).rank(pct=True)
    vol_rank = volume.rolling(7).rank(pct=True)
    out["L2_30_007"] = price_rank * vol_rank
    # L2_30_008: Price-volume rank 8
    price_rank = close.rolling(8).rank(pct=True)
    vol_rank = volume.rolling(8).rank(pct=True)
    out["L2_30_008"] = price_rank * vol_rank
    # L2_30_009: Price-volume rank 9
    price_rank = close.rolling(9).rank(pct=True)
    vol_rank = volume.rolling(9).rank(pct=True)
    out["L2_30_009"] = price_rank * vol_rank
    # L2_30_010: Price-volume rank 10
    price_rank = close.rolling(10).rank(pct=True)
    vol_rank = volume.rolling(10).rank(pct=True)
    out["L2_30_010"] = price_rank * vol_rank
    # L2_30_011: Price-volume rank 11
    price_rank = close.rolling(11).rank(pct=True)
    vol_rank = volume.rolling(11).rank(pct=True)
    out["L2_30_011"] = price_rank * vol_rank
    # L2_30_012: Price-volume rank 12
    price_rank = close.rolling(12).rank(pct=True)
    vol_rank = volume.rolling(12).rank(pct=True)
    out["L2_30_012"] = price_rank * vol_rank
    # L2_30_013: Price-volume rank 13
    price_rank = close.rolling(13).rank(pct=True)
    vol_rank = volume.rolling(13).rank(pct=True)
    out["L2_30_013"] = price_rank * vol_rank
    # L2_30_014: Price-volume rank 14
    price_rank = close.rolling(14).rank(pct=True)
    vol_rank = volume.rolling(14).rank(pct=True)
    out["L2_30_014"] = price_rank * vol_rank
    # L2_30_015: Price-volume rank 15
    price_rank = close.rolling(15).rank(pct=True)
    vol_rank = volume.rolling(15).rank(pct=True)
    out["L2_30_015"] = price_rank * vol_rank
    # L2_30_016: Price-volume rank 16
    price_rank = close.rolling(16).rank(pct=True)
    vol_rank = volume.rolling(16).rank(pct=True)
    out["L2_30_016"] = price_rank * vol_rank
    # L2_30_017: Price-volume rank 17
    price_rank = close.rolling(17).rank(pct=True)
    vol_rank = volume.rolling(17).rank(pct=True)
    out["L2_30_017"] = price_rank * vol_rank
    # L2_30_018: Price-volume rank 18
    price_rank = close.rolling(18).rank(pct=True)
    vol_rank = volume.rolling(18).rank(pct=True)
    out["L2_30_018"] = price_rank * vol_rank
    # L2_30_019: Price-volume rank 19
    price_rank = close.rolling(19).rank(pct=True)
    vol_rank = volume.rolling(19).rank(pct=True)
    out["L2_30_019"] = price_rank * vol_rank
    # L2_30_020: Price-volume rank 20
    price_rank = close.rolling(20).rank(pct=True)
    vol_rank = volume.rolling(20).rank(pct=True)
    out["L2_30_020"] = price_rank * vol_rank
    # L2_30_021: Price-volume rank 21
    price_rank = close.rolling(21).rank(pct=True)
    vol_rank = volume.rolling(21).rank(pct=True)
    out["L2_30_021"] = price_rank * vol_rank
    # L2_30_022: Price-volume rank 22
    price_rank = close.rolling(22).rank(pct=True)
    vol_rank = volume.rolling(22).rank(pct=True)
    out["L2_30_022"] = price_rank * vol_rank
    # L2_30_023: Price-volume rank 23
    price_rank = close.rolling(23).rank(pct=True)
    vol_rank = volume.rolling(23).rank(pct=True)
    out["L2_30_023"] = price_rank * vol_rank
    # L2_30_024: Price-volume rank 24
    price_rank = close.rolling(24).rank(pct=True)
    vol_rank = volume.rolling(24).rank(pct=True)
    out["L2_30_024"] = price_rank * vol_rank
    # L2_30_025: Price-volume rank 25
    price_rank = close.rolling(25).rank(pct=True)
    vol_rank = volume.rolling(25).rank(pct=True)
    out["L2_30_025"] = price_rank * vol_rank
    # L2_30_026: Price-volume rank 26
    price_rank = close.rolling(26).rank(pct=True)
    vol_rank = volume.rolling(26).rank(pct=True)
    out["L2_30_026"] = price_rank * vol_rank
    # L2_30_027: Price-volume rank 27
    price_rank = close.rolling(27).rank(pct=True)
    vol_rank = volume.rolling(27).rank(pct=True)
    out["L2_30_027"] = price_rank * vol_rank
    # L2_30_028: Price-volume rank 28
    price_rank = close.rolling(28).rank(pct=True)
    vol_rank = volume.rolling(28).rank(pct=True)
    out["L2_30_028"] = price_rank * vol_rank
    # L2_30_029: Price-volume rank 29
    price_rank = close.rolling(29).rank(pct=True)
    vol_rank = volume.rolling(29).rank(pct=True)
    out["L2_30_029"] = price_rank * vol_rank
    # L2_30_030: Price-volume rank 30
    price_rank = close.rolling(30).rank(pct=True)
    vol_rank = volume.rolling(30).rank(pct=True)
    out["L2_30_030"] = price_rank * vol_rank
    # L2_30_031: Price-volume rank 31
    price_rank = close.rolling(31).rank(pct=True)
    vol_rank = volume.rolling(31).rank(pct=True)
    out["L2_30_031"] = price_rank * vol_rank
    # L2_30_032: Price-volume rank 32
    price_rank = close.rolling(32).rank(pct=True)
    vol_rank = volume.rolling(32).rank(pct=True)
    out["L2_30_032"] = price_rank * vol_rank
    # L2_30_033: Price-volume rank 33
    price_rank = close.rolling(33).rank(pct=True)
    vol_rank = volume.rolling(33).rank(pct=True)
    out["L2_30_033"] = price_rank * vol_rank
    # L2_30_034: Price-volume rank 34
    price_rank = close.rolling(34).rank(pct=True)
    vol_rank = volume.rolling(34).rank(pct=True)
    out["L2_30_034"] = price_rank * vol_rank
    # L2_30_035: Price-volume rank 35
    price_rank = close.rolling(35).rank(pct=True)
    vol_rank = volume.rolling(35).rank(pct=True)
    out["L2_30_035"] = price_rank * vol_rank
    # L2_30_036: Price-volume rank 36
    price_rank = close.rolling(36).rank(pct=True)
    vol_rank = volume.rolling(36).rank(pct=True)
    out["L2_30_036"] = price_rank * vol_rank
    # L2_30_037: Price-volume rank 37
    price_rank = close.rolling(37).rank(pct=True)
    vol_rank = volume.rolling(37).rank(pct=True)
    out["L2_30_037"] = price_rank * vol_rank
    # L2_30_038: Price-volume rank 38
    price_rank = close.rolling(38).rank(pct=True)
    vol_rank = volume.rolling(38).rank(pct=True)
    out["L2_30_038"] = price_rank * vol_rank
    # L2_30_039: Price-volume rank 39
    price_rank = close.rolling(39).rank(pct=True)
    vol_rank = volume.rolling(39).rank(pct=True)
    out["L2_30_039"] = price_rank * vol_rank
    # L2_30_040: Price-volume rank 40
    price_rank = close.rolling(40).rank(pct=True)
    vol_rank = volume.rolling(40).rank(pct=True)
    out["L2_30_040"] = price_rank * vol_rank
    # L2_30_041: Price-volume rank 41
    price_rank = close.rolling(41).rank(pct=True)
    vol_rank = volume.rolling(41).rank(pct=True)
    out["L2_30_041"] = price_rank * vol_rank
    # L2_30_042: Price-volume rank 42
    price_rank = close.rolling(42).rank(pct=True)
    vol_rank = volume.rolling(42).rank(pct=True)
    out["L2_30_042"] = price_rank * vol_rank
    # L2_30_043: Price-volume rank 43
    price_rank = close.rolling(43).rank(pct=True)
    vol_rank = volume.rolling(43).rank(pct=True)
    out["L2_30_043"] = price_rank * vol_rank
    # L2_30_044: Price-volume rank 44
    price_rank = close.rolling(44).rank(pct=True)
    vol_rank = volume.rolling(44).rank(pct=True)
    out["L2_30_044"] = price_rank * vol_rank
    # L2_30_045: Price-volume rank 45
    price_rank = close.rolling(45).rank(pct=True)
    vol_rank = volume.rolling(45).rank(pct=True)
    out["L2_30_045"] = price_rank * vol_rank
    # L2_30_046: Price-volume rank 46
    price_rank = close.rolling(46).rank(pct=True)
    vol_rank = volume.rolling(46).rank(pct=True)
    out["L2_30_046"] = price_rank * vol_rank
    # L2_30_047: Price-volume rank 47
    price_rank = close.rolling(47).rank(pct=True)
    vol_rank = volume.rolling(47).rank(pct=True)
    out["L2_30_047"] = price_rank * vol_rank
    # L2_30_048: Price-volume rank 48
    price_rank = close.rolling(48).rank(pct=True)
    vol_rank = volume.rolling(48).rank(pct=True)
    out["L2_30_048"] = price_rank * vol_rank
    # L2_30_049: Price-volume rank 49
    price_rank = close.rolling(49).rank(pct=True)
    vol_rank = volume.rolling(49).rank(pct=True)
    out["L2_30_049"] = price_rank * vol_rank
    # L2_30_050: Price-volume rank 50
    price_rank = close.rolling(50).rank(pct=True)
    vol_rank = volume.rolling(50).rank(pct=True)
    out["L2_30_050"] = price_rank * vol_rank
    # L2_30_051: Price-volume rank 51
    price_rank = close.rolling(51).rank(pct=True)
    vol_rank = volume.rolling(51).rank(pct=True)
    out["L2_30_051"] = price_rank * vol_rank
    # L2_30_052: Price-volume rank 52
    price_rank = close.rolling(52).rank(pct=True)
    vol_rank = volume.rolling(52).rank(pct=True)
    out["L2_30_052"] = price_rank * vol_rank
    # L2_30_053: Price-volume rank 53
    price_rank = close.rolling(53).rank(pct=True)
    vol_rank = volume.rolling(53).rank(pct=True)
    out["L2_30_053"] = price_rank * vol_rank
    # L2_30_054: Price-volume rank 54
    price_rank = close.rolling(54).rank(pct=True)
    vol_rank = volume.rolling(54).rank(pct=True)
    out["L2_30_054"] = price_rank * vol_rank
    # L2_30_055: Price-volume rank 55
    price_rank = close.rolling(55).rank(pct=True)
    vol_rank = volume.rolling(55).rank(pct=True)
    out["L2_30_055"] = price_rank * vol_rank
    # L2_30_056: Price-volume rank 56
    price_rank = close.rolling(56).rank(pct=True)
    vol_rank = volume.rolling(56).rank(pct=True)
    out["L2_30_056"] = price_rank * vol_rank
    # L2_30_057: Price-volume rank 57
    price_rank = close.rolling(57).rank(pct=True)
    vol_rank = volume.rolling(57).rank(pct=True)
    out["L2_30_057"] = price_rank * vol_rank
    # L2_30_058: Price-volume rank 58
    price_rank = close.rolling(58).rank(pct=True)
    vol_rank = volume.rolling(58).rank(pct=True)
    out["L2_30_058"] = price_rank * vol_rank
    # L2_30_059: Price-volume rank 59
    price_rank = close.rolling(59).rank(pct=True)
    vol_rank = volume.rolling(59).rank(pct=True)
    out["L2_30_059"] = price_rank * vol_rank
    # L2_30_060: Price-volume rank 60
    price_rank = close.rolling(60).rank(pct=True)
    vol_rank = volume.rolling(60).rank(pct=True)
    out["L2_30_060"] = price_rank * vol_rank
    # L2_30_061: Price-volume rank 61
    price_rank = close.rolling(61).rank(pct=True)
    vol_rank = volume.rolling(61).rank(pct=True)
    out["L2_30_061"] = price_rank * vol_rank
    # L2_30_062: Price-volume rank 62
    price_rank = close.rolling(62).rank(pct=True)
    vol_rank = volume.rolling(62).rank(pct=True)
    out["L2_30_062"] = price_rank * vol_rank
    # L2_30_063: Price-volume rank 63
    price_rank = close.rolling(63).rank(pct=True)
    vol_rank = volume.rolling(63).rank(pct=True)
    out["L2_30_063"] = price_rank * vol_rank
    # L2_30_064: Price-volume rank 64
    price_rank = close.rolling(64).rank(pct=True)
    vol_rank = volume.rolling(64).rank(pct=True)
    out["L2_30_064"] = price_rank * vol_rank
    # L2_30_065: Price-volume rank 65
    price_rank = close.rolling(65).rank(pct=True)
    vol_rank = volume.rolling(65).rank(pct=True)
    out["L2_30_065"] = price_rank * vol_rank
    # L2_30_066: Price-volume rank 66
    price_rank = close.rolling(66).rank(pct=True)
    vol_rank = volume.rolling(66).rank(pct=True)
    out["L2_30_066"] = price_rank * vol_rank
    # L2_30_067: Price-volume rank 67
    price_rank = close.rolling(67).rank(pct=True)
    vol_rank = volume.rolling(67).rank(pct=True)
    out["L2_30_067"] = price_rank * vol_rank
    # L2_30_068: Price-volume rank 68
    price_rank = close.rolling(68).rank(pct=True)
    vol_rank = volume.rolling(68).rank(pct=True)
    out["L2_30_068"] = price_rank * vol_rank
    # L2_30_069: Price-volume rank 69
    price_rank = close.rolling(69).rank(pct=True)
    vol_rank = volume.rolling(69).rank(pct=True)
    out["L2_30_069"] = price_rank * vol_rank
    # L2_30_070: Price-volume rank 70
    price_rank = close.rolling(70).rank(pct=True)
    vol_rank = volume.rolling(70).rank(pct=True)
    out["L2_30_070"] = price_rank * vol_rank
    # L2_30_071: Price-volume rank 71
    price_rank = close.rolling(71).rank(pct=True)
    vol_rank = volume.rolling(71).rank(pct=True)
    out["L2_30_071"] = price_rank * vol_rank
    # L2_30_072: Price-volume rank 72
    price_rank = close.rolling(72).rank(pct=True)
    vol_rank = volume.rolling(72).rank(pct=True)
    out["L2_30_072"] = price_rank * vol_rank
    # L2_30_073: Price-volume rank 73
    price_rank = close.rolling(73).rank(pct=True)
    vol_rank = volume.rolling(73).rank(pct=True)
    out["L2_30_073"] = price_rank * vol_rank
    # L2_30_074: Price-volume rank 74
    price_rank = close.rolling(74).rank(pct=True)
    vol_rank = volume.rolling(74).rank(pct=True)
    out["L2_30_074"] = price_rank * vol_rank
    # L2_30_075: Price-volume rank 75
    price_rank = close.rolling(75).rank(pct=True)
    vol_rank = volume.rolling(75).rank(pct=True)
    out["L2_30_075"] = price_rank * vol_rank
    # L2_30_076: Price-volume rank 76
    price_rank = close.rolling(76).rank(pct=True)
    vol_rank = volume.rolling(76).rank(pct=True)
    out["L2_30_076"] = price_rank * vol_rank
    # L2_30_077: Price-volume rank 77
    price_rank = close.rolling(77).rank(pct=True)
    vol_rank = volume.rolling(77).rank(pct=True)
    out["L2_30_077"] = price_rank * vol_rank
    # L2_30_078: Price-volume rank 78
    price_rank = close.rolling(78).rank(pct=True)
    vol_rank = volume.rolling(78).rank(pct=True)
    out["L2_30_078"] = price_rank * vol_rank
    # L2_30_079: Price-volume rank 79
    price_rank = close.rolling(79).rank(pct=True)
    vol_rank = volume.rolling(79).rank(pct=True)
    out["L2_30_079"] = price_rank * vol_rank
    # L2_30_080: Price-volume rank 80
    price_rank = close.rolling(80).rank(pct=True)
    vol_rank = volume.rolling(80).rank(pct=True)
    out["L2_30_080"] = price_rank * vol_rank
    # L2_30_081: Price-volume rank 81
    price_rank = close.rolling(81).rank(pct=True)
    vol_rank = volume.rolling(81).rank(pct=True)
    out["L2_30_081"] = price_rank * vol_rank
    # L2_30_082: Price-volume rank 82
    price_rank = close.rolling(82).rank(pct=True)
    vol_rank = volume.rolling(82).rank(pct=True)
    out["L2_30_082"] = price_rank * vol_rank
    # L2_30_083: Price-volume rank 83
    price_rank = close.rolling(83).rank(pct=True)
    vol_rank = volume.rolling(83).rank(pct=True)
    out["L2_30_083"] = price_rank * vol_rank
    # L2_30_084: Price-volume rank 84
    price_rank = close.rolling(84).rank(pct=True)
    vol_rank = volume.rolling(84).rank(pct=True)
    out["L2_30_084"] = price_rank * vol_rank
    # L2_30_085: Price-volume rank 85
    price_rank = close.rolling(85).rank(pct=True)
    vol_rank = volume.rolling(85).rank(pct=True)
    out["L2_30_085"] = price_rank * vol_rank
    # L2_30_086: Price-volume rank 86
    price_rank = close.rolling(86).rank(pct=True)
    vol_rank = volume.rolling(86).rank(pct=True)
    out["L2_30_086"] = price_rank * vol_rank
    # L2_30_087: Price-volume rank 87
    price_rank = close.rolling(87).rank(pct=True)
    vol_rank = volume.rolling(87).rank(pct=True)
    out["L2_30_087"] = price_rank * vol_rank
    # L2_30_088: Price-volume rank 88
    price_rank = close.rolling(88).rank(pct=True)
    vol_rank = volume.rolling(88).rank(pct=True)
    out["L2_30_088"] = price_rank * vol_rank
    # L2_30_089: Price-volume rank 89
    price_rank = close.rolling(89).rank(pct=True)
    vol_rank = volume.rolling(89).rank(pct=True)
    out["L2_30_089"] = price_rank * vol_rank
    # L2_30_090: Price-volume rank 90
    price_rank = close.rolling(90).rank(pct=True)
    vol_rank = volume.rolling(90).rank(pct=True)
    out["L2_30_090"] = price_rank * vol_rank
    # L2_30_091: Price-volume rank 91
    price_rank = close.rolling(91).rank(pct=True)
    vol_rank = volume.rolling(91).rank(pct=True)
    out["L2_30_091"] = price_rank * vol_rank
    # L2_30_092: Price-volume rank 92
    price_rank = close.rolling(92).rank(pct=True)
    vol_rank = volume.rolling(92).rank(pct=True)
    out["L2_30_092"] = price_rank * vol_rank
    # L2_30_093: Price-volume rank 93
    price_rank = close.rolling(93).rank(pct=True)
    vol_rank = volume.rolling(93).rank(pct=True)
    out["L2_30_093"] = price_rank * vol_rank
    # L2_30_094: Price-volume rank 94
    price_rank = close.rolling(94).rank(pct=True)
    vol_rank = volume.rolling(94).rank(pct=True)
    out["L2_30_094"] = price_rank * vol_rank
    # L2_30_095: Price-volume rank 95
    price_rank = close.rolling(95).rank(pct=True)
    vol_rank = volume.rolling(95).rank(pct=True)
    out["L2_30_095"] = price_rank * vol_rank
    # L2_30_096: Price-volume rank 96
    price_rank = close.rolling(96).rank(pct=True)
    vol_rank = volume.rolling(96).rank(pct=True)
    out["L2_30_096"] = price_rank * vol_rank
    # L2_30_097: Price-volume rank 97
    price_rank = close.rolling(97).rank(pct=True)
    vol_rank = volume.rolling(97).rank(pct=True)
    out["L2_30_097"] = price_rank * vol_rank
    # L2_30_098: Price-volume rank 98
    price_rank = close.rolling(98).rank(pct=True)
    vol_rank = volume.rolling(98).rank(pct=True)
    out["L2_30_098"] = price_rank * vol_rank
    # L2_30_099: Price-volume rank 99
    price_rank = close.rolling(99).rank(pct=True)
    vol_rank = volume.rolling(99).rank(pct=True)
    out["L2_30_099"] = price_rank * vol_rank
    # L2_30_100: Price-volume rank 100
    price_rank = close.rolling(100).rank(pct=True)
    vol_rank = volume.rolling(100).rank(pct=True)
    out["L2_30_100"] = price_rank * vol_rank

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
