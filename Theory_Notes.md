# Section 1: Statistical Definitions for Asset Returns

## Simple Return vs. Log Return

**Simple Return (Rₜ):**  
The most common measure of an asset’s return over a single period. It represents the percentage change in price between two periods.

\[
R_t = \frac{P_t - P_{t-1}}{P_{t-1}}
\]

**Log Return (rₜ):**  
Also known as continuously compounded return. Log returns are preferred in quantitative finance because they are *time-additive*, meaning that multi-period returns can be obtained by summing individual period returns.

\[
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
\]

---

## Mean, Variance, and Standard Deviation

**Mean (μ):**  
The average value of the return series, often interpreted as the asset’s expected return.

\[
\mu = \frac{1}{n} \sum_{i=1}^{n} r_i
\]

**Variance (σ²):**  
Measures the dispersion of returns around the mean, capturing how widely returns fluctuate.

\[
\sigma^2 = \frac{1}{n-1} \sum_{i=1}^{n} (r_i - \mu)^2
\]

**Standard Deviation (σ):**  
The square root of variance. In finance, this is the primary measure of volatility.

\[
\sigma = \sqrt{\sigma^2}
\]

---

## Skewness

**Skewness:**  
Measures the asymmetry of the return distribution.

- **Negative Skew:** Frequent small gains with occasional large losses (typical of equity markets).
- **Positive Skew:** Frequent small losses with occasional large gains.

\[
\text{Skewness} = \frac{E[(r - \mu)^3]}{\sigma^3}
\]

---

## Kurtosis (Excess Kurtosis)

**Kurtosis:**  
Measures the thickness of the tails of a distribution. In finance, we focus on *excess kurtosis*, which compares the distribution to a normal distribution.

- **High Kurtosis (Leptokurtic):** Greater probability of extreme outcomes (“fat tails”).

\[
\text{Excess Kurtosis} = \frac{E[(r - \mu)^4]}{\sigma^4} - 3
\]

---

## Why These Statistics Matter for Risk

While mean and standard deviation describe the average outcome and overall volatility, skewness and kurtosis capture *tail risk*. Ignoring higher moments leads to systematic underestimation of extreme losses and crash risk.


Phase 3 Conclusion — Normality Rejected

The Jarque–Bera test strongly rejects the hypothesis that equity index returns are normally distributed for both the S&P 500 (JB = 30,951.81) and the ASX 200 (JB = 15,115.14), with p-values effectively equal to zero. This confirms that return distributions exhibit significant skewness and excess kurtosis, consistent with empirical evidence of crash risk and fat tails. Consequently, risk models relying on Gaussian assumptions materially underestimate the probability and severity of extreme market events.
