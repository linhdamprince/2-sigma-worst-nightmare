"""
Parabolic SAR
Category ID: L2_48
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_48(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Parabolic SAR features"""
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
    
    # L2_48_001: Parabolic SAR 1
    up_trend = close > close.shift(1)
    sar = close.shift(1) if up_trend else close.shift(1) * 1.02
    out["L2_48_001"] = (close - sar) / sar
    # L2_48_002: Parabolic SAR 2
    up_trend = close > close.shift(2)
    sar = close.shift(2) if up_trend else close.shift(2) * 1.02
    out["L2_48_002"] = (close - sar) / sar
    # L2_48_003: Parabolic SAR 3
    up_trend = close > close.shift(3)
    sar = close.shift(3) if up_trend else close.shift(3) * 1.02
    out["L2_48_003"] = (close - sar) / sar
    # L2_48_004: Parabolic SAR 4
    up_trend = close > close.shift(4)
    sar = close.shift(4) if up_trend else close.shift(4) * 1.02
    out["L2_48_004"] = (close - sar) / sar
    # L2_48_005: Parabolic SAR 5
    up_trend = close > close.shift(5)
    sar = close.shift(5) if up_trend else close.shift(5) * 1.02
    out["L2_48_005"] = (close - sar) / sar
    # L2_48_006: Parabolic SAR 6
    up_trend = close > close.shift(6)
    sar = close.shift(6) if up_trend else close.shift(6) * 1.02
    out["L2_48_006"] = (close - sar) / sar
    # L2_48_007: Parabolic SAR 7
    up_trend = close > close.shift(7)
    sar = close.shift(7) if up_trend else close.shift(7) * 1.02
    out["L2_48_007"] = (close - sar) / sar
    # L2_48_008: Parabolic SAR 8
    up_trend = close > close.shift(8)
    sar = close.shift(8) if up_trend else close.shift(8) * 1.02
    out["L2_48_008"] = (close - sar) / sar
    # L2_48_009: Parabolic SAR 9
    up_trend = close > close.shift(9)
    sar = close.shift(9) if up_trend else close.shift(9) * 1.02
    out["L2_48_009"] = (close - sar) / sar
    # L2_48_010: Parabolic SAR 10
    up_trend = close > close.shift(10)
    sar = close.shift(10) if up_trend else close.shift(10) * 1.02
    out["L2_48_010"] = (close - sar) / sar
    # L2_48_011: Parabolic SAR 11
    up_trend = close > close.shift(11)
    sar = close.shift(11) if up_trend else close.shift(11) * 1.02
    out["L2_48_011"] = (close - sar) / sar
    # L2_48_012: Parabolic SAR 12
    up_trend = close > close.shift(12)
    sar = close.shift(12) if up_trend else close.shift(12) * 1.02
    out["L2_48_012"] = (close - sar) / sar
    # L2_48_013: Parabolic SAR 13
    up_trend = close > close.shift(13)
    sar = close.shift(13) if up_trend else close.shift(13) * 1.02
    out["L2_48_013"] = (close - sar) / sar
    # L2_48_014: Parabolic SAR 14
    up_trend = close > close.shift(14)
    sar = close.shift(14) if up_trend else close.shift(14) * 1.02
    out["L2_48_014"] = (close - sar) / sar
    # L2_48_015: Parabolic SAR 15
    up_trend = close > close.shift(15)
    sar = close.shift(15) if up_trend else close.shift(15) * 1.02
    out["L2_48_015"] = (close - sar) / sar
    # L2_48_016: Parabolic SAR 16
    up_trend = close > close.shift(16)
    sar = close.shift(16) if up_trend else close.shift(16) * 1.02
    out["L2_48_016"] = (close - sar) / sar
    # L2_48_017: Parabolic SAR 17
    up_trend = close > close.shift(17)
    sar = close.shift(17) if up_trend else close.shift(17) * 1.02
    out["L2_48_017"] = (close - sar) / sar
    # L2_48_018: Parabolic SAR 18
    up_trend = close > close.shift(18)
    sar = close.shift(18) if up_trend else close.shift(18) * 1.02
    out["L2_48_018"] = (close - sar) / sar
    # L2_48_019: Parabolic SAR 19
    up_trend = close > close.shift(19)
    sar = close.shift(19) if up_trend else close.shift(19) * 1.02
    out["L2_48_019"] = (close - sar) / sar
    # L2_48_020: Parabolic SAR 20
    up_trend = close > close.shift(20)
    sar = close.shift(20) if up_trend else close.shift(20) * 1.02
    out["L2_48_020"] = (close - sar) / sar
    # L2_48_021: Parabolic SAR 21
    up_trend = close > close.shift(21)
    sar = close.shift(21) if up_trend else close.shift(21) * 1.02
    out["L2_48_021"] = (close - sar) / sar
    # L2_48_022: Parabolic SAR 22
    up_trend = close > close.shift(22)
    sar = close.shift(22) if up_trend else close.shift(22) * 1.02
    out["L2_48_022"] = (close - sar) / sar
    # L2_48_023: Parabolic SAR 23
    up_trend = close > close.shift(23)
    sar = close.shift(23) if up_trend else close.shift(23) * 1.02
    out["L2_48_023"] = (close - sar) / sar
    # L2_48_024: Parabolic SAR 24
    up_trend = close > close.shift(24)
    sar = close.shift(24) if up_trend else close.shift(24) * 1.02
    out["L2_48_024"] = (close - sar) / sar
    # L2_48_025: Parabolic SAR 25
    up_trend = close > close.shift(25)
    sar = close.shift(25) if up_trend else close.shift(25) * 1.02
    out["L2_48_025"] = (close - sar) / sar
    # L2_48_026: Parabolic SAR 26
    up_trend = close > close.shift(26)
    sar = close.shift(26) if up_trend else close.shift(26) * 1.02
    out["L2_48_026"] = (close - sar) / sar
    # L2_48_027: Parabolic SAR 27
    up_trend = close > close.shift(27)
    sar = close.shift(27) if up_trend else close.shift(27) * 1.02
    out["L2_48_027"] = (close - sar) / sar
    # L2_48_028: Parabolic SAR 28
    up_trend = close > close.shift(28)
    sar = close.shift(28) if up_trend else close.shift(28) * 1.02
    out["L2_48_028"] = (close - sar) / sar
    # L2_48_029: Parabolic SAR 29
    up_trend = close > close.shift(29)
    sar = close.shift(29) if up_trend else close.shift(29) * 1.02
    out["L2_48_029"] = (close - sar) / sar
    # L2_48_030: Parabolic SAR 30
    up_trend = close > close.shift(30)
    sar = close.shift(30) if up_trend else close.shift(30) * 1.02
    out["L2_48_030"] = (close - sar) / sar
    # L2_48_031: Parabolic SAR 31
    up_trend = close > close.shift(31)
    sar = close.shift(31) if up_trend else close.shift(31) * 1.02
    out["L2_48_031"] = (close - sar) / sar
    # L2_48_032: Parabolic SAR 32
    up_trend = close > close.shift(32)
    sar = close.shift(32) if up_trend else close.shift(32) * 1.02
    out["L2_48_032"] = (close - sar) / sar
    # L2_48_033: Parabolic SAR 33
    up_trend = close > close.shift(33)
    sar = close.shift(33) if up_trend else close.shift(33) * 1.02
    out["L2_48_033"] = (close - sar) / sar
    # L2_48_034: Parabolic SAR 34
    up_trend = close > close.shift(34)
    sar = close.shift(34) if up_trend else close.shift(34) * 1.02
    out["L2_48_034"] = (close - sar) / sar
    # L2_48_035: Parabolic SAR 35
    up_trend = close > close.shift(35)
    sar = close.shift(35) if up_trend else close.shift(35) * 1.02
    out["L2_48_035"] = (close - sar) / sar
    # L2_48_036: Parabolic SAR 36
    up_trend = close > close.shift(36)
    sar = close.shift(36) if up_trend else close.shift(36) * 1.02
    out["L2_48_036"] = (close - sar) / sar
    # L2_48_037: Parabolic SAR 37
    up_trend = close > close.shift(37)
    sar = close.shift(37) if up_trend else close.shift(37) * 1.02
    out["L2_48_037"] = (close - sar) / sar
    # L2_48_038: Parabolic SAR 38
    up_trend = close > close.shift(38)
    sar = close.shift(38) if up_trend else close.shift(38) * 1.02
    out["L2_48_038"] = (close - sar) / sar
    # L2_48_039: Parabolic SAR 39
    up_trend = close > close.shift(39)
    sar = close.shift(39) if up_trend else close.shift(39) * 1.02
    out["L2_48_039"] = (close - sar) / sar
    # L2_48_040: Parabolic SAR 40
    up_trend = close > close.shift(40)
    sar = close.shift(40) if up_trend else close.shift(40) * 1.02
    out["L2_48_040"] = (close - sar) / sar
    # L2_48_041: Parabolic SAR 41
    up_trend = close > close.shift(41)
    sar = close.shift(41) if up_trend else close.shift(41) * 1.02
    out["L2_48_041"] = (close - sar) / sar
    # L2_48_042: Parabolic SAR 42
    up_trend = close > close.shift(42)
    sar = close.shift(42) if up_trend else close.shift(42) * 1.02
    out["L2_48_042"] = (close - sar) / sar
    # L2_48_043: Parabolic SAR 43
    up_trend = close > close.shift(43)
    sar = close.shift(43) if up_trend else close.shift(43) * 1.02
    out["L2_48_043"] = (close - sar) / sar
    # L2_48_044: Parabolic SAR 44
    up_trend = close > close.shift(44)
    sar = close.shift(44) if up_trend else close.shift(44) * 1.02
    out["L2_48_044"] = (close - sar) / sar
    # L2_48_045: Parabolic SAR 45
    up_trend = close > close.shift(45)
    sar = close.shift(45) if up_trend else close.shift(45) * 1.02
    out["L2_48_045"] = (close - sar) / sar
    # L2_48_046: Parabolic SAR 46
    up_trend = close > close.shift(46)
    sar = close.shift(46) if up_trend else close.shift(46) * 1.02
    out["L2_48_046"] = (close - sar) / sar
    # L2_48_047: Parabolic SAR 47
    up_trend = close > close.shift(47)
    sar = close.shift(47) if up_trend else close.shift(47) * 1.02
    out["L2_48_047"] = (close - sar) / sar
    # L2_48_048: Parabolic SAR 48
    up_trend = close > close.shift(48)
    sar = close.shift(48) if up_trend else close.shift(48) * 1.02
    out["L2_48_048"] = (close - sar) / sar
    # L2_48_049: Parabolic SAR 49
    up_trend = close > close.shift(49)
    sar = close.shift(49) if up_trend else close.shift(49) * 1.02
    out["L2_48_049"] = (close - sar) / sar
    # L2_48_050: Parabolic SAR 50
    up_trend = close > close.shift(50)
    sar = close.shift(50) if up_trend else close.shift(50) * 1.02
    out["L2_48_050"] = (close - sar) / sar
    # L2_48_051: Parabolic SAR 51
    up_trend = close > close.shift(51)
    sar = close.shift(51) if up_trend else close.shift(51) * 1.02
    out["L2_48_051"] = (close - sar) / sar
    # L2_48_052: Parabolic SAR 52
    up_trend = close > close.shift(52)
    sar = close.shift(52) if up_trend else close.shift(52) * 1.02
    out["L2_48_052"] = (close - sar) / sar
    # L2_48_053: Parabolic SAR 53
    up_trend = close > close.shift(53)
    sar = close.shift(53) if up_trend else close.shift(53) * 1.02
    out["L2_48_053"] = (close - sar) / sar
    # L2_48_054: Parabolic SAR 54
    up_trend = close > close.shift(54)
    sar = close.shift(54) if up_trend else close.shift(54) * 1.02
    out["L2_48_054"] = (close - sar) / sar
    # L2_48_055: Parabolic SAR 55
    up_trend = close > close.shift(55)
    sar = close.shift(55) if up_trend else close.shift(55) * 1.02
    out["L2_48_055"] = (close - sar) / sar
    # L2_48_056: Parabolic SAR 56
    up_trend = close > close.shift(56)
    sar = close.shift(56) if up_trend else close.shift(56) * 1.02
    out["L2_48_056"] = (close - sar) / sar
    # L2_48_057: Parabolic SAR 57
    up_trend = close > close.shift(57)
    sar = close.shift(57) if up_trend else close.shift(57) * 1.02
    out["L2_48_057"] = (close - sar) / sar
    # L2_48_058: Parabolic SAR 58
    up_trend = close > close.shift(58)
    sar = close.shift(58) if up_trend else close.shift(58) * 1.02
    out["L2_48_058"] = (close - sar) / sar
    # L2_48_059: Parabolic SAR 59
    up_trend = close > close.shift(59)
    sar = close.shift(59) if up_trend else close.shift(59) * 1.02
    out["L2_48_059"] = (close - sar) / sar
    # L2_48_060: Parabolic SAR 60
    up_trend = close > close.shift(60)
    sar = close.shift(60) if up_trend else close.shift(60) * 1.02
    out["L2_48_060"] = (close - sar) / sar
    # L2_48_061: Parabolic SAR 61
    up_trend = close > close.shift(61)
    sar = close.shift(61) if up_trend else close.shift(61) * 1.02
    out["L2_48_061"] = (close - sar) / sar
    # L2_48_062: Parabolic SAR 62
    up_trend = close > close.shift(62)
    sar = close.shift(62) if up_trend else close.shift(62) * 1.02
    out["L2_48_062"] = (close - sar) / sar
    # L2_48_063: Parabolic SAR 63
    up_trend = close > close.shift(63)
    sar = close.shift(63) if up_trend else close.shift(63) * 1.02
    out["L2_48_063"] = (close - sar) / sar
    # L2_48_064: Parabolic SAR 64
    up_trend = close > close.shift(64)
    sar = close.shift(64) if up_trend else close.shift(64) * 1.02
    out["L2_48_064"] = (close - sar) / sar
    # L2_48_065: Parabolic SAR 65
    up_trend = close > close.shift(65)
    sar = close.shift(65) if up_trend else close.shift(65) * 1.02
    out["L2_48_065"] = (close - sar) / sar
    # L2_48_066: Parabolic SAR 66
    up_trend = close > close.shift(66)
    sar = close.shift(66) if up_trend else close.shift(66) * 1.02
    out["L2_48_066"] = (close - sar) / sar
    # L2_48_067: Parabolic SAR 67
    up_trend = close > close.shift(67)
    sar = close.shift(67) if up_trend else close.shift(67) * 1.02
    out["L2_48_067"] = (close - sar) / sar
    # L2_48_068: Parabolic SAR 68
    up_trend = close > close.shift(68)
    sar = close.shift(68) if up_trend else close.shift(68) * 1.02
    out["L2_48_068"] = (close - sar) / sar
    # L2_48_069: Parabolic SAR 69
    up_trend = close > close.shift(69)
    sar = close.shift(69) if up_trend else close.shift(69) * 1.02
    out["L2_48_069"] = (close - sar) / sar
    # L2_48_070: Parabolic SAR 70
    up_trend = close > close.shift(70)
    sar = close.shift(70) if up_trend else close.shift(70) * 1.02
    out["L2_48_070"] = (close - sar) / sar
    # L2_48_071: Parabolic SAR 71
    up_trend = close > close.shift(71)
    sar = close.shift(71) if up_trend else close.shift(71) * 1.02
    out["L2_48_071"] = (close - sar) / sar
    # L2_48_072: Parabolic SAR 72
    up_trend = close > close.shift(72)
    sar = close.shift(72) if up_trend else close.shift(72) * 1.02
    out["L2_48_072"] = (close - sar) / sar
    # L2_48_073: Parabolic SAR 73
    up_trend = close > close.shift(73)
    sar = close.shift(73) if up_trend else close.shift(73) * 1.02
    out["L2_48_073"] = (close - sar) / sar
    # L2_48_074: Parabolic SAR 74
    up_trend = close > close.shift(74)
    sar = close.shift(74) if up_trend else close.shift(74) * 1.02
    out["L2_48_074"] = (close - sar) / sar
    # L2_48_075: Parabolic SAR 75
    up_trend = close > close.shift(75)
    sar = close.shift(75) if up_trend else close.shift(75) * 1.02
    out["L2_48_075"] = (close - sar) / sar
    # L2_48_076: Parabolic SAR 76
    up_trend = close > close.shift(76)
    sar = close.shift(76) if up_trend else close.shift(76) * 1.02
    out["L2_48_076"] = (close - sar) / sar
    # L2_48_077: Parabolic SAR 77
    up_trend = close > close.shift(77)
    sar = close.shift(77) if up_trend else close.shift(77) * 1.02
    out["L2_48_077"] = (close - sar) / sar
    # L2_48_078: Parabolic SAR 78
    up_trend = close > close.shift(78)
    sar = close.shift(78) if up_trend else close.shift(78) * 1.02
    out["L2_48_078"] = (close - sar) / sar
    # L2_48_079: Parabolic SAR 79
    up_trend = close > close.shift(79)
    sar = close.shift(79) if up_trend else close.shift(79) * 1.02
    out["L2_48_079"] = (close - sar) / sar
    # L2_48_080: Parabolic SAR 80
    up_trend = close > close.shift(80)
    sar = close.shift(80) if up_trend else close.shift(80) * 1.02
    out["L2_48_080"] = (close - sar) / sar
    # L2_48_081: Parabolic SAR 81
    up_trend = close > close.shift(81)
    sar = close.shift(81) if up_trend else close.shift(81) * 1.02
    out["L2_48_081"] = (close - sar) / sar
    # L2_48_082: Parabolic SAR 82
    up_trend = close > close.shift(82)
    sar = close.shift(82) if up_trend else close.shift(82) * 1.02
    out["L2_48_082"] = (close - sar) / sar
    # L2_48_083: Parabolic SAR 83
    up_trend = close > close.shift(83)
    sar = close.shift(83) if up_trend else close.shift(83) * 1.02
    out["L2_48_083"] = (close - sar) / sar
    # L2_48_084: Parabolic SAR 84
    up_trend = close > close.shift(84)
    sar = close.shift(84) if up_trend else close.shift(84) * 1.02
    out["L2_48_084"] = (close - sar) / sar
    # L2_48_085: Parabolic SAR 85
    up_trend = close > close.shift(85)
    sar = close.shift(85) if up_trend else close.shift(85) * 1.02
    out["L2_48_085"] = (close - sar) / sar
    # L2_48_086: Parabolic SAR 86
    up_trend = close > close.shift(86)
    sar = close.shift(86) if up_trend else close.shift(86) * 1.02
    out["L2_48_086"] = (close - sar) / sar
    # L2_48_087: Parabolic SAR 87
    up_trend = close > close.shift(87)
    sar = close.shift(87) if up_trend else close.shift(87) * 1.02
    out["L2_48_087"] = (close - sar) / sar
    # L2_48_088: Parabolic SAR 88
    up_trend = close > close.shift(88)
    sar = close.shift(88) if up_trend else close.shift(88) * 1.02
    out["L2_48_088"] = (close - sar) / sar
    # L2_48_089: Parabolic SAR 89
    up_trend = close > close.shift(89)
    sar = close.shift(89) if up_trend else close.shift(89) * 1.02
    out["L2_48_089"] = (close - sar) / sar
    # L2_48_090: Parabolic SAR 90
    up_trend = close > close.shift(90)
    sar = close.shift(90) if up_trend else close.shift(90) * 1.02
    out["L2_48_090"] = (close - sar) / sar
    # L2_48_091: Parabolic SAR 91
    up_trend = close > close.shift(91)
    sar = close.shift(91) if up_trend else close.shift(91) * 1.02
    out["L2_48_091"] = (close - sar) / sar
    # L2_48_092: Parabolic SAR 92
    up_trend = close > close.shift(92)
    sar = close.shift(92) if up_trend else close.shift(92) * 1.02
    out["L2_48_092"] = (close - sar) / sar
    # L2_48_093: Parabolic SAR 93
    up_trend = close > close.shift(93)
    sar = close.shift(93) if up_trend else close.shift(93) * 1.02
    out["L2_48_093"] = (close - sar) / sar
    # L2_48_094: Parabolic SAR 94
    up_trend = close > close.shift(94)
    sar = close.shift(94) if up_trend else close.shift(94) * 1.02
    out["L2_48_094"] = (close - sar) / sar
    # L2_48_095: Parabolic SAR 95
    up_trend = close > close.shift(95)
    sar = close.shift(95) if up_trend else close.shift(95) * 1.02
    out["L2_48_095"] = (close - sar) / sar
    # L2_48_096: Parabolic SAR 96
    up_trend = close > close.shift(96)
    sar = close.shift(96) if up_trend else close.shift(96) * 1.02
    out["L2_48_096"] = (close - sar) / sar
    # L2_48_097: Parabolic SAR 97
    up_trend = close > close.shift(97)
    sar = close.shift(97) if up_trend else close.shift(97) * 1.02
    out["L2_48_097"] = (close - sar) / sar
    # L2_48_098: Parabolic SAR 98
    up_trend = close > close.shift(98)
    sar = close.shift(98) if up_trend else close.shift(98) * 1.02
    out["L2_48_098"] = (close - sar) / sar
    # L2_48_099: Parabolic SAR 99
    up_trend = close > close.shift(99)
    sar = close.shift(99) if up_trend else close.shift(99) * 1.02
    out["L2_48_099"] = (close - sar) / sar
    # L2_48_100: Parabolic SAR 100
    up_trend = close > close.shift(100)
    sar = close.shift(100) if up_trend else close.shift(100) * 1.02
    out["L2_48_100"] = (close - sar) / sar

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
