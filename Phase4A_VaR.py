import yfinance as yf
import pandas as pd
import numpy as np
from scipy.stats import norm

# Download data
sp500 = yf.download("^GSPC", start="2010-01-01", progress=False)["Close"]
asx200 = yf.download("^AXJO", start="2010-01-01", progress=False)["Close"]

# Compute log returns
sp500_returns = np.log(sp500 / sp500.shift(1)).dropna()
asx200_returns = np.log(asx200 / asx200.shift(1)).dropna()

# Confidence level
confidence = 0.99

# Parametric VaR formula
sp500_var = norm.ppf(
    1 - confidence,
    sp500_returns.mean(),
    sp500_returns.std()
).item()

asx200_var = norm.ppf(
    1 - confidence,
    asx200_returns.mean(),
    asx200_returns.std()
).item()

print("Parametric VaR (99%)")
print(f"S&P 500 VaR: {sp500_var:.4%}")
print(f"ASX 200 VaR: {asx200_var:.4%}")
