"""
Volume Acceleration
Category ID: L2_04
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_04(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Volume Acceleration features"""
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
    
    # L2_04_001: Volume acceleration 1
    vol_accel = volume.diff(1) / volume.rolling(1).mean()
    out["L2_04_001"] = vol_accel
    # L2_04_002: Volume acceleration 2
    vol_accel = volume.diff(2) / volume.rolling(2).mean()
    out["L2_04_002"] = vol_accel
    # L2_04_003: Volume acceleration 3
    vol_accel = volume.diff(3) / volume.rolling(3).mean()
    out["L2_04_003"] = vol_accel
    # L2_04_004: Volume acceleration 4
    vol_accel = volume.diff(4) / volume.rolling(4).mean()
    out["L2_04_004"] = vol_accel
    # L2_04_005: Volume acceleration 5
    vol_accel = volume.diff(5) / volume.rolling(5).mean()
    out["L2_04_005"] = vol_accel
    # L2_04_006: Volume acceleration 6
    vol_accel = volume.diff(6) / volume.rolling(6).mean()
    out["L2_04_006"] = vol_accel
    # L2_04_007: Volume acceleration 7
    vol_accel = volume.diff(7) / volume.rolling(7).mean()
    out["L2_04_007"] = vol_accel
    # L2_04_008: Volume acceleration 8
    vol_accel = volume.diff(8) / volume.rolling(8).mean()
    out["L2_04_008"] = vol_accel
    # L2_04_009: Volume acceleration 9
    vol_accel = volume.diff(9) / volume.rolling(9).mean()
    out["L2_04_009"] = vol_accel
    # L2_04_010: Volume acceleration 10
    vol_accel = volume.diff(10) / volume.rolling(10).mean()
    out["L2_04_010"] = vol_accel
    # L2_04_011: Volume acceleration 11
    vol_accel = volume.diff(11) / volume.rolling(11).mean()
    out["L2_04_011"] = vol_accel
    # L2_04_012: Volume acceleration 12
    vol_accel = volume.diff(12) / volume.rolling(12).mean()
    out["L2_04_012"] = vol_accel
    # L2_04_013: Volume acceleration 13
    vol_accel = volume.diff(13) / volume.rolling(13).mean()
    out["L2_04_013"] = vol_accel
    # L2_04_014: Volume acceleration 14
    vol_accel = volume.diff(14) / volume.rolling(14).mean()
    out["L2_04_014"] = vol_accel
    # L2_04_015: Volume acceleration 15
    vol_accel = volume.diff(15) / volume.rolling(15).mean()
    out["L2_04_015"] = vol_accel
    # L2_04_016: Volume acceleration 16
    vol_accel = volume.diff(16) / volume.rolling(16).mean()
    out["L2_04_016"] = vol_accel
    # L2_04_017: Volume acceleration 17
    vol_accel = volume.diff(17) / volume.rolling(17).mean()
    out["L2_04_017"] = vol_accel
    # L2_04_018: Volume acceleration 18
    vol_accel = volume.diff(18) / volume.rolling(18).mean()
    out["L2_04_018"] = vol_accel
    # L2_04_019: Volume acceleration 19
    vol_accel = volume.diff(19) / volume.rolling(19).mean()
    out["L2_04_019"] = vol_accel
    # L2_04_020: Volume acceleration 20
    vol_accel = volume.diff(20) / volume.rolling(20).mean()
    out["L2_04_020"] = vol_accel
    # L2_04_021: Volume acceleration 21
    vol_accel = volume.diff(21) / volume.rolling(21).mean()
    out["L2_04_021"] = vol_accel
    # L2_04_022: Volume acceleration 22
    vol_accel = volume.diff(22) / volume.rolling(22).mean()
    out["L2_04_022"] = vol_accel
    # L2_04_023: Volume acceleration 23
    vol_accel = volume.diff(23) / volume.rolling(23).mean()
    out["L2_04_023"] = vol_accel
    # L2_04_024: Volume acceleration 24
    vol_accel = volume.diff(24) / volume.rolling(24).mean()
    out["L2_04_024"] = vol_accel
    # L2_04_025: Volume acceleration 25
    vol_accel = volume.diff(25) / volume.rolling(25).mean()
    out["L2_04_025"] = vol_accel
    # L2_04_026: Volume acceleration 26
    vol_accel = volume.diff(26) / volume.rolling(26).mean()
    out["L2_04_026"] = vol_accel
    # L2_04_027: Volume acceleration 27
    vol_accel = volume.diff(27) / volume.rolling(27).mean()
    out["L2_04_027"] = vol_accel
    # L2_04_028: Volume acceleration 28
    vol_accel = volume.diff(28) / volume.rolling(28).mean()
    out["L2_04_028"] = vol_accel
    # L2_04_029: Volume acceleration 29
    vol_accel = volume.diff(29) / volume.rolling(29).mean()
    out["L2_04_029"] = vol_accel
    # L2_04_030: Volume acceleration 30
    vol_accel = volume.diff(30) / volume.rolling(30).mean()
    out["L2_04_030"] = vol_accel
    # L2_04_031: Volume acceleration 31
    vol_accel = volume.diff(31) / volume.rolling(31).mean()
    out["L2_04_031"] = vol_accel
    # L2_04_032: Volume acceleration 32
    vol_accel = volume.diff(32) / volume.rolling(32).mean()
    out["L2_04_032"] = vol_accel
    # L2_04_033: Volume acceleration 33
    vol_accel = volume.diff(33) / volume.rolling(33).mean()
    out["L2_04_033"] = vol_accel
    # L2_04_034: Volume acceleration 34
    vol_accel = volume.diff(34) / volume.rolling(34).mean()
    out["L2_04_034"] = vol_accel
    # L2_04_035: Volume acceleration 35
    vol_accel = volume.diff(35) / volume.rolling(35).mean()
    out["L2_04_035"] = vol_accel
    # L2_04_036: Volume acceleration 36
    vol_accel = volume.diff(36) / volume.rolling(36).mean()
    out["L2_04_036"] = vol_accel
    # L2_04_037: Volume acceleration 37
    vol_accel = volume.diff(37) / volume.rolling(37).mean()
    out["L2_04_037"] = vol_accel
    # L2_04_038: Volume acceleration 38
    vol_accel = volume.diff(38) / volume.rolling(38).mean()
    out["L2_04_038"] = vol_accel
    # L2_04_039: Volume acceleration 39
    vol_accel = volume.diff(39) / volume.rolling(39).mean()
    out["L2_04_039"] = vol_accel
    # L2_04_040: Volume acceleration 40
    vol_accel = volume.diff(40) / volume.rolling(40).mean()
    out["L2_04_040"] = vol_accel
    # L2_04_041: Volume acceleration 41
    vol_accel = volume.diff(41) / volume.rolling(41).mean()
    out["L2_04_041"] = vol_accel
    # L2_04_042: Volume acceleration 42
    vol_accel = volume.diff(42) / volume.rolling(42).mean()
    out["L2_04_042"] = vol_accel
    # L2_04_043: Volume acceleration 43
    vol_accel = volume.diff(43) / volume.rolling(43).mean()
    out["L2_04_043"] = vol_accel
    # L2_04_044: Volume acceleration 44
    vol_accel = volume.diff(44) / volume.rolling(44).mean()
    out["L2_04_044"] = vol_accel
    # L2_04_045: Volume acceleration 45
    vol_accel = volume.diff(45) / volume.rolling(45).mean()
    out["L2_04_045"] = vol_accel
    # L2_04_046: Volume acceleration 46
    vol_accel = volume.diff(46) / volume.rolling(46).mean()
    out["L2_04_046"] = vol_accel
    # L2_04_047: Volume acceleration 47
    vol_accel = volume.diff(47) / volume.rolling(47).mean()
    out["L2_04_047"] = vol_accel
    # L2_04_048: Volume acceleration 48
    vol_accel = volume.diff(48) / volume.rolling(48).mean()
    out["L2_04_048"] = vol_accel
    # L2_04_049: Volume acceleration 49
    vol_accel = volume.diff(49) / volume.rolling(49).mean()
    out["L2_04_049"] = vol_accel
    # L2_04_050: Volume acceleration 50
    vol_accel = volume.diff(50) / volume.rolling(50).mean()
    out["L2_04_050"] = vol_accel
    # L2_04_051: Volume acceleration 51
    vol_accel = volume.diff(51) / volume.rolling(51).mean()
    out["L2_04_051"] = vol_accel
    # L2_04_052: Volume acceleration 52
    vol_accel = volume.diff(52) / volume.rolling(52).mean()
    out["L2_04_052"] = vol_accel
    # L2_04_053: Volume acceleration 53
    vol_accel = volume.diff(53) / volume.rolling(53).mean()
    out["L2_04_053"] = vol_accel
    # L2_04_054: Volume acceleration 54
    vol_accel = volume.diff(54) / volume.rolling(54).mean()
    out["L2_04_054"] = vol_accel
    # L2_04_055: Volume acceleration 55
    vol_accel = volume.diff(55) / volume.rolling(55).mean()
    out["L2_04_055"] = vol_accel
    # L2_04_056: Volume acceleration 56
    vol_accel = volume.diff(56) / volume.rolling(56).mean()
    out["L2_04_056"] = vol_accel
    # L2_04_057: Volume acceleration 57
    vol_accel = volume.diff(57) / volume.rolling(57).mean()
    out["L2_04_057"] = vol_accel
    # L2_04_058: Volume acceleration 58
    vol_accel = volume.diff(58) / volume.rolling(58).mean()
    out["L2_04_058"] = vol_accel
    # L2_04_059: Volume acceleration 59
    vol_accel = volume.diff(59) / volume.rolling(59).mean()
    out["L2_04_059"] = vol_accel
    # L2_04_060: Volume acceleration 60
    vol_accel = volume.diff(60) / volume.rolling(60).mean()
    out["L2_04_060"] = vol_accel
    # L2_04_061: Volume acceleration 61
    vol_accel = volume.diff(61) / volume.rolling(61).mean()
    out["L2_04_061"] = vol_accel
    # L2_04_062: Volume acceleration 62
    vol_accel = volume.diff(62) / volume.rolling(62).mean()
    out["L2_04_062"] = vol_accel
    # L2_04_063: Volume acceleration 63
    vol_accel = volume.diff(63) / volume.rolling(63).mean()
    out["L2_04_063"] = vol_accel
    # L2_04_064: Volume acceleration 64
    vol_accel = volume.diff(64) / volume.rolling(64).mean()
    out["L2_04_064"] = vol_accel
    # L2_04_065: Volume acceleration 65
    vol_accel = volume.diff(65) / volume.rolling(65).mean()
    out["L2_04_065"] = vol_accel
    # L2_04_066: Volume acceleration 66
    vol_accel = volume.diff(66) / volume.rolling(66).mean()
    out["L2_04_066"] = vol_accel
    # L2_04_067: Volume acceleration 67
    vol_accel = volume.diff(67) / volume.rolling(67).mean()
    out["L2_04_067"] = vol_accel
    # L2_04_068: Volume acceleration 68
    vol_accel = volume.diff(68) / volume.rolling(68).mean()
    out["L2_04_068"] = vol_accel
    # L2_04_069: Volume acceleration 69
    vol_accel = volume.diff(69) / volume.rolling(69).mean()
    out["L2_04_069"] = vol_accel
    # L2_04_070: Volume acceleration 70
    vol_accel = volume.diff(70) / volume.rolling(70).mean()
    out["L2_04_070"] = vol_accel
    # L2_04_071: Volume acceleration 71
    vol_accel = volume.diff(71) / volume.rolling(71).mean()
    out["L2_04_071"] = vol_accel
    # L2_04_072: Volume acceleration 72
    vol_accel = volume.diff(72) / volume.rolling(72).mean()
    out["L2_04_072"] = vol_accel
    # L2_04_073: Volume acceleration 73
    vol_accel = volume.diff(73) / volume.rolling(73).mean()
    out["L2_04_073"] = vol_accel
    # L2_04_074: Volume acceleration 74
    vol_accel = volume.diff(74) / volume.rolling(74).mean()
    out["L2_04_074"] = vol_accel
    # L2_04_075: Volume acceleration 75
    vol_accel = volume.diff(75) / volume.rolling(75).mean()
    out["L2_04_075"] = vol_accel
    # L2_04_076: Volume acceleration 76
    vol_accel = volume.diff(76) / volume.rolling(76).mean()
    out["L2_04_076"] = vol_accel
    # L2_04_077: Volume acceleration 77
    vol_accel = volume.diff(77) / volume.rolling(77).mean()
    out["L2_04_077"] = vol_accel
    # L2_04_078: Volume acceleration 78
    vol_accel = volume.diff(78) / volume.rolling(78).mean()
    out["L2_04_078"] = vol_accel
    # L2_04_079: Volume acceleration 79
    vol_accel = volume.diff(79) / volume.rolling(79).mean()
    out["L2_04_079"] = vol_accel
    # L2_04_080: Volume acceleration 80
    vol_accel = volume.diff(80) / volume.rolling(80).mean()
    out["L2_04_080"] = vol_accel
    # L2_04_081: Volume acceleration 81
    vol_accel = volume.diff(81) / volume.rolling(81).mean()
    out["L2_04_081"] = vol_accel
    # L2_04_082: Volume acceleration 82
    vol_accel = volume.diff(82) / volume.rolling(82).mean()
    out["L2_04_082"] = vol_accel
    # L2_04_083: Volume acceleration 83
    vol_accel = volume.diff(83) / volume.rolling(83).mean()
    out["L2_04_083"] = vol_accel
    # L2_04_084: Volume acceleration 84
    vol_accel = volume.diff(84) / volume.rolling(84).mean()
    out["L2_04_084"] = vol_accel
    # L2_04_085: Volume acceleration 85
    vol_accel = volume.diff(85) / volume.rolling(85).mean()
    out["L2_04_085"] = vol_accel
    # L2_04_086: Volume acceleration 86
    vol_accel = volume.diff(86) / volume.rolling(86).mean()
    out["L2_04_086"] = vol_accel
    # L2_04_087: Volume acceleration 87
    vol_accel = volume.diff(87) / volume.rolling(87).mean()
    out["L2_04_087"] = vol_accel
    # L2_04_088: Volume acceleration 88
    vol_accel = volume.diff(88) / volume.rolling(88).mean()
    out["L2_04_088"] = vol_accel
    # L2_04_089: Volume acceleration 89
    vol_accel = volume.diff(89) / volume.rolling(89).mean()
    out["L2_04_089"] = vol_accel
    # L2_04_090: Volume acceleration 90
    vol_accel = volume.diff(90) / volume.rolling(90).mean()
    out["L2_04_090"] = vol_accel
    # L2_04_091: Volume acceleration 91
    vol_accel = volume.diff(91) / volume.rolling(91).mean()
    out["L2_04_091"] = vol_accel
    # L2_04_092: Volume acceleration 92
    vol_accel = volume.diff(92) / volume.rolling(92).mean()
    out["L2_04_092"] = vol_accel
    # L2_04_093: Volume acceleration 93
    vol_accel = volume.diff(93) / volume.rolling(93).mean()
    out["L2_04_093"] = vol_accel
    # L2_04_094: Volume acceleration 94
    vol_accel = volume.diff(94) / volume.rolling(94).mean()
    out["L2_04_094"] = vol_accel
    # L2_04_095: Volume acceleration 95
    vol_accel = volume.diff(95) / volume.rolling(95).mean()
    out["L2_04_095"] = vol_accel
    # L2_04_096: Volume acceleration 96
    vol_accel = volume.diff(96) / volume.rolling(96).mean()
    out["L2_04_096"] = vol_accel
    # L2_04_097: Volume acceleration 97
    vol_accel = volume.diff(97) / volume.rolling(97).mean()
    out["L2_04_097"] = vol_accel
    # L2_04_098: Volume acceleration 98
    vol_accel = volume.diff(98) / volume.rolling(98).mean()
    out["L2_04_098"] = vol_accel
    # L2_04_099: Volume acceleration 99
    vol_accel = volume.diff(99) / volume.rolling(99).mean()
    out["L2_04_099"] = vol_accel
    # L2_04_100: Volume acceleration 100
    vol_accel = volume.diff(100) / volume.rolling(100).mean()
    out["L2_04_100"] = vol_accel

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
