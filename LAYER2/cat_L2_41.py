"""
Momentum Score
Category ID: L2_41
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_41(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Momentum Score features"""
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
    
    # L2_41_001: Momentum score 1
    score = close.pct_change(1) * volume.pct_change(1)
    out["L2_41_001"] = score
    # L2_41_002: Momentum score 2
    score = close.pct_change(2) * volume.pct_change(2)
    out["L2_41_002"] = score
    # L2_41_003: Momentum score 3
    score = close.pct_change(3) * volume.pct_change(3)
    out["L2_41_003"] = score
    # L2_41_004: Momentum score 4
    score = close.pct_change(4) * volume.pct_change(4)
    out["L2_41_004"] = score
    # L2_41_005: Momentum score 5
    score = close.pct_change(5) * volume.pct_change(5)
    out["L2_41_005"] = score
    # L2_41_006: Momentum score 6
    score = close.pct_change(6) * volume.pct_change(6)
    out["L2_41_006"] = score
    # L2_41_007: Momentum score 7
    score = close.pct_change(7) * volume.pct_change(7)
    out["L2_41_007"] = score
    # L2_41_008: Momentum score 8
    score = close.pct_change(8) * volume.pct_change(8)
    out["L2_41_008"] = score
    # L2_41_009: Momentum score 9
    score = close.pct_change(9) * volume.pct_change(9)
    out["L2_41_009"] = score
    # L2_41_010: Momentum score 10
    score = close.pct_change(10) * volume.pct_change(10)
    out["L2_41_010"] = score
    # L2_41_011: Momentum score 11
    score = close.pct_change(11) * volume.pct_change(11)
    out["L2_41_011"] = score
    # L2_41_012: Momentum score 12
    score = close.pct_change(12) * volume.pct_change(12)
    out["L2_41_012"] = score
    # L2_41_013: Momentum score 13
    score = close.pct_change(13) * volume.pct_change(13)
    out["L2_41_013"] = score
    # L2_41_014: Momentum score 14
    score = close.pct_change(14) * volume.pct_change(14)
    out["L2_41_014"] = score
    # L2_41_015: Momentum score 15
    score = close.pct_change(15) * volume.pct_change(15)
    out["L2_41_015"] = score
    # L2_41_016: Momentum score 16
    score = close.pct_change(16) * volume.pct_change(16)
    out["L2_41_016"] = score
    # L2_41_017: Momentum score 17
    score = close.pct_change(17) * volume.pct_change(17)
    out["L2_41_017"] = score
    # L2_41_018: Momentum score 18
    score = close.pct_change(18) * volume.pct_change(18)
    out["L2_41_018"] = score
    # L2_41_019: Momentum score 19
    score = close.pct_change(19) * volume.pct_change(19)
    out["L2_41_019"] = score
    # L2_41_020: Momentum score 20
    score = close.pct_change(20) * volume.pct_change(20)
    out["L2_41_020"] = score
    # L2_41_021: Momentum score 21
    score = close.pct_change(21) * volume.pct_change(21)
    out["L2_41_021"] = score
    # L2_41_022: Momentum score 22
    score = close.pct_change(22) * volume.pct_change(22)
    out["L2_41_022"] = score
    # L2_41_023: Momentum score 23
    score = close.pct_change(23) * volume.pct_change(23)
    out["L2_41_023"] = score
    # L2_41_024: Momentum score 24
    score = close.pct_change(24) * volume.pct_change(24)
    out["L2_41_024"] = score
    # L2_41_025: Momentum score 25
    score = close.pct_change(25) * volume.pct_change(25)
    out["L2_41_025"] = score
    # L2_41_026: Momentum score 26
    score = close.pct_change(26) * volume.pct_change(26)
    out["L2_41_026"] = score
    # L2_41_027: Momentum score 27
    score = close.pct_change(27) * volume.pct_change(27)
    out["L2_41_027"] = score
    # L2_41_028: Momentum score 28
    score = close.pct_change(28) * volume.pct_change(28)
    out["L2_41_028"] = score
    # L2_41_029: Momentum score 29
    score = close.pct_change(29) * volume.pct_change(29)
    out["L2_41_029"] = score
    # L2_41_030: Momentum score 30
    score = close.pct_change(30) * volume.pct_change(30)
    out["L2_41_030"] = score
    # L2_41_031: Momentum score 31
    score = close.pct_change(31) * volume.pct_change(31)
    out["L2_41_031"] = score
    # L2_41_032: Momentum score 32
    score = close.pct_change(32) * volume.pct_change(32)
    out["L2_41_032"] = score
    # L2_41_033: Momentum score 33
    score = close.pct_change(33) * volume.pct_change(33)
    out["L2_41_033"] = score
    # L2_41_034: Momentum score 34
    score = close.pct_change(34) * volume.pct_change(34)
    out["L2_41_034"] = score
    # L2_41_035: Momentum score 35
    score = close.pct_change(35) * volume.pct_change(35)
    out["L2_41_035"] = score
    # L2_41_036: Momentum score 36
    score = close.pct_change(36) * volume.pct_change(36)
    out["L2_41_036"] = score
    # L2_41_037: Momentum score 37
    score = close.pct_change(37) * volume.pct_change(37)
    out["L2_41_037"] = score
    # L2_41_038: Momentum score 38
    score = close.pct_change(38) * volume.pct_change(38)
    out["L2_41_038"] = score
    # L2_41_039: Momentum score 39
    score = close.pct_change(39) * volume.pct_change(39)
    out["L2_41_039"] = score
    # L2_41_040: Momentum score 40
    score = close.pct_change(40) * volume.pct_change(40)
    out["L2_41_040"] = score
    # L2_41_041: Momentum score 41
    score = close.pct_change(41) * volume.pct_change(41)
    out["L2_41_041"] = score
    # L2_41_042: Momentum score 42
    score = close.pct_change(42) * volume.pct_change(42)
    out["L2_41_042"] = score
    # L2_41_043: Momentum score 43
    score = close.pct_change(43) * volume.pct_change(43)
    out["L2_41_043"] = score
    # L2_41_044: Momentum score 44
    score = close.pct_change(44) * volume.pct_change(44)
    out["L2_41_044"] = score
    # L2_41_045: Momentum score 45
    score = close.pct_change(45) * volume.pct_change(45)
    out["L2_41_045"] = score
    # L2_41_046: Momentum score 46
    score = close.pct_change(46) * volume.pct_change(46)
    out["L2_41_046"] = score
    # L2_41_047: Momentum score 47
    score = close.pct_change(47) * volume.pct_change(47)
    out["L2_41_047"] = score
    # L2_41_048: Momentum score 48
    score = close.pct_change(48) * volume.pct_change(48)
    out["L2_41_048"] = score
    # L2_41_049: Momentum score 49
    score = close.pct_change(49) * volume.pct_change(49)
    out["L2_41_049"] = score
    # L2_41_050: Momentum score 50
    score = close.pct_change(50) * volume.pct_change(50)
    out["L2_41_050"] = score
    # L2_41_051: Momentum score 51
    score = close.pct_change(51) * volume.pct_change(51)
    out["L2_41_051"] = score
    # L2_41_052: Momentum score 52
    score = close.pct_change(52) * volume.pct_change(52)
    out["L2_41_052"] = score
    # L2_41_053: Momentum score 53
    score = close.pct_change(53) * volume.pct_change(53)
    out["L2_41_053"] = score
    # L2_41_054: Momentum score 54
    score = close.pct_change(54) * volume.pct_change(54)
    out["L2_41_054"] = score
    # L2_41_055: Momentum score 55
    score = close.pct_change(55) * volume.pct_change(55)
    out["L2_41_055"] = score
    # L2_41_056: Momentum score 56
    score = close.pct_change(56) * volume.pct_change(56)
    out["L2_41_056"] = score
    # L2_41_057: Momentum score 57
    score = close.pct_change(57) * volume.pct_change(57)
    out["L2_41_057"] = score
    # L2_41_058: Momentum score 58
    score = close.pct_change(58) * volume.pct_change(58)
    out["L2_41_058"] = score
    # L2_41_059: Momentum score 59
    score = close.pct_change(59) * volume.pct_change(59)
    out["L2_41_059"] = score
    # L2_41_060: Momentum score 60
    score = close.pct_change(60) * volume.pct_change(60)
    out["L2_41_060"] = score
    # L2_41_061: Momentum score 61
    score = close.pct_change(61) * volume.pct_change(61)
    out["L2_41_061"] = score
    # L2_41_062: Momentum score 62
    score = close.pct_change(62) * volume.pct_change(62)
    out["L2_41_062"] = score
    # L2_41_063: Momentum score 63
    score = close.pct_change(63) * volume.pct_change(63)
    out["L2_41_063"] = score
    # L2_41_064: Momentum score 64
    score = close.pct_change(64) * volume.pct_change(64)
    out["L2_41_064"] = score
    # L2_41_065: Momentum score 65
    score = close.pct_change(65) * volume.pct_change(65)
    out["L2_41_065"] = score
    # L2_41_066: Momentum score 66
    score = close.pct_change(66) * volume.pct_change(66)
    out["L2_41_066"] = score
    # L2_41_067: Momentum score 67
    score = close.pct_change(67) * volume.pct_change(67)
    out["L2_41_067"] = score
    # L2_41_068: Momentum score 68
    score = close.pct_change(68) * volume.pct_change(68)
    out["L2_41_068"] = score
    # L2_41_069: Momentum score 69
    score = close.pct_change(69) * volume.pct_change(69)
    out["L2_41_069"] = score
    # L2_41_070: Momentum score 70
    score = close.pct_change(70) * volume.pct_change(70)
    out["L2_41_070"] = score
    # L2_41_071: Momentum score 71
    score = close.pct_change(71) * volume.pct_change(71)
    out["L2_41_071"] = score
    # L2_41_072: Momentum score 72
    score = close.pct_change(72) * volume.pct_change(72)
    out["L2_41_072"] = score
    # L2_41_073: Momentum score 73
    score = close.pct_change(73) * volume.pct_change(73)
    out["L2_41_073"] = score
    # L2_41_074: Momentum score 74
    score = close.pct_change(74) * volume.pct_change(74)
    out["L2_41_074"] = score
    # L2_41_075: Momentum score 75
    score = close.pct_change(75) * volume.pct_change(75)
    out["L2_41_075"] = score
    # L2_41_076: Momentum score 76
    score = close.pct_change(76) * volume.pct_change(76)
    out["L2_41_076"] = score
    # L2_41_077: Momentum score 77
    score = close.pct_change(77) * volume.pct_change(77)
    out["L2_41_077"] = score
    # L2_41_078: Momentum score 78
    score = close.pct_change(78) * volume.pct_change(78)
    out["L2_41_078"] = score
    # L2_41_079: Momentum score 79
    score = close.pct_change(79) * volume.pct_change(79)
    out["L2_41_079"] = score
    # L2_41_080: Momentum score 80
    score = close.pct_change(80) * volume.pct_change(80)
    out["L2_41_080"] = score
    # L2_41_081: Momentum score 81
    score = close.pct_change(81) * volume.pct_change(81)
    out["L2_41_081"] = score
    # L2_41_082: Momentum score 82
    score = close.pct_change(82) * volume.pct_change(82)
    out["L2_41_082"] = score
    # L2_41_083: Momentum score 83
    score = close.pct_change(83) * volume.pct_change(83)
    out["L2_41_083"] = score
    # L2_41_084: Momentum score 84
    score = close.pct_change(84) * volume.pct_change(84)
    out["L2_41_084"] = score
    # L2_41_085: Momentum score 85
    score = close.pct_change(85) * volume.pct_change(85)
    out["L2_41_085"] = score
    # L2_41_086: Momentum score 86
    score = close.pct_change(86) * volume.pct_change(86)
    out["L2_41_086"] = score
    # L2_41_087: Momentum score 87
    score = close.pct_change(87) * volume.pct_change(87)
    out["L2_41_087"] = score
    # L2_41_088: Momentum score 88
    score = close.pct_change(88) * volume.pct_change(88)
    out["L2_41_088"] = score
    # L2_41_089: Momentum score 89
    score = close.pct_change(89) * volume.pct_change(89)
    out["L2_41_089"] = score
    # L2_41_090: Momentum score 90
    score = close.pct_change(90) * volume.pct_change(90)
    out["L2_41_090"] = score
    # L2_41_091: Momentum score 91
    score = close.pct_change(91) * volume.pct_change(91)
    out["L2_41_091"] = score
    # L2_41_092: Momentum score 92
    score = close.pct_change(92) * volume.pct_change(92)
    out["L2_41_092"] = score
    # L2_41_093: Momentum score 93
    score = close.pct_change(93) * volume.pct_change(93)
    out["L2_41_093"] = score
    # L2_41_094: Momentum score 94
    score = close.pct_change(94) * volume.pct_change(94)
    out["L2_41_094"] = score
    # L2_41_095: Momentum score 95
    score = close.pct_change(95) * volume.pct_change(95)
    out["L2_41_095"] = score
    # L2_41_096: Momentum score 96
    score = close.pct_change(96) * volume.pct_change(96)
    out["L2_41_096"] = score
    # L2_41_097: Momentum score 97
    score = close.pct_change(97) * volume.pct_change(97)
    out["L2_41_097"] = score
    # L2_41_098: Momentum score 98
    score = close.pct_change(98) * volume.pct_change(98)
    out["L2_41_098"] = score
    # L2_41_099: Momentum score 99
    score = close.pct_change(99) * volume.pct_change(99)
    out["L2_41_099"] = score
    # L2_41_100: Momentum score 100
    score = close.pct_change(100) * volume.pct_change(100)
    out["L2_41_100"] = score

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
