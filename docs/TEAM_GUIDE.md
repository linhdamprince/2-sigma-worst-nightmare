# TEAM GUIDE
## Onboarding and Guidelines for Team Members

**Last Updated:** 2026-12-01

---

## 🎯 Project Mission

Build a quantitative trading system for VN30 Futures that generates reliable 5-minute buy/sell signals with a target win rate of 90%.

**Core Values:**
- Integrity: No false performance claims
- Rigor: Test everything before delivery
- Innovation: Beyond standard indicators
- Collaboration: Work together transparently

---

## 👥 Team Roles

### 1. Equation Developers (Mathematics Team)
**Responsibilities:**
- Develop Layer 2 microstructure equations
- Ensure equations meet quality standards (EQUATION_RULES.md)
- Validate predictive power before delivery
- Document economic rationale

**Required Skills:**
- Market microstructure theory
- Stochastic calculus
- Causal inference
- Information theory
- Python programming

### 2. Model Developers (ML Team)
**Responsibilities:**
- Train and optimize ML models
- Implement Layer 3 nonlinear models
- Develop ensemble strategies
- Validate model performance

**Required Skills:**
- Machine learning (XGBoost, LightGBM, neural networks)
- Time series analysis
- Backtesting
- Feature engineering

### 3. Data Engineers
**Responsibilities:**
- Maintain data pipelines
- Set up real-time data streaming (DNSE WebSocket)
- Archive historical tick data
- Ensure data quality

**Required Skills:**
- API integration
- WebSocket programming
- Database management
- Data validation

### 4. Backtest Engineers
**Responsibilities:**
- Design and run backtests
- Validate strategies
- Measure performance metrics
- Report results honestly

**Required Skills:**
- Backtesting frameworks
- Statistical analysis
- Performance measurement
- Risk management

---

## 📋 Onboarding Checklist

### Week 1: Orientation
- [ ] Read README.md
- [ ] Read TEAM_GUIDE.md (this file)
- [ ] Read PROJECT_STRUCTURE.md
- [ ] Read WORKFLOW.md
- [ ] Read LAYER2/EQUATION_RULES.md
- [ ] Read DATA_INVENTORY.md
- [ ] Read LAYER2_AUDIT_REPORT.md
- [ ] Clone repository and set up environment

### Week 2: Technical Setup
- [ ] Install dependencies
- [ ] Run test scripts
- [ ] Review existing code
- [ ] Understand data flow
- [ ] Set up development environment

### Week 3: First Task
- [ ] Assigned first task by team lead
- [ ] Implement solution
- [ ] Run validation tests
- [ ] Submit for code review
- [ ] Address feedback

---

## 🏗️ Code of Conduct

### 1. Performance Claims
**MANDATORY:** Never claim predictive power without evidence.
- Backtest results must be reproducible
- Report out-of-sample performance, not in-sample
- Include confidence intervals
- Be honest about limitations

**Violation:** Immediate performance review, possible termination

### 2. Testing
**MANDATORY:** Test everything before delivery.
- Equations must pass validation (WR+ > 52%)
- Models must pass out-of-sample tests
- Code must run without errors
- Numerical stability verified

**Violation:** Code rejected, must fix before resubmission

### 3. Documentation
**MANDATORY:** Document everything.
- Equation: ID, name, formula, inputs, hypothesis
- Model: Architecture, hyperparameters, performance
- Code: Docstrings, comments, type hints
- Results: Metrics, methodology, limitations

**Violation:** Code rejected until documentation complete

### 4. Collaboration
- Respect all team members
- Constructive feedback only
- No blame game
- Share knowledge
- Help teammates

**Violation:** Warning, possible removal from team

### 5. Transparency
- Report failures honestly
- Don't hide problems
- Ask for help when stuck
- Share progress regularly
- Document lessons learned

**Violation:** Performance review

---

## 📏 Quality Standards

### Equation Quality
- **Uniqueness:** Correlation < 0.95 with other equations
- **Predictive Power:** WR+ > 52% on out-of-sample test
- **No Look-Ahead:** Must use only historical data
- **Numerical Stability:** Handle division by zero, log of zero
- **Documentation:** Complete metadata

### Model Quality
- **Out-of-Sample Performance:** Must be tested on unseen data
- **Robustness:** Consistent across time periods
- **Overfitting Check:** In-sample vs out-of-sample gap < 5%
- **Explainability:** Feature importance analysis
- **Documentation:** Architecture, hyperparameters, performance

### Code Quality
- **Style:** Follow PEP 8
- **Type Hints:** Required for all functions
- **Docstrings:** Required for all functions
- **Error Handling:** Graceful failure, meaningful errors
- **Testing:** Unit tests for critical functions

---

## 🔄 Communication Guidelines

### Daily Standup
- What did you accomplish yesterday?
- What will you do today?
- Any blockers?
- Keep it under 2 minutes per person

### Pull Request Process
1. Create feature branch
2. Implement changes
3. Run tests locally
4. Submit PR with description
5. Address review feedback
6. Get approval before merge

### Issue Reporting
- Use GitHub Issues
- Include:
  - Clear description
  - Steps to reproduce
  - Expected vs actual behavior
  - Environment details
- Label appropriately (bug, feature, enhancement)

### Documentation Updates
- Update README.md for user-facing changes
- Update docs/ for developer-facing changes
- Changelog in CHANGELOG.md

---

## 🎓 Learning Resources

### Required Reading
1. **Market Microstructure:**
   - "Market Microstructure Theory" by Maureen O'Hara
   - "High-Frequency Trading" by Irene Aldridge

2. **Quantitative Finance:**
   - "Advances in Financial Machine Learning" by Marcos Lopez de Prado
   - "Quantitative Trading" by Ernest Chan

3. **Machine Learning:**
   - "Hands-On Machine Learning" by Aurélien Géron
   - "Deep Learning" by Ian Goodfellow

### Internal Resources
- EQUATION_RULES.md
- DATA_INVENTORY.md
- Audit reports
- Existing code examples

---

## ⚠️ Common Pitfalls

### 1. Look-Ahead Bias
**Problem:** Using future data in calculations
**Solution:** Verify all `.shift(n)` with n >= 0
**Check:** Test with forward-looking warnings enabled

### 2. Overfitting
**Problem:** Good in-sample, bad out-of-sample
**Solution:** Strict train/validation/test split
**Check:** Out-of-sample performance must be similar to in-sample

### 3. Data Leakage
**Problem:** Test data contaminates training
**Solution:** Purge data around target horizon
**Check:** Walk-forward validation

### 4. Numerical Instability
**Problem:** Division by zero, log of zero
**Solution:** Use EPS (1e-12) or clipping
**Check:** Test with edge cases

### 5. False Performance Claims
**Problem:** Claiming edge without evidence
**Solution:** Backtest on out-of-sample data
**Check:** Statistical significance testing

---

## 📈 Performance Metrics

### For Equations
- **WR+**: Win rate when signal says BUY
- **WR-**: Win rate when signal says SELL
- **Balanced Accuracy:** (WR+ + WR-) / 2
- **Correlation:** Pearson correlation with target
- **Information Coefficient:** Rank correlation
- **Coverage:** Percentage of bars with valid signal

### For Models
- **Accuracy:** Overall prediction accuracy
- **Precision:** True positive rate
- **Recall:** True positive coverage
- **F1-Score:** Harmonic mean of precision and recall
- **AUC-ROC:** Area under ROC curve
- **Sharpe Ratio:** Risk-adjusted return
- **Max Drawdown:** Maximum loss

### For Strategies
- **Win Rate:** Percentage of profitable trades
- **Profit Factor:** Gross profit / gross loss
- **Expectancy:** Average profit per trade
- **Maximum Drawdown:** Maximum peak-to-trough loss
- **Calmar Ratio:** Annual return / max drawdown

---

## 🔐 Security Guidelines

### Credentials
- Never commit API keys or secrets
- Use environment variables
- Use `.env` files (in .gitignore)
- Rotate compromised credentials immediately

### Data Privacy
- Handle user data with care
- Follow data protection regulations
- Anonymize where required
- Secure storage

### Code Security
- Review dependencies for vulnerabilities
- Keep dependencies updated
- Use static analysis tools
- Follow secure coding practices

---

## 🚨 Escalation Path

### Blockers
1. Try to resolve independently (1-2 hours)
2. Ask teammate for help
3. Post in team channel
4. Escalate to team lead (if unresolved > 1 day)

### Bugs
1. Create GitHub Issue
2. Label as bug
3. Assign to appropriate team member
4. Track resolution

### Performance Issues
1. Profile code
2. Identify bottleneck
3. Optimize or refactor
4. Document optimization

---

## 📅 Meetings

### Daily Standup
- Time: 9:00 AM (or team agreed time)
- Duration: 15 minutes
- Format: Standup

### Weekly Review
- Time: Friday 4:00 PM
- Duration: 1 hour
- Agenda: Progress review, blockers, next week plan

### Monthly Planning
- Time: First Monday of month
- Duration: 2 hours
- Agenda: Goals, milestones, resource allocation

---

## 🎯 Performance Reviews

### Evaluation Criteria
- Code quality
- Test coverage
- Documentation
- Collaboration
- Delivery timeliness
- Innovation

### Review Schedule
- Probation: 1 month after joining
- Quarterly: Every 3 months
- Annual: Every 12 months

### Improvement Plans
- If performance below expectations
- Clear goals and timeline
- Regular check-ins
- Support and resources

---

## 🏆 Recognition

### Awards
- **Innovation Award:** Most novel approach
- **Quality Award:** Best code/test coverage
- **Collaboration Award:** Most helpful teammate
- **Performance Award:** Best predictive model

### KPIs
- Equations delivered per month
- Model accuracy improvement
- Bug fix rate
- Documentation completeness
- Team contribution

---

## 📞 Support

### Technical Support
- Team lead: [TBD]
- Senior engineers: [TBD]
- GitHub Issues: For bugs and feature requests

### HR/Admin
- HR contact: [TBD]
- IT support: [TBD]

### Mental Health
- Take breaks when needed
- Speak up if overwhelmed
- Seek help when struggling
- Team is here to support you

---

## 📜 Legal and Compliance

### Trading Regulations
- Follow all applicable laws
- No insider trading
- No market manipulation
- Proper risk management
- Compliance with exchange rules

### Intellectual Property
- All code belongs to project
- No unauthorized sharing
- Respect licenses
- Attribute sources

### Data Usage
- Only use data from authorized sources
- Respect data provider terms
- No data scraping unless permitted
- Archive data responsibly

---

## 🎉 Welcome to the Team!

We're excited to have you on board. This is a challenging project with ambitious goals, but with your skills and collaboration, we can achieve great things.

**Remember:**
- Test everything
- Be honest about results
- Ask for help when needed
- Share knowledge freely
- Have fun!

---

**Document Owner:** Team Lead
**Last Updated:** 2026-12-01
**Next Review:** 2027-03-01
