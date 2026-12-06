---
tags:
  - status/seed
  - probability
related:
  - "[[probability-distributions]]"
  - "[[normal-distribution]]"
  - "[[exponential-distribution]]"
  - "[[probability-fundamentals]]"
domain: probability
sources:
  - "https://mml-book.github.io/book/mml-book.pdf"
  - "https://www.packtpub.com/"
  - "https://www.khanacademy.org/math/statistics-probability"
  - "https://docs.scipy.org/doc/scipy/reference/stats.html"
---

> **TL;DR** — CDF = P(X ≤ x). Inverse CDF (quantile function) = "what x gives P(X≤x)=p?". Foundation of confidence intervals, percentiles, and sampling from any distribution.

---

## Intuition

The CDF answers "what fraction of probability mass lies at or below x?" It accumulates probability from left to right. The inverse CDF flips the question: given a probability level p, what value x does it correspond to?

Practical payoff: confidence intervals, anomaly thresholds, and percentiles are all just evaluations of the inverse CDF. Inverse transform sampling lets you draw from any distribution using only Uniform(0,1).

## Mechanics

**CDF:** F(x) = P(X ≤ x)
- Always starts at 0, ends at 1, non-decreasing
- Continuous distribution: F(x) = ∫_{−∞}^x f(t) dt

**Inverse CDF (quantile function):** F^{−1}(p) = inf{x : F(x) ≥ p}

**95% CI from Normal:** lower = F^{−1}(0.025) = −1.96, upper = F^{−1}(0.975) = 1.96

**Inverse transform sampling algorithm:**
1. Draw u ~ Uniform(0, 1)
2. Return x = F^{−1}(u)

This works because F^{−1} maps uniform probability to the correct density.

| Distribution | CDF F(x) | Inverse CDF F^{−1}(p) |
|---|---|---|
| Uniform(a,b) | (x−a)/(b−a) | a + p(b−a) |
| Exponential(λ) | 1 − e^{−λx} | −ln(1−p)/λ |
| Normal(μ,σ) | Φ((x−μ)/σ) | μ + σΦ^{−1}(p) |

```python
import numpy as np
from scipy.stats import norm

# CDF by hand: accumulate the N(0,1) density from the left (area = probability)
x = np.linspace(-8, 8, 160_001)
pdf = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)
cdf = np.cumsum(pdf) * (x[1] - x[0])              # F(x) on the grid
print(cdf[np.searchsorted(x, 1.96)])              # 0.9750  F(1.96)
print(x[np.searchsorted(cdf, 0.975)])             # 1.96    F⁻¹(0.975): first x with F(x) ≥ p
print(norm.cdf(1.96), norm.ppf(0.975))            # 0.9750 1.96  library (replaces Table A-2)

alpha = 0.05                                      # 95% interval: F⁻¹(α/2), F⁻¹(1 − α/2)
print(norm.ppf([alpha / 2, 1 - alpha / 2]))       # [-1.96  1.96]

# Inverse transform sampling: Exponential(λ = 2) from Uniform(0, 1) only
rng = np.random.default_rng(0)
lam = 2.0
u = rng.uniform(0, 1, size=100_000)
x_exp = -np.log(1 - u) / lam                      # F⁻¹(u) = −ln(1 − u)/λ
print(x_exp.mean())                               # ≈ 0.50 = 1/λ
```

> Runnable: [[code/foundations/cdf_and_quantiles.py]]

## In ML

**Confidence intervals.** The 95% CI for a Normal estimate is [μ − 1.96σ, μ + 1.96σ]. The 1.96 comes directly from Normal inverse CDF at p=0.975. Different distributions → different quantile values.

**Anomaly detection thresholds.** Flag x as anomalous if F(x) > 0.99 — it falls in the top 1% of the distribution. This converts the threshold-setting problem into a quantile problem you can solve analytically.

**P-values are CDF evaluations.** A p-value is P(statistic ≥ observed | H₀ true) = 1 − F(observed). Computing p-values requires knowing the CDF of the test statistic under the null hypothesis.

## Exercises

**Basic** — Use scipy to find the 99th percentile of N(0,1). Then find the 1st percentile. What is the relationship?

**Intermediate** — Implement inverse transform sampling for Exponential(2) from scratch using only np.random.uniform. Verify E and Var match the theoretical values.

**Advanced** — Explain why the Normal distribution has no closed-form inverse CDF. What does this mean computationally for confidence interval calculations?
