# PROJECT STRUCTURE
## Codebase Architecture and Module Documentation

**Last Updated:** 2026-12-01

---

## 📁 Directory Structure

```
2-sigma-worst-nightmare/
├── README.md                  # Project overview and quick start
├── docs/                      # Documentation
│   ├── TEAM_GUIDE.md         # Team onboarding and guidelines
│   ├── PROJECT_STRUCTURE.md  # This file
│   └── WORKFLOW.md           # Development workflow
├── LAYER2/                    # Layer 2 microstructure equations
│   ├── cat_L2_01.py          # Category 01: Order Flow Imbalance
│   ├── cat_L2_02.py          # Category 02: Spread Dynamics
│   ├── ...                   # (50 categories total)
│   ├── __init__.py           # Module initialization
│   ├── EQUATION_INDEX.md     # Index of all equations
│   └── EQUATION_RULES.md     # Quality assurance rules
├── cats/                      # Original equations (B1, B2, C1-01)
│   ├── cat_b1_01.py          # B1 equations (price momentum)
│   ├── cat_b1_02.py
│   ├── ...                   # (B1-01 through B1-25)
│   ├── cat_b2_01.py          # B2 equations (volume dynamics)
│   ├── ...                   # (B2-01 through B2-05)
│   ├── cat_c1_01.py          # C1-01: Volume Dynamics
│   ├── cat_c1_01_part1.py    # C1-01 Part 1
│   └── __init__.py
├── data_connectors.py         # API connectors (DNSE, QuantVN, Vietfin)
├── download_*.py              # Data download scripts
├── backtest_*.py             # Backtesting engine
├── train_*.py                # Model training scripts
├── ensemble_*.py             # Ensemble strategies
├── quant_signal_tool.py      # Main signal generation tool
├── helpers.py                # Utility functions
└── *.md                      # Documentation files
```

---

## 🏗️ Module Descriptions

### LAYER2/ - Microstructure Equations

**Purpose:** Contains 5,000 microstructure mathematics equations organized into 50 categories.

**Key Files:**
- `cat_L2_01.py` through `cat_L2_50.py`: Category implementations
- `__init__.py`: Module initialization with build functions
- `EQUATION_INDEX.md`: Complete equation listing
- `EQUATION_RULES.md`: Quality assurance rules

**Function Signature:**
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

**Usage:**
```python
from LAYER2 import build_all_layer2, build_single_category

# Build all 5000 features
all_features = build_all_layer2(frame)

# Build single category
single_cat = build_single_category("L2_01", frame)
```

**Status:** 🔴 Requires revision - see LAYER2_AUDIT_REPORT.md

---

### cats/ - Original Equations

**Purpose:** Contains original B1, B2, and C1-01 equations from previous development phases.

**Categories:**
- **B1 (cat_b1_01.py through cat_b1_25.py):** Price momentum and trend indicators
- **B2 (cat_b2_01.py through cat_b2_05.py):** Volume dynamics
- **C1-01 (cat_c1_01.py, cat_c1_01_part1.py):** Volume-Price Convergence

**Status:** ❌ Failed audit - no predictive power, deleted from production use

---

### data_connectors.py

**Purpose:** API connectors for various data sources.

**Classes/Functions:**
- `DNSEConnector`: DNSE OpenAPI WebSocket connector
- `QuantVNConnector`: QuantVN API connector
- `VietfinConnector`: Vietfin API connector

**Usage:**
```python
from data_connectors import DNSEConnector

connector = DNSEConnector(api_key, api_secret)
connector.connect()
connector.subscribe_to_trades('VN30F1M')
```

---

### download_*.py Scripts

**Purpose:** Download historical data from various sources.

**Files:**
- `download_vn30_vietfin.py`: Download from Vietfin
- `download_vn30f_1m.py`: Download 1-minute OHLCV
- `download_vn30f_dnse.py`: Download from DNSE
- `download_vn30f_huggingface.py`: Download from HuggingFace
- `download_vn30f_quantvn.py`: Download from QuantVN

**Usage:**
```python
python download_vn30f_1m.py --start_date 2023-01-01 --end_date 2026-11-30
```

---

### backtest_*.py Scripts

**Purpose:** Backtesting engine and strategy evaluation.

**Key Files:**
- `backtest_vn30f_5m.py`: Main backtest for 5-minute strategies
- `backtest_b1_b2.py`: Backtest B1/B2 equations
- `backtest_parallel.py`: Parallel backtesting
- `real_backtest.py`: Real-time backtest simulation

**Metrics:**
- Win rate
- Profit factor
- Maximum drawdown
- Sharpe ratio
- Calmar ratio

**Usage:**
```python
python backtest_vn30f_5m.py --data VN30F1M_5m.csv --model model.pkl
```

---

### train_*.py Scripts

**Purpose:** Model training and optimization.

**Key Files:**
- `train_xgboost_5min.py`: Train XGBoost model for 5-minute prediction
- `train_ensemble.py`: Train ensemble models
- `train_ensemble_lgb.py`: Train LightGBM ensemble
- `train_momentum_xgboost.py`: Train momentum-based XGBoost
- `train_optimized.py`: Optimized training pipeline

**Models:**
- XGBoost
- LightGBM
- Random Forest
- Neural Networks (future)

**Usage:**
```python
python train_xgboost_5min.py --data VN30F1M_5m.csv --output model.pkl
```

---

### ensemble_*.py Scripts

**Purpose:** Ensemble and hybrid strategies.

**Key Files:**
- `ensemble_hybrid.py`: Hybrid ensemble strategy
- `ensemble_parallel.py`: Parallel ensemble
- `optimized_hybrid.py`: Optimized hybrid approach

**Strategies:**
- Majority voting
- Weighted averaging
- Stacking
- Bayesian model averaging

---

### quant_signal_tool.py

**Purpose:** Main signal generation tool for live trading.

**Features:**
- Load trained model
- Generate buy/sell signals
- Risk management
- Position sizing

**Usage:**
```python
python quant_signal_tool.py --model model.pkl --live
```

---

### helpers.py

**Purpose:** Utility functions used across the project.

**Functions:**
- Data preprocessing
- Feature engineering helpers
- Performance metrics calculation
- Plotting utilities

---

## 🔄 Data Flow

### 1. Data Ingestion
```
DNSE WebSocket / API → Raw Tick Data
                 ↓
         Tick Data Aggregation
                 ↓
            OHLCV Bars (1m, 5m)
```

### 2. Feature Generation
```
OHLCV Data → Layer 1 (Raw Data)
              ↓
         Layer 2 (Microstructure Equations)
              ↓
         Layer 3 (Nonlinear Models)
              ↓
         Layer 4 (Signal Confirmation)
              ↓
         Layer 5 (Trading Decisions)
```

### 3. Model Training
```
Historical Data → Feature Generation → Model Training → Validation → Deployment
```

### 4. Backtesting
```
Historical Data → Feature Generation → Model Prediction → Strategy Execution → Performance Metrics
```

### 5. Live Trading
```
Live Data → Feature Generation → Model Prediction → Signal Generation → Order Execution
```

---

## 🔗 Dependencies

### Core Dependencies
- `pandas`: Data manipulation
- `numpy`: Numerical computing
- `scikit-learn`: Machine learning
- `xgboost`: Gradient boosting
- `lightgbm`: Gradient boosting
- `tensorflow` / `pytorch`: Neural networks (future)

### Data Dependencies
- `dnse`: DNSE OpenAPI SDK
- `requests`: HTTP requests
- `websocket-client`: WebSocket communication

### Utility Dependencies
- `matplotlib`: Plotting
- `seaborn`: Statistical visualization
- `tqdm`: Progress bars

---

## 🧪 Testing

### Test Scripts
- `test_layer2_fast.py`: Fast Layer 2 validation
- `test_dnse_pypi.py`: DNSE connection test
- `test_dnse_websocket.py`: DNSE WebSocket test
- `test_c1_01.py`: C1-01 equation test

### Test Data
- `VN30F1M_5m_test.csv`: Test dataset
- Sample tick data in repository

### Running Tests
```bash
python test_layer2_fast.py
python test_dnse_pypi.py
```

---

## 📊 Configuration

### Environment Variables
```bash
DNSE_API_KEY=your_api_key
DNSE_API_SECRET=your_api_secret
QUANTVN_API_KEY=your_api_key
```

### Configuration Files
- `.env`: Environment variables (not in git)
- `config.json`: Model configuration (future)

---

## 🚀 Deployment

### Development
```bash
python quant_signal_tool.py --mode development
```

### Production
```bash
python quant_signal_tool.py --mode production --live
```

### Monitoring
- Log files in `logs/` directory
- Performance metrics dashboard (future)

---

## 📝 Notes

### Current Limitations
- Layer 2 equations need revision
- Tick data only 4.5 days
- No bid/ask prices
- No order book depth

### Future Enhancements
- Real tick data streaming
- Order book depth features
- Neural network models
- Reinforcement learning
- Multi-asset strategies

---

**Document Owner:** Technical Lead
**Last Updated:** 2026-12-01
