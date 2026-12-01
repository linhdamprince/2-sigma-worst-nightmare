"""
Rate of Change
Category ID: L2_40
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_40(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Rate of Change features"""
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
    
    # L2_40_001: Rate of change 1
    roc = (close / close.shift(1) - 1) * 100
    out["L2_40_001"] = roc
    # L2_40_002: Rate of change 2
    roc = (close / close.shift(2) - 1) * 100
    out["L2_40_002"] = roc
    # L2_40_003: Rate of change 3
    roc = (close / close.shift(3) - 1) * 100
    out["L2_40_003"] = roc
    # L2_40_004: Rate of change 4
    roc = (close / close.shift(4) - 1) * 100
    out["L2_40_004"] = roc
    # L2_40_005: Rate of change 5
    roc = (close / close.shift(5) - 1) * 100
    out["L2_40_005"] = roc
    # L2_40_006: Rate of change 6
    roc = (close / close.shift(6) - 1) * 100
    out["L2_40_006"] = roc
    # L2_40_007: Rate of change 7
    roc = (close / close.shift(7) - 1) * 100
    out["L2_40_007"] = roc
    # L2_40_008: Rate of change 8
    roc = (close / close.shift(8) - 1) * 100
    out["L2_40_008"] = roc
    # L2_40_009: Rate of change 9
    roc = (close / close.shift(9) - 1) * 100
    out["L2_40_009"] = roc
    # L2_40_010: Rate of change 10
    roc = (close / close.shift(10) - 1) * 100
    out["L2_40_010"] = roc
    # L2_40_011: Rate of change 11
    roc = (close / close.shift(11) - 1) * 100
    out["L2_40_011"] = roc
    # L2_40_012: Rate of change 12
    roc = (close / close.shift(12) - 1) * 100
    out["L2_40_012"] = roc
    # L2_40_013: Rate of change 13
    roc = (close / close.shift(13) - 1) * 100
    out["L2_40_013"] = roc
    # L2_40_014: Rate of change 14
    roc = (close / close.shift(14) - 1) * 100
    out["L2_40_014"] = roc
    # L2_40_015: Rate of change 15
    roc = (close / close.shift(15) - 1) * 100
    out["L2_40_015"] = roc
    # L2_40_016: Rate of change 16
    roc = (close / close.shift(16) - 1) * 100
    out["L2_40_016"] = roc
    # L2_40_017: Rate of change 17
    roc = (close / close.shift(17) - 1) * 100
    out["L2_40_017"] = roc
    # L2_40_018: Rate of change 18
    roc = (close / close.shift(18) - 1) * 100
    out["L2_40_018"] = roc
    # L2_40_019: Rate of change 19
    roc = (close / close.shift(19) - 1) * 100
    out["L2_40_019"] = roc
    # L2_40_020: Rate of change 20
    roc = (close / close.shift(20) - 1) * 100
    out["L2_40_020"] = roc
    # L2_40_021: Rate of change 21
    roc = (close / close.shift(21) - 1) * 100
    out["L2_40_021"] = roc
    # L2_40_022: Rate of change 22
    roc = (close / close.shift(22) - 1) * 100
    out["L2_40_022"] = roc
    # L2_40_023: Rate of change 23
    roc = (close / close.shift(23) - 1) * 100
    out["L2_40_023"] = roc
    # L2_40_024: Rate of change 24
    roc = (close / close.shift(24) - 1) * 100
    out["L2_40_024"] = roc
    # L2_40_025: Rate of change 25
    roc = (close / close.shift(25) - 1) * 100
    out["L2_40_025"] = roc
    # L2_40_026: Rate of change 26
    roc = (close / close.shift(26) - 1) * 100
    out["L2_40_026"] = roc
    # L2_40_027: Rate of change 27
    roc = (close / close.shift(27) - 1) * 100
    out["L2_40_027"] = roc
    # L2_40_028: Rate of change 28
    roc = (close / close.shift(28) - 1) * 100
    out["L2_40_028"] = roc
    # L2_40_029: Rate of change 29
    roc = (close / close.shift(29) - 1) * 100
    out["L2_40_029"] = roc
    # L2_40_030: Rate of change 30
    roc = (close / close.shift(30) - 1) * 100
    out["L2_40_030"] = roc
    # L2_40_031: Rate of change 31
    roc = (close / close.shift(31) - 1) * 100
    out["L2_40_031"] = roc
    # L2_40_032: Rate of change 32
    roc = (close / close.shift(32) - 1) * 100
    out["L2_40_032"] = roc
    # L2_40_033: Rate of change 33
    roc = (close / close.shift(33) - 1) * 100
    out["L2_40_033"] = roc
    # L2_40_034: Rate of change 34
    roc = (close / close.shift(34) - 1) * 100
    out["L2_40_034"] = roc
    # L2_40_035: Rate of change 35
    roc = (close / close.shift(35) - 1) * 100
    out["L2_40_035"] = roc
    # L2_40_036: Rate of change 36
    roc = (close / close.shift(36) - 1) * 100
    out["L2_40_036"] = roc
    # L2_40_037: Rate of change 37
    roc = (close / close.shift(37) - 1) * 100
    out["L2_40_037"] = roc
    # L2_40_038: Rate of change 38
    roc = (close / close.shift(38) - 1) * 100
    out["L2_40_038"] = roc
    # L2_40_039: Rate of change 39
    roc = (close / close.shift(39) - 1) * 100
    out["L2_40_039"] = roc
    # L2_40_040: Rate of change 40
    roc = (close / close.shift(40) - 1) * 100
    out["L2_40_040"] = roc
    # L2_40_041: Rate of change 41
    roc = (close / close.shift(41) - 1) * 100
    out["L2_40_041"] = roc
    # L2_40_042: Rate of change 42
    roc = (close / close.shift(42) - 1) * 100
    out["L2_40_042"] = roc
    # L2_40_043: Rate of change 43
    roc = (close / close.shift(43) - 1) * 100
    out["L2_40_043"] = roc
    # L2_40_044: Rate of change 44
    roc = (close / close.shift(44) - 1) * 100
    out["L2_40_044"] = roc
    # L2_40_045: Rate of change 45
    roc = (close / close.shift(45) - 1) * 100
    out["L2_40_045"] = roc
    # L2_40_046: Rate of change 46
    roc = (close / close.shift(46) - 1) * 100
    out["L2_40_046"] = roc
    # L2_40_047: Rate of change 47
    roc = (close / close.shift(47) - 1) * 100
    out["L2_40_047"] = roc
    # L2_40_048: Rate of change 48
    roc = (close / close.shift(48) - 1) * 100
    out["L2_40_048"] = roc
    # L2_40_049: Rate of change 49
    roc = (close / close.shift(49) - 1) * 100
    out["L2_40_049"] = roc
    # L2_40_050: Rate of change 50
    roc = (close / close.shift(50) - 1) * 100
    out["L2_40_050"] = roc
    # L2_40_051: Rate of change 51
    roc = (close / close.shift(51) - 1) * 100
    out["L2_40_051"] = roc
    # L2_40_052: Rate of change 52
    roc = (close / close.shift(52) - 1) * 100
    out["L2_40_052"] = roc
    # L2_40_053: Rate of change 53
    roc = (close / close.shift(53) - 1) * 100
    out["L2_40_053"] = roc
    # L2_40_054: Rate of change 54
    roc = (close / close.shift(54) - 1) * 100
    out["L2_40_054"] = roc
    # L2_40_055: Rate of change 55
    roc = (close / close.shift(55) - 1) * 100
    out["L2_40_055"] = roc
    # L2_40_056: Rate of change 56
    roc = (close / close.shift(56) - 1) * 100
    out["L2_40_056"] = roc
    # L2_40_057: Rate of change 57
    roc = (close / close.shift(57) - 1) * 100
    out["L2_40_057"] = roc
    # L2_40_058: Rate of change 58
    roc = (close / close.shift(58) - 1) * 100
    out["L2_40_058"] = roc
    # L2_40_059: Rate of change 59
    roc = (close / close.shift(59) - 1) * 100
    out["L2_40_059"] = roc
    # L2_40_060: Rate of change 60
    roc = (close / close.shift(60) - 1) * 100
    out["L2_40_060"] = roc
    # L2_40_061: Rate of change 61
    roc = (close / close.shift(61) - 1) * 100
    out["L2_40_061"] = roc
    # L2_40_062: Rate of change 62
    roc = (close / close.shift(62) - 1) * 100
    out["L2_40_062"] = roc
    # L2_40_063: Rate of change 63
    roc = (close / close.shift(63) - 1) * 100
    out["L2_40_063"] = roc
    # L2_40_064: Rate of change 64
    roc = (close / close.shift(64) - 1) * 100
    out["L2_40_064"] = roc
    # L2_40_065: Rate of change 65
    roc = (close / close.shift(65) - 1) * 100
    out["L2_40_065"] = roc
    # L2_40_066: Rate of change 66
    roc = (close / close.shift(66) - 1) * 100
    out["L2_40_066"] = roc
    # L2_40_067: Rate of change 67
    roc = (close / close.shift(67) - 1) * 100
    out["L2_40_067"] = roc
    # L2_40_068: Rate of change 68
    roc = (close / close.shift(68) - 1) * 100
    out["L2_40_068"] = roc
    # L2_40_069: Rate of change 69
    roc = (close / close.shift(69) - 1) * 100
    out["L2_40_069"] = roc
    # L2_40_070: Rate of change 70
    roc = (close / close.shift(70) - 1) * 100
    out["L2_40_070"] = roc
    # L2_40_071: Rate of change 71
    roc = (close / close.shift(71) - 1) * 100
    out["L2_40_071"] = roc
    # L2_40_072: Rate of change 72
    roc = (close / close.shift(72) - 1) * 100
    out["L2_40_072"] = roc
    # L2_40_073: Rate of change 73
    roc = (close / close.shift(73) - 1) * 100
    out["L2_40_073"] = roc
    # L2_40_074: Rate of change 74
    roc = (close / close.shift(74) - 1) * 100
    out["L2_40_074"] = roc
    # L2_40_075: Rate of change 75
    roc = (close / close.shift(75) - 1) * 100
    out["L2_40_075"] = roc
    # L2_40_076: Rate of change 76
    roc = (close / close.shift(76) - 1) * 100
    out["L2_40_076"] = roc
    # L2_40_077: Rate of change 77
    roc = (close / close.shift(77) - 1) * 100
    out["L2_40_077"] = roc
    # L2_40_078: Rate of change 78
    roc = (close / close.shift(78) - 1) * 100
    out["L2_40_078"] = roc
    # L2_40_079: Rate of change 79
    roc = (close / close.shift(79) - 1) * 100
    out["L2_40_079"] = roc
    # L2_40_080: Rate of change 80
    roc = (close / close.shift(80) - 1) * 100
    out["L2_40_080"] = roc
    # L2_40_081: Rate of change 81
    roc = (close / close.shift(81) - 1) * 100
    out["L2_40_081"] = roc
    # L2_40_082: Rate of change 82
    roc = (close / close.shift(82) - 1) * 100
    out["L2_40_082"] = roc
    # L2_40_083: Rate of change 83
    roc = (close / close.shift(83) - 1) * 100
    out["L2_40_083"] = roc
    # L2_40_084: Rate of change 84
    roc = (close / close.shift(84) - 1) * 100
    out["L2_40_084"] = roc
    # L2_40_085: Rate of change 85
    roc = (close / close.shift(85) - 1) * 100
    out["L2_40_085"] = roc
    # L2_40_086: Rate of change 86
    roc = (close / close.shift(86) - 1) * 100
    out["L2_40_086"] = roc
    # L2_40_087: Rate of change 87
    roc = (close / close.shift(87) - 1) * 100
    out["L2_40_087"] = roc
    # L2_40_088: Rate of change 88
    roc = (close / close.shift(88) - 1) * 100
    out["L2_40_088"] = roc
    # L2_40_089: Rate of change 89
    roc = (close / close.shift(89) - 1) * 100
    out["L2_40_089"] = roc
    # L2_40_090: Rate of change 90
    roc = (close / close.shift(90) - 1) * 100
    out["L2_40_090"] = roc
    # L2_40_091: Rate of change 91
    roc = (close / close.shift(91) - 1) * 100
    out["L2_40_091"] = roc
    # L2_40_092: Rate of change 92
    roc = (close / close.shift(92) - 1) * 100
    out["L2_40_092"] = roc
    # L2_40_093: Rate of change 93
    roc = (close / close.shift(93) - 1) * 100
    out["L2_40_093"] = roc
    # L2_40_094: Rate of change 94
    roc = (close / close.shift(94) - 1) * 100
    out["L2_40_094"] = roc
    # L2_40_095: Rate of change 95
    roc = (close / close.shift(95) - 1) * 100
    out["L2_40_095"] = roc
    # L2_40_096: Rate of change 96
    roc = (close / close.shift(96) - 1) * 100
    out["L2_40_096"] = roc
    # L2_40_097: Rate of change 97
    roc = (close / close.shift(97) - 1) * 100
    out["L2_40_097"] = roc
    # L2_40_098: Rate of change 98
    roc = (close / close.shift(98) - 1) * 100
    out["L2_40_098"] = roc
    # L2_40_099: Rate of change 99
    roc = (close / close.shift(99) - 1) * 100
    out["L2_40_099"] = roc
    # L2_40_100: Rate of change 100
    roc = (close / close.shift(100) - 1) * 100
    out["L2_40_100"] = roc

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
