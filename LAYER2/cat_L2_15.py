"""
Momentum Reversal
Category ID: L2_15
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_15(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Momentum Reversal features"""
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
    
    # L2_15_001: Momentum reversal 1
    mom = close.pct_change(1)
    out["L2_15_001"] = -mom
    # L2_15_002: Momentum reversal 2
    mom = close.pct_change(2)
    out["L2_15_002"] = -mom
    # L2_15_003: Momentum reversal 3
    mom = close.pct_change(3)
    out["L2_15_003"] = -mom
    # L2_15_004: Momentum reversal 4
    mom = close.pct_change(4)
    out["L2_15_004"] = -mom
    # L2_15_005: Momentum reversal 5
    mom = close.pct_change(5)
    out["L2_15_005"] = -mom
    # L2_15_006: Momentum reversal 6
    mom = close.pct_change(6)
    out["L2_15_006"] = -mom
    # L2_15_007: Momentum reversal 7
    mom = close.pct_change(7)
    out["L2_15_007"] = -mom
    # L2_15_008: Momentum reversal 8
    mom = close.pct_change(8)
    out["L2_15_008"] = -mom
    # L2_15_009: Momentum reversal 9
    mom = close.pct_change(9)
    out["L2_15_009"] = -mom
    # L2_15_010: Momentum reversal 10
    mom = close.pct_change(10)
    out["L2_15_010"] = -mom
    # L2_15_011: Momentum reversal 11
    mom = close.pct_change(11)
    out["L2_15_011"] = -mom
    # L2_15_012: Momentum reversal 12
    mom = close.pct_change(12)
    out["L2_15_012"] = -mom
    # L2_15_013: Momentum reversal 13
    mom = close.pct_change(13)
    out["L2_15_013"] = -mom
    # L2_15_014: Momentum reversal 14
    mom = close.pct_change(14)
    out["L2_15_014"] = -mom
    # L2_15_015: Momentum reversal 15
    mom = close.pct_change(15)
    out["L2_15_015"] = -mom
    # L2_15_016: Momentum reversal 16
    mom = close.pct_change(16)
    out["L2_15_016"] = -mom
    # L2_15_017: Momentum reversal 17
    mom = close.pct_change(17)
    out["L2_15_017"] = -mom
    # L2_15_018: Momentum reversal 18
    mom = close.pct_change(18)
    out["L2_15_018"] = -mom
    # L2_15_019: Momentum reversal 19
    mom = close.pct_change(19)
    out["L2_15_019"] = -mom
    # L2_15_020: Momentum reversal 20
    mom = close.pct_change(20)
    out["L2_15_020"] = -mom
    # L2_15_021: Momentum reversal 21
    mom = close.pct_change(21)
    out["L2_15_021"] = -mom
    # L2_15_022: Momentum reversal 22
    mom = close.pct_change(22)
    out["L2_15_022"] = -mom
    # L2_15_023: Momentum reversal 23
    mom = close.pct_change(23)
    out["L2_15_023"] = -mom
    # L2_15_024: Momentum reversal 24
    mom = close.pct_change(24)
    out["L2_15_024"] = -mom
    # L2_15_025: Momentum reversal 25
    mom = close.pct_change(25)
    out["L2_15_025"] = -mom
    # L2_15_026: Momentum reversal 26
    mom = close.pct_change(26)
    out["L2_15_026"] = -mom
    # L2_15_027: Momentum reversal 27
    mom = close.pct_change(27)
    out["L2_15_027"] = -mom
    # L2_15_028: Momentum reversal 28
    mom = close.pct_change(28)
    out["L2_15_028"] = -mom
    # L2_15_029: Momentum reversal 29
    mom = close.pct_change(29)
    out["L2_15_029"] = -mom
    # L2_15_030: Momentum reversal 30
    mom = close.pct_change(30)
    out["L2_15_030"] = -mom
    # L2_15_031: Momentum reversal 31
    mom = close.pct_change(31)
    out["L2_15_031"] = -mom
    # L2_15_032: Momentum reversal 32
    mom = close.pct_change(32)
    out["L2_15_032"] = -mom
    # L2_15_033: Momentum reversal 33
    mom = close.pct_change(33)
    out["L2_15_033"] = -mom
    # L2_15_034: Momentum reversal 34
    mom = close.pct_change(34)
    out["L2_15_034"] = -mom
    # L2_15_035: Momentum reversal 35
    mom = close.pct_change(35)
    out["L2_15_035"] = -mom
    # L2_15_036: Momentum reversal 36
    mom = close.pct_change(36)
    out["L2_15_036"] = -mom
    # L2_15_037: Momentum reversal 37
    mom = close.pct_change(37)
    out["L2_15_037"] = -mom
    # L2_15_038: Momentum reversal 38
    mom = close.pct_change(38)
    out["L2_15_038"] = -mom
    # L2_15_039: Momentum reversal 39
    mom = close.pct_change(39)
    out["L2_15_039"] = -mom
    # L2_15_040: Momentum reversal 40
    mom = close.pct_change(40)
    out["L2_15_040"] = -mom
    # L2_15_041: Momentum reversal 41
    mom = close.pct_change(41)
    out["L2_15_041"] = -mom
    # L2_15_042: Momentum reversal 42
    mom = close.pct_change(42)
    out["L2_15_042"] = -mom
    # L2_15_043: Momentum reversal 43
    mom = close.pct_change(43)
    out["L2_15_043"] = -mom
    # L2_15_044: Momentum reversal 44
    mom = close.pct_change(44)
    out["L2_15_044"] = -mom
    # L2_15_045: Momentum reversal 45
    mom = close.pct_change(45)
    out["L2_15_045"] = -mom
    # L2_15_046: Momentum reversal 46
    mom = close.pct_change(46)
    out["L2_15_046"] = -mom
    # L2_15_047: Momentum reversal 47
    mom = close.pct_change(47)
    out["L2_15_047"] = -mom
    # L2_15_048: Momentum reversal 48
    mom = close.pct_change(48)
    out["L2_15_048"] = -mom
    # L2_15_049: Momentum reversal 49
    mom = close.pct_change(49)
    out["L2_15_049"] = -mom
    # L2_15_050: Momentum reversal 50
    mom = close.pct_change(50)
    out["L2_15_050"] = -mom
    # L2_15_051: Momentum reversal 51
    mom = close.pct_change(51)
    out["L2_15_051"] = -mom
    # L2_15_052: Momentum reversal 52
    mom = close.pct_change(52)
    out["L2_15_052"] = -mom
    # L2_15_053: Momentum reversal 53
    mom = close.pct_change(53)
    out["L2_15_053"] = -mom
    # L2_15_054: Momentum reversal 54
    mom = close.pct_change(54)
    out["L2_15_054"] = -mom
    # L2_15_055: Momentum reversal 55
    mom = close.pct_change(55)
    out["L2_15_055"] = -mom
    # L2_15_056: Momentum reversal 56
    mom = close.pct_change(56)
    out["L2_15_056"] = -mom
    # L2_15_057: Momentum reversal 57
    mom = close.pct_change(57)
    out["L2_15_057"] = -mom
    # L2_15_058: Momentum reversal 58
    mom = close.pct_change(58)
    out["L2_15_058"] = -mom
    # L2_15_059: Momentum reversal 59
    mom = close.pct_change(59)
    out["L2_15_059"] = -mom
    # L2_15_060: Momentum reversal 60
    mom = close.pct_change(60)
    out["L2_15_060"] = -mom
    # L2_15_061: Momentum reversal 61
    mom = close.pct_change(61)
    out["L2_15_061"] = -mom
    # L2_15_062: Momentum reversal 62
    mom = close.pct_change(62)
    out["L2_15_062"] = -mom
    # L2_15_063: Momentum reversal 63
    mom = close.pct_change(63)
    out["L2_15_063"] = -mom
    # L2_15_064: Momentum reversal 64
    mom = close.pct_change(64)
    out["L2_15_064"] = -mom
    # L2_15_065: Momentum reversal 65
    mom = close.pct_change(65)
    out["L2_15_065"] = -mom
    # L2_15_066: Momentum reversal 66
    mom = close.pct_change(66)
    out["L2_15_066"] = -mom
    # L2_15_067: Momentum reversal 67
    mom = close.pct_change(67)
    out["L2_15_067"] = -mom
    # L2_15_068: Momentum reversal 68
    mom = close.pct_change(68)
    out["L2_15_068"] = -mom
    # L2_15_069: Momentum reversal 69
    mom = close.pct_change(69)
    out["L2_15_069"] = -mom
    # L2_15_070: Momentum reversal 70
    mom = close.pct_change(70)
    out["L2_15_070"] = -mom
    # L2_15_071: Momentum reversal 71
    mom = close.pct_change(71)
    out["L2_15_071"] = -mom
    # L2_15_072: Momentum reversal 72
    mom = close.pct_change(72)
    out["L2_15_072"] = -mom
    # L2_15_073: Momentum reversal 73
    mom = close.pct_change(73)
    out["L2_15_073"] = -mom
    # L2_15_074: Momentum reversal 74
    mom = close.pct_change(74)
    out["L2_15_074"] = -mom
    # L2_15_075: Momentum reversal 75
    mom = close.pct_change(75)
    out["L2_15_075"] = -mom
    # L2_15_076: Momentum reversal 76
    mom = close.pct_change(76)
    out["L2_15_076"] = -mom
    # L2_15_077: Momentum reversal 77
    mom = close.pct_change(77)
    out["L2_15_077"] = -mom
    # L2_15_078: Momentum reversal 78
    mom = close.pct_change(78)
    out["L2_15_078"] = -mom
    # L2_15_079: Momentum reversal 79
    mom = close.pct_change(79)
    out["L2_15_079"] = -mom
    # L2_15_080: Momentum reversal 80
    mom = close.pct_change(80)
    out["L2_15_080"] = -mom
    # L2_15_081: Momentum reversal 81
    mom = close.pct_change(81)
    out["L2_15_081"] = -mom
    # L2_15_082: Momentum reversal 82
    mom = close.pct_change(82)
    out["L2_15_082"] = -mom
    # L2_15_083: Momentum reversal 83
    mom = close.pct_change(83)
    out["L2_15_083"] = -mom
    # L2_15_084: Momentum reversal 84
    mom = close.pct_change(84)
    out["L2_15_084"] = -mom
    # L2_15_085: Momentum reversal 85
    mom = close.pct_change(85)
    out["L2_15_085"] = -mom
    # L2_15_086: Momentum reversal 86
    mom = close.pct_change(86)
    out["L2_15_086"] = -mom
    # L2_15_087: Momentum reversal 87
    mom = close.pct_change(87)
    out["L2_15_087"] = -mom
    # L2_15_088: Momentum reversal 88
    mom = close.pct_change(88)
    out["L2_15_088"] = -mom
    # L2_15_089: Momentum reversal 89
    mom = close.pct_change(89)
    out["L2_15_089"] = -mom
    # L2_15_090: Momentum reversal 90
    mom = close.pct_change(90)
    out["L2_15_090"] = -mom
    # L2_15_091: Momentum reversal 91
    mom = close.pct_change(91)
    out["L2_15_091"] = -mom
    # L2_15_092: Momentum reversal 92
    mom = close.pct_change(92)
    out["L2_15_092"] = -mom
    # L2_15_093: Momentum reversal 93
    mom = close.pct_change(93)
    out["L2_15_093"] = -mom
    # L2_15_094: Momentum reversal 94
    mom = close.pct_change(94)
    out["L2_15_094"] = -mom
    # L2_15_095: Momentum reversal 95
    mom = close.pct_change(95)
    out["L2_15_095"] = -mom
    # L2_15_096: Momentum reversal 96
    mom = close.pct_change(96)
    out["L2_15_096"] = -mom
    # L2_15_097: Momentum reversal 97
    mom = close.pct_change(97)
    out["L2_15_097"] = -mom
    # L2_15_098: Momentum reversal 98
    mom = close.pct_change(98)
    out["L2_15_098"] = -mom
    # L2_15_099: Momentum reversal 99
    mom = close.pct_change(99)
    out["L2_15_099"] = -mom
    # L2_15_100: Momentum reversal 100
    mom = close.pct_change(100)
    out["L2_15_100"] = -mom

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
