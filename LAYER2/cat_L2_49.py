"""
Average Directional Index
Category ID: L2_49
Total Equations: 100
"""
import numpy as np
import pandas as pd

EPS = 1e-12

def build_L2_49(frame: pd.DataFrame) -> pd.DataFrame:
    """Build Average Directional Index features"""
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
    
    # L2_49_001: ADX 1
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(1).sum()
    smx = (up + down).abs().rolling(1).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_001"] = adx
    # L2_49_002: ADX 2
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(2).sum()
    smx = (up + down).abs().rolling(2).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_002"] = adx
    # L2_49_003: ADX 3
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(3).sum()
    smx = (up + down).abs().rolling(3).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_003"] = adx
    # L2_49_004: ADX 4
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(4).sum()
    smx = (up + down).abs().rolling(4).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_004"] = adx
    # L2_49_005: ADX 5
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(5).sum()
    smx = (up + down).abs().rolling(5).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_005"] = adx
    # L2_49_006: ADX 6
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(6).sum()
    smx = (up + down).abs().rolling(6).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_006"] = adx
    # L2_49_007: ADX 7
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(7).sum()
    smx = (up + down).abs().rolling(7).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_007"] = adx
    # L2_49_008: ADX 8
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(8).sum()
    smx = (up + down).abs().rolling(8).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_008"] = adx
    # L2_49_009: ADX 9
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(9).sum()
    smx = (up + down).abs().rolling(9).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_009"] = adx
    # L2_49_010: ADX 10
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(10).sum()
    smx = (up + down).abs().rolling(10).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_010"] = adx
    # L2_49_011: ADX 11
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(11).sum()
    smx = (up + down).abs().rolling(11).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_011"] = adx
    # L2_49_012: ADX 12
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(12).sum()
    smx = (up + down).abs().rolling(12).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_012"] = adx
    # L2_49_013: ADX 13
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(13).sum()
    smx = (up + down).abs().rolling(13).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_013"] = adx
    # L2_49_014: ADX 14
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(14).sum()
    smx = (up + down).abs().rolling(14).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_014"] = adx
    # L2_49_015: ADX 15
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(15).sum()
    smx = (up + down).abs().rolling(15).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_015"] = adx
    # L2_49_016: ADX 16
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(16).sum()
    smx = (up + down).abs().rolling(16).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_016"] = adx
    # L2_49_017: ADX 17
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(17).sum()
    smx = (up + down).abs().rolling(17).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_017"] = adx
    # L2_49_018: ADX 18
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(18).sum()
    smx = (up + down).abs().rolling(18).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_018"] = adx
    # L2_49_019: ADX 19
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(19).sum()
    smx = (up + down).abs().rolling(19).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_019"] = adx
    # L2_49_020: ADX 20
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(20).sum()
    smx = (up + down).abs().rolling(20).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_020"] = adx
    # L2_49_021: ADX 21
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(21).sum()
    smx = (up + down).abs().rolling(21).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_021"] = adx
    # L2_49_022: ADX 22
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(22).sum()
    smx = (up + down).abs().rolling(22).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_022"] = adx
    # L2_49_023: ADX 23
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(23).sum()
    smx = (up + down).abs().rolling(23).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_023"] = adx
    # L2_49_024: ADX 24
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(24).sum()
    smx = (up + down).abs().rolling(24).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_024"] = adx
    # L2_49_025: ADX 25
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(25).sum()
    smx = (up + down).abs().rolling(25).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_025"] = adx
    # L2_49_026: ADX 26
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(26).sum()
    smx = (up + down).abs().rolling(26).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_026"] = adx
    # L2_49_027: ADX 27
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(27).sum()
    smx = (up + down).abs().rolling(27).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_027"] = adx
    # L2_49_028: ADX 28
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(28).sum()
    smx = (up + down).abs().rolling(28).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_028"] = adx
    # L2_49_029: ADX 29
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(29).sum()
    smx = (up + down).abs().rolling(29).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_029"] = adx
    # L2_49_030: ADX 30
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(30).sum()
    smx = (up + down).abs().rolling(30).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_030"] = adx
    # L2_49_031: ADX 31
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(31).sum()
    smx = (up + down).abs().rolling(31).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_031"] = adx
    # L2_49_032: ADX 32
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(32).sum()
    smx = (up + down).abs().rolling(32).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_032"] = adx
    # L2_49_033: ADX 33
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(33).sum()
    smx = (up + down).abs().rolling(33).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_033"] = adx
    # L2_49_034: ADX 34
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(34).sum()
    smx = (up + down).abs().rolling(34).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_034"] = adx
    # L2_49_035: ADX 35
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(35).sum()
    smx = (up + down).abs().rolling(35).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_035"] = adx
    # L2_49_036: ADX 36
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(36).sum()
    smx = (up + down).abs().rolling(36).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_036"] = adx
    # L2_49_037: ADX 37
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(37).sum()
    smx = (up + down).abs().rolling(37).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_037"] = adx
    # L2_49_038: ADX 38
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(38).sum()
    smx = (up + down).abs().rolling(38).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_038"] = adx
    # L2_49_039: ADX 39
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(39).sum()
    smx = (up + down).abs().rolling(39).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_039"] = adx
    # L2_49_040: ADX 40
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(40).sum()
    smx = (up + down).abs().rolling(40).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_040"] = adx
    # L2_49_041: ADX 41
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(41).sum()
    smx = (up + down).abs().rolling(41).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_041"] = adx
    # L2_49_042: ADX 42
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(42).sum()
    smx = (up + down).abs().rolling(42).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_042"] = adx
    # L2_49_043: ADX 43
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(43).sum()
    smx = (up + down).abs().rolling(43).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_043"] = adx
    # L2_49_044: ADX 44
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(44).sum()
    smx = (up + down).abs().rolling(44).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_044"] = adx
    # L2_49_045: ADX 45
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(45).sum()
    smx = (up + down).abs().rolling(45).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_045"] = adx
    # L2_49_046: ADX 46
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(46).sum()
    smx = (up + down).abs().rolling(46).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_046"] = adx
    # L2_49_047: ADX 47
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(47).sum()
    smx = (up + down).abs().rolling(47).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_047"] = adx
    # L2_49_048: ADX 48
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(48).sum()
    smx = (up + down).abs().rolling(48).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_048"] = adx
    # L2_49_049: ADX 49
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(49).sum()
    smx = (up + down).abs().rolling(49).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_049"] = adx
    # L2_49_050: ADX 50
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(50).sum()
    smx = (up + down).abs().rolling(50).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_050"] = adx
    # L2_49_051: ADX 51
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(51).sum()
    smx = (up + down).abs().rolling(51).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_051"] = adx
    # L2_49_052: ADX 52
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(52).sum()
    smx = (up + down).abs().rolling(52).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_052"] = adx
    # L2_49_053: ADX 53
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(53).sum()
    smx = (up + down).abs().rolling(53).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_053"] = adx
    # L2_49_054: ADX 54
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(54).sum()
    smx = (up + down).abs().rolling(54).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_054"] = adx
    # L2_49_055: ADX 55
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(55).sum()
    smx = (up + down).abs().rolling(55).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_055"] = adx
    # L2_49_056: ADX 56
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(56).sum()
    smx = (up + down).abs().rolling(56).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_056"] = adx
    # L2_49_057: ADX 57
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(57).sum()
    smx = (up + down).abs().rolling(57).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_057"] = adx
    # L2_49_058: ADX 58
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(58).sum()
    smx = (up + down).abs().rolling(58).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_058"] = adx
    # L2_49_059: ADX 59
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(59).sum()
    smx = (up + down).abs().rolling(59).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_059"] = adx
    # L2_49_060: ADX 60
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(60).sum()
    smx = (up + down).abs().rolling(60).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_060"] = adx
    # L2_49_061: ADX 61
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(61).sum()
    smx = (up + down).abs().rolling(61).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_061"] = adx
    # L2_49_062: ADX 62
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(62).sum()
    smx = (up + down).abs().rolling(62).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_062"] = adx
    # L2_49_063: ADX 63
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(63).sum()
    smx = (up + down).abs().rolling(63).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_063"] = adx
    # L2_49_064: ADX 64
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(64).sum()
    smx = (up + down).abs().rolling(64).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_064"] = adx
    # L2_49_065: ADX 65
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(65).sum()
    smx = (up + down).abs().rolling(65).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_065"] = adx
    # L2_49_066: ADX 66
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(66).sum()
    smx = (up + down).abs().rolling(66).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_066"] = adx
    # L2_49_067: ADX 67
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(67).sum()
    smx = (up + down).abs().rolling(67).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_067"] = adx
    # L2_49_068: ADX 68
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(68).sum()
    smx = (up + down).abs().rolling(68).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_068"] = adx
    # L2_49_069: ADX 69
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(69).sum()
    smx = (up + down).abs().rolling(69).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_069"] = adx
    # L2_49_070: ADX 70
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(70).sum()
    smx = (up + down).abs().rolling(70).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_070"] = adx
    # L2_49_071: ADX 71
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(71).sum()
    smx = (up + down).abs().rolling(71).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_071"] = adx
    # L2_49_072: ADX 72
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(72).sum()
    smx = (up + down).abs().rolling(72).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_072"] = adx
    # L2_49_073: ADX 73
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(73).sum()
    smx = (up + down).abs().rolling(73).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_073"] = adx
    # L2_49_074: ADX 74
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(74).sum()
    smx = (up + down).abs().rolling(74).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_074"] = adx
    # L2_49_075: ADX 75
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(75).sum()
    smx = (up + down).abs().rolling(75).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_075"] = adx
    # L2_49_076: ADX 76
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(76).sum()
    smx = (up + down).abs().rolling(76).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_076"] = adx
    # L2_49_077: ADX 77
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(77).sum()
    smx = (up + down).abs().rolling(77).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_077"] = adx
    # L2_49_078: ADX 78
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(78).sum()
    smx = (up + down).abs().rolling(78).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_078"] = adx
    # L2_49_079: ADX 79
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(79).sum()
    smx = (up + down).abs().rolling(79).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_079"] = adx
    # L2_49_080: ADX 80
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(80).sum()
    smx = (up + down).abs().rolling(80).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_080"] = adx
    # L2_49_081: ADX 81
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(81).sum()
    smx = (up + down).abs().rolling(81).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_081"] = adx
    # L2_49_082: ADX 82
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(82).sum()
    smx = (up + down).abs().rolling(82).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_082"] = adx
    # L2_49_083: ADX 83
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(83).sum()
    smx = (up + down).abs().rolling(83).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_083"] = adx
    # L2_49_084: ADX 84
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(84).sum()
    smx = (up + down).abs().rolling(84).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_084"] = adx
    # L2_49_085: ADX 85
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(85).sum()
    smx = (up + down).abs().rolling(85).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_085"] = adx
    # L2_49_086: ADX 86
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(86).sum()
    smx = (up + down).abs().rolling(86).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_086"] = adx
    # L2_49_087: ADX 87
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(87).sum()
    smx = (up + down).abs().rolling(87).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_087"] = adx
    # L2_49_088: ADX 88
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(88).sum()
    smx = (up + down).abs().rolling(88).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_088"] = adx
    # L2_49_089: ADX 89
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(89).sum()
    smx = (up + down).abs().rolling(89).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_089"] = adx
    # L2_49_090: ADX 90
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(90).sum()
    smx = (up + down).abs().rolling(90).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_090"] = adx
    # L2_49_091: ADX 91
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(91).sum()
    smx = (up + down).abs().rolling(91).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_091"] = adx
    # L2_49_092: ADX 92
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(92).sum()
    smx = (up + down).abs().rolling(92).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_092"] = adx
    # L2_49_093: ADX 93
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(93).sum()
    smx = (up + down).abs().rolling(93).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_093"] = adx
    # L2_49_094: ADX 94
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(94).sum()
    smx = (up + down).abs().rolling(94).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_094"] = adx
    # L2_49_095: ADX 95
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(95).sum()
    smx = (up + down).abs().rolling(95).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_095"] = adx
    # L2_49_096: ADX 96
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(96).sum()
    smx = (up + down).abs().rolling(96).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_096"] = adx
    # L2_49_097: ADX 97
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(97).sum()
    smx = (up + down).abs().rolling(97).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_097"] = adx
    # L2_49_098: ADX 98
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(98).sum()
    smx = (up + down).abs().rolling(98).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_098"] = adx
    # L2_49_099: ADX 99
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(99).sum()
    smx = (up + down).abs().rolling(99).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_099"] = adx
    # L2_49_100: ADX 100
    up = close.diff(1).clip(lower=0)
    down = -close.diff(1).clip(upper=0)
    dx = (up - down).abs().rolling(100).sum()
    smx = (up + down).abs().rolling(100).sum()
    adx = 100 * dx / (smx + EPS)
    out["L2_49_100"] = adx

    out = out.replace([np.inf, -np.inf], np.nan)
    return out
