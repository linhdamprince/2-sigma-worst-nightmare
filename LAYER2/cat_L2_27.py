"""
Tick Volume Analysis
Category ID: L2_27
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_27(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Tick Volume Analysis features"""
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
    
    # L2_27_001: Tick volume 1
    tick_vol = volume.diff(1)
    out["L2_27_001"] = tick_vol
    # L2_27_002: Tick volume 2
    tick_vol = volume.diff(2)
    out["L2_27_002"] = tick_vol
    # L2_27_003: Tick volume 3
    tick_vol = volume.diff(3)
    out["L2_27_003"] = tick_vol
    # L2_27_004: Tick volume 4
    tick_vol = volume.diff(4)
    out["L2_27_004"] = tick_vol
    # L2_27_005: Tick volume 5
    tick_vol = volume.diff(5)
    out["L2_27_005"] = tick_vol
    # L2_27_006: Tick volume 6
    tick_vol = volume.diff(6)
    out["L2_27_006"] = tick_vol
    # L2_27_007: Tick volume 7
    tick_vol = volume.diff(7)
    out["L2_27_007"] = tick_vol
    # L2_27_008: Tick volume 8
    tick_vol = volume.diff(8)
    out["L2_27_008"] = tick_vol
    # L2_27_009: Tick volume 9
    tick_vol = volume.diff(9)
    out["L2_27_009"] = tick_vol
    # L2_27_010: Tick volume 10
    tick_vol = volume.diff(10)
    out["L2_27_010"] = tick_vol
    # L2_27_011: Tick volume 11
    tick_vol = volume.diff(11)
    out["L2_27_011"] = tick_vol
    # L2_27_012: Tick volume 12
    tick_vol = volume.diff(12)
    out["L2_27_012"] = tick_vol
    # L2_27_013: Tick volume 13
    tick_vol = volume.diff(13)
    out["L2_27_013"] = tick_vol
    # L2_27_014: Tick volume 14
    tick_vol = volume.diff(14)
    out["L2_27_014"] = tick_vol
    # L2_27_015: Tick volume 15
    tick_vol = volume.diff(15)
    out["L2_27_015"] = tick_vol
    # L2_27_016: Tick volume 16
    tick_vol = volume.diff(16)
    out["L2_27_016"] = tick_vol
    # L2_27_017: Tick volume 17
    tick_vol = volume.diff(17)
    out["L2_27_017"] = tick_vol
    # L2_27_018: Tick volume 18
    tick_vol = volume.diff(18)
    out["L2_27_018"] = tick_vol
    # L2_27_019: Tick volume 19
    tick_vol = volume.diff(19)
    out["L2_27_019"] = tick_vol
    # L2_27_020: Tick volume 20
    tick_vol = volume.diff(20)
    out["L2_27_020"] = tick_vol
    # L2_27_021: Tick volume 21
    tick_vol = volume.diff(21)
    out["L2_27_021"] = tick_vol
    # L2_27_022: Tick volume 22
    tick_vol = volume.diff(22)
    out["L2_27_022"] = tick_vol
    # L2_27_023: Tick volume 23
    tick_vol = volume.diff(23)
    out["L2_27_023"] = tick_vol
    # L2_27_024: Tick volume 24
    tick_vol = volume.diff(24)
    out["L2_27_024"] = tick_vol
    # L2_27_025: Tick volume 25
    tick_vol = volume.diff(25)
    out["L2_27_025"] = tick_vol
    # L2_27_026: Tick volume 26
    tick_vol = volume.diff(26)
    out["L2_27_026"] = tick_vol
    # L2_27_027: Tick volume 27
    tick_vol = volume.diff(27)
    out["L2_27_027"] = tick_vol
    # L2_27_028: Tick volume 28
    tick_vol = volume.diff(28)
    out["L2_27_028"] = tick_vol
    # L2_27_029: Tick volume 29
    tick_vol = volume.diff(29)
    out["L2_27_029"] = tick_vol
    # L2_27_030: Tick volume 30
    tick_vol = volume.diff(30)
    out["L2_27_030"] = tick_vol
    # L2_27_031: Tick volume 31
    tick_vol = volume.diff(31)
    out["L2_27_031"] = tick_vol
    # L2_27_032: Tick volume 32
    tick_vol = volume.diff(32)
    out["L2_27_032"] = tick_vol
    # L2_27_033: Tick volume 33
    tick_vol = volume.diff(33)
    out["L2_27_033"] = tick_vol
    # L2_27_034: Tick volume 34
    tick_vol = volume.diff(34)
    out["L2_27_034"] = tick_vol
    # L2_27_035: Tick volume 35
    tick_vol = volume.diff(35)
    out["L2_27_035"] = tick_vol
    # L2_27_036: Tick volume 36
    tick_vol = volume.diff(36)
    out["L2_27_036"] = tick_vol
    # L2_27_037: Tick volume 37
    tick_vol = volume.diff(37)
    out["L2_27_037"] = tick_vol
    # L2_27_038: Tick volume 38
    tick_vol = volume.diff(38)
    out["L2_27_038"] = tick_vol
    # L2_27_039: Tick volume 39
    tick_vol = volume.diff(39)
    out["L2_27_039"] = tick_vol
    # L2_27_040: Tick volume 40
    tick_vol = volume.diff(40)
    out["L2_27_040"] = tick_vol
    # L2_27_041: Tick volume 41
    tick_vol = volume.diff(41)
    out["L2_27_041"] = tick_vol
    # L2_27_042: Tick volume 42
    tick_vol = volume.diff(42)
    out["L2_27_042"] = tick_vol
    # L2_27_043: Tick volume 43
    tick_vol = volume.diff(43)
    out["L2_27_043"] = tick_vol
    # L2_27_044: Tick volume 44
    tick_vol = volume.diff(44)
    out["L2_27_044"] = tick_vol
    # L2_27_045: Tick volume 45
    tick_vol = volume.diff(45)
    out["L2_27_045"] = tick_vol
    # L2_27_046: Tick volume 46
    tick_vol = volume.diff(46)
    out["L2_27_046"] = tick_vol
    # L2_27_047: Tick volume 47
    tick_vol = volume.diff(47)
    out["L2_27_047"] = tick_vol
    # L2_27_048: Tick volume 48
    tick_vol = volume.diff(48)
    out["L2_27_048"] = tick_vol
    # L2_27_049: Tick volume 49
    tick_vol = volume.diff(49)
    out["L2_27_049"] = tick_vol
    # L2_27_050: Tick volume 50
    tick_vol = volume.diff(50)
    out["L2_27_050"] = tick_vol
    # L2_27_051: Tick volume 51
    tick_vol = volume.diff(51)
    out["L2_27_051"] = tick_vol
    # L2_27_052: Tick volume 52
    tick_vol = volume.diff(52)
    out["L2_27_052"] = tick_vol
    # L2_27_053: Tick volume 53
    tick_vol = volume.diff(53)
    out["L2_27_053"] = tick_vol
    # L2_27_054: Tick volume 54
    tick_vol = volume.diff(54)
    out["L2_27_054"] = tick_vol
    # L2_27_055: Tick volume 55
    tick_vol = volume.diff(55)
    out["L2_27_055"] = tick_vol
    # L2_27_056: Tick volume 56
    tick_vol = volume.diff(56)
    out["L2_27_056"] = tick_vol
    # L2_27_057: Tick volume 57
    tick_vol = volume.diff(57)
    out["L2_27_057"] = tick_vol
    # L2_27_058: Tick volume 58
    tick_vol = volume.diff(58)
    out["L2_27_058"] = tick_vol
    # L2_27_059: Tick volume 59
    tick_vol = volume.diff(59)
    out["L2_27_059"] = tick_vol
    # L2_27_060: Tick volume 60
    tick_vol = volume.diff(60)
    out["L2_27_060"] = tick_vol
    # L2_27_061: Tick volume 61
    tick_vol = volume.diff(61)
    out["L2_27_061"] = tick_vol
    # L2_27_062: Tick volume 62
    tick_vol = volume.diff(62)
    out["L2_27_062"] = tick_vol
    # L2_27_063: Tick volume 63
    tick_vol = volume.diff(63)
    out["L2_27_063"] = tick_vol
    # L2_27_064: Tick volume 64
    tick_vol = volume.diff(64)
    out["L2_27_064"] = tick_vol
    # L2_27_065: Tick volume 65
    tick_vol = volume.diff(65)
    out["L2_27_065"] = tick_vol
    # L2_27_066: Tick volume 66
    tick_vol = volume.diff(66)
    out["L2_27_066"] = tick_vol
    # L2_27_067: Tick volume 67
    tick_vol = volume.diff(67)
    out["L2_27_067"] = tick_vol
    # L2_27_068: Tick volume 68
    tick_vol = volume.diff(68)
    out["L2_27_068"] = tick_vol
    # L2_27_069: Tick volume 69
    tick_vol = volume.diff(69)
    out["L2_27_069"] = tick_vol
    # L2_27_070: Tick volume 70
    tick_vol = volume.diff(70)
    out["L2_27_070"] = tick_vol
    # L2_27_071: Tick volume 71
    tick_vol = volume.diff(71)
    out["L2_27_071"] = tick_vol
    # L2_27_072: Tick volume 72
    tick_vol = volume.diff(72)
    out["L2_27_072"] = tick_vol
    # L2_27_073: Tick volume 73
    tick_vol = volume.diff(73)
    out["L2_27_073"] = tick_vol
    # L2_27_074: Tick volume 74
    tick_vol = volume.diff(74)
    out["L2_27_074"] = tick_vol
    # L2_27_075: Tick volume 75
    tick_vol = volume.diff(75)
    out["L2_27_075"] = tick_vol
    # L2_27_076: Tick volume 76
    tick_vol = volume.diff(76)
    out["L2_27_076"] = tick_vol
    # L2_27_077: Tick volume 77
    tick_vol = volume.diff(77)
    out["L2_27_077"] = tick_vol
    # L2_27_078: Tick volume 78
    tick_vol = volume.diff(78)
    out["L2_27_078"] = tick_vol
    # L2_27_079: Tick volume 79
    tick_vol = volume.diff(79)
    out["L2_27_079"] = tick_vol
    # L2_27_080: Tick volume 80
    tick_vol = volume.diff(80)
    out["L2_27_080"] = tick_vol
    # L2_27_081: Tick volume 81
    tick_vol = volume.diff(81)
    out["L2_27_081"] = tick_vol
    # L2_27_082: Tick volume 82
    tick_vol = volume.diff(82)
    out["L2_27_082"] = tick_vol
    # L2_27_083: Tick volume 83
    tick_vol = volume.diff(83)
    out["L2_27_083"] = tick_vol
    # L2_27_084: Tick volume 84
    tick_vol = volume.diff(84)
    out["L2_27_084"] = tick_vol
    # L2_27_085: Tick volume 85
    tick_vol = volume.diff(85)
    out["L2_27_085"] = tick_vol
    # L2_27_086: Tick volume 86
    tick_vol = volume.diff(86)
    out["L2_27_086"] = tick_vol
    # L2_27_087: Tick volume 87
    tick_vol = volume.diff(87)
    out["L2_27_087"] = tick_vol
    # L2_27_088: Tick volume 88
    tick_vol = volume.diff(88)
    out["L2_27_088"] = tick_vol
    # L2_27_089: Tick volume 89
    tick_vol = volume.diff(89)
    out["L2_27_089"] = tick_vol
    # L2_27_090: Tick volume 90
    tick_vol = volume.diff(90)
    out["L2_27_090"] = tick_vol
    # L2_27_091: Tick volume 91
    tick_vol = volume.diff(91)
    out["L2_27_091"] = tick_vol
    # L2_27_092: Tick volume 92
    tick_vol = volume.diff(92)
    out["L2_27_092"] = tick_vol
    # L2_27_093: Tick volume 93
    tick_vol = volume.diff(93)
    out["L2_27_093"] = tick_vol
    # L2_27_094: Tick volume 94
    tick_vol = volume.diff(94)
    out["L2_27_094"] = tick_vol
    # L2_27_095: Tick volume 95
    tick_vol = volume.diff(95)
    out["L2_27_095"] = tick_vol
    # L2_27_096: Tick volume 96
    tick_vol = volume.diff(96)
    out["L2_27_096"] = tick_vol
    # L2_27_097: Tick volume 97
    tick_vol = volume.diff(97)
    out["L2_27_097"] = tick_vol
    # L2_27_098: Tick volume 98
    tick_vol = volume.diff(98)
    out["L2_27_098"] = tick_vol
    # L2_27_099: Tick volume 99
    tick_vol = volume.diff(99)
    out["L2_27_099"] = tick_vol
    # L2_27_100: Tick volume 100
    tick_vol = volume.diff(100)
    out["L2_27_100"] = tick_vol

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
