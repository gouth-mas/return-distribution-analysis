# Return Distribution & Tail Risk Analysis  
### Evidence from the S&P 500 and ASX 200

## 📌 Project Overview
This project analyzes the statistical properties of equity index returns and evaluates the effectiveness of classical risk models under normal and crisis market conditions.

Using historical data for the **S&P 500** and **ASX 200**, the study demonstrates that:
- Equity returns are **non-normal**, exhibiting skewness and fat tails
- Traditional **Value at Risk (VaR)** models systematically underestimate downside risk
- **Expected Shortfall (ES)** and **regime-aware risk models** provide a more realistic assessment of tail risk

The project is motivated by real-world failures of risk models during financial crises and aligns with modern regulatory frameworks such as **Basel III**, which replaced VaR with Expected Shortfall.

---

## 🧠 Key Questions Addressed
1. Are equity index returns normally distributed?
2. How do parametric and historical VaR compare?
3. Does VaR fail regulatory backtests?
4. How severe are tail losses beyond VaR?
5. How does risk change across market regimes (normal vs crisis)?

---

## 📊 Data
- **Source:** Yahoo Finance (via `yfinance`)
- **Indices:**
  - S&P 500 (`^GSPC`)
  - ASX 200 (`^AXJO`)
- **Frequency:** Daily
- **Returns:** Log returns (continuously compounded)

---

## 🛠 Methodology

### 1. Return Distribution Analysis
- Log return computation
- Histogram visualization
- Skewness and kurtosis analysis

### 2. Normality Testing
- Jarque–Bera test  
- Normality strongly rejected for both indices (p ≈ 0)

### 3. Risk Measures
- Parametric VaR (Normal assumption)
- Historical VaR
- Expected Shortfall (ES)

### 4. Model Validation
- Kupiec unconditional coverage backtest
- VaR failure rates significantly exceed theoretical expectations

### 5. Regime-Based Risk Analysis
- Market regimes classified using rolling volatility
- Separate VaR and ES estimates for:
  - Normal regimes
  - Crisis regimes

---

## 📈 Key Results

### Expected Shortfall (99%) by Regime

| Index | Normal Regime ES | Crisis Regime ES |
|-----|------------------|------------------|
| S&P 500 | −2.29% | **−10.40%** |
| ASX 200 | −1.81% | **−8.54%** |

**Key Insight:**  
Crisis losses are **non-linear** and far more severe than suggested by normal-distribution-based models.

---

## 🔍 Conclusions
- Financial return distributions are fat-tailed and asymmetric
- VaR fails precisely when protection is most needed
- Expected Shortfall captures the magnitude of extreme losses
- Risk is **regime-dependent**, not constant through time

This project highlights why modern risk management must move beyond normality assumptions and static models.

---

## 📁 Project Structure

## Data Policy

Raw price data is not stored in this repository.

All financial data is downloaded programmatically using `yfinance`
to ensure reproducibility and compliance with data licensing.