"""
On-Balance Volume
Category ID: L2_24
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_24(frame: pd.DataFrame) -> pd.DataFrame:
    """Build On-Balance Volume features"""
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
    
    # L2_24_001: OBV 1
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(1).sum()
    out["L2_24_001"] = obv_cum
    # L2_24_002: OBV 2
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(2).sum()
    out["L2_24_002"] = obv_cum
    # L2_24_003: OBV 3
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(3).sum()
    out["L2_24_003"] = obv_cum
    # L2_24_004: OBV 4
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(4).sum()
    out["L2_24_004"] = obv_cum
    # L2_24_005: OBV 5
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(5).sum()
    out["L2_24_005"] = obv_cum
    # L2_24_006: OBV 6
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(6).sum()
    out["L2_24_006"] = obv_cum
    # L2_24_007: OBV 7
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(7).sum()
    out["L2_24_007"] = obv_cum
    # L2_24_008: OBV 8
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(8).sum()
    out["L2_24_008"] = obv_cum
    # L2_24_009: OBV 9
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(9).sum()
    out["L2_24_009"] = obv_cum
    # L2_24_010: OBV 10
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(10).sum()
    out["L2_24_010"] = obv_cum
    # L2_24_011: OBV 11
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(11).sum()
    out["L2_24_011"] = obv_cum
    # L2_24_012: OBV 12
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(12).sum()
    out["L2_24_012"] = obv_cum
    # L2_24_013: OBV 13
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(13).sum()
    out["L2_24_013"] = obv_cum
    # L2_24_014: OBV 14
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(14).sum()
    out["L2_24_014"] = obv_cum
    # L2_24_015: OBV 15
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(15).sum()
    out["L2_24_015"] = obv_cum
    # L2_24_016: OBV 16
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(16).sum()
    out["L2_24_016"] = obv_cum
    # L2_24_017: OBV 17
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(17).sum()
    out["L2_24_017"] = obv_cum
    # L2_24_018: OBV 18
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(18).sum()
    out["L2_24_018"] = obv_cum
    # L2_24_019: OBV 19
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(19).sum()
    out["L2_24_019"] = obv_cum
    # L2_24_020: OBV 20
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(20).sum()
    out["L2_24_020"] = obv_cum
    # L2_24_021: OBV 21
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(21).sum()
    out["L2_24_021"] = obv_cum
    # L2_24_022: OBV 22
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(22).sum()
    out["L2_24_022"] = obv_cum
    # L2_24_023: OBV 23
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(23).sum()
    out["L2_24_023"] = obv_cum
    # L2_24_024: OBV 24
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(24).sum()
    out["L2_24_024"] = obv_cum
    # L2_24_025: OBV 25
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(25).sum()
    out["L2_24_025"] = obv_cum
    # L2_24_026: OBV 26
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(26).sum()
    out["L2_24_026"] = obv_cum
    # L2_24_027: OBV 27
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(27).sum()
    out["L2_24_027"] = obv_cum
    # L2_24_028: OBV 28
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(28).sum()
    out["L2_24_028"] = obv_cum
    # L2_24_029: OBV 29
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(29).sum()
    out["L2_24_029"] = obv_cum
    # L2_24_030: OBV 30
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(30).sum()
    out["L2_24_030"] = obv_cum
    # L2_24_031: OBV 31
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(31).sum()
    out["L2_24_031"] = obv_cum
    # L2_24_032: OBV 32
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(32).sum()
    out["L2_24_032"] = obv_cum
    # L2_24_033: OBV 33
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(33).sum()
    out["L2_24_033"] = obv_cum
    # L2_24_034: OBV 34
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(34).sum()
    out["L2_24_034"] = obv_cum
    # L2_24_035: OBV 35
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(35).sum()
    out["L2_24_035"] = obv_cum
    # L2_24_036: OBV 36
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(36).sum()
    out["L2_24_036"] = obv_cum
    # L2_24_037: OBV 37
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(37).sum()
    out["L2_24_037"] = obv_cum
    # L2_24_038: OBV 38
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(38).sum()
    out["L2_24_038"] = obv_cum
    # L2_24_039: OBV 39
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(39).sum()
    out["L2_24_039"] = obv_cum
    # L2_24_040: OBV 40
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(40).sum()
    out["L2_24_040"] = obv_cum
    # L2_24_041: OBV 41
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(41).sum()
    out["L2_24_041"] = obv_cum
    # L2_24_042: OBV 42
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(42).sum()
    out["L2_24_042"] = obv_cum
    # L2_24_043: OBV 43
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(43).sum()
    out["L2_24_043"] = obv_cum
    # L2_24_044: OBV 44
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(44).sum()
    out["L2_24_044"] = obv_cum
    # L2_24_045: OBV 45
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(45).sum()
    out["L2_24_045"] = obv_cum
    # L2_24_046: OBV 46
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(46).sum()
    out["L2_24_046"] = obv_cum
    # L2_24_047: OBV 47
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(47).sum()
    out["L2_24_047"] = obv_cum
    # L2_24_048: OBV 48
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(48).sum()
    out["L2_24_048"] = obv_cum
    # L2_24_049: OBV 49
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(49).sum()
    out["L2_24_049"] = obv_cum
    # L2_24_050: OBV 50
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(50).sum()
    out["L2_24_050"] = obv_cum
    # L2_24_051: OBV 51
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(51).sum()
    out["L2_24_051"] = obv_cum
    # L2_24_052: OBV 52
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(52).sum()
    out["L2_24_052"] = obv_cum
    # L2_24_053: OBV 53
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(53).sum()
    out["L2_24_053"] = obv_cum
    # L2_24_054: OBV 54
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(54).sum()
    out["L2_24_054"] = obv_cum
    # L2_24_055: OBV 55
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(55).sum()
    out["L2_24_055"] = obv_cum
    # L2_24_056: OBV 56
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(56).sum()
    out["L2_24_056"] = obv_cum
    # L2_24_057: OBV 57
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(57).sum()
    out["L2_24_057"] = obv_cum
    # L2_24_058: OBV 58
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(58).sum()
    out["L2_24_058"] = obv_cum
    # L2_24_059: OBV 59
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(59).sum()
    out["L2_24_059"] = obv_cum
    # L2_24_060: OBV 60
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(60).sum()
    out["L2_24_060"] = obv_cum
    # L2_24_061: OBV 61
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(61).sum()
    out["L2_24_061"] = obv_cum
    # L2_24_062: OBV 62
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(62).sum()
    out["L2_24_062"] = obv_cum
    # L2_24_063: OBV 63
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(63).sum()
    out["L2_24_063"] = obv_cum
    # L2_24_064: OBV 64
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(64).sum()
    out["L2_24_064"] = obv_cum
    # L2_24_065: OBV 65
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(65).sum()
    out["L2_24_065"] = obv_cum
    # L2_24_066: OBV 66
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(66).sum()
    out["L2_24_066"] = obv_cum
    # L2_24_067: OBV 67
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(67).sum()
    out["L2_24_067"] = obv_cum
    # L2_24_068: OBV 68
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(68).sum()
    out["L2_24_068"] = obv_cum
    # L2_24_069: OBV 69
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(69).sum()
    out["L2_24_069"] = obv_cum
    # L2_24_070: OBV 70
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(70).sum()
    out["L2_24_070"] = obv_cum
    # L2_24_071: OBV 71
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(71).sum()
    out["L2_24_071"] = obv_cum
    # L2_24_072: OBV 72
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(72).sum()
    out["L2_24_072"] = obv_cum
    # L2_24_073: OBV 73
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(73).sum()
    out["L2_24_073"] = obv_cum
    # L2_24_074: OBV 74
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(74).sum()
    out["L2_24_074"] = obv_cum
    # L2_24_075: OBV 75
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(75).sum()
    out["L2_24_075"] = obv_cum
    # L2_24_076: OBV 76
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(76).sum()
    out["L2_24_076"] = obv_cum
    # L2_24_077: OBV 77
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(77).sum()
    out["L2_24_077"] = obv_cum
    # L2_24_078: OBV 78
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(78).sum()
    out["L2_24_078"] = obv_cum
    # L2_24_079: OBV 79
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(79).sum()
    out["L2_24_079"] = obv_cum
    # L2_24_080: OBV 80
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(80).sum()
    out["L2_24_080"] = obv_cum
    # L2_24_081: OBV 81
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(81).sum()
    out["L2_24_081"] = obv_cum
    # L2_24_082: OBV 82
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(82).sum()
    out["L2_24_082"] = obv_cum
    # L2_24_083: OBV 83
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(83).sum()
    out["L2_24_083"] = obv_cum
    # L2_24_084: OBV 84
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(84).sum()
    out["L2_24_084"] = obv_cum
    # L2_24_085: OBV 85
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(85).sum()
    out["L2_24_085"] = obv_cum
    # L2_24_086: OBV 86
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(86).sum()
    out["L2_24_086"] = obv_cum
    # L2_24_087: OBV 87
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(87).sum()
    out["L2_24_087"] = obv_cum
    # L2_24_088: OBV 88
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(88).sum()
    out["L2_24_088"] = obv_cum
    # L2_24_089: OBV 89
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(89).sum()
    out["L2_24_089"] = obv_cum
    # L2_24_090: OBV 90
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(90).sum()
    out["L2_24_090"] = obv_cum
    # L2_24_091: OBV 91
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(91).sum()
    out["L2_24_091"] = obv_cum
    # L2_24_092: OBV 92
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(92).sum()
    out["L2_24_092"] = obv_cum
    # L2_24_093: OBV 93
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(93).sum()
    out["L2_24_093"] = obv_cum
    # L2_24_094: OBV 94
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(94).sum()
    out["L2_24_094"] = obv_cum
    # L2_24_095: OBV 95
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(95).sum()
    out["L2_24_095"] = obv_cum
    # L2_24_096: OBV 96
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(96).sum()
    out["L2_24_096"] = obv_cum
    # L2_24_097: OBV 97
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(97).sum()
    out["L2_24_097"] = obv_cum
    # L2_24_098: OBV 98
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(98).sum()
    out["L2_24_098"] = obv_cum
    # L2_24_099: OBV 99
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(99).sum()
    out["L2_24_099"] = obv_cum
    # L2_24_100: OBV 100
    obv = (close - open_price).astype(float) * volume
    obv_cum = obv.rolling(100).sum()
    out["L2_24_100"] = obv_cum

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
