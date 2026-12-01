# 2-Sigma Worst Nightmare
## VN30 Futures 5-Minute Prediction System

**Objective:** Build a quantitative trading system for VN30 Futures that generates reliable 5-minute buy/sell signals with a target win rate of 90%.

**Status:** 🔴 Development Phase - Layer 2 equations need revision

---

## 📋 Project Overview

This project aims to develop a sophisticated quantitative trading system for VN30 Futures with a five-layer architecture:

1. **Layer 1:** Raw market information (DNSE WebSocket, tick data, OHLCV)
2. **Layer 2:** Microstructure mathematics (~5,000 equations)
3. **Layer 3:** Nonlinear mathematical models (~3,000 equations)
4. **Layer 4:** Signal confirmation
5. **Layer 5:** Trading decisions

### Current Focus
- Layer 2: 5,000 microstructure equations have been generated but require revision
- Audit found duplicate equations and lack of predictive power
- Team needs to revise equations following strict quality rules

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Git
- Required packages (see `requirements.txt`)

### Installation
```bash
git clone https://github.com/linhdamprince/2-sigma-worst-nightmare.git
cd 2-sigma-worst-nightmare
pip install -r requirements.txt
```

### Running the System
```bash
# Generate Layer 2 features
python generate_layer2.py

# Test Layer 2 equations
python test_layer2_fast.py

# Train model
python train_xgboost_5min.py

# Run backtest
python backtest_vn30f_5m.py
```

---

## 📊 Data Sources

### Available Data
- **Tick Data:** `vn30f_raw_huggingface.csv` (311,849 ticks, 4.5 days)
- **1-Minute OHLCV:** `VN30F1M_1m.csv` (113,521 bars, 1.9 years)
- **5-Minute OHLCV:** `VN30F1M_5m.csv` (48,664 bars, 3.9 years)
- **Daily OHLCV:** `vn30_daily_bars.csv` (4,290 bars, 17 years)

### Data Connectors
- **DNSE OpenAPI:** WebSocket streaming for real-time tick data
- **QuantVN:** Alternative data source
- **Vietfin:** Historical data download

See `DATA_INVENTORY.md` for detailed data information.

---

## 🏗️ Project Structure

```
2-sigma-worst-nightmare/
├── LAYER2/                    # Layer 2 microstructure equations
│   ├── cat_L2_01.py          # Category 01: Order Flow Imbalance
│   ├── cat_L2_02.py          # Category 02: Spread Dynamics
│   ├── ...                   # (50 categories total)
│   ├── __init__.py           # Module initialization
│   ├── EQUATION_INDEX.md     # Index of all equations
│   └── EQUATION_RULES.md     # Quality assurance rules
├── cats/                      # Original equations (B1, B2, C1-01)
│   ├── cat_b1_01.py
│   ├── cat_b2_01.py
│   └── cat_c1_01.py
├── data_connectors.py         # API connectors
├── download_*.py              # Data download scripts
├── backtest_*.py             # Backtesting engine
├── train_*.py                # Model training scripts
├── ensemble_*.py             # Ensemble strategies
├── quant_signal_tool.py      # Main signal generation tool
├── helpers.py                # Utility functions
└── docs/                     # Documentation
    ├── TEAM_GUIDE.md
    ├── PROJECT_STRUCTURE.md
    └── WORKFLOW.md
```

---

## 📖 Documentation

### Essential Reading for New Team Members

1. **TEAM_GUIDE.md** - Comprehensive guide for team members
   - Team roles and responsibilities
   - Code of conduct
   - Communication guidelines

2. **PROJECT_STRUCTURE.md** - Codebase architecture
   - Module descriptions
   - Data flow
   - Dependencies

3. **WORKFLOW.md** - Development workflow
   - How to contribute
   - Code review process
   - Testing procedures

4. **LAYER2/EQUATION_RULES.md** - Equation development rules
   - Uniqueness requirements
   - Predictive power thresholds
   - Validation procedures

5. **DATA_INVENTORY.md** - Data documentation
   - Available data sources
   - Data quality
   - Feature capabilities

### Audit Reports

- **LAYER2_AUDIT_REPORT.md** - Detailed audit of Layer 2 equations
- **LAYER2_AUDIT_SUMMARY.md** - Quick summary of audit findings
- **FINAL_AUDIT_REPORT.md** - Audit of original B1/B2 equations

---

## 🔧 Layer 2 Equation Development

### Current Status
- **Generated:** 5,000 equations (50 categories × 100 equations)
- **Issue:** Equations are duplicates (only ~50 unique equations)
- **Predictive Power:** Best WR+ = 49.74% vs 49.62% base (no edge)
- **Action Required:** Revision following EQUATION_RULES.md

### Requirements for Revision
- No duplicate equations (correlation < 0.95)
- WR+ > 52% on out-of-sample test
- No look-ahead bias
- Numerical stability
- Proper documentation

### How to Contribute
1. Read `LAYER2/EQUATION_RULES.md`
2. Review `LAYER2_AUDIT_REPORT.md` to understand issues
3. Create equations following the rules
4. Test with `test_layer2_fast.py`
5. Submit pull request with validation results

---

## 🎯 Key Metrics

### Target Metrics
- **Win Rate:** 90% (target)
- **Realistic Expectation:** 55-65% (based on industry benchmarks)
- **Prediction Horizon:** 5 minutes
- **Asset:** VN30 Futures

### Current Performance
- **Layer 2 (current):** 49.74% WR+ (no edge)
- **B1/B2 (original):** 47.8% - 49.3% WR+ (no edge)
- **C1-01 (volume dynamics):** <52% WR+ (no edge)

---

## 🤝 Contributing

### For Equation Developers
1. Read `LAYER2/EQUATION_RULES.md`
2. Follow the validation checklist
3. Ensure equations achieve WR+ > 52%
4. Document economic rationale
5. Submit with test results

### For Model Developers
1. Review `train_*.py` scripts
2. Follow existing patterns
3. Use out-of-sample validation
4. Document model architecture
5. Track performance metrics

### Code of Conduct
- Respect all team members
- Constructive feedback only
- No false performance claims
- Test before commit
- Document thoroughly

---

## 📞 Contact

- **Project Owner:** linhdamprince
- **Repository:** https://github.com/linhdamprince/2-sigma-worst-nightmare
- **Issues:** Use GitHub Issues

---

## ⚠️ Important Notes

### 90% Win Rate Target
While the target is 90%, industry benchmarks suggest:
- Institutional HFT: 55-65% WR+
- Statistical arbitrage: 52-58% WR+
- Standard indicators: 48-52% WR+

Achieving 90% may require:
- Revolutionary mathematics (quantum-inspired, chaos theory, causal inference)
- Real tick data with order book depth
- Sub-millisecond latency
- Significant capital and infrastructure

### Data Limitations
- Tick data only covers 4.5 days (insufficient for robust testing)
- No bid/ask prices in current data
- No order book depth

### Current Challenges
- Layer 2 equations need complete revision
- Maths team has been terminated due to non-delivery
- Need new team with expertise in:
  - Market microstructure
  - Stochastic calculus
  - Causal inference
  - Information theory
  - Advanced ML

---

## 📜 License

[Specify license here]

---

## 🙏 Acknowledgments

- DNSE for OpenAPI and WebSocket access
- QuantVN for historical data
- All contributors to the project

---

**Last Updated:** 2026-12-01
