import yfinance as yf
import numpy as np
import pandas as pd

# Parameters

confidence = 0.99
start_date = "2000-01-01"

# Download data

sp500 = yf.download("^GSPC", start=start_date, progress=False)
asx200 = yf.download("^AXJO", start=start_date, progress=False)

# Compute returns

sp500_returns = sp500["Close"].pct_change().dropna()
asx200_returns = asx200["Close"].pct_change().dropna()

# Compute Historical VaR

sp500_var = np.percentile(sp500_returns, (1 - confidence) * 100)
asx200_var = np.percentile(asx200_returns, (1 - confidence) * 100)

# Compute Expected Shortfall

sp500_es = sp500_returns[sp500_returns <= sp500_var].mean()
asx200_es = asx200_returns[asx200_returns <= asx200_var].mean()

# Output

print("Expected Shortfall (99%)")
print(f"S&P 500 ES: {sp500_es.item():.4%}")
print(f"ASX 200 ES: {asx200_es.item():.4%}")
