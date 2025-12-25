import yfinance as yf
import pandas as pd
import numpy as np

# Parameters

confidence = 0.99
start_date = "2000-01-01"

# Download data

sp500 = yf.download("^GSPC", start=start_date, progress=False)
asx200 = yf.download("^AXJO", start=start_date, progress=False)

# Compute returns

sp500_returns = sp500["Close"].pct_change().dropna()
asx200_returns = asx200["Close"].pct_change().dropna()

# Historical VaR calculation

sp500_var_hist = np.percentile(sp500_returns, (1 - confidence) * 100)
asx200_var_hist = np.percentile(asx200_returns, (1 - confidence) * 100)

# Output

print("Historical VaR (99%)")
print(f"S&P 500 VaR: {sp500_var_hist:.4%}")
print(f"ASX 200 VaR: {asx200_var_hist:.4%}")
