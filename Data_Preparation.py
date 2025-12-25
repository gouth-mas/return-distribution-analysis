# Return Distribution Analysis
# S&P 500 vs ASX 200

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
from scipy import stats
import scipy.stats as scs

# Helper function to clean yfinance output

def get_index_data(ticker, name):
    print(f"\nDownloading {name} data ({ticker})...")

    df = yf.download(ticker, start="2010-01-01", progress=False)

    if df.empty:
        raise ValueError(f"No data downloaded for {name}")

    # If MultiIndex columns exist, flatten them
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    # Reset index to get Date column
    df.reset_index(inplace=True)

    # Check required columns
    if "Close" not in df.columns:
        raise KeyError(f"'Close' column not found. Columns: {df.columns}")

    # Keep only what we need
    df = df[["Date", "Close"]].copy()
    df.rename(columns={"Close": "price"}, inplace=True)

    # Compute log returns
    df["log_return"] = np.log(df["price"] / df["price"].shift(1))
    df.dropna(inplace=True)

    print(f"{name} rows after cleaning: {df.shape[0]}")
    return df

# Download datasets

sp500 = get_index_data("^GSPC", "S&P 500")
asx200 = get_index_data("^AXJO", "ASX 200")

# Descriptive statistics

print("\nS&P 500 Log Return Statistics:")
print(sp500["log_return"].describe())

print("\nASX 200 Log Return Statistics:")
print(asx200["log_return"].describe())

# Skewness & Kurtosis

print("\nS&P 500 Skewness:", stats.skew(sp500["log_return"]))
print("S&P 500 Excess Kurtosis:", stats.kurtosis(sp500["log_return"]))

print("\nASX 200 Skewness:", stats.skew(asx200["log_return"]))
print("ASX 200 Excess Kurtosis:", stats.kurtosis(asx200["log_return"]))

# Histogram comparison

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(sp500["log_return"], bins=50, density=True)
plt.title("S&P 500 Log Returns")

plt.subplot(1, 2, 2)
plt.hist(asx200["log_return"], bins=50, density=True)
plt.title("ASX 200 Log Returns")

plt.tight_layout()
plt.show()

# QQ plots (Normality check)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
scs.probplot(sp500["log_return"], dist="norm", plot=plt)
plt.title("QQ Plot – S&P 500")

plt.subplot(1, 2, 2)
scs.probplot(asx200["log_return"], dist="norm", plot=plt)
plt.title("QQ Plot – ASX 200")

plt.tight_layout()
plt.show()

from scipy.stats import jarque_bera

jb_sp500 = jarque_bera(sp500["log_return"])
jb_asx200 = jarque_bera(asx200["log_return"])

print("\nJarque-Bera Test Results")
print(f"S&P 500: JB={jb_sp500.statistic:.2f}, p-value={jb_sp500.pvalue:.5f}")
print(f"ASX 200: JB={jb_asx200.statistic:.2f}, p-value={jb_asx200.pvalue:.5f}")
