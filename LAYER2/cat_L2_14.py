"""
Price Velocity
Category ID: L2_14
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_14(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Price Velocity features"""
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
    
    # L2_14_001: Price velocity 1
    velocity = close.diff(1)
    out["L2_14_001"] = velocity
    # L2_14_002: Price velocity 2
    velocity = close.diff(2)
    out["L2_14_002"] = velocity
    # L2_14_003: Price velocity 3
    velocity = close.diff(3)
    out["L2_14_003"] = velocity
    # L2_14_004: Price velocity 4
    velocity = close.diff(4)
    out["L2_14_004"] = velocity
    # L2_14_005: Price velocity 5
    velocity = close.diff(5)
    out["L2_14_005"] = velocity
    # L2_14_006: Price velocity 6
    velocity = close.diff(6)
    out["L2_14_006"] = velocity
    # L2_14_007: Price velocity 7
    velocity = close.diff(7)
    out["L2_14_007"] = velocity
    # L2_14_008: Price velocity 8
    velocity = close.diff(8)
    out["L2_14_008"] = velocity
    # L2_14_009: Price velocity 9
    velocity = close.diff(9)
    out["L2_14_009"] = velocity
    # L2_14_010: Price velocity 10
    velocity = close.diff(10)
    out["L2_14_010"] = velocity
    # L2_14_011: Price velocity 11
    velocity = close.diff(11)
    out["L2_14_011"] = velocity
    # L2_14_012: Price velocity 12
    velocity = close.diff(12)
    out["L2_14_012"] = velocity
    # L2_14_013: Price velocity 13
    velocity = close.diff(13)
    out["L2_14_013"] = velocity
    # L2_14_014: Price velocity 14
    velocity = close.diff(14)
    out["L2_14_014"] = velocity
    # L2_14_015: Price velocity 15
    velocity = close.diff(15)
    out["L2_14_015"] = velocity
    # L2_14_016: Price velocity 16
    velocity = close.diff(16)
    out["L2_14_016"] = velocity
    # L2_14_017: Price velocity 17
    velocity = close.diff(17)
    out["L2_14_017"] = velocity
    # L2_14_018: Price velocity 18
    velocity = close.diff(18)
    out["L2_14_018"] = velocity
    # L2_14_019: Price velocity 19
    velocity = close.diff(19)
    out["L2_14_019"] = velocity
    # L2_14_020: Price velocity 20
    velocity = close.diff(20)
    out["L2_14_020"] = velocity
    # L2_14_021: Price velocity 21
    velocity = close.diff(21)
    out["L2_14_021"] = velocity
    # L2_14_022: Price velocity 22
    velocity = close.diff(22)
    out["L2_14_022"] = velocity
    # L2_14_023: Price velocity 23
    velocity = close.diff(23)
    out["L2_14_023"] = velocity
    # L2_14_024: Price velocity 24
    velocity = close.diff(24)
    out["L2_14_024"] = velocity
    # L2_14_025: Price velocity 25
    velocity = close.diff(25)
    out["L2_14_025"] = velocity
    # L2_14_026: Price velocity 26
    velocity = close.diff(26)
    out["L2_14_026"] = velocity
    # L2_14_027: Price velocity 27
    velocity = close.diff(27)
    out["L2_14_027"] = velocity
    # L2_14_028: Price velocity 28
    velocity = close.diff(28)
    out["L2_14_028"] = velocity
    # L2_14_029: Price velocity 29
    velocity = close.diff(29)
    out["L2_14_029"] = velocity
    # L2_14_030: Price velocity 30
    velocity = close.diff(30)
    out["L2_14_030"] = velocity
    # L2_14_031: Price velocity 31
    velocity = close.diff(31)
    out["L2_14_031"] = velocity
    # L2_14_032: Price velocity 32
    velocity = close.diff(32)
    out["L2_14_032"] = velocity
    # L2_14_033: Price velocity 33
    velocity = close.diff(33)
    out["L2_14_033"] = velocity
    # L2_14_034: Price velocity 34
    velocity = close.diff(34)
    out["L2_14_034"] = velocity
    # L2_14_035: Price velocity 35
    velocity = close.diff(35)
    out["L2_14_035"] = velocity
    # L2_14_036: Price velocity 36
    velocity = close.diff(36)
    out["L2_14_036"] = velocity
    # L2_14_037: Price velocity 37
    velocity = close.diff(37)
    out["L2_14_037"] = velocity
    # L2_14_038: Price velocity 38
    velocity = close.diff(38)
    out["L2_14_038"] = velocity
    # L2_14_039: Price velocity 39
    velocity = close.diff(39)
    out["L2_14_039"] = velocity
    # L2_14_040: Price velocity 40
    velocity = close.diff(40)
    out["L2_14_040"] = velocity
    # L2_14_041: Price velocity 41
    velocity = close.diff(41)
    out["L2_14_041"] = velocity
    # L2_14_042: Price velocity 42
    velocity = close.diff(42)
    out["L2_14_042"] = velocity
    # L2_14_043: Price velocity 43
    velocity = close.diff(43)
    out["L2_14_043"] = velocity
    # L2_14_044: Price velocity 44
    velocity = close.diff(44)
    out["L2_14_044"] = velocity
    # L2_14_045: Price velocity 45
    velocity = close.diff(45)
    out["L2_14_045"] = velocity
    # L2_14_046: Price velocity 46
    velocity = close.diff(46)
    out["L2_14_046"] = velocity
    # L2_14_047: Price velocity 47
    velocity = close.diff(47)
    out["L2_14_047"] = velocity
    # L2_14_048: Price velocity 48
    velocity = close.diff(48)
    out["L2_14_048"] = velocity
    # L2_14_049: Price velocity 49
    velocity = close.diff(49)
    out["L2_14_049"] = velocity
    # L2_14_050: Price velocity 50
    velocity = close.diff(50)
    out["L2_14_050"] = velocity
    # L2_14_051: Price velocity 51
    velocity = close.diff(51)
    out["L2_14_051"] = velocity
    # L2_14_052: Price velocity 52
    velocity = close.diff(52)
    out["L2_14_052"] = velocity
    # L2_14_053: Price velocity 53
    velocity = close.diff(53)
    out["L2_14_053"] = velocity
    # L2_14_054: Price velocity 54
    velocity = close.diff(54)
    out["L2_14_054"] = velocity
    # L2_14_055: Price velocity 55
    velocity = close.diff(55)
    out["L2_14_055"] = velocity
    # L2_14_056: Price velocity 56
    velocity = close.diff(56)
    out["L2_14_056"] = velocity
    # L2_14_057: Price velocity 57
    velocity = close.diff(57)
    out["L2_14_057"] = velocity
    # L2_14_058: Price velocity 58
    velocity = close.diff(58)
    out["L2_14_058"] = velocity
    # L2_14_059: Price velocity 59
    velocity = close.diff(59)
    out["L2_14_059"] = velocity
    # L2_14_060: Price velocity 60
    velocity = close.diff(60)
    out["L2_14_060"] = velocity
    # L2_14_061: Price velocity 61
    velocity = close.diff(61)
    out["L2_14_061"] = velocity
    # L2_14_062: Price velocity 62
    velocity = close.diff(62)
    out["L2_14_062"] = velocity
    # L2_14_063: Price velocity 63
    velocity = close.diff(63)
    out["L2_14_063"] = velocity
    # L2_14_064: Price velocity 64
    velocity = close.diff(64)
    out["L2_14_064"] = velocity
    # L2_14_065: Price velocity 65
    velocity = close.diff(65)
    out["L2_14_065"] = velocity
    # L2_14_066: Price velocity 66
    velocity = close.diff(66)
    out["L2_14_066"] = velocity
    # L2_14_067: Price velocity 67
    velocity = close.diff(67)
    out["L2_14_067"] = velocity
    # L2_14_068: Price velocity 68
    velocity = close.diff(68)
    out["L2_14_068"] = velocity
    # L2_14_069: Price velocity 69
    velocity = close.diff(69)
    out["L2_14_069"] = velocity
    # L2_14_070: Price velocity 70
    velocity = close.diff(70)
    out["L2_14_070"] = velocity
    # L2_14_071: Price velocity 71
    velocity = close.diff(71)
    out["L2_14_071"] = velocity
    # L2_14_072: Price velocity 72
    velocity = close.diff(72)
    out["L2_14_072"] = velocity
    # L2_14_073: Price velocity 73
    velocity = close.diff(73)
    out["L2_14_073"] = velocity
    # L2_14_074: Price velocity 74
    velocity = close.diff(74)
    out["L2_14_074"] = velocity
    # L2_14_075: Price velocity 75
    velocity = close.diff(75)
    out["L2_14_075"] = velocity
    # L2_14_076: Price velocity 76
    velocity = close.diff(76)
    out["L2_14_076"] = velocity
    # L2_14_077: Price velocity 77
    velocity = close.diff(77)
    out["L2_14_077"] = velocity
    # L2_14_078: Price velocity 78
    velocity = close.diff(78)
    out["L2_14_078"] = velocity
    # L2_14_079: Price velocity 79
    velocity = close.diff(79)
    out["L2_14_079"] = velocity
    # L2_14_080: Price velocity 80
    velocity = close.diff(80)
    out["L2_14_080"] = velocity
    # L2_14_081: Price velocity 81
    velocity = close.diff(81)
    out["L2_14_081"] = velocity
    # L2_14_082: Price velocity 82
    velocity = close.diff(82)
    out["L2_14_082"] = velocity
    # L2_14_083: Price velocity 83
    velocity = close.diff(83)
    out["L2_14_083"] = velocity
    # L2_14_084: Price velocity 84
    velocity = close.diff(84)
    out["L2_14_084"] = velocity
    # L2_14_085: Price velocity 85
    velocity = close.diff(85)
    out["L2_14_085"] = velocity
    # L2_14_086: Price velocity 86
    velocity = close.diff(86)
    out["L2_14_086"] = velocity
    # L2_14_087: Price velocity 87
    velocity = close.diff(87)
    out["L2_14_087"] = velocity
    # L2_14_088: Price velocity 88
    velocity = close.diff(88)
    out["L2_14_088"] = velocity
    # L2_14_089: Price velocity 89
    velocity = close.diff(89)
    out["L2_14_089"] = velocity
    # L2_14_090: Price velocity 90
    velocity = close.diff(90)
    out["L2_14_090"] = velocity
    # L2_14_091: Price velocity 91
    velocity = close.diff(91)
    out["L2_14_091"] = velocity
    # L2_14_092: Price velocity 92
    velocity = close.diff(92)
    out["L2_14_092"] = velocity
    # L2_14_093: Price velocity 93
    velocity = close.diff(93)
    out["L2_14_093"] = velocity
    # L2_14_094: Price velocity 94
    velocity = close.diff(94)
    out["L2_14_094"] = velocity
    # L2_14_095: Price velocity 95
    velocity = close.diff(95)
    out["L2_14_095"] = velocity
    # L2_14_096: Price velocity 96
    velocity = close.diff(96)
    out["L2_14_096"] = velocity
    # L2_14_097: Price velocity 97
    velocity = close.diff(97)
    out["L2_14_097"] = velocity
    # L2_14_098: Price velocity 98
    velocity = close.diff(98)
    out["L2_14_098"] = velocity
    # L2_14_099: Price velocity 99
    velocity = close.diff(99)
    out["L2_14_099"] = velocity
    # L2_14_100: Price velocity 100
    velocity = close.diff(100)
    out["L2_14_100"] = velocity

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
