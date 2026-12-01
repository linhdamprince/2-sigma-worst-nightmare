"""
Volatility Regime
Category ID: L2_06
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_06(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Volatility Regime features"""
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
    
    # L2_06_001: Volatility regime 1
    vol = (high - low) / close
    out["L2_06_001"] = vol / vol.rolling(1).mean()
    # L2_06_002: Volatility regime 2
    vol = (high - low) / close
    out["L2_06_002"] = vol / vol.rolling(2).mean()
    # L2_06_003: Volatility regime 3
    vol = (high - low) / close
    out["L2_06_003"] = vol / vol.rolling(3).mean()
    # L2_06_004: Volatility regime 4
    vol = (high - low) / close
    out["L2_06_004"] = vol / vol.rolling(4).mean()
    # L2_06_005: Volatility regime 5
    vol = (high - low) / close
    out["L2_06_005"] = vol / vol.rolling(5).mean()
    # L2_06_006: Volatility regime 6
    vol = (high - low) / close
    out["L2_06_006"] = vol / vol.rolling(6).mean()
    # L2_06_007: Volatility regime 7
    vol = (high - low) / close
    out["L2_06_007"] = vol / vol.rolling(7).mean()
    # L2_06_008: Volatility regime 8
    vol = (high - low) / close
    out["L2_06_008"] = vol / vol.rolling(8).mean()
    # L2_06_009: Volatility regime 9
    vol = (high - low) / close
    out["L2_06_009"] = vol / vol.rolling(9).mean()
    # L2_06_010: Volatility regime 10
    vol = (high - low) / close
    out["L2_06_010"] = vol / vol.rolling(10).mean()
    # L2_06_011: Volatility regime 11
    vol = (high - low) / close
    out["L2_06_011"] = vol / vol.rolling(11).mean()
    # L2_06_012: Volatility regime 12
    vol = (high - low) / close
    out["L2_06_012"] = vol / vol.rolling(12).mean()
    # L2_06_013: Volatility regime 13
    vol = (high - low) / close
    out["L2_06_013"] = vol / vol.rolling(13).mean()
    # L2_06_014: Volatility regime 14
    vol = (high - low) / close
    out["L2_06_014"] = vol / vol.rolling(14).mean()
    # L2_06_015: Volatility regime 15
    vol = (high - low) / close
    out["L2_06_015"] = vol / vol.rolling(15).mean()
    # L2_06_016: Volatility regime 16
    vol = (high - low) / close
    out["L2_06_016"] = vol / vol.rolling(16).mean()
    # L2_06_017: Volatility regime 17
    vol = (high - low) / close
    out["L2_06_017"] = vol / vol.rolling(17).mean()
    # L2_06_018: Volatility regime 18
    vol = (high - low) / close
    out["L2_06_018"] = vol / vol.rolling(18).mean()
    # L2_06_019: Volatility regime 19
    vol = (high - low) / close
    out["L2_06_019"] = vol / vol.rolling(19).mean()
    # L2_06_020: Volatility regime 20
    vol = (high - low) / close
    out["L2_06_020"] = vol / vol.rolling(20).mean()
    # L2_06_021: Volatility regime 21
    vol = (high - low) / close
    out["L2_06_021"] = vol / vol.rolling(21).mean()
    # L2_06_022: Volatility regime 22
    vol = (high - low) / close
    out["L2_06_022"] = vol / vol.rolling(22).mean()
    # L2_06_023: Volatility regime 23
    vol = (high - low) / close
    out["L2_06_023"] = vol / vol.rolling(23).mean()
    # L2_06_024: Volatility regime 24
    vol = (high - low) / close
    out["L2_06_024"] = vol / vol.rolling(24).mean()
    # L2_06_025: Volatility regime 25
    vol = (high - low) / close
    out["L2_06_025"] = vol / vol.rolling(25).mean()
    # L2_06_026: Volatility regime 26
    vol = (high - low) / close
    out["L2_06_026"] = vol / vol.rolling(26).mean()
    # L2_06_027: Volatility regime 27
    vol = (high - low) / close
    out["L2_06_027"] = vol / vol.rolling(27).mean()
    # L2_06_028: Volatility regime 28
    vol = (high - low) / close
    out["L2_06_028"] = vol / vol.rolling(28).mean()
    # L2_06_029: Volatility regime 29
    vol = (high - low) / close
    out["L2_06_029"] = vol / vol.rolling(29).mean()
    # L2_06_030: Volatility regime 30
    vol = (high - low) / close
    out["L2_06_030"] = vol / vol.rolling(30).mean()
    # L2_06_031: Volatility regime 31
    vol = (high - low) / close
    out["L2_06_031"] = vol / vol.rolling(31).mean()
    # L2_06_032: Volatility regime 32
    vol = (high - low) / close
    out["L2_06_032"] = vol / vol.rolling(32).mean()
    # L2_06_033: Volatility regime 33
    vol = (high - low) / close
    out["L2_06_033"] = vol / vol.rolling(33).mean()
    # L2_06_034: Volatility regime 34
    vol = (high - low) / close
    out["L2_06_034"] = vol / vol.rolling(34).mean()
    # L2_06_035: Volatility regime 35
    vol = (high - low) / close
    out["L2_06_035"] = vol / vol.rolling(35).mean()
    # L2_06_036: Volatility regime 36
    vol = (high - low) / close
    out["L2_06_036"] = vol / vol.rolling(36).mean()
    # L2_06_037: Volatility regime 37
    vol = (high - low) / close
    out["L2_06_037"] = vol / vol.rolling(37).mean()
    # L2_06_038: Volatility regime 38
    vol = (high - low) / close
    out["L2_06_038"] = vol / vol.rolling(38).mean()
    # L2_06_039: Volatility regime 39
    vol = (high - low) / close
    out["L2_06_039"] = vol / vol.rolling(39).mean()
    # L2_06_040: Volatility regime 40
    vol = (high - low) / close
    out["L2_06_040"] = vol / vol.rolling(40).mean()
    # L2_06_041: Volatility regime 41
    vol = (high - low) / close
    out["L2_06_041"] = vol / vol.rolling(41).mean()
    # L2_06_042: Volatility regime 42
    vol = (high - low) / close
    out["L2_06_042"] = vol / vol.rolling(42).mean()
    # L2_06_043: Volatility regime 43
    vol = (high - low) / close
    out["L2_06_043"] = vol / vol.rolling(43).mean()
    # L2_06_044: Volatility regime 44
    vol = (high - low) / close
    out["L2_06_044"] = vol / vol.rolling(44).mean()
    # L2_06_045: Volatility regime 45
    vol = (high - low) / close
    out["L2_06_045"] = vol / vol.rolling(45).mean()
    # L2_06_046: Volatility regime 46
    vol = (high - low) / close
    out["L2_06_046"] = vol / vol.rolling(46).mean()
    # L2_06_047: Volatility regime 47
    vol = (high - low) / close
    out["L2_06_047"] = vol / vol.rolling(47).mean()
    # L2_06_048: Volatility regime 48
    vol = (high - low) / close
    out["L2_06_048"] = vol / vol.rolling(48).mean()
    # L2_06_049: Volatility regime 49
    vol = (high - low) / close
    out["L2_06_049"] = vol / vol.rolling(49).mean()
    # L2_06_050: Volatility regime 50
    vol = (high - low) / close
    out["L2_06_050"] = vol / vol.rolling(50).mean()
    # L2_06_051: Volatility regime 51
    vol = (high - low) / close
    out["L2_06_051"] = vol / vol.rolling(51).mean()
    # L2_06_052: Volatility regime 52
    vol = (high - low) / close
    out["L2_06_052"] = vol / vol.rolling(52).mean()
    # L2_06_053: Volatility regime 53
    vol = (high - low) / close
    out["L2_06_053"] = vol / vol.rolling(53).mean()
    # L2_06_054: Volatility regime 54
    vol = (high - low) / close
    out["L2_06_054"] = vol / vol.rolling(54).mean()
    # L2_06_055: Volatility regime 55
    vol = (high - low) / close
    out["L2_06_055"] = vol / vol.rolling(55).mean()
    # L2_06_056: Volatility regime 56
    vol = (high - low) / close
    out["L2_06_056"] = vol / vol.rolling(56).mean()
    # L2_06_057: Volatility regime 57
    vol = (high - low) / close
    out["L2_06_057"] = vol / vol.rolling(57).mean()
    # L2_06_058: Volatility regime 58
    vol = (high - low) / close
    out["L2_06_058"] = vol / vol.rolling(58).mean()
    # L2_06_059: Volatility regime 59
    vol = (high - low) / close
    out["L2_06_059"] = vol / vol.rolling(59).mean()
    # L2_06_060: Volatility regime 60
    vol = (high - low) / close
    out["L2_06_060"] = vol / vol.rolling(60).mean()
    # L2_06_061: Volatility regime 61
    vol = (high - low) / close
    out["L2_06_061"] = vol / vol.rolling(61).mean()
    # L2_06_062: Volatility regime 62
    vol = (high - low) / close
    out["L2_06_062"] = vol / vol.rolling(62).mean()
    # L2_06_063: Volatility regime 63
    vol = (high - low) / close
    out["L2_06_063"] = vol / vol.rolling(63).mean()
    # L2_06_064: Volatility regime 64
    vol = (high - low) / close
    out["L2_06_064"] = vol / vol.rolling(64).mean()
    # L2_06_065: Volatility regime 65
    vol = (high - low) / close
    out["L2_06_065"] = vol / vol.rolling(65).mean()
    # L2_06_066: Volatility regime 66
    vol = (high - low) / close
    out["L2_06_066"] = vol / vol.rolling(66).mean()
    # L2_06_067: Volatility regime 67
    vol = (high - low) / close
    out["L2_06_067"] = vol / vol.rolling(67).mean()
    # L2_06_068: Volatility regime 68
    vol = (high - low) / close
    out["L2_06_068"] = vol / vol.rolling(68).mean()
    # L2_06_069: Volatility regime 69
    vol = (high - low) / close
    out["L2_06_069"] = vol / vol.rolling(69).mean()
    # L2_06_070: Volatility regime 70
    vol = (high - low) / close
    out["L2_06_070"] = vol / vol.rolling(70).mean()
    # L2_06_071: Volatility regime 71
    vol = (high - low) / close
    out["L2_06_071"] = vol / vol.rolling(71).mean()
    # L2_06_072: Volatility regime 72
    vol = (high - low) / close
    out["L2_06_072"] = vol / vol.rolling(72).mean()
    # L2_06_073: Volatility regime 73
    vol = (high - low) / close
    out["L2_06_073"] = vol / vol.rolling(73).mean()
    # L2_06_074: Volatility regime 74
    vol = (high - low) / close
    out["L2_06_074"] = vol / vol.rolling(74).mean()
    # L2_06_075: Volatility regime 75
    vol = (high - low) / close
    out["L2_06_075"] = vol / vol.rolling(75).mean()
    # L2_06_076: Volatility regime 76
    vol = (high - low) / close
    out["L2_06_076"] = vol / vol.rolling(76).mean()
    # L2_06_077: Volatility regime 77
    vol = (high - low) / close
    out["L2_06_077"] = vol / vol.rolling(77).mean()
    # L2_06_078: Volatility regime 78
    vol = (high - low) / close
    out["L2_06_078"] = vol / vol.rolling(78).mean()
    # L2_06_079: Volatility regime 79
    vol = (high - low) / close
    out["L2_06_079"] = vol / vol.rolling(79).mean()
    # L2_06_080: Volatility regime 80
    vol = (high - low) / close
    out["L2_06_080"] = vol / vol.rolling(80).mean()
    # L2_06_081: Volatility regime 81
    vol = (high - low) / close
    out["L2_06_081"] = vol / vol.rolling(81).mean()
    # L2_06_082: Volatility regime 82
    vol = (high - low) / close
    out["L2_06_082"] = vol / vol.rolling(82).mean()
    # L2_06_083: Volatility regime 83
    vol = (high - low) / close
    out["L2_06_083"] = vol / vol.rolling(83).mean()
    # L2_06_084: Volatility regime 84
    vol = (high - low) / close
    out["L2_06_084"] = vol / vol.rolling(84).mean()
    # L2_06_085: Volatility regime 85
    vol = (high - low) / close
    out["L2_06_085"] = vol / vol.rolling(85).mean()
    # L2_06_086: Volatility regime 86
    vol = (high - low) / close
    out["L2_06_086"] = vol / vol.rolling(86).mean()
    # L2_06_087: Volatility regime 87
    vol = (high - low) / close
    out["L2_06_087"] = vol / vol.rolling(87).mean()
    # L2_06_088: Volatility regime 88
    vol = (high - low) / close
    out["L2_06_088"] = vol / vol.rolling(88).mean()
    # L2_06_089: Volatility regime 89
    vol = (high - low) / close
    out["L2_06_089"] = vol / vol.rolling(89).mean()
    # L2_06_090: Volatility regime 90
    vol = (high - low) / close
    out["L2_06_090"] = vol / vol.rolling(90).mean()
    # L2_06_091: Volatility regime 91
    vol = (high - low) / close
    out["L2_06_091"] = vol / vol.rolling(91).mean()
    # L2_06_092: Volatility regime 92
    vol = (high - low) / close
    out["L2_06_092"] = vol / vol.rolling(92).mean()
    # L2_06_093: Volatility regime 93
    vol = (high - low) / close
    out["L2_06_093"] = vol / vol.rolling(93).mean()
    # L2_06_094: Volatility regime 94
    vol = (high - low) / close
    out["L2_06_094"] = vol / vol.rolling(94).mean()
    # L2_06_095: Volatility regime 95
    vol = (high - low) / close
    out["L2_06_095"] = vol / vol.rolling(95).mean()
    # L2_06_096: Volatility regime 96
    vol = (high - low) / close
    out["L2_06_096"] = vol / vol.rolling(96).mean()
    # L2_06_097: Volatility regime 97
    vol = (high - low) / close
    out["L2_06_097"] = vol / vol.rolling(97).mean()
    # L2_06_098: Volatility regime 98
    vol = (high - low) / close
    out["L2_06_098"] = vol / vol.rolling(98).mean()
    # L2_06_099: Volatility regime 99
    vol = (high - low) / close
    out["L2_06_099"] = vol / vol.rolling(99).mean()
    # L2_06_100: Volatility regime 100
    vol = (high - low) / close
    out["L2_06_100"] = vol / vol.rolling(100).mean()

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
