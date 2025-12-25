import numpy as np
import pandas as pd
import yfinance as yf
from scipy.stats import norm

ALPHA = 0.01

def download_returns(ticker):
    df = yf.download(ticker, start="2000-01-01", progress=False)
    prices = df["Close"]
    if isinstance(prices, pd.DataFrame):
        prices = prices.iloc[:, 0]
    returns = np.log(prices / prices.shift(1)).dropna()
    return returns

def split_regimes(returns):
    threshold = returns.abs().quantile(0.95)
    normal = returns[returns.abs() <= threshold]
    crisis = returns[returns.abs() > threshold]
    return normal, crisis

def parametric_var(returns):
    mu = returns.mean()
    sigma = returns.std()
    return mu + sigma * norm.ppf(ALPHA)

# Download data
sp500 = download_returns("^GSPC")
asx200 = download_returns("^AXJO")

# Split regimes
sp500_normal, sp500_crisis = split_regimes(sp500)
asx_normal, asx_crisis = split_regimes(asx200)

# Compute VaR
print("\nParametric VaR (99%) by Regime\n")

print("S&P 500")
print(f"Normal Regime VaR: {parametric_var(sp500_normal):.4%}")
print(f"Crisis Regime VaR: {parametric_var(sp500_crisis):.4%}")

print("\nASX 200")
print(f"Normal Regime VaR: {parametric_var(asx_normal):.4%}")
print(f"Crisis Regime VaR: {parametric_var(asx_crisis):.4%}")
