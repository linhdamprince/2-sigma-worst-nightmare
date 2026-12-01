"""
Price Momentum
Category ID: L2_05
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_05(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Price Momentum features"""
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
    
    # L2_05_001: Price momentum 1
    momentum = close.pct_change(1)
    out["L2_05_001"] = momentum
    # L2_05_002: Price momentum 2
    momentum = close.pct_change(2)
    out["L2_05_002"] = momentum
    # L2_05_003: Price momentum 3
    momentum = close.pct_change(3)
    out["L2_05_003"] = momentum
    # L2_05_004: Price momentum 4
    momentum = close.pct_change(4)
    out["L2_05_004"] = momentum
    # L2_05_005: Price momentum 5
    momentum = close.pct_change(5)
    out["L2_05_005"] = momentum
    # L2_05_006: Price momentum 6
    momentum = close.pct_change(6)
    out["L2_05_006"] = momentum
    # L2_05_007: Price momentum 7
    momentum = close.pct_change(7)
    out["L2_05_007"] = momentum
    # L2_05_008: Price momentum 8
    momentum = close.pct_change(8)
    out["L2_05_008"] = momentum
    # L2_05_009: Price momentum 9
    momentum = close.pct_change(9)
    out["L2_05_009"] = momentum
    # L2_05_010: Price momentum 10
    momentum = close.pct_change(10)
    out["L2_05_010"] = momentum
    # L2_05_011: Price momentum 11
    momentum = close.pct_change(11)
    out["L2_05_011"] = momentum
    # L2_05_012: Price momentum 12
    momentum = close.pct_change(12)
    out["L2_05_012"] = momentum
    # L2_05_013: Price momentum 13
    momentum = close.pct_change(13)
    out["L2_05_013"] = momentum
    # L2_05_014: Price momentum 14
    momentum = close.pct_change(14)
    out["L2_05_014"] = momentum
    # L2_05_015: Price momentum 15
    momentum = close.pct_change(15)
    out["L2_05_015"] = momentum
    # L2_05_016: Price momentum 16
    momentum = close.pct_change(16)
    out["L2_05_016"] = momentum
    # L2_05_017: Price momentum 17
    momentum = close.pct_change(17)
    out["L2_05_017"] = momentum
    # L2_05_018: Price momentum 18
    momentum = close.pct_change(18)
    out["L2_05_018"] = momentum
    # L2_05_019: Price momentum 19
    momentum = close.pct_change(19)
    out["L2_05_019"] = momentum
    # L2_05_020: Price momentum 20
    momentum = close.pct_change(20)
    out["L2_05_020"] = momentum
    # L2_05_021: Price momentum 21
    momentum = close.pct_change(21)
    out["L2_05_021"] = momentum
    # L2_05_022: Price momentum 22
    momentum = close.pct_change(22)
    out["L2_05_022"] = momentum
    # L2_05_023: Price momentum 23
    momentum = close.pct_change(23)
    out["L2_05_023"] = momentum
    # L2_05_024: Price momentum 24
    momentum = close.pct_change(24)
    out["L2_05_024"] = momentum
    # L2_05_025: Price momentum 25
    momentum = close.pct_change(25)
    out["L2_05_025"] = momentum
    # L2_05_026: Price momentum 26
    momentum = close.pct_change(26)
    out["L2_05_026"] = momentum
    # L2_05_027: Price momentum 27
    momentum = close.pct_change(27)
    out["L2_05_027"] = momentum
    # L2_05_028: Price momentum 28
    momentum = close.pct_change(28)
    out["L2_05_028"] = momentum
    # L2_05_029: Price momentum 29
    momentum = close.pct_change(29)
    out["L2_05_029"] = momentum
    # L2_05_030: Price momentum 30
    momentum = close.pct_change(30)
    out["L2_05_030"] = momentum
    # L2_05_031: Price momentum 31
    momentum = close.pct_change(31)
    out["L2_05_031"] = momentum
    # L2_05_032: Price momentum 32
    momentum = close.pct_change(32)
    out["L2_05_032"] = momentum
    # L2_05_033: Price momentum 33
    momentum = close.pct_change(33)
    out["L2_05_033"] = momentum
    # L2_05_034: Price momentum 34
    momentum = close.pct_change(34)
    out["L2_05_034"] = momentum
    # L2_05_035: Price momentum 35
    momentum = close.pct_change(35)
    out["L2_05_035"] = momentum
    # L2_05_036: Price momentum 36
    momentum = close.pct_change(36)
    out["L2_05_036"] = momentum
    # L2_05_037: Price momentum 37
    momentum = close.pct_change(37)
    out["L2_05_037"] = momentum
    # L2_05_038: Price momentum 38
    momentum = close.pct_change(38)
    out["L2_05_038"] = momentum
    # L2_05_039: Price momentum 39
    momentum = close.pct_change(39)
    out["L2_05_039"] = momentum
    # L2_05_040: Price momentum 40
    momentum = close.pct_change(40)
    out["L2_05_040"] = momentum
    # L2_05_041: Price momentum 41
    momentum = close.pct_change(41)
    out["L2_05_041"] = momentum
    # L2_05_042: Price momentum 42
    momentum = close.pct_change(42)
    out["L2_05_042"] = momentum
    # L2_05_043: Price momentum 43
    momentum = close.pct_change(43)
    out["L2_05_043"] = momentum
    # L2_05_044: Price momentum 44
    momentum = close.pct_change(44)
    out["L2_05_044"] = momentum
    # L2_05_045: Price momentum 45
    momentum = close.pct_change(45)
    out["L2_05_045"] = momentum
    # L2_05_046: Price momentum 46
    momentum = close.pct_change(46)
    out["L2_05_046"] = momentum
    # L2_05_047: Price momentum 47
    momentum = close.pct_change(47)
    out["L2_05_047"] = momentum
    # L2_05_048: Price momentum 48
    momentum = close.pct_change(48)
    out["L2_05_048"] = momentum
    # L2_05_049: Price momentum 49
    momentum = close.pct_change(49)
    out["L2_05_049"] = momentum
    # L2_05_050: Price momentum 50
    momentum = close.pct_change(50)
    out["L2_05_050"] = momentum
    # L2_05_051: Price momentum 51
    momentum = close.pct_change(51)
    out["L2_05_051"] = momentum
    # L2_05_052: Price momentum 52
    momentum = close.pct_change(52)
    out["L2_05_052"] = momentum
    # L2_05_053: Price momentum 53
    momentum = close.pct_change(53)
    out["L2_05_053"] = momentum
    # L2_05_054: Price momentum 54
    momentum = close.pct_change(54)
    out["L2_05_054"] = momentum
    # L2_05_055: Price momentum 55
    momentum = close.pct_change(55)
    out["L2_05_055"] = momentum
    # L2_05_056: Price momentum 56
    momentum = close.pct_change(56)
    out["L2_05_056"] = momentum
    # L2_05_057: Price momentum 57
    momentum = close.pct_change(57)
    out["L2_05_057"] = momentum
    # L2_05_058: Price momentum 58
    momentum = close.pct_change(58)
    out["L2_05_058"] = momentum
    # L2_05_059: Price momentum 59
    momentum = close.pct_change(59)
    out["L2_05_059"] = momentum
    # L2_05_060: Price momentum 60
    momentum = close.pct_change(60)
    out["L2_05_060"] = momentum
    # L2_05_061: Price momentum 61
    momentum = close.pct_change(61)
    out["L2_05_061"] = momentum
    # L2_05_062: Price momentum 62
    momentum = close.pct_change(62)
    out["L2_05_062"] = momentum
    # L2_05_063: Price momentum 63
    momentum = close.pct_change(63)
    out["L2_05_063"] = momentum
    # L2_05_064: Price momentum 64
    momentum = close.pct_change(64)
    out["L2_05_064"] = momentum
    # L2_05_065: Price momentum 65
    momentum = close.pct_change(65)
    out["L2_05_065"] = momentum
    # L2_05_066: Price momentum 66
    momentum = close.pct_change(66)
    out["L2_05_066"] = momentum
    # L2_05_067: Price momentum 67
    momentum = close.pct_change(67)
    out["L2_05_067"] = momentum
    # L2_05_068: Price momentum 68
    momentum = close.pct_change(68)
    out["L2_05_068"] = momentum
    # L2_05_069: Price momentum 69
    momentum = close.pct_change(69)
    out["L2_05_069"] = momentum
    # L2_05_070: Price momentum 70
    momentum = close.pct_change(70)
    out["L2_05_070"] = momentum
    # L2_05_071: Price momentum 71
    momentum = close.pct_change(71)
    out["L2_05_071"] = momentum
    # L2_05_072: Price momentum 72
    momentum = close.pct_change(72)
    out["L2_05_072"] = momentum
    # L2_05_073: Price momentum 73
    momentum = close.pct_change(73)
    out["L2_05_073"] = momentum
    # L2_05_074: Price momentum 74
    momentum = close.pct_change(74)
    out["L2_05_074"] = momentum
    # L2_05_075: Price momentum 75
    momentum = close.pct_change(75)
    out["L2_05_075"] = momentum
    # L2_05_076: Price momentum 76
    momentum = close.pct_change(76)
    out["L2_05_076"] = momentum
    # L2_05_077: Price momentum 77
    momentum = close.pct_change(77)
    out["L2_05_077"] = momentum
    # L2_05_078: Price momentum 78
    momentum = close.pct_change(78)
    out["L2_05_078"] = momentum
    # L2_05_079: Price momentum 79
    momentum = close.pct_change(79)
    out["L2_05_079"] = momentum
    # L2_05_080: Price momentum 80
    momentum = close.pct_change(80)
    out["L2_05_080"] = momentum
    # L2_05_081: Price momentum 81
    momentum = close.pct_change(81)
    out["L2_05_081"] = momentum
    # L2_05_082: Price momentum 82
    momentum = close.pct_change(82)
    out["L2_05_082"] = momentum
    # L2_05_083: Price momentum 83
    momentum = close.pct_change(83)
    out["L2_05_083"] = momentum
    # L2_05_084: Price momentum 84
    momentum = close.pct_change(84)
    out["L2_05_084"] = momentum
    # L2_05_085: Price momentum 85
    momentum = close.pct_change(85)
    out["L2_05_085"] = momentum
    # L2_05_086: Price momentum 86
    momentum = close.pct_change(86)
    out["L2_05_086"] = momentum
    # L2_05_087: Price momentum 87
    momentum = close.pct_change(87)
    out["L2_05_087"] = momentum
    # L2_05_088: Price momentum 88
    momentum = close.pct_change(88)
    out["L2_05_088"] = momentum
    # L2_05_089: Price momentum 89
    momentum = close.pct_change(89)
    out["L2_05_089"] = momentum
    # L2_05_090: Price momentum 90
    momentum = close.pct_change(90)
    out["L2_05_090"] = momentum
    # L2_05_091: Price momentum 91
    momentum = close.pct_change(91)
    out["L2_05_091"] = momentum
    # L2_05_092: Price momentum 92
    momentum = close.pct_change(92)
    out["L2_05_092"] = momentum
    # L2_05_093: Price momentum 93
    momentum = close.pct_change(93)
    out["L2_05_093"] = momentum
    # L2_05_094: Price momentum 94
    momentum = close.pct_change(94)
    out["L2_05_094"] = momentum
    # L2_05_095: Price momentum 95
    momentum = close.pct_change(95)
    out["L2_05_095"] = momentum
    # L2_05_096: Price momentum 96
    momentum = close.pct_change(96)
    out["L2_05_096"] = momentum
    # L2_05_097: Price momentum 97
    momentum = close.pct_change(97)
    out["L2_05_097"] = momentum
    # L2_05_098: Price momentum 98
    momentum = close.pct_change(98)
    out["L2_05_098"] = momentum
    # L2_05_099: Price momentum 99
    momentum = close.pct_change(99)
    out["L2_05_099"] = momentum
    # L2_05_100: Price momentum 100
    momentum = close.pct_change(100)
    out["L2_05_100"] = momentum

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
