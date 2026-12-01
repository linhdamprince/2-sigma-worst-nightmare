"""
Price Change Distribution
Category ID: L2_28
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_28(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Price Change Distribution features"""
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
    
    # L2_28_001: Price change distribution 1
    change = close.pct_change(1)
    out["L2_28_001"] = change
    # L2_28_002: Price change distribution 2
    change = close.pct_change(2)
    out["L2_28_002"] = change
    # L2_28_003: Price change distribution 3
    change = close.pct_change(3)
    out["L2_28_003"] = change
    # L2_28_004: Price change distribution 4
    change = close.pct_change(4)
    out["L2_28_004"] = change
    # L2_28_005: Price change distribution 5
    change = close.pct_change(5)
    out["L2_28_005"] = change
    # L2_28_006: Price change distribution 6
    change = close.pct_change(6)
    out["L2_28_006"] = change
    # L2_28_007: Price change distribution 7
    change = close.pct_change(7)
    out["L2_28_007"] = change
    # L2_28_008: Price change distribution 8
    change = close.pct_change(8)
    out["L2_28_008"] = change
    # L2_28_009: Price change distribution 9
    change = close.pct_change(9)
    out["L2_28_009"] = change
    # L2_28_010: Price change distribution 10
    change = close.pct_change(10)
    out["L2_28_010"] = change
    # L2_28_011: Price change distribution 11
    change = close.pct_change(11)
    out["L2_28_011"] = change
    # L2_28_012: Price change distribution 12
    change = close.pct_change(12)
    out["L2_28_012"] = change
    # L2_28_013: Price change distribution 13
    change = close.pct_change(13)
    out["L2_28_013"] = change
    # L2_28_014: Price change distribution 14
    change = close.pct_change(14)
    out["L2_28_014"] = change
    # L2_28_015: Price change distribution 15
    change = close.pct_change(15)
    out["L2_28_015"] = change
    # L2_28_016: Price change distribution 16
    change = close.pct_change(16)
    out["L2_28_016"] = change
    # L2_28_017: Price change distribution 17
    change = close.pct_change(17)
    out["L2_28_017"] = change
    # L2_28_018: Price change distribution 18
    change = close.pct_change(18)
    out["L2_28_018"] = change
    # L2_28_019: Price change distribution 19
    change = close.pct_change(19)
    out["L2_28_019"] = change
    # L2_28_020: Price change distribution 20
    change = close.pct_change(20)
    out["L2_28_020"] = change
    # L2_28_021: Price change distribution 21
    change = close.pct_change(21)
    out["L2_28_021"] = change
    # L2_28_022: Price change distribution 22
    change = close.pct_change(22)
    out["L2_28_022"] = change
    # L2_28_023: Price change distribution 23
    change = close.pct_change(23)
    out["L2_28_023"] = change
    # L2_28_024: Price change distribution 24
    change = close.pct_change(24)
    out["L2_28_024"] = change
    # L2_28_025: Price change distribution 25
    change = close.pct_change(25)
    out["L2_28_025"] = change
    # L2_28_026: Price change distribution 26
    change = close.pct_change(26)
    out["L2_28_026"] = change
    # L2_28_027: Price change distribution 27
    change = close.pct_change(27)
    out["L2_28_027"] = change
    # L2_28_028: Price change distribution 28
    change = close.pct_change(28)
    out["L2_28_028"] = change
    # L2_28_029: Price change distribution 29
    change = close.pct_change(29)
    out["L2_28_029"] = change
    # L2_28_030: Price change distribution 30
    change = close.pct_change(30)
    out["L2_28_030"] = change
    # L2_28_031: Price change distribution 31
    change = close.pct_change(31)
    out["L2_28_031"] = change
    # L2_28_032: Price change distribution 32
    change = close.pct_change(32)
    out["L2_28_032"] = change
    # L2_28_033: Price change distribution 33
    change = close.pct_change(33)
    out["L2_28_033"] = change
    # L2_28_034: Price change distribution 34
    change = close.pct_change(34)
    out["L2_28_034"] = change
    # L2_28_035: Price change distribution 35
    change = close.pct_change(35)
    out["L2_28_035"] = change
    # L2_28_036: Price change distribution 36
    change = close.pct_change(36)
    out["L2_28_036"] = change
    # L2_28_037: Price change distribution 37
    change = close.pct_change(37)
    out["L2_28_037"] = change
    # L2_28_038: Price change distribution 38
    change = close.pct_change(38)
    out["L2_28_038"] = change
    # L2_28_039: Price change distribution 39
    change = close.pct_change(39)
    out["L2_28_039"] = change
    # L2_28_040: Price change distribution 40
    change = close.pct_change(40)
    out["L2_28_040"] = change
    # L2_28_041: Price change distribution 41
    change = close.pct_change(41)
    out["L2_28_041"] = change
    # L2_28_042: Price change distribution 42
    change = close.pct_change(42)
    out["L2_28_042"] = change
    # L2_28_043: Price change distribution 43
    change = close.pct_change(43)
    out["L2_28_043"] = change
    # L2_28_044: Price change distribution 44
    change = close.pct_change(44)
    out["L2_28_044"] = change
    # L2_28_045: Price change distribution 45
    change = close.pct_change(45)
    out["L2_28_045"] = change
    # L2_28_046: Price change distribution 46
    change = close.pct_change(46)
    out["L2_28_046"] = change
    # L2_28_047: Price change distribution 47
    change = close.pct_change(47)
    out["L2_28_047"] = change
    # L2_28_048: Price change distribution 48
    change = close.pct_change(48)
    out["L2_28_048"] = change
    # L2_28_049: Price change distribution 49
    change = close.pct_change(49)
    out["L2_28_049"] = change
    # L2_28_050: Price change distribution 50
    change = close.pct_change(50)
    out["L2_28_050"] = change
    # L2_28_051: Price change distribution 51
    change = close.pct_change(51)
    out["L2_28_051"] = change
    # L2_28_052: Price change distribution 52
    change = close.pct_change(52)
    out["L2_28_052"] = change
    # L2_28_053: Price change distribution 53
    change = close.pct_change(53)
    out["L2_28_053"] = change
    # L2_28_054: Price change distribution 54
    change = close.pct_change(54)
    out["L2_28_054"] = change
    # L2_28_055: Price change distribution 55
    change = close.pct_change(55)
    out["L2_28_055"] = change
    # L2_28_056: Price change distribution 56
    change = close.pct_change(56)
    out["L2_28_056"] = change
    # L2_28_057: Price change distribution 57
    change = close.pct_change(57)
    out["L2_28_057"] = change
    # L2_28_058: Price change distribution 58
    change = close.pct_change(58)
    out["L2_28_058"] = change
    # L2_28_059: Price change distribution 59
    change = close.pct_change(59)
    out["L2_28_059"] = change
    # L2_28_060: Price change distribution 60
    change = close.pct_change(60)
    out["L2_28_060"] = change
    # L2_28_061: Price change distribution 61
    change = close.pct_change(61)
    out["L2_28_061"] = change
    # L2_28_062: Price change distribution 62
    change = close.pct_change(62)
    out["L2_28_062"] = change
    # L2_28_063: Price change distribution 63
    change = close.pct_change(63)
    out["L2_28_063"] = change
    # L2_28_064: Price change distribution 64
    change = close.pct_change(64)
    out["L2_28_064"] = change
    # L2_28_065: Price change distribution 65
    change = close.pct_change(65)
    out["L2_28_065"] = change
    # L2_28_066: Price change distribution 66
    change = close.pct_change(66)
    out["L2_28_066"] = change
    # L2_28_067: Price change distribution 67
    change = close.pct_change(67)
    out["L2_28_067"] = change
    # L2_28_068: Price change distribution 68
    change = close.pct_change(68)
    out["L2_28_068"] = change
    # L2_28_069: Price change distribution 69
    change = close.pct_change(69)
    out["L2_28_069"] = change
    # L2_28_070: Price change distribution 70
    change = close.pct_change(70)
    out["L2_28_070"] = change
    # L2_28_071: Price change distribution 71
    change = close.pct_change(71)
    out["L2_28_071"] = change
    # L2_28_072: Price change distribution 72
    change = close.pct_change(72)
    out["L2_28_072"] = change
    # L2_28_073: Price change distribution 73
    change = close.pct_change(73)
    out["L2_28_073"] = change
    # L2_28_074: Price change distribution 74
    change = close.pct_change(74)
    out["L2_28_074"] = change
    # L2_28_075: Price change distribution 75
    change = close.pct_change(75)
    out["L2_28_075"] = change
    # L2_28_076: Price change distribution 76
    change = close.pct_change(76)
    out["L2_28_076"] = change
    # L2_28_077: Price change distribution 77
    change = close.pct_change(77)
    out["L2_28_077"] = change
    # L2_28_078: Price change distribution 78
    change = close.pct_change(78)
    out["L2_28_078"] = change
    # L2_28_079: Price change distribution 79
    change = close.pct_change(79)
    out["L2_28_079"] = change
    # L2_28_080: Price change distribution 80
    change = close.pct_change(80)
    out["L2_28_080"] = change
    # L2_28_081: Price change distribution 81
    change = close.pct_change(81)
    out["L2_28_081"] = change
    # L2_28_082: Price change distribution 82
    change = close.pct_change(82)
    out["L2_28_082"] = change
    # L2_28_083: Price change distribution 83
    change = close.pct_change(83)
    out["L2_28_083"] = change
    # L2_28_084: Price change distribution 84
    change = close.pct_change(84)
    out["L2_28_084"] = change
    # L2_28_085: Price change distribution 85
    change = close.pct_change(85)
    out["L2_28_085"] = change
    # L2_28_086: Price change distribution 86
    change = close.pct_change(86)
    out["L2_28_086"] = change
    # L2_28_087: Price change distribution 87
    change = close.pct_change(87)
    out["L2_28_087"] = change
    # L2_28_088: Price change distribution 88
    change = close.pct_change(88)
    out["L2_28_088"] = change
    # L2_28_089: Price change distribution 89
    change = close.pct_change(89)
    out["L2_28_089"] = change
    # L2_28_090: Price change distribution 90
    change = close.pct_change(90)
    out["L2_28_090"] = change
    # L2_28_091: Price change distribution 91
    change = close.pct_change(91)
    out["L2_28_091"] = change
    # L2_28_092: Price change distribution 92
    change = close.pct_change(92)
    out["L2_28_092"] = change
    # L2_28_093: Price change distribution 93
    change = close.pct_change(93)
    out["L2_28_093"] = change
    # L2_28_094: Price change distribution 94
    change = close.pct_change(94)
    out["L2_28_094"] = change
    # L2_28_095: Price change distribution 95
    change = close.pct_change(95)
    out["L2_28_095"] = change
    # L2_28_096: Price change distribution 96
    change = close.pct_change(96)
    out["L2_28_096"] = change
    # L2_28_097: Price change distribution 97
    change = close.pct_change(97)
    out["L2_28_097"] = change
    # L2_28_098: Price change distribution 98
    change = close.pct_change(98)
    out["L2_28_098"] = change
    # L2_28_099: Price change distribution 99
    change = close.pct_change(99)
    out["L2_28_099"] = change
    # L2_28_100: Price change distribution 100
    change = close.pct_change(100)
    out["L2_28_100"] = change

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
