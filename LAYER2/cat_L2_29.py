"""
Volume Change Distribution
Category ID: L2_29
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_29(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Volume Change Distribution features"""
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
    
    # L2_29_001: Volume change distribution 1
    vol_change = volume.pct_change(1)
    out["L2_29_001"] = vol_change
    # L2_29_002: Volume change distribution 2
    vol_change = volume.pct_change(2)
    out["L2_29_002"] = vol_change
    # L2_29_003: Volume change distribution 3
    vol_change = volume.pct_change(3)
    out["L2_29_003"] = vol_change
    # L2_29_004: Volume change distribution 4
    vol_change = volume.pct_change(4)
    out["L2_29_004"] = vol_change
    # L2_29_005: Volume change distribution 5
    vol_change = volume.pct_change(5)
    out["L2_29_005"] = vol_change
    # L2_29_006: Volume change distribution 6
    vol_change = volume.pct_change(6)
    out["L2_29_006"] = vol_change
    # L2_29_007: Volume change distribution 7
    vol_change = volume.pct_change(7)
    out["L2_29_007"] = vol_change
    # L2_29_008: Volume change distribution 8
    vol_change = volume.pct_change(8)
    out["L2_29_008"] = vol_change
    # L2_29_009: Volume change distribution 9
    vol_change = volume.pct_change(9)
    out["L2_29_009"] = vol_change
    # L2_29_010: Volume change distribution 10
    vol_change = volume.pct_change(10)
    out["L2_29_010"] = vol_change
    # L2_29_011: Volume change distribution 11
    vol_change = volume.pct_change(11)
    out["L2_29_011"] = vol_change
    # L2_29_012: Volume change distribution 12
    vol_change = volume.pct_change(12)
    out["L2_29_012"] = vol_change
    # L2_29_013: Volume change distribution 13
    vol_change = volume.pct_change(13)
    out["L2_29_013"] = vol_change
    # L2_29_014: Volume change distribution 14
    vol_change = volume.pct_change(14)
    out["L2_29_014"] = vol_change
    # L2_29_015: Volume change distribution 15
    vol_change = volume.pct_change(15)
    out["L2_29_015"] = vol_change
    # L2_29_016: Volume change distribution 16
    vol_change = volume.pct_change(16)
    out["L2_29_016"] = vol_change
    # L2_29_017: Volume change distribution 17
    vol_change = volume.pct_change(17)
    out["L2_29_017"] = vol_change
    # L2_29_018: Volume change distribution 18
    vol_change = volume.pct_change(18)
    out["L2_29_018"] = vol_change
    # L2_29_019: Volume change distribution 19
    vol_change = volume.pct_change(19)
    out["L2_29_019"] = vol_change
    # L2_29_020: Volume change distribution 20
    vol_change = volume.pct_change(20)
    out["L2_29_020"] = vol_change
    # L2_29_021: Volume change distribution 21
    vol_change = volume.pct_change(21)
    out["L2_29_021"] = vol_change
    # L2_29_022: Volume change distribution 22
    vol_change = volume.pct_change(22)
    out["L2_29_022"] = vol_change
    # L2_29_023: Volume change distribution 23
    vol_change = volume.pct_change(23)
    out["L2_29_023"] = vol_change
    # L2_29_024: Volume change distribution 24
    vol_change = volume.pct_change(24)
    out["L2_29_024"] = vol_change
    # L2_29_025: Volume change distribution 25
    vol_change = volume.pct_change(25)
    out["L2_29_025"] = vol_change
    # L2_29_026: Volume change distribution 26
    vol_change = volume.pct_change(26)
    out["L2_29_026"] = vol_change
    # L2_29_027: Volume change distribution 27
    vol_change = volume.pct_change(27)
    out["L2_29_027"] = vol_change
    # L2_29_028: Volume change distribution 28
    vol_change = volume.pct_change(28)
    out["L2_29_028"] = vol_change
    # L2_29_029: Volume change distribution 29
    vol_change = volume.pct_change(29)
    out["L2_29_029"] = vol_change
    # L2_29_030: Volume change distribution 30
    vol_change = volume.pct_change(30)
    out["L2_29_030"] = vol_change
    # L2_29_031: Volume change distribution 31
    vol_change = volume.pct_change(31)
    out["L2_29_031"] = vol_change
    # L2_29_032: Volume change distribution 32
    vol_change = volume.pct_change(32)
    out["L2_29_032"] = vol_change
    # L2_29_033: Volume change distribution 33
    vol_change = volume.pct_change(33)
    out["L2_29_033"] = vol_change
    # L2_29_034: Volume change distribution 34
    vol_change = volume.pct_change(34)
    out["L2_29_034"] = vol_change
    # L2_29_035: Volume change distribution 35
    vol_change = volume.pct_change(35)
    out["L2_29_035"] = vol_change
    # L2_29_036: Volume change distribution 36
    vol_change = volume.pct_change(36)
    out["L2_29_036"] = vol_change
    # L2_29_037: Volume change distribution 37
    vol_change = volume.pct_change(37)
    out["L2_29_037"] = vol_change
    # L2_29_038: Volume change distribution 38
    vol_change = volume.pct_change(38)
    out["L2_29_038"] = vol_change
    # L2_29_039: Volume change distribution 39
    vol_change = volume.pct_change(39)
    out["L2_29_039"] = vol_change
    # L2_29_040: Volume change distribution 40
    vol_change = volume.pct_change(40)
    out["L2_29_040"] = vol_change
    # L2_29_041: Volume change distribution 41
    vol_change = volume.pct_change(41)
    out["L2_29_041"] = vol_change
    # L2_29_042: Volume change distribution 42
    vol_change = volume.pct_change(42)
    out["L2_29_042"] = vol_change
    # L2_29_043: Volume change distribution 43
    vol_change = volume.pct_change(43)
    out["L2_29_043"] = vol_change
    # L2_29_044: Volume change distribution 44
    vol_change = volume.pct_change(44)
    out["L2_29_044"] = vol_change
    # L2_29_045: Volume change distribution 45
    vol_change = volume.pct_change(45)
    out["L2_29_045"] = vol_change
    # L2_29_046: Volume change distribution 46
    vol_change = volume.pct_change(46)
    out["L2_29_046"] = vol_change
    # L2_29_047: Volume change distribution 47
    vol_change = volume.pct_change(47)
    out["L2_29_047"] = vol_change
    # L2_29_048: Volume change distribution 48
    vol_change = volume.pct_change(48)
    out["L2_29_048"] = vol_change
    # L2_29_049: Volume change distribution 49
    vol_change = volume.pct_change(49)
    out["L2_29_049"] = vol_change
    # L2_29_050: Volume change distribution 50
    vol_change = volume.pct_change(50)
    out["L2_29_050"] = vol_change
    # L2_29_051: Volume change distribution 51
    vol_change = volume.pct_change(51)
    out["L2_29_051"] = vol_change
    # L2_29_052: Volume change distribution 52
    vol_change = volume.pct_change(52)
    out["L2_29_052"] = vol_change
    # L2_29_053: Volume change distribution 53
    vol_change = volume.pct_change(53)
    out["L2_29_053"] = vol_change
    # L2_29_054: Volume change distribution 54
    vol_change = volume.pct_change(54)
    out["L2_29_054"] = vol_change
    # L2_29_055: Volume change distribution 55
    vol_change = volume.pct_change(55)
    out["L2_29_055"] = vol_change
    # L2_29_056: Volume change distribution 56
    vol_change = volume.pct_change(56)
    out["L2_29_056"] = vol_change
    # L2_29_057: Volume change distribution 57
    vol_change = volume.pct_change(57)
    out["L2_29_057"] = vol_change
    # L2_29_058: Volume change distribution 58
    vol_change = volume.pct_change(58)
    out["L2_29_058"] = vol_change
    # L2_29_059: Volume change distribution 59
    vol_change = volume.pct_change(59)
    out["L2_29_059"] = vol_change
    # L2_29_060: Volume change distribution 60
    vol_change = volume.pct_change(60)
    out["L2_29_060"] = vol_change
    # L2_29_061: Volume change distribution 61
    vol_change = volume.pct_change(61)
    out["L2_29_061"] = vol_change
    # L2_29_062: Volume change distribution 62
    vol_change = volume.pct_change(62)
    out["L2_29_062"] = vol_change
    # L2_29_063: Volume change distribution 63
    vol_change = volume.pct_change(63)
    out["L2_29_063"] = vol_change
    # L2_29_064: Volume change distribution 64
    vol_change = volume.pct_change(64)
    out["L2_29_064"] = vol_change
    # L2_29_065: Volume change distribution 65
    vol_change = volume.pct_change(65)
    out["L2_29_065"] = vol_change
    # L2_29_066: Volume change distribution 66
    vol_change = volume.pct_change(66)
    out["L2_29_066"] = vol_change
    # L2_29_067: Volume change distribution 67
    vol_change = volume.pct_change(67)
    out["L2_29_067"] = vol_change
    # L2_29_068: Volume change distribution 68
    vol_change = volume.pct_change(68)
    out["L2_29_068"] = vol_change
    # L2_29_069: Volume change distribution 69
    vol_change = volume.pct_change(69)
    out["L2_29_069"] = vol_change
    # L2_29_070: Volume change distribution 70
    vol_change = volume.pct_change(70)
    out["L2_29_070"] = vol_change
    # L2_29_071: Volume change distribution 71
    vol_change = volume.pct_change(71)
    out["L2_29_071"] = vol_change
    # L2_29_072: Volume change distribution 72
    vol_change = volume.pct_change(72)
    out["L2_29_072"] = vol_change
    # L2_29_073: Volume change distribution 73
    vol_change = volume.pct_change(73)
    out["L2_29_073"] = vol_change
    # L2_29_074: Volume change distribution 74
    vol_change = volume.pct_change(74)
    out["L2_29_074"] = vol_change
    # L2_29_075: Volume change distribution 75
    vol_change = volume.pct_change(75)
    out["L2_29_075"] = vol_change
    # L2_29_076: Volume change distribution 76
    vol_change = volume.pct_change(76)
    out["L2_29_076"] = vol_change
    # L2_29_077: Volume change distribution 77
    vol_change = volume.pct_change(77)
    out["L2_29_077"] = vol_change
    # L2_29_078: Volume change distribution 78
    vol_change = volume.pct_change(78)
    out["L2_29_078"] = vol_change
    # L2_29_079: Volume change distribution 79
    vol_change = volume.pct_change(79)
    out["L2_29_079"] = vol_change
    # L2_29_080: Volume change distribution 80
    vol_change = volume.pct_change(80)
    out["L2_29_080"] = vol_change
    # L2_29_081: Volume change distribution 81
    vol_change = volume.pct_change(81)
    out["L2_29_081"] = vol_change
    # L2_29_082: Volume change distribution 82
    vol_change = volume.pct_change(82)
    out["L2_29_082"] = vol_change
    # L2_29_083: Volume change distribution 83
    vol_change = volume.pct_change(83)
    out["L2_29_083"] = vol_change
    # L2_29_084: Volume change distribution 84
    vol_change = volume.pct_change(84)
    out["L2_29_084"] = vol_change
    # L2_29_085: Volume change distribution 85
    vol_change = volume.pct_change(85)
    out["L2_29_085"] = vol_change
    # L2_29_086: Volume change distribution 86
    vol_change = volume.pct_change(86)
    out["L2_29_086"] = vol_change
    # L2_29_087: Volume change distribution 87
    vol_change = volume.pct_change(87)
    out["L2_29_087"] = vol_change
    # L2_29_088: Volume change distribution 88
    vol_change = volume.pct_change(88)
    out["L2_29_088"] = vol_change
    # L2_29_089: Volume change distribution 89
    vol_change = volume.pct_change(89)
    out["L2_29_089"] = vol_change
    # L2_29_090: Volume change distribution 90
    vol_change = volume.pct_change(90)
    out["L2_29_090"] = vol_change
    # L2_29_091: Volume change distribution 91
    vol_change = volume.pct_change(91)
    out["L2_29_091"] = vol_change
    # L2_29_092: Volume change distribution 92
    vol_change = volume.pct_change(92)
    out["L2_29_092"] = vol_change
    # L2_29_093: Volume change distribution 93
    vol_change = volume.pct_change(93)
    out["L2_29_093"] = vol_change
    # L2_29_094: Volume change distribution 94
    vol_change = volume.pct_change(94)
    out["L2_29_094"] = vol_change
    # L2_29_095: Volume change distribution 95
    vol_change = volume.pct_change(95)
    out["L2_29_095"] = vol_change
    # L2_29_096: Volume change distribution 96
    vol_change = volume.pct_change(96)
    out["L2_29_096"] = vol_change
    # L2_29_097: Volume change distribution 97
    vol_change = volume.pct_change(97)
    out["L2_29_097"] = vol_change
    # L2_29_098: Volume change distribution 98
    vol_change = volume.pct_change(98)
    out["L2_29_098"] = vol_change
    # L2_29_099: Volume change distribution 99
    vol_change = volume.pct_change(99)
    out["L2_29_099"] = vol_change
    # L2_29_100: Volume change distribution 100
    vol_change = volume.pct_change(100)
    out["L2_29_100"] = vol_change

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
