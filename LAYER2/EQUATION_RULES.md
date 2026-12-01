# LAYER 2 EQUATION DEVELOPMENT RULES
## Quality Assurance and Delivery Standards

**Version:** 1.0
**Effective:** 2026-11-30
**Purpose:** Ensure quality, uniqueness, and predictive power of Layer 2 equations

---

## 1. EQUATION UNIQUENESS REQUIREMENTS

### 1.1 No Duplicates
- **MANDATORY:** Each equation must be mathematically unique
- **Verification:** All equations in a category must produce different values on test data
- **Threshold:** Correlation between any two equations < 0.95

### 1.2 Parameter Diversity
- For rolling window operations: use at least 5 different window sizes (e.g., 3, 5, 10, 20, 50)
- For normalization: use at least 3 different methods (z-score, min-max, rank)
- For combinations: vary weights, order, and operators

### 1.3 Category Diversity
- Each category must have a distinct mathematical approach
- No two categories can share the same core formula
- Categories must differ in:
  - Input variables
  - Mathematical operations
  - Time horizons
  - Conceptual basis

### 1.4 Example of UNACCEPTABLE Duplication
```python
# ❌ BAD: 100 identical equations with only ID change
# L2_01_001 through L2_01_100 ALL use:
delta = ((side == 'BUY').astype(float) * volume - (side == 'SELL').astype(float) * volume)
out["L2_01_XXX"] = delta / (delta.abs().rolling(5).mean() + EPS)
```

### 1.5 Example of ACCEPTABLE Diversity
```python
# ✅ GOOD: 100 unique equations with variations
# L2_01_001: OFI normalized by 5-period mean
delta = buy_volume - sell_volume
out["L2_01_001"] = delta / delta.rolling(5).mean()

# L2_01_002: OFI normalized by 10-period mean
out["L2_01_002"] = delta / delta.rolling(10).mean()

# L2_01_003: OFI z-score (5-period)
out["L2_01_003"] = (delta - delta.rolling(5).mean()) / delta.rolling(5).std()

# L2_01_004: OFI rank percentile (20-period)
out["L2_01_004"] = delta.rolling(20).rank(pct=True)

# L2_01_005: OFI acceleration (2nd derivative)
out["L2_01_005"] = delta.diff(2)

# ... (95 more variations)
```

---

## 2. MATHEMATICAL VALIDITY REQUIREMENTS

### 2.1 No Look-Ahead Bias
- **MANDATORY:** All calculations must use only historical data available at time t
- **Forbidden:** Using future values (shift with negative index)
- **Check:** Verify all `.shift(n)` with n >= 0
- **Check:** Verify all rolling operations use `.mean()`, `.sum()`, etc. (not future peeking)

### 2.2 Causal Direction
- Signal at time t must predict outcome at time t+n (n > 0)
- Signal cannot use data from future bars
- Target variable must be strictly in the future

### 2.3 Numerical Stability
- **MANDATORY:** Handle division by zero with EPS (1e-12) or similar
- **MANDATORY:** Handle log of zero/negative numbers with log(x + EPS) or log(max(x, EPS))
- **MANDATORY:** Handle sqrt of negative numbers with sqrt(max(x, 0))
- **Check:** Test with edge cases (zero volume, zero spread, constant prices)

### 2.4 Warmup Period
- Document minimum data points required for valid output
- For rolling(n), warmup = n-1 periods
- Mark initial values as NaN until warmup complete

### 2.5 Scale Invariance
- Prefer scale-invariant forms (ratios, percentages, z-scores)
- Avoid raw price levels (use returns, log-returns instead)
- If using absolute values, document scaling method

---

## 3. PREDICTIVE POWER REQUIREMENTS

### 3.1 Minimum Performance Threshold
- **MANDATORY:** Each equation must achieve WR+ > 52% on out-of-sample test
- **MANDATORY:** Each equation must have |correlation| > 0.01 with target
- **Note:** Base rate for VN30F 5-minute is ~49.6%, so 52% is minimum edge

### 3.2 Test Dataset
- Use at least 50,000 bars of historical VN30F data
- Split: 70% train, 15% validation, 15% test
- Test set must be strictly out-of-sample (unseen during development)

### 3.3 Evaluation Metrics
For each equation, report:
- **WR+**: Win rate when signal says BUY
- **WR-**: Win rate when signal says SELL
- **Balanced Accuracy**: (WR+ + WR-) / 2
- **Correlation**: Pearson correlation with target return
- **Information Coefficient**: Rank correlation with target
- **Coverage**: Percentage of bars with valid signal

### 3.4 Statistical Significance
- Perform t-test vs base rate
- Require p-value < 0.05 for statistical significance
- Require at least 1000 valid signal instances

### 3.5 Example Test Output Format
```python
{
    "equation_id": "L2_01_001",
    "wr_plus": 0.5342,
    "wr_minus": 0.4891,
    "balanced_accuracy": 0.5116,
    "correlation": 0.0234,
    "ic": 0.0189,
    "coverage": 0.8934,
    "n_signals": 43456,
    "p_value": 0.0012,
    "status": "PASS"
}
```

---

## 4. TESTING AND VALIDATION REQUIREMENTS

### 4.1 Pre-Delivery Validation
**MANDATORY:** Before delivery, each equation must pass:

1. **Syntax Check:** Code runs without errors
2. **Duplicate Check:** Correlation with other equations < 0.95
3. **Look-Ahead Check:** No future data leakage
4. **Numerical Check:** No NaN/Inf in valid region (after warmup)
5. **Performance Check:** WR+ > 52% on out-of-sample test
6. **Stability Check:** Performance consistent across multiple time periods

### 4.2 Test Script Template
```python
def validate_equation(equation_func, test_data):
    """Run full validation on a single equation"""
    # 1. Syntax check
    try:
        features = equation_func(test_data)
    except Exception as e:
        return {"status": "FAIL", "reason": f"Syntax error: {e}"}
    
    # 2. Duplicate check
    for col in features.columns:
        for other_col in features.columns:
            if col != other_col:
                corr = features[col].corr(features[other_col])
                if corr > 0.95:
                    return {"status": "FAIL", "reason": f"Duplicate: {col} ~ {other_col}"}
    
    # 3. Look-ahead check
    # (Verify all operations use only historical data)
    
    # 4. Numerical check
    nan_ratio = features.isna().sum() / len(features)
    if nan_ratio > 0.5:
        return {"status": "FAIL", "reason": f"Too many NaN: {nan_ratio:.2%}"}
    
    # 5. Performance check
    wr_plus = calculate_wr_plus(features, test_data)
    if wr_plus < 0.52:
        return {"status": "FAIL", "reason": f"WR+ too low: {wr_plus:.2%}"}
    
    return {"status": "PASS", "wr_plus": wr_plus}
```

### 4.3 Continuous Integration
- All equations must pass automated tests before merge
- Test suite runs on every commit
- Failed equations block delivery

---

## 5. DOCUMENTATION REQUIREMENTS

### 5.1 Equation Metadata
Each equation must include:
- **ID:** Unique identifier (e.g., L2_01_001)
- **Name:** Descriptive name (e.g., "Order flow imbalance z-score 5-period")
- **Category:** Category ID (e.g., L2_01)
- **Formula:** Mathematical formula in LaTeX or plain text
- **Inputs:** Required input variables (close, volume, etc.)
- **Parameters:** Tunable parameters (window sizes, thresholds)
- **Lookback:** Maximum historical data required
- **Warmup:** Minimum bars before valid output
- **Output Scale:** Range of output values
- **Hypothesis:** Economic rationale for why this should work

### 5.2 Example Documentation Format
```python
"""
L2_01_001: Order Flow Imbalance Z-Score (5-period)

Category: L2_01 - Order Flow Imbalance
Formula: OFI_z = (OFI - mean[OFI_5]) / std[OFI_5]
where OFI = buy_volume - sell_volume

Inputs:
- side: trade direction ('BUY' or 'SELL')
- volume: trade volume

Parameters:
- window: 5 (rolling window for z-score)

Lookback: 5 bars
Warmup: 5 bars
Output Scale: Standard normal (approximately -3 to +3)

Hypothesis:
Buy-side pressure indicates future price appreciation. 
Z-score normalization controls for varying market conditions.
"""
```

### 5.3 Category Documentation
Each category must include:
- **Category ID:** e.g., L2_01
- **Category Name:** e.g., Order Flow Imbalance
- **Conceptual Basis:** Economic theory behind this category
- **Total Equations:** Number of equations in category
- **Equation List:** IDs of all equations in category
- **Performance Summary:** Aggregate performance metrics

---

## 6. DELIVERY REQUIREMENTS

### 6.1 Package Structure
```
LAYER2/
├── __init__.py              # Module initialization
├── EQUATION_RULES.md        # This file
├── EQUATION_INDEX.md        # Index of all equations
├── cat_L2_01.py            # Category implementation
├── cat_L2_02.py
├── ...
├── cat_L2_50.py
├── validation/
│   ├── test_layer2.py      # Automated test suite
│   ├── results/            # Test results
│   └── requirements.txt    # Python dependencies
└── docs/
    ├── L2_01.md            # Category documentation
    ├── L2_02.md
    └── ...
```

### 6.2 Code Style
- Follow PEP 8
- Use type hints
- Add docstrings for all functions
- Maximum line length: 100 characters
- Use descriptive variable names

### 6.3 Function Signature
```python
def build_L2_XX(frame: pd.DataFrame) -> pd.DataFrame:
    """
    Build Layer 2 Category L2_XX features
    
    Args:
        frame: DataFrame with columns: close, volume, high, low, open,
               ask_price, bid_price, ask_volume, bid_volume, side
    
    Returns:
        DataFrame with feature columns: L2_XX_001, L2_XX_002, ...
    """
```

### 6.4 Delivery Checklist
Before delivery, verify:
- [ ] All equations pass validation tests
- [ ] No duplicate equations (correlation < 0.95)
- [ ] All equations achieve WR+ > 52%
- [ ] Documentation complete for all equations
- [ ] Code follows style guidelines
- [ ] No look-ahead bias
- [ ] Numerical stability verified
- [ ] Test results saved in validation/results/
- [ ] EQUATION_INDEX.md updated

---

## 7. QUALITY ASSURANCE PROCESS

### 7.1 Review Process
1. **Self-Review:** Developer validates own equations
2. **Peer Review:** Another mathematician reviews equations
3. **Automated Test:** CI/CD runs full test suite
4. **Management Approval:** Final sign-off before delivery

### 7.2 Failure Handling
If an equation fails validation:
- Document failure reason
- Either fix equation or remove it
- Do not deliver failed equations
- Track failure rate by developer

### 7.3 Performance Tracking
Track metrics per developer:
- Number of equations delivered
- Number of equations passing validation
- Average WR+ of delivered equations
- Time to deliver

### 7.4 Continuous Improvement
- Review failed equations quarterly
- Identify common failure patterns
- Update rules based on findings
- Provide training on new requirements

---

## 8. REVOLUTIONARY EQUATION REQUIREMENTS

### 8.1 Beyond Standard Indicators
Standard indicators (RSI, MACD, Bollinger, etc.) are **NOT SUFFICIENT** for 90% win rate target.

### 8.2 Required Innovation Areas
To achieve 90% win rate, equations must draw from:

**Area 1: Quantum-Inspired Mathematics**
- Market wavefunction amplitude
- Quantum entanglement between assets
- Uncertainty principle features
- Tunneling probability

**Area 2: Chaos Theory**
- Lyapunov exponents
- Fractal dimension of price path
- Strange attractor reconstruction
- Bifurcation detection

**Area 3: Causal Inference**
- Do-calculus causal effects
- Counterfactual predictions
- Causal discovery
- Intervention effects

**Area 4: Information Geometry**
- Persistent homology
- Betti numbers
- Wasserstein distance
- Optimal transport

**Area 5: Neural SDEs**
- Neural drift term
- Neural diffusion term
- Neural jump term
- Neural volatility surface

**Area 6: Behavioral Economics**
- Loss aversion bias
- Herding behavior
- Prospect theory value function
- Disposition effect

**Area 7: Multi-Scale Entropy**
- Shannon entropy at scales
- Transfer entropy
- Granger causality in information flow

**Area 8: Game Theory**
- Nash equilibrium strategies
- Mixed strategy randomization
- Bayesian game theory
- Zero-sum game optimization

**Area 9: Spatiotemporal Fields**
- Price field gradients
- Price field divergence
- Price field curl
- Price field potential

**Area 10: Category Theory**
- Functor mappings
- Natural transformations
- Adjunctions
- Monads

### 8.3 Innovation Requirements
- At least 20% of equations must be from revolutionary areas
- No equation can be a standard indicator without justification
- All equations must have clear economic/market rationale
- Equations must be testable and falsifiable

---

## 9. PENALTIES FOR NON-COMPLIANCE

### 9.1 Duplicate Equations
- **First offense:** Warning + required rewrite
- **Second offense:** Performance review
- **Third offense:** Termination

### 9.2 Failed Validation
- **WR+ < 52%:** Equation rejected, developer rewrites
- **Look-ahead bias:** Equation rejected, immediate performance review
- **Numerical instability:** Equation rejected, developer fixes

### 9.3 Missing Documentation
- **No docstring:** Reject until fixed
- **No hypothesis:** Reject until fixed
- **Incomplete metadata:** Reject until fixed

### 9.4 Pattern of Failure
If >30% of equations from a developer fail validation:
- Mandatory retraining
- Reduced delivery quota
- Possible termination

---

## 10. APPROVAL PROCESS

### 10.1 Pre-Delivery Sign-Off
Before delivery, must obtain signatures from:
- [ ] Developer (self-certification)
- [ ] Peer reviewer
- [ ] QA engineer (automated test results)
- [ ] Project manager

### 10.2 Post-Delivery Audit
Random audit of 10% of delivered equations:
- Verify test results are reproducible
- Verify no regression in performance
- Verify documentation accuracy

### 10.3 Revision History
- Document all changes to equations
- Track performance changes over time
- Maintain version control

---

## APPENDICES

### Appendix A: Validation Script Template
See `validation/test_layer2.py` for automated test suite.

### Appendix B: Performance Benchmarks
- **Excellent:** WR+ > 60%, IC > 0.05
- **Good:** WR+ > 55%, IC > 0.03
- **Acceptable:** WR+ > 52%, IC > 0.01
- **Unacceptable:** WR+ < 52%, IC < 0.01

### Appendix C: Common Failure Modes
1. **Look-ahead bias:** Using future data
2. **Overfitting:** Good in-sample, bad out-of-sample
3. **Numerical instability:** Division by zero, log of zero
4. **Duplications:** Same formula with different IDs
5. **Insufficient variation:** All equations in category are similar

### Appendix D: Contact Information
- **QA Lead:** [TBD]
- **Project Manager:** [TBD]
- **Technical Lead:** [TBD]

---

**Document Owner:** Project Management
**Review Cycle:** Quarterly
**Last Updated:** 2026-11-30
