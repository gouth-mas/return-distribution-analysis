import numpy as np
import pandas as pd
import yfinance as yf
from scipy.stats import chi2

CONF_LEVEL = 0.99
ALPHA = 1 - CONF_LEVEL

def download_returns(ticker):
    df = yf.download(ticker, start="2000-01-01", progress=False)
    
    # Force single column Series
    prices = df["Close"]
    if isinstance(prices, pd.DataFrame):
        prices = prices.iloc[:, 0]

    returns = np.log(prices / prices.shift(1)).dropna()
    return returns


def kupiec_test(returns, var):
    returns = returns.squeeze()  # safety net

    T = len(returns)
    exceptions = int((returns < var).sum())
    p_hat = exceptions / T

    LR = -2 * (
        (T - exceptions) * np.log((1 - ALPHA) / (1 - p_hat)) +
        exceptions * np.log(ALPHA / p_hat)
    )

    p_value = 1 - chi2.cdf(LR, df=1)
    return exceptions, LR, p_value


# Download data

sp500_returns = download_returns("^GSPC")
asx200_returns = download_returns("^AXJO")

# Parametric VaR (Normal)

sp500_var = sp500_returns.mean() + sp500_returns.std() * np.quantile(np.random.normal(size=100000), ALPHA)
asx200_var = asx200_returns.mean() + asx200_returns.std() * np.quantile(np.random.normal(size=100000), ALPHA)

# Kupiec Test

sp500_exc, sp500_lr, sp500_p = kupiec_test(sp500_returns, sp500_var)
asx200_exc, asx200_lr, asx200_p = kupiec_test(asx200_returns, asx200_var)

print("Kupiec VaR Backtest (99%)\n")

print("S&P 500")
print(f"Exceptions: {sp500_exc}")
print(f"LR Statistic: {sp500_lr:.2f}")
print(f"p-value: {sp500_p:.4f}\n")

print("ASX 200")
print(f"Exceptions: {asx200_exc}")
print(f"LR Statistic: {asx200_lr:.2f}")
print(f"p-value: {asx200_p:.4f}")
