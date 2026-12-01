"""
C1-01 Volume-Price Convergence - 25 equations
Part 1/2: Equations C1-01-001 to C1-01-025
"""
import numpy as np
import pandas as pd

def build_c1_01_part1(frame: pd.DataFrame) -> pd.DataFrame:
    EPS = 1e-12

    # Required columns
    required = ["open", "high", "low", "close", "volume"]
    for col in required:
        if col not in frame.columns:
            raise ValueError(f"Missing required column: {col}")

    # Extract series
    C = frame["close"].astype(float)
    O = frame["open"].astype(float)
    H = frame["high"].astype(float)
    L = frame["low"].astype(float)
    V = frame["volume"].astype(float)

    # A. Close-to-close log return
    r = np.log(C / C.shift(1))

    # B. Relative volume (5-bar historical average)
    M = V.shift(1).rolling(5, min_periods=5).mean()
    vrel = V / (M + EPS)

    # C. Log relative-volume surprise
    q = np.log(np.maximum(vrel, EPS))

    # D. Volume participation weight
    w = np.sqrt(vrel)

    # E. Bounded volume participation
    g = vrel / (1 + vrel)

    # F. Recent absolute-return scale
    a = r.shift(1).abs().rolling(5, min_periods=5).mean()

    # G. Candle body efficiency
    b = (C - O) / (H - L + EPS)

    # H. Candle close location
    z = (2 * C - H - L) / (H - L + EPS)

    # Initialize output
    out = pd.DataFrame(index=frame.index)

    # ===== Subgroup 01-A: One-Bar Volume-Price Convergence =====

    # C1-01-001: Relative-Volume-Weighted Log Return
    out["c1_01_001"] = r * np.sqrt(vrel)

    # C1-01-002: Bounded Candle-Body Participation
    out["c1_01_002"] = b * g

    # C1-01-003: Volume-Conditioned Closing-Position Strength
    out["c1_01_003"] = z * g

    # C1-01-004: Excess-Volume-Gated Directional Return
    q_pos = q.clip(lower=0)
    out["c1_01_004"] = r * q_pos / (1 + q_pos)

    # C1-01-005: Interbar and Intrabar Directional Agreement
    out["c1_01_005"] = g * (np.tanh(r / (a + EPS)) + b) / 2

    # ===== Subgroup 01-B: Two- and Three-Bar Convergence =====

    # C1-01-006: Two-Bar Relative-Volume-Weighted Return
    out["c1_01_006"] = (r * w + r.shift(1) * w.shift(1)) / (w + w.shift(1) + EPS)

    # C1-01-007: Three-Bar Convergence with Path Efficiency
    r3 = r + r.shift(1) + r.shift(2)
    path3 = r.abs() + r.shift(1).abs() + r.shift(2).abs()
    efficiency3 = r3.abs() / (path3 + EPS)
    out["c1_01_007"] = r3 * efficiency3 * (w + w.shift(1) + w.shift(2)) / 3

    # C1-01-008: Volume-Weighted Directional Participation Vote
    directional_vote = (
        np.sign(r) * w +
        np.sign(r.shift(1)) * w.shift(1) +
        np.sign(r.shift(2)) * w.shift(2)
    ) / (w + w.shift(1) + w.shift(2) + EPS)
    average_movement = (r.abs() + r.shift(1).abs() + r.shift(2).abs()) / 3
    out["c1_01_008"] = directional_vote * average_movement

    # C1-01-009: Previous-Activity-to-Current-Displacement Response
    out["c1_01_009"] = r * np.log1p(vrel.shift(1))

    # C1-01-010: Two-Bar Displacement with Volume-Acceleration Conditioning
    volume_acceleration = q - q.shift(1)
    acceleration_gate = (1 + np.tanh(volume_acceleration / 2)) / 2
    out["c1_01_010"] = (r + r.shift(1)) * acceleration_gate

    # ===== Subgroup 01-C: Directional Convergence Strength =====

    # C1-01-011: Five-Bar Price-Activity Cosine Similarity
    numerator = (r * w).rolling(5).sum()
    denominator = np.sqrt(
        (r.pow(2).rolling(5).sum()) *
        (w.pow(2).rolling(5).sum())
    )
    out["c1_01_011"] = numerator / (denominator + EPS)

    # C1-01-012: Return and Volume-Surprise Correlation (Directionally Corrected)
    R5 = r.rolling(5).sum()
    covariance = r.rolling(5).cov(q)
    std_product = r.rolling(5).std() * q.rolling(5).std()
    rho = covariance / (std_product + EPS)
    rho = rho.replace([np.inf, -np.inf], np.nan).fillna(0.0).clip(-1, 1)
    out["c1_01_012"] = R5 * (1 + rho) / 2

    # C1-01-013: Volume-Surprise-to-Return Regression Slope (Directionally Corrected)
    covariance = r.rolling(5).cov(q)
    volume_variance = q.rolling(5).var()
    beta = covariance / (volume_variance + EPS)
    out["c1_01_013"] = R5 * (1 + np.tanh(beta / (a + EPS))) / 2

    # C1-01-014: Above-Baseline Activity-Conditioned Return
    positive_shock = q.clip(lower=0)
    out["c1_01_014"] = (
        (r * positive_shock).rolling(5).sum() /
        (positive_shock.rolling(5).sum() + EPS)
    )

    # C1-01-015: Concave Volume-Weighted Return Strength
    normalized_signed_return = np.sign(r) * np.sqrt(r.abs() / (a + EPS))
    activity_weight = np.log1p(vrel)
    out["c1_01_015"] = (
        (normalized_signed_return * activity_weight).rolling(5).sum() /
        (activity_weight.rolling(5).sum() + EPS)
    )

    # ===== Subgroup 01-D: Bullish/Bearish Convergence Asymmetry =====

    # C1-01-016: Conditional Mean Volume Participation Asymmetry
    up_mask = (r > 0).astype(float)
    down_mask = (r < 0).astype(float)
    up_mean_volume = (
        (vrel * up_mask).rolling(5).sum() /
        (up_mask.rolling(5).sum() + EPS)
    )
    down_mean_volume = (
        (vrel * down_mask).rolling(5).sum() /
        (down_mask.rolling(5).sum() + EPS)
    )
    out["c1_01_016"] = (up_mean_volume - down_mean_volume) / (up_mean_volume + down_mean_volume + EPS)

    # C1-01-017: Volume-Weighted Semivariance Asymmetry
    positive_semivariance = (r.clip(lower=0).pow(2) * vrel).rolling(5).sum()
    negative_semivariance = ((-r).clip(lower=0).pow(2) * vrel).rolling(5).sum()
    out["c1_01_017"] = (positive_semivariance - negative_semivariance) / (positive_semivariance + negative_semivariance + EPS)

    # C1-01-018: Directional Aggregate Activity Mass Ratio
    up_activity_mass = (vrel * (r > 0)).rolling(5).sum()
    down_activity_mass = (vrel * (r < 0)).rolling(5).sum()
    out["c1_01_018"] = np.log((up_activity_mass + EPS) / (down_activity_mass + EPS))

    # C1-01-019: Directional Volume-Response Elasticity Difference (Directionally Corrected)
    def conditional_slope(mask):
        mask = mask.astype(float)
        x = r.abs().where(mask > 0, 0.0)
        y = q.where(mask > 0, 0.0)
        n = mask.rolling(5).sum()
        sx = x.rolling(5).sum()
        sy = y.rolling(5).sum()
        sxx = x.pow(2).rolling(5).sum()
        sxy = (x * y).rolling(5).sum()
        variance_numerator = (sxx - sx.pow(2) / (n + EPS)).clip(lower=0)
        covariance_numerator = sxy - sx * sy / (n + EPS)
        return covariance_numerator / (variance_numerator + EPS)

    beta_up = conditional_slope(r > 0)
    beta_down = conditional_slope(r < 0)
    beta_diff = beta_up - beta_down
    out["c1_01_019"] = R5 * (1 + np.tanh(beta_diff / (a + EPS))) / 2

    # C1-01-020: Volume-Weighted Upside/Downside Displacement Ratio
    up_displacement = (r.clip(lower=0) * w).rolling(5).sum()
    down_displacement = ((-r).clip(lower=0) * w).rolling(5).sum()
    out["c1_01_020"] = np.log((up_displacement + EPS) / (down_displacement + EPS))

    # ===== Subgroup 01-E: Convergence Persistence and Breakdown =====

    # Convergence state (from C1-01-001)
    c = r * w

    # C1-01-021: Direction-Anchored Convergence Persistence
    direction = np.sign(r)
    aligned_0 = (direction * c).clip(lower=0)
    aligned_1 = (direction * c.shift(1)).clip(lower=0)
    aligned_2 = (direction * c.shift(2)).clip(lower=0)
    aligned_3 = (direction * c.shift(3)).clip(lower=0)
    out["c1_01_021"] = direction * (aligned_0 + 0.5 * aligned_1 + 0.25 * aligned_2 + 0.125 * aligned_3)

    # C1-01-022: First Difference of Convergence Strength
    out["c1_01_022"] = c - c.shift(1)

    # C1-01-023: Autocorrelation-Conditioned Three-Bar Direction
    convergence_autocorr = c.rolling(4).corr(c.shift(1))
    convergence_autocorr = convergence_autocorr.replace([np.inf, -np.inf], np.nan).fillna(0.0).clip(-1, 1)
    persistence_gate = (1 + convergence_autocorr) / 2
    out["c1_01_023"] = (r + r.shift(1) + r.shift(2)) * persistence_gate

    # C1-01-024: Directional Convergence Decay Signal
    previous_strength = c.shift(1)
    strength_decay = (previous_strength.abs() - c.abs()).clip(lower=0)
    out["c1_01_024"] = -np.sign(previous_strength) * strength_decay

    # C1-01-025: Convergence Sign-Reversal Intensity
    previous_convergence = c.shift(1)
    sign_reversal = (c * previous_convergence) < 0
    reversal_strength = np.sqrt(c.abs() * previous_convergence.abs())
    out["c1_01_025"] = np.sign(c) * reversal_strength * sign_reversal.astype(float)

    # Clean up infinities
    out = out.replace([np.inf, -np.inf], np.nan)

    return out
