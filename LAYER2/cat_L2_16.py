"""
RSI-like Oscillators
Category ID: L2_16
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_16(frame: pd.DataFrame) -> pd.DataFrame:
    """Build RSI-like Oscillators features"""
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
    
    # L2_16_001: RSI-like 1
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(1).sum()
    loss = -delta.where(delta < 0, 0).rolling(1).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_001"] = rsi
    # L2_16_002: RSI-like 2
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(2).sum()
    loss = -delta.where(delta < 0, 0).rolling(2).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_002"] = rsi
    # L2_16_003: RSI-like 3
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(3).sum()
    loss = -delta.where(delta < 0, 0).rolling(3).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_003"] = rsi
    # L2_16_004: RSI-like 4
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(4).sum()
    loss = -delta.where(delta < 0, 0).rolling(4).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_004"] = rsi
    # L2_16_005: RSI-like 5
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(5).sum()
    loss = -delta.where(delta < 0, 0).rolling(5).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_005"] = rsi
    # L2_16_006: RSI-like 6
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(6).sum()
    loss = -delta.where(delta < 0, 0).rolling(6).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_006"] = rsi
    # L2_16_007: RSI-like 7
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(7).sum()
    loss = -delta.where(delta < 0, 0).rolling(7).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_007"] = rsi
    # L2_16_008: RSI-like 8
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(8).sum()
    loss = -delta.where(delta < 0, 0).rolling(8).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_008"] = rsi
    # L2_16_009: RSI-like 9
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(9).sum()
    loss = -delta.where(delta < 0, 0).rolling(9).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_009"] = rsi
    # L2_16_010: RSI-like 10
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(10).sum()
    loss = -delta.where(delta < 0, 0).rolling(10).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_010"] = rsi
    # L2_16_011: RSI-like 11
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(11).sum()
    loss = -delta.where(delta < 0, 0).rolling(11).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_011"] = rsi
    # L2_16_012: RSI-like 12
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(12).sum()
    loss = -delta.where(delta < 0, 0).rolling(12).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_012"] = rsi
    # L2_16_013: RSI-like 13
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(13).sum()
    loss = -delta.where(delta < 0, 0).rolling(13).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_013"] = rsi
    # L2_16_014: RSI-like 14
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(14).sum()
    loss = -delta.where(delta < 0, 0).rolling(14).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_014"] = rsi
    # L2_16_015: RSI-like 15
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(15).sum()
    loss = -delta.where(delta < 0, 0).rolling(15).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_015"] = rsi
    # L2_16_016: RSI-like 16
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(16).sum()
    loss = -delta.where(delta < 0, 0).rolling(16).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_016"] = rsi
    # L2_16_017: RSI-like 17
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(17).sum()
    loss = -delta.where(delta < 0, 0).rolling(17).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_017"] = rsi
    # L2_16_018: RSI-like 18
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(18).sum()
    loss = -delta.where(delta < 0, 0).rolling(18).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_018"] = rsi
    # L2_16_019: RSI-like 19
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(19).sum()
    loss = -delta.where(delta < 0, 0).rolling(19).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_019"] = rsi
    # L2_16_020: RSI-like 20
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(20).sum()
    loss = -delta.where(delta < 0, 0).rolling(20).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_020"] = rsi
    # L2_16_021: RSI-like 21
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(21).sum()
    loss = -delta.where(delta < 0, 0).rolling(21).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_021"] = rsi
    # L2_16_022: RSI-like 22
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(22).sum()
    loss = -delta.where(delta < 0, 0).rolling(22).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_022"] = rsi
    # L2_16_023: RSI-like 23
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(23).sum()
    loss = -delta.where(delta < 0, 0).rolling(23).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_023"] = rsi
    # L2_16_024: RSI-like 24
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(24).sum()
    loss = -delta.where(delta < 0, 0).rolling(24).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_024"] = rsi
    # L2_16_025: RSI-like 25
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(25).sum()
    loss = -delta.where(delta < 0, 0).rolling(25).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_025"] = rsi
    # L2_16_026: RSI-like 26
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(26).sum()
    loss = -delta.where(delta < 0, 0).rolling(26).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_026"] = rsi
    # L2_16_027: RSI-like 27
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(27).sum()
    loss = -delta.where(delta < 0, 0).rolling(27).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_027"] = rsi
    # L2_16_028: RSI-like 28
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(28).sum()
    loss = -delta.where(delta < 0, 0).rolling(28).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_028"] = rsi
    # L2_16_029: RSI-like 29
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(29).sum()
    loss = -delta.where(delta < 0, 0).rolling(29).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_029"] = rsi
    # L2_16_030: RSI-like 30
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(30).sum()
    loss = -delta.where(delta < 0, 0).rolling(30).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_030"] = rsi
    # L2_16_031: RSI-like 31
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(31).sum()
    loss = -delta.where(delta < 0, 0).rolling(31).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_031"] = rsi
    # L2_16_032: RSI-like 32
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(32).sum()
    loss = -delta.where(delta < 0, 0).rolling(32).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_032"] = rsi
    # L2_16_033: RSI-like 33
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(33).sum()
    loss = -delta.where(delta < 0, 0).rolling(33).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_033"] = rsi
    # L2_16_034: RSI-like 34
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(34).sum()
    loss = -delta.where(delta < 0, 0).rolling(34).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_034"] = rsi
    # L2_16_035: RSI-like 35
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(35).sum()
    loss = -delta.where(delta < 0, 0).rolling(35).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_035"] = rsi
    # L2_16_036: RSI-like 36
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(36).sum()
    loss = -delta.where(delta < 0, 0).rolling(36).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_036"] = rsi
    # L2_16_037: RSI-like 37
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(37).sum()
    loss = -delta.where(delta < 0, 0).rolling(37).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_037"] = rsi
    # L2_16_038: RSI-like 38
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(38).sum()
    loss = -delta.where(delta < 0, 0).rolling(38).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_038"] = rsi
    # L2_16_039: RSI-like 39
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(39).sum()
    loss = -delta.where(delta < 0, 0).rolling(39).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_039"] = rsi
    # L2_16_040: RSI-like 40
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(40).sum()
    loss = -delta.where(delta < 0, 0).rolling(40).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_040"] = rsi
    # L2_16_041: RSI-like 41
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(41).sum()
    loss = -delta.where(delta < 0, 0).rolling(41).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_041"] = rsi
    # L2_16_042: RSI-like 42
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(42).sum()
    loss = -delta.where(delta < 0, 0).rolling(42).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_042"] = rsi
    # L2_16_043: RSI-like 43
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(43).sum()
    loss = -delta.where(delta < 0, 0).rolling(43).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_043"] = rsi
    # L2_16_044: RSI-like 44
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(44).sum()
    loss = -delta.where(delta < 0, 0).rolling(44).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_044"] = rsi
    # L2_16_045: RSI-like 45
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(45).sum()
    loss = -delta.where(delta < 0, 0).rolling(45).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_045"] = rsi
    # L2_16_046: RSI-like 46
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(46).sum()
    loss = -delta.where(delta < 0, 0).rolling(46).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_046"] = rsi
    # L2_16_047: RSI-like 47
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(47).sum()
    loss = -delta.where(delta < 0, 0).rolling(47).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_047"] = rsi
    # L2_16_048: RSI-like 48
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(48).sum()
    loss = -delta.where(delta < 0, 0).rolling(48).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_048"] = rsi
    # L2_16_049: RSI-like 49
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(49).sum()
    loss = -delta.where(delta < 0, 0).rolling(49).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_049"] = rsi
    # L2_16_050: RSI-like 50
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(50).sum()
    loss = -delta.where(delta < 0, 0).rolling(50).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_050"] = rsi
    # L2_16_051: RSI-like 51
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(51).sum()
    loss = -delta.where(delta < 0, 0).rolling(51).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_051"] = rsi
    # L2_16_052: RSI-like 52
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(52).sum()
    loss = -delta.where(delta < 0, 0).rolling(52).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_052"] = rsi
    # L2_16_053: RSI-like 53
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(53).sum()
    loss = -delta.where(delta < 0, 0).rolling(53).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_053"] = rsi
    # L2_16_054: RSI-like 54
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(54).sum()
    loss = -delta.where(delta < 0, 0).rolling(54).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_054"] = rsi
    # L2_16_055: RSI-like 55
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(55).sum()
    loss = -delta.where(delta < 0, 0).rolling(55).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_055"] = rsi
    # L2_16_056: RSI-like 56
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(56).sum()
    loss = -delta.where(delta < 0, 0).rolling(56).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_056"] = rsi
    # L2_16_057: RSI-like 57
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(57).sum()
    loss = -delta.where(delta < 0, 0).rolling(57).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_057"] = rsi
    # L2_16_058: RSI-like 58
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(58).sum()
    loss = -delta.where(delta < 0, 0).rolling(58).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_058"] = rsi
    # L2_16_059: RSI-like 59
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(59).sum()
    loss = -delta.where(delta < 0, 0).rolling(59).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_059"] = rsi
    # L2_16_060: RSI-like 60
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(60).sum()
    loss = -delta.where(delta < 0, 0).rolling(60).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_060"] = rsi
    # L2_16_061: RSI-like 61
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(61).sum()
    loss = -delta.where(delta < 0, 0).rolling(61).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_061"] = rsi
    # L2_16_062: RSI-like 62
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(62).sum()
    loss = -delta.where(delta < 0, 0).rolling(62).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_062"] = rsi
    # L2_16_063: RSI-like 63
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(63).sum()
    loss = -delta.where(delta < 0, 0).rolling(63).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_063"] = rsi
    # L2_16_064: RSI-like 64
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(64).sum()
    loss = -delta.where(delta < 0, 0).rolling(64).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_064"] = rsi
    # L2_16_065: RSI-like 65
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(65).sum()
    loss = -delta.where(delta < 0, 0).rolling(65).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_065"] = rsi
    # L2_16_066: RSI-like 66
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(66).sum()
    loss = -delta.where(delta < 0, 0).rolling(66).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_066"] = rsi
    # L2_16_067: RSI-like 67
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(67).sum()
    loss = -delta.where(delta < 0, 0).rolling(67).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_067"] = rsi
    # L2_16_068: RSI-like 68
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(68).sum()
    loss = -delta.where(delta < 0, 0).rolling(68).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_068"] = rsi
    # L2_16_069: RSI-like 69
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(69).sum()
    loss = -delta.where(delta < 0, 0).rolling(69).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_069"] = rsi
    # L2_16_070: RSI-like 70
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(70).sum()
    loss = -delta.where(delta < 0, 0).rolling(70).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_070"] = rsi
    # L2_16_071: RSI-like 71
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(71).sum()
    loss = -delta.where(delta < 0, 0).rolling(71).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_071"] = rsi
    # L2_16_072: RSI-like 72
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(72).sum()
    loss = -delta.where(delta < 0, 0).rolling(72).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_072"] = rsi
    # L2_16_073: RSI-like 73
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(73).sum()
    loss = -delta.where(delta < 0, 0).rolling(73).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_073"] = rsi
    # L2_16_074: RSI-like 74
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(74).sum()
    loss = -delta.where(delta < 0, 0).rolling(74).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_074"] = rsi
    # L2_16_075: RSI-like 75
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(75).sum()
    loss = -delta.where(delta < 0, 0).rolling(75).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_075"] = rsi
    # L2_16_076: RSI-like 76
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(76).sum()
    loss = -delta.where(delta < 0, 0).rolling(76).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_076"] = rsi
    # L2_16_077: RSI-like 77
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(77).sum()
    loss = -delta.where(delta < 0, 0).rolling(77).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_077"] = rsi
    # L2_16_078: RSI-like 78
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(78).sum()
    loss = -delta.where(delta < 0, 0).rolling(78).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_078"] = rsi
    # L2_16_079: RSI-like 79
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(79).sum()
    loss = -delta.where(delta < 0, 0).rolling(79).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_079"] = rsi
    # L2_16_080: RSI-like 80
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(80).sum()
    loss = -delta.where(delta < 0, 0).rolling(80).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_080"] = rsi
    # L2_16_081: RSI-like 81
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(81).sum()
    loss = -delta.where(delta < 0, 0).rolling(81).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_081"] = rsi
    # L2_16_082: RSI-like 82
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(82).sum()
    loss = -delta.where(delta < 0, 0).rolling(82).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_082"] = rsi
    # L2_16_083: RSI-like 83
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(83).sum()
    loss = -delta.where(delta < 0, 0).rolling(83).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_083"] = rsi
    # L2_16_084: RSI-like 84
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(84).sum()
    loss = -delta.where(delta < 0, 0).rolling(84).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_084"] = rsi
    # L2_16_085: RSI-like 85
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(85).sum()
    loss = -delta.where(delta < 0, 0).rolling(85).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_085"] = rsi
    # L2_16_086: RSI-like 86
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(86).sum()
    loss = -delta.where(delta < 0, 0).rolling(86).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_086"] = rsi
    # L2_16_087: RSI-like 87
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(87).sum()
    loss = -delta.where(delta < 0, 0).rolling(87).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_087"] = rsi
    # L2_16_088: RSI-like 88
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(88).sum()
    loss = -delta.where(delta < 0, 0).rolling(88).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_088"] = rsi
    # L2_16_089: RSI-like 89
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(89).sum()
    loss = -delta.where(delta < 0, 0).rolling(89).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_089"] = rsi
    # L2_16_090: RSI-like 90
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(90).sum()
    loss = -delta.where(delta < 0, 0).rolling(90).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_090"] = rsi
    # L2_16_091: RSI-like 91
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(91).sum()
    loss = -delta.where(delta < 0, 0).rolling(91).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_091"] = rsi
    # L2_16_092: RSI-like 92
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(92).sum()
    loss = -delta.where(delta < 0, 0).rolling(92).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_092"] = rsi
    # L2_16_093: RSI-like 93
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(93).sum()
    loss = -delta.where(delta < 0, 0).rolling(93).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_093"] = rsi
    # L2_16_094: RSI-like 94
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(94).sum()
    loss = -delta.where(delta < 0, 0).rolling(94).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_094"] = rsi
    # L2_16_095: RSI-like 95
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(95).sum()
    loss = -delta.where(delta < 0, 0).rolling(95).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_095"] = rsi
    # L2_16_096: RSI-like 96
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(96).sum()
    loss = -delta.where(delta < 0, 0).rolling(96).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_096"] = rsi
    # L2_16_097: RSI-like 97
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(97).sum()
    loss = -delta.where(delta < 0, 0).rolling(97).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_097"] = rsi
    # L2_16_098: RSI-like 98
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(98).sum()
    loss = -delta.where(delta < 0, 0).rolling(98).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_098"] = rsi
    # L2_16_099: RSI-like 99
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(99).sum()
    loss = -delta.where(delta < 0, 0).rolling(99).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_099"] = rsi
    # L2_16_100: RSI-like 100
    delta = close.diff(1)
    gain = delta.where(delta > 0, 0).rolling(100).sum()
    loss = -delta.where(delta < 0, 0).rolling(100).sum()
    rsi = 100 - 100 / (1 + gain / (loss + EPS))
    out["L2_16_100"] = rsi

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
