"""
Volume Profile
Category ID: L2_50
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_50(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Volume Profile features"""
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
    
    # L2_50_001: Volume profile 1
    vol_at_price = volume.rolling(1).sum()
    vol_avg = volume.rolling(2).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_001"] = vol_ratio
    # L2_50_002: Volume profile 2
    vol_at_price = volume.rolling(2).sum()
    vol_avg = volume.rolling(4).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_002"] = vol_ratio
    # L2_50_003: Volume profile 3
    vol_at_price = volume.rolling(3).sum()
    vol_avg = volume.rolling(6).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_003"] = vol_ratio
    # L2_50_004: Volume profile 4
    vol_at_price = volume.rolling(4).sum()
    vol_avg = volume.rolling(8).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_004"] = vol_ratio
    # L2_50_005: Volume profile 5
    vol_at_price = volume.rolling(5).sum()
    vol_avg = volume.rolling(10).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_005"] = vol_ratio
    # L2_50_006: Volume profile 6
    vol_at_price = volume.rolling(6).sum()
    vol_avg = volume.rolling(12).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_006"] = vol_ratio
    # L2_50_007: Volume profile 7
    vol_at_price = volume.rolling(7).sum()
    vol_avg = volume.rolling(14).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_007"] = vol_ratio
    # L2_50_008: Volume profile 8
    vol_at_price = volume.rolling(8).sum()
    vol_avg = volume.rolling(16).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_008"] = vol_ratio
    # L2_50_009: Volume profile 9
    vol_at_price = volume.rolling(9).sum()
    vol_avg = volume.rolling(18).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_009"] = vol_ratio
    # L2_50_010: Volume profile 10
    vol_at_price = volume.rolling(10).sum()
    vol_avg = volume.rolling(20).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_010"] = vol_ratio
    # L2_50_011: Volume profile 11
    vol_at_price = volume.rolling(11).sum()
    vol_avg = volume.rolling(22).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_011"] = vol_ratio
    # L2_50_012: Volume profile 12
    vol_at_price = volume.rolling(12).sum()
    vol_avg = volume.rolling(24).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_012"] = vol_ratio
    # L2_50_013: Volume profile 13
    vol_at_price = volume.rolling(13).sum()
    vol_avg = volume.rolling(26).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_013"] = vol_ratio
    # L2_50_014: Volume profile 14
    vol_at_price = volume.rolling(14).sum()
    vol_avg = volume.rolling(28).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_014"] = vol_ratio
    # L2_50_015: Volume profile 15
    vol_at_price = volume.rolling(15).sum()
    vol_avg = volume.rolling(30).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_015"] = vol_ratio
    # L2_50_016: Volume profile 16
    vol_at_price = volume.rolling(16).sum()
    vol_avg = volume.rolling(32).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_016"] = vol_ratio
    # L2_50_017: Volume profile 17
    vol_at_price = volume.rolling(17).sum()
    vol_avg = volume.rolling(34).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_017"] = vol_ratio
    # L2_50_018: Volume profile 18
    vol_at_price = volume.rolling(18).sum()
    vol_avg = volume.rolling(36).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_018"] = vol_ratio
    # L2_50_019: Volume profile 19
    vol_at_price = volume.rolling(19).sum()
    vol_avg = volume.rolling(38).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_019"] = vol_ratio
    # L2_50_020: Volume profile 20
    vol_at_price = volume.rolling(20).sum()
    vol_avg = volume.rolling(40).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_020"] = vol_ratio
    # L2_50_021: Volume profile 21
    vol_at_price = volume.rolling(21).sum()
    vol_avg = volume.rolling(42).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_021"] = vol_ratio
    # L2_50_022: Volume profile 22
    vol_at_price = volume.rolling(22).sum()
    vol_avg = volume.rolling(44).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_022"] = vol_ratio
    # L2_50_023: Volume profile 23
    vol_at_price = volume.rolling(23).sum()
    vol_avg = volume.rolling(46).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_023"] = vol_ratio
    # L2_50_024: Volume profile 24
    vol_at_price = volume.rolling(24).sum()
    vol_avg = volume.rolling(48).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_024"] = vol_ratio
    # L2_50_025: Volume profile 25
    vol_at_price = volume.rolling(25).sum()
    vol_avg = volume.rolling(50).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_025"] = vol_ratio
    # L2_50_026: Volume profile 26
    vol_at_price = volume.rolling(26).sum()
    vol_avg = volume.rolling(52).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_026"] = vol_ratio
    # L2_50_027: Volume profile 27
    vol_at_price = volume.rolling(27).sum()
    vol_avg = volume.rolling(54).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_027"] = vol_ratio
    # L2_50_028: Volume profile 28
    vol_at_price = volume.rolling(28).sum()
    vol_avg = volume.rolling(56).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_028"] = vol_ratio
    # L2_50_029: Volume profile 29
    vol_at_price = volume.rolling(29).sum()
    vol_avg = volume.rolling(58).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_029"] = vol_ratio
    # L2_50_030: Volume profile 30
    vol_at_price = volume.rolling(30).sum()
    vol_avg = volume.rolling(60).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_030"] = vol_ratio
    # L2_50_031: Volume profile 31
    vol_at_price = volume.rolling(31).sum()
    vol_avg = volume.rolling(62).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_031"] = vol_ratio
    # L2_50_032: Volume profile 32
    vol_at_price = volume.rolling(32).sum()
    vol_avg = volume.rolling(64).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_032"] = vol_ratio
    # L2_50_033: Volume profile 33
    vol_at_price = volume.rolling(33).sum()
    vol_avg = volume.rolling(66).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_033"] = vol_ratio
    # L2_50_034: Volume profile 34
    vol_at_price = volume.rolling(34).sum()
    vol_avg = volume.rolling(68).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_034"] = vol_ratio
    # L2_50_035: Volume profile 35
    vol_at_price = volume.rolling(35).sum()
    vol_avg = volume.rolling(70).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_035"] = vol_ratio
    # L2_50_036: Volume profile 36
    vol_at_price = volume.rolling(36).sum()
    vol_avg = volume.rolling(72).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_036"] = vol_ratio
    # L2_50_037: Volume profile 37
    vol_at_price = volume.rolling(37).sum()
    vol_avg = volume.rolling(74).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_037"] = vol_ratio
    # L2_50_038: Volume profile 38
    vol_at_price = volume.rolling(38).sum()
    vol_avg = volume.rolling(76).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_038"] = vol_ratio
    # L2_50_039: Volume profile 39
    vol_at_price = volume.rolling(39).sum()
    vol_avg = volume.rolling(78).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_039"] = vol_ratio
    # L2_50_040: Volume profile 40
    vol_at_price = volume.rolling(40).sum()
    vol_avg = volume.rolling(80).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_040"] = vol_ratio
    # L2_50_041: Volume profile 41
    vol_at_price = volume.rolling(41).sum()
    vol_avg = volume.rolling(82).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_041"] = vol_ratio
    # L2_50_042: Volume profile 42
    vol_at_price = volume.rolling(42).sum()
    vol_avg = volume.rolling(84).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_042"] = vol_ratio
    # L2_50_043: Volume profile 43
    vol_at_price = volume.rolling(43).sum()
    vol_avg = volume.rolling(86).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_043"] = vol_ratio
    # L2_50_044: Volume profile 44
    vol_at_price = volume.rolling(44).sum()
    vol_avg = volume.rolling(88).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_044"] = vol_ratio
    # L2_50_045: Volume profile 45
    vol_at_price = volume.rolling(45).sum()
    vol_avg = volume.rolling(90).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_045"] = vol_ratio
    # L2_50_046: Volume profile 46
    vol_at_price = volume.rolling(46).sum()
    vol_avg = volume.rolling(92).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_046"] = vol_ratio
    # L2_50_047: Volume profile 47
    vol_at_price = volume.rolling(47).sum()
    vol_avg = volume.rolling(94).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_047"] = vol_ratio
    # L2_50_048: Volume profile 48
    vol_at_price = volume.rolling(48).sum()
    vol_avg = volume.rolling(96).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_048"] = vol_ratio
    # L2_50_049: Volume profile 49
    vol_at_price = volume.rolling(49).sum()
    vol_avg = volume.rolling(98).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_049"] = vol_ratio
    # L2_50_050: Volume profile 50
    vol_at_price = volume.rolling(50).sum()
    vol_avg = volume.rolling(100).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_050"] = vol_ratio
    # L2_50_051: Volume profile 51
    vol_at_price = volume.rolling(51).sum()
    vol_avg = volume.rolling(102).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_051"] = vol_ratio
    # L2_50_052: Volume profile 52
    vol_at_price = volume.rolling(52).sum()
    vol_avg = volume.rolling(104).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_052"] = vol_ratio
    # L2_50_053: Volume profile 53
    vol_at_price = volume.rolling(53).sum()
    vol_avg = volume.rolling(106).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_053"] = vol_ratio
    # L2_50_054: Volume profile 54
    vol_at_price = volume.rolling(54).sum()
    vol_avg = volume.rolling(108).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_054"] = vol_ratio
    # L2_50_055: Volume profile 55
    vol_at_price = volume.rolling(55).sum()
    vol_avg = volume.rolling(110).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_055"] = vol_ratio
    # L2_50_056: Volume profile 56
    vol_at_price = volume.rolling(56).sum()
    vol_avg = volume.rolling(112).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_056"] = vol_ratio
    # L2_50_057: Volume profile 57
    vol_at_price = volume.rolling(57).sum()
    vol_avg = volume.rolling(114).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_057"] = vol_ratio
    # L2_50_058: Volume profile 58
    vol_at_price = volume.rolling(58).sum()
    vol_avg = volume.rolling(116).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_058"] = vol_ratio
    # L2_50_059: Volume profile 59
    vol_at_price = volume.rolling(59).sum()
    vol_avg = volume.rolling(118).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_059"] = vol_ratio
    # L2_50_060: Volume profile 60
    vol_at_price = volume.rolling(60).sum()
    vol_avg = volume.rolling(120).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_060"] = vol_ratio
    # L2_50_061: Volume profile 61
    vol_at_price = volume.rolling(61).sum()
    vol_avg = volume.rolling(122).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_061"] = vol_ratio
    # L2_50_062: Volume profile 62
    vol_at_price = volume.rolling(62).sum()
    vol_avg = volume.rolling(124).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_062"] = vol_ratio
    # L2_50_063: Volume profile 63
    vol_at_price = volume.rolling(63).sum()
    vol_avg = volume.rolling(126).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_063"] = vol_ratio
    # L2_50_064: Volume profile 64
    vol_at_price = volume.rolling(64).sum()
    vol_avg = volume.rolling(128).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_064"] = vol_ratio
    # L2_50_065: Volume profile 65
    vol_at_price = volume.rolling(65).sum()
    vol_avg = volume.rolling(130).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_065"] = vol_ratio
    # L2_50_066: Volume profile 66
    vol_at_price = volume.rolling(66).sum()
    vol_avg = volume.rolling(132).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_066"] = vol_ratio
    # L2_50_067: Volume profile 67
    vol_at_price = volume.rolling(67).sum()
    vol_avg = volume.rolling(134).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_067"] = vol_ratio
    # L2_50_068: Volume profile 68
    vol_at_price = volume.rolling(68).sum()
    vol_avg = volume.rolling(136).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_068"] = vol_ratio
    # L2_50_069: Volume profile 69
    vol_at_price = volume.rolling(69).sum()
    vol_avg = volume.rolling(138).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_069"] = vol_ratio
    # L2_50_070: Volume profile 70
    vol_at_price = volume.rolling(70).sum()
    vol_avg = volume.rolling(140).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_070"] = vol_ratio
    # L2_50_071: Volume profile 71
    vol_at_price = volume.rolling(71).sum()
    vol_avg = volume.rolling(142).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_071"] = vol_ratio
    # L2_50_072: Volume profile 72
    vol_at_price = volume.rolling(72).sum()
    vol_avg = volume.rolling(144).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_072"] = vol_ratio
    # L2_50_073: Volume profile 73
    vol_at_price = volume.rolling(73).sum()
    vol_avg = volume.rolling(146).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_073"] = vol_ratio
    # L2_50_074: Volume profile 74
    vol_at_price = volume.rolling(74).sum()
    vol_avg = volume.rolling(148).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_074"] = vol_ratio
    # L2_50_075: Volume profile 75
    vol_at_price = volume.rolling(75).sum()
    vol_avg = volume.rolling(150).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_075"] = vol_ratio
    # L2_50_076: Volume profile 76
    vol_at_price = volume.rolling(76).sum()
    vol_avg = volume.rolling(152).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_076"] = vol_ratio
    # L2_50_077: Volume profile 77
    vol_at_price = volume.rolling(77).sum()
    vol_avg = volume.rolling(154).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_077"] = vol_ratio
    # L2_50_078: Volume profile 78
    vol_at_price = volume.rolling(78).sum()
    vol_avg = volume.rolling(156).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_078"] = vol_ratio
    # L2_50_079: Volume profile 79
    vol_at_price = volume.rolling(79).sum()
    vol_avg = volume.rolling(158).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_079"] = vol_ratio
    # L2_50_080: Volume profile 80
    vol_at_price = volume.rolling(80).sum()
    vol_avg = volume.rolling(160).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_080"] = vol_ratio
    # L2_50_081: Volume profile 81
    vol_at_price = volume.rolling(81).sum()
    vol_avg = volume.rolling(162).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_081"] = vol_ratio
    # L2_50_082: Volume profile 82
    vol_at_price = volume.rolling(82).sum()
    vol_avg = volume.rolling(164).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_082"] = vol_ratio
    # L2_50_083: Volume profile 83
    vol_at_price = volume.rolling(83).sum()
    vol_avg = volume.rolling(166).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_083"] = vol_ratio
    # L2_50_084: Volume profile 84
    vol_at_price = volume.rolling(84).sum()
    vol_avg = volume.rolling(168).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_084"] = vol_ratio
    # L2_50_085: Volume profile 85
    vol_at_price = volume.rolling(85).sum()
    vol_avg = volume.rolling(170).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_085"] = vol_ratio
    # L2_50_086: Volume profile 86
    vol_at_price = volume.rolling(86).sum()
    vol_avg = volume.rolling(172).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_086"] = vol_ratio
    # L2_50_087: Volume profile 87
    vol_at_price = volume.rolling(87).sum()
    vol_avg = volume.rolling(174).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_087"] = vol_ratio
    # L2_50_088: Volume profile 88
    vol_at_price = volume.rolling(88).sum()
    vol_avg = volume.rolling(176).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_088"] = vol_ratio
    # L2_50_089: Volume profile 89
    vol_at_price = volume.rolling(89).sum()
    vol_avg = volume.rolling(178).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_089"] = vol_ratio
    # L2_50_090: Volume profile 90
    vol_at_price = volume.rolling(90).sum()
    vol_avg = volume.rolling(180).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_090"] = vol_ratio
    # L2_50_091: Volume profile 91
    vol_at_price = volume.rolling(91).sum()
    vol_avg = volume.rolling(182).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_091"] = vol_ratio
    # L2_50_092: Volume profile 92
    vol_at_price = volume.rolling(92).sum()
    vol_avg = volume.rolling(184).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_092"] = vol_ratio
    # L2_50_093: Volume profile 93
    vol_at_price = volume.rolling(93).sum()
    vol_avg = volume.rolling(186).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_093"] = vol_ratio
    # L2_50_094: Volume profile 94
    vol_at_price = volume.rolling(94).sum()
    vol_avg = volume.rolling(188).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_094"] = vol_ratio
    # L2_50_095: Volume profile 95
    vol_at_price = volume.rolling(95).sum()
    vol_avg = volume.rolling(190).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_095"] = vol_ratio
    # L2_50_096: Volume profile 96
    vol_at_price = volume.rolling(96).sum()
    vol_avg = volume.rolling(192).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_096"] = vol_ratio
    # L2_50_097: Volume profile 97
    vol_at_price = volume.rolling(97).sum()
    vol_avg = volume.rolling(194).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_097"] = vol_ratio
    # L2_50_098: Volume profile 98
    vol_at_price = volume.rolling(98).sum()
    vol_avg = volume.rolling(196).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_098"] = vol_ratio
    # L2_50_099: Volume profile 99
    vol_at_price = volume.rolling(99).sum()
    vol_avg = volume.rolling(198).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_099"] = vol_ratio
    # L2_50_100: Volume profile 100
    vol_at_price = volume.rolling(100).sum()
    vol_avg = volume.rolling(200).mean()
    vol_ratio = vol_at_price / (vol_avg + EPS)
    out["L2_50_100"] = vol_ratio

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
