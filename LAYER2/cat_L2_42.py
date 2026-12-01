"""
Relative Strength Index
Category ID: L2_42
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_42(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Relative Strength Index features"""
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
    
    # L2_42_001: RSI 1
    up = close.diff(1).clip(lower=0).rolling(1).sum()
    down = -close.diff(1).clip(upper=0).rolling(1).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_001"] = rsi
    # L2_42_002: RSI 2
    up = close.diff(1).clip(lower=0).rolling(2).sum()
    down = -close.diff(1).clip(upper=0).rolling(2).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_002"] = rsi
    # L2_42_003: RSI 3
    up = close.diff(1).clip(lower=0).rolling(3).sum()
    down = -close.diff(1).clip(upper=0).rolling(3).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_003"] = rsi
    # L2_42_004: RSI 4
    up = close.diff(1).clip(lower=0).rolling(4).sum()
    down = -close.diff(1).clip(upper=0).rolling(4).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_004"] = rsi
    # L2_42_005: RSI 5
    up = close.diff(1).clip(lower=0).rolling(5).sum()
    down = -close.diff(1).clip(upper=0).rolling(5).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_005"] = rsi
    # L2_42_006: RSI 6
    up = close.diff(1).clip(lower=0).rolling(6).sum()
    down = -close.diff(1).clip(upper=0).rolling(6).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_006"] = rsi
    # L2_42_007: RSI 7
    up = close.diff(1).clip(lower=0).rolling(7).sum()
    down = -close.diff(1).clip(upper=0).rolling(7).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_007"] = rsi
    # L2_42_008: RSI 8
    up = close.diff(1).clip(lower=0).rolling(8).sum()
    down = -close.diff(1).clip(upper=0).rolling(8).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_008"] = rsi
    # L2_42_009: RSI 9
    up = close.diff(1).clip(lower=0).rolling(9).sum()
    down = -close.diff(1).clip(upper=0).rolling(9).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_009"] = rsi
    # L2_42_010: RSI 10
    up = close.diff(1).clip(lower=0).rolling(10).sum()
    down = -close.diff(1).clip(upper=0).rolling(10).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_010"] = rsi
    # L2_42_011: RSI 11
    up = close.diff(1).clip(lower=0).rolling(11).sum()
    down = -close.diff(1).clip(upper=0).rolling(11).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_011"] = rsi
    # L2_42_012: RSI 12
    up = close.diff(1).clip(lower=0).rolling(12).sum()
    down = -close.diff(1).clip(upper=0).rolling(12).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_012"] = rsi
    # L2_42_013: RSI 13
    up = close.diff(1).clip(lower=0).rolling(13).sum()
    down = -close.diff(1).clip(upper=0).rolling(13).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_013"] = rsi
    # L2_42_014: RSI 14
    up = close.diff(1).clip(lower=0).rolling(14).sum()
    down = -close.diff(1).clip(upper=0).rolling(14).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_014"] = rsi
    # L2_42_015: RSI 15
    up = close.diff(1).clip(lower=0).rolling(15).sum()
    down = -close.diff(1).clip(upper=0).rolling(15).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_015"] = rsi
    # L2_42_016: RSI 16
    up = close.diff(1).clip(lower=0).rolling(16).sum()
    down = -close.diff(1).clip(upper=0).rolling(16).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_016"] = rsi
    # L2_42_017: RSI 17
    up = close.diff(1).clip(lower=0).rolling(17).sum()
    down = -close.diff(1).clip(upper=0).rolling(17).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_017"] = rsi
    # L2_42_018: RSI 18
    up = close.diff(1).clip(lower=0).rolling(18).sum()
    down = -close.diff(1).clip(upper=0).rolling(18).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_018"] = rsi
    # L2_42_019: RSI 19
    up = close.diff(1).clip(lower=0).rolling(19).sum()
    down = -close.diff(1).clip(upper=0).rolling(19).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_019"] = rsi
    # L2_42_020: RSI 20
    up = close.diff(1).clip(lower=0).rolling(20).sum()
    down = -close.diff(1).clip(upper=0).rolling(20).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_020"] = rsi
    # L2_42_021: RSI 21
    up = close.diff(1).clip(lower=0).rolling(21).sum()
    down = -close.diff(1).clip(upper=0).rolling(21).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_021"] = rsi
    # L2_42_022: RSI 22
    up = close.diff(1).clip(lower=0).rolling(22).sum()
    down = -close.diff(1).clip(upper=0).rolling(22).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_022"] = rsi
    # L2_42_023: RSI 23
    up = close.diff(1).clip(lower=0).rolling(23).sum()
    down = -close.diff(1).clip(upper=0).rolling(23).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_023"] = rsi
    # L2_42_024: RSI 24
    up = close.diff(1).clip(lower=0).rolling(24).sum()
    down = -close.diff(1).clip(upper=0).rolling(24).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_024"] = rsi
    # L2_42_025: RSI 25
    up = close.diff(1).clip(lower=0).rolling(25).sum()
    down = -close.diff(1).clip(upper=0).rolling(25).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_025"] = rsi
    # L2_42_026: RSI 26
    up = close.diff(1).clip(lower=0).rolling(26).sum()
    down = -close.diff(1).clip(upper=0).rolling(26).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_026"] = rsi
    # L2_42_027: RSI 27
    up = close.diff(1).clip(lower=0).rolling(27).sum()
    down = -close.diff(1).clip(upper=0).rolling(27).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_027"] = rsi
    # L2_42_028: RSI 28
    up = close.diff(1).clip(lower=0).rolling(28).sum()
    down = -close.diff(1).clip(upper=0).rolling(28).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_028"] = rsi
    # L2_42_029: RSI 29
    up = close.diff(1).clip(lower=0).rolling(29).sum()
    down = -close.diff(1).clip(upper=0).rolling(29).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_029"] = rsi
    # L2_42_030: RSI 30
    up = close.diff(1).clip(lower=0).rolling(30).sum()
    down = -close.diff(1).clip(upper=0).rolling(30).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_030"] = rsi
    # L2_42_031: RSI 31
    up = close.diff(1).clip(lower=0).rolling(31).sum()
    down = -close.diff(1).clip(upper=0).rolling(31).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_031"] = rsi
    # L2_42_032: RSI 32
    up = close.diff(1).clip(lower=0).rolling(32).sum()
    down = -close.diff(1).clip(upper=0).rolling(32).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_032"] = rsi
    # L2_42_033: RSI 33
    up = close.diff(1).clip(lower=0).rolling(33).sum()
    down = -close.diff(1).clip(upper=0).rolling(33).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_033"] = rsi
    # L2_42_034: RSI 34
    up = close.diff(1).clip(lower=0).rolling(34).sum()
    down = -close.diff(1).clip(upper=0).rolling(34).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_034"] = rsi
    # L2_42_035: RSI 35
    up = close.diff(1).clip(lower=0).rolling(35).sum()
    down = -close.diff(1).clip(upper=0).rolling(35).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_035"] = rsi
    # L2_42_036: RSI 36
    up = close.diff(1).clip(lower=0).rolling(36).sum()
    down = -close.diff(1).clip(upper=0).rolling(36).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_036"] = rsi
    # L2_42_037: RSI 37
    up = close.diff(1).clip(lower=0).rolling(37).sum()
    down = -close.diff(1).clip(upper=0).rolling(37).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_037"] = rsi
    # L2_42_038: RSI 38
    up = close.diff(1).clip(lower=0).rolling(38).sum()
    down = -close.diff(1).clip(upper=0).rolling(38).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_038"] = rsi
    # L2_42_039: RSI 39
    up = close.diff(1).clip(lower=0).rolling(39).sum()
    down = -close.diff(1).clip(upper=0).rolling(39).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_039"] = rsi
    # L2_42_040: RSI 40
    up = close.diff(1).clip(lower=0).rolling(40).sum()
    down = -close.diff(1).clip(upper=0).rolling(40).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_040"] = rsi
    # L2_42_041: RSI 41
    up = close.diff(1).clip(lower=0).rolling(41).sum()
    down = -close.diff(1).clip(upper=0).rolling(41).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_041"] = rsi
    # L2_42_042: RSI 42
    up = close.diff(1).clip(lower=0).rolling(42).sum()
    down = -close.diff(1).clip(upper=0).rolling(42).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_042"] = rsi
    # L2_42_043: RSI 43
    up = close.diff(1).clip(lower=0).rolling(43).sum()
    down = -close.diff(1).clip(upper=0).rolling(43).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_043"] = rsi
    # L2_42_044: RSI 44
    up = close.diff(1).clip(lower=0).rolling(44).sum()
    down = -close.diff(1).clip(upper=0).rolling(44).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_044"] = rsi
    # L2_42_045: RSI 45
    up = close.diff(1).clip(lower=0).rolling(45).sum()
    down = -close.diff(1).clip(upper=0).rolling(45).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_045"] = rsi
    # L2_42_046: RSI 46
    up = close.diff(1).clip(lower=0).rolling(46).sum()
    down = -close.diff(1).clip(upper=0).rolling(46).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_046"] = rsi
    # L2_42_047: RSI 47
    up = close.diff(1).clip(lower=0).rolling(47).sum()
    down = -close.diff(1).clip(upper=0).rolling(47).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_047"] = rsi
    # L2_42_048: RSI 48
    up = close.diff(1).clip(lower=0).rolling(48).sum()
    down = -close.diff(1).clip(upper=0).rolling(48).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_048"] = rsi
    # L2_42_049: RSI 49
    up = close.diff(1).clip(lower=0).rolling(49).sum()
    down = -close.diff(1).clip(upper=0).rolling(49).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_049"] = rsi
    # L2_42_050: RSI 50
    up = close.diff(1).clip(lower=0).rolling(50).sum()
    down = -close.diff(1).clip(upper=0).rolling(50).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_050"] = rsi
    # L2_42_051: RSI 51
    up = close.diff(1).clip(lower=0).rolling(51).sum()
    down = -close.diff(1).clip(upper=0).rolling(51).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_051"] = rsi
    # L2_42_052: RSI 52
    up = close.diff(1).clip(lower=0).rolling(52).sum()
    down = -close.diff(1).clip(upper=0).rolling(52).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_052"] = rsi
    # L2_42_053: RSI 53
    up = close.diff(1).clip(lower=0).rolling(53).sum()
    down = -close.diff(1).clip(upper=0).rolling(53).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_053"] = rsi
    # L2_42_054: RSI 54
    up = close.diff(1).clip(lower=0).rolling(54).sum()
    down = -close.diff(1).clip(upper=0).rolling(54).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_054"] = rsi
    # L2_42_055: RSI 55
    up = close.diff(1).clip(lower=0).rolling(55).sum()
    down = -close.diff(1).clip(upper=0).rolling(55).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_055"] = rsi
    # L2_42_056: RSI 56
    up = close.diff(1).clip(lower=0).rolling(56).sum()
    down = -close.diff(1).clip(upper=0).rolling(56).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_056"] = rsi
    # L2_42_057: RSI 57
    up = close.diff(1).clip(lower=0).rolling(57).sum()
    down = -close.diff(1).clip(upper=0).rolling(57).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_057"] = rsi
    # L2_42_058: RSI 58
    up = close.diff(1).clip(lower=0).rolling(58).sum()
    down = -close.diff(1).clip(upper=0).rolling(58).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_058"] = rsi
    # L2_42_059: RSI 59
    up = close.diff(1).clip(lower=0).rolling(59).sum()
    down = -close.diff(1).clip(upper=0).rolling(59).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_059"] = rsi
    # L2_42_060: RSI 60
    up = close.diff(1).clip(lower=0).rolling(60).sum()
    down = -close.diff(1).clip(upper=0).rolling(60).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_060"] = rsi
    # L2_42_061: RSI 61
    up = close.diff(1).clip(lower=0).rolling(61).sum()
    down = -close.diff(1).clip(upper=0).rolling(61).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_061"] = rsi
    # L2_42_062: RSI 62
    up = close.diff(1).clip(lower=0).rolling(62).sum()
    down = -close.diff(1).clip(upper=0).rolling(62).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_062"] = rsi
    # L2_42_063: RSI 63
    up = close.diff(1).clip(lower=0).rolling(63).sum()
    down = -close.diff(1).clip(upper=0).rolling(63).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_063"] = rsi
    # L2_42_064: RSI 64
    up = close.diff(1).clip(lower=0).rolling(64).sum()
    down = -close.diff(1).clip(upper=0).rolling(64).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_064"] = rsi
    # L2_42_065: RSI 65
    up = close.diff(1).clip(lower=0).rolling(65).sum()
    down = -close.diff(1).clip(upper=0).rolling(65).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_065"] = rsi
    # L2_42_066: RSI 66
    up = close.diff(1).clip(lower=0).rolling(66).sum()
    down = -close.diff(1).clip(upper=0).rolling(66).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_066"] = rsi
    # L2_42_067: RSI 67
    up = close.diff(1).clip(lower=0).rolling(67).sum()
    down = -close.diff(1).clip(upper=0).rolling(67).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_067"] = rsi
    # L2_42_068: RSI 68
    up = close.diff(1).clip(lower=0).rolling(68).sum()
    down = -close.diff(1).clip(upper=0).rolling(68).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_068"] = rsi
    # L2_42_069: RSI 69
    up = close.diff(1).clip(lower=0).rolling(69).sum()
    down = -close.diff(1).clip(upper=0).rolling(69).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_069"] = rsi
    # L2_42_070: RSI 70
    up = close.diff(1).clip(lower=0).rolling(70).sum()
    down = -close.diff(1).clip(upper=0).rolling(70).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_070"] = rsi
    # L2_42_071: RSI 71
    up = close.diff(1).clip(lower=0).rolling(71).sum()
    down = -close.diff(1).clip(upper=0).rolling(71).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_071"] = rsi
    # L2_42_072: RSI 72
    up = close.diff(1).clip(lower=0).rolling(72).sum()
    down = -close.diff(1).clip(upper=0).rolling(72).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_072"] = rsi
    # L2_42_073: RSI 73
    up = close.diff(1).clip(lower=0).rolling(73).sum()
    down = -close.diff(1).clip(upper=0).rolling(73).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_073"] = rsi
    # L2_42_074: RSI 74
    up = close.diff(1).clip(lower=0).rolling(74).sum()
    down = -close.diff(1).clip(upper=0).rolling(74).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_074"] = rsi
    # L2_42_075: RSI 75
    up = close.diff(1).clip(lower=0).rolling(75).sum()
    down = -close.diff(1).clip(upper=0).rolling(75).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_075"] = rsi
    # L2_42_076: RSI 76
    up = close.diff(1).clip(lower=0).rolling(76).sum()
    down = -close.diff(1).clip(upper=0).rolling(76).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_076"] = rsi
    # L2_42_077: RSI 77
    up = close.diff(1).clip(lower=0).rolling(77).sum()
    down = -close.diff(1).clip(upper=0).rolling(77).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_077"] = rsi
    # L2_42_078: RSI 78
    up = close.diff(1).clip(lower=0).rolling(78).sum()
    down = -close.diff(1).clip(upper=0).rolling(78).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_078"] = rsi
    # L2_42_079: RSI 79
    up = close.diff(1).clip(lower=0).rolling(79).sum()
    down = -close.diff(1).clip(upper=0).rolling(79).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_079"] = rsi
    # L2_42_080: RSI 80
    up = close.diff(1).clip(lower=0).rolling(80).sum()
    down = -close.diff(1).clip(upper=0).rolling(80).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_080"] = rsi
    # L2_42_081: RSI 81
    up = close.diff(1).clip(lower=0).rolling(81).sum()
    down = -close.diff(1).clip(upper=0).rolling(81).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_081"] = rsi
    # L2_42_082: RSI 82
    up = close.diff(1).clip(lower=0).rolling(82).sum()
    down = -close.diff(1).clip(upper=0).rolling(82).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_082"] = rsi
    # L2_42_083: RSI 83
    up = close.diff(1).clip(lower=0).rolling(83).sum()
    down = -close.diff(1).clip(upper=0).rolling(83).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_083"] = rsi
    # L2_42_084: RSI 84
    up = close.diff(1).clip(lower=0).rolling(84).sum()
    down = -close.diff(1).clip(upper=0).rolling(84).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_084"] = rsi
    # L2_42_085: RSI 85
    up = close.diff(1).clip(lower=0).rolling(85).sum()
    down = -close.diff(1).clip(upper=0).rolling(85).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_085"] = rsi
    # L2_42_086: RSI 86
    up = close.diff(1).clip(lower=0).rolling(86).sum()
    down = -close.diff(1).clip(upper=0).rolling(86).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_086"] = rsi
    # L2_42_087: RSI 87
    up = close.diff(1).clip(lower=0).rolling(87).sum()
    down = -close.diff(1).clip(upper=0).rolling(87).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_087"] = rsi
    # L2_42_088: RSI 88
    up = close.diff(1).clip(lower=0).rolling(88).sum()
    down = -close.diff(1).clip(upper=0).rolling(88).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_088"] = rsi
    # L2_42_089: RSI 89
    up = close.diff(1).clip(lower=0).rolling(89).sum()
    down = -close.diff(1).clip(upper=0).rolling(89).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_089"] = rsi
    # L2_42_090: RSI 90
    up = close.diff(1).clip(lower=0).rolling(90).sum()
    down = -close.diff(1).clip(upper=0).rolling(90).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_090"] = rsi
    # L2_42_091: RSI 91
    up = close.diff(1).clip(lower=0).rolling(91).sum()
    down = -close.diff(1).clip(upper=0).rolling(91).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_091"] = rsi
    # L2_42_092: RSI 92
    up = close.diff(1).clip(lower=0).rolling(92).sum()
    down = -close.diff(1).clip(upper=0).rolling(92).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_092"] = rsi
    # L2_42_093: RSI 93
    up = close.diff(1).clip(lower=0).rolling(93).sum()
    down = -close.diff(1).clip(upper=0).rolling(93).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_093"] = rsi
    # L2_42_094: RSI 94
    up = close.diff(1).clip(lower=0).rolling(94).sum()
    down = -close.diff(1).clip(upper=0).rolling(94).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_094"] = rsi
    # L2_42_095: RSI 95
    up = close.diff(1).clip(lower=0).rolling(95).sum()
    down = -close.diff(1).clip(upper=0).rolling(95).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_095"] = rsi
    # L2_42_096: RSI 96
    up = close.diff(1).clip(lower=0).rolling(96).sum()
    down = -close.diff(1).clip(upper=0).rolling(96).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_096"] = rsi
    # L2_42_097: RSI 97
    up = close.diff(1).clip(lower=0).rolling(97).sum()
    down = -close.diff(1).clip(upper=0).rolling(97).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_097"] = rsi
    # L2_42_098: RSI 98
    up = close.diff(1).clip(lower=0).rolling(98).sum()
    down = -close.diff(1).clip(upper=0).rolling(98).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_098"] = rsi
    # L2_42_099: RSI 99
    up = close.diff(1).clip(lower=0).rolling(99).sum()
    down = -close.diff(1).clip(upper=0).rolling(99).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_099"] = rsi
    # L2_42_100: RSI 100
    up = close.diff(1).clip(lower=0).rolling(100).sum()
    down = -close.diff(1).clip(upper=0).rolling(100).sum()
    rsi = 100 - 100 / (1 + up / (down + EPS))
    out["L2_42_100"] = rsi

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
