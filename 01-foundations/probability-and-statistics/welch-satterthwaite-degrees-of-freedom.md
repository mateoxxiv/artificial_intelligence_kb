---
tags:
  - status/seed
  - probability
related:
  - "[[two-mean-t-test]]"
  - "[[student-t-distribution]]"
  - "[[chi-squared-distribution]]"
  - "[[variance-of-a-difference]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[one-mean-t-test]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-3 Parte 1 (Fórmula 9-1)"
  - "Welch, B. L. (1947). The generalization of 'Student's' problem when several different population variances are involved. Biometrika 34(1–2)."
  - "Satterthwaite, F. E. (1946). An approximate distribution of estimates of variance components. Biometrics Bulletin 2(6)."
---

> **TL;DR** — $\nu = (A+B)^2 \big/ \big(\tfrac{A^2}{n_1-1} + \tfrac{B^2}{n_2-1}\big)$ with $A = s_1^2/n_1$, $B = s_2^2/n_2$ is the df of the χ² that best **matches the mean and variance** of the unpooled $\text{SE}^2$; it always lies between $\min(n_1-1, n_2-1)$ and $n_1 + n_2 - 2$.

---

## Intuition

df measures how much information backs your estimate of the noise. In the [[two-mean-t-test]], the estimated noise $A + B$ is built from two variance estimates of different quality. If one group's term dominates, its sample alone decides how reliable the SE is, so df shrinks toward that group's $n - 1$. If both terms contribute equally, the two samples pool their information and df approaches the total, $n_1 + n_2 - 2$. Welch's formula is a smooth weighting between those two extremes.

## Mechanics

**Derivation (moment matching)** — in the one-sample case, $s^2 \sim \frac{\sigma^2}{k}\chi^2_k$ exactly. Here $V = A + B$ is a sum of two such pieces and isn't exactly χ², so **pretend** it is: $V \approx \frac{\mathbb E[V]}{\nu}\chi^2_\nu$ and choose ν to match the variance. Write $a = \sigma_1^2/n_1$, $b = \sigma_2^2/n_2$, $k_i = n_i - 1$.
- Model: $\operatorname{Var}\big(\tfrac{a+b}{\nu}\chi^2_\nu\big) = \tfrac{(a+b)^2}{\nu^2}\cdot 2\nu = \tfrac{2(a+b)^2}{\nu}$.
- Truth, for normal data with $\operatorname{Var}(s_i^2) = 2\sigma_i^4/k_i$: $\operatorname{Var}(V) = \tfrac{2a^2}{k_1} + \tfrac{2b^2}{k_2}$ (independent samples, [[variance-of-a-difference]]).

Equate and solve: $\nu = (a+b)^2/(a^2/k_1 + b^2/k_2)$. Plug in $s_i$ for $\sigma_i$ to get Formula 9-1. ν is usually not an integer.

**Bounds** — say $k_1 \le k_2$.
- **Lower:** $\tfrac{A^2}{k_1} + \tfrac{B^2}{k_2} \le \tfrac{A^2 + B^2}{k_1} \le \tfrac{(A+B)^2}{k_1}$, so $\nu \ge k_1$. Equality when $B \to 0$.
- **Upper:** Cauchy–Schwarz on $\big(\sqrt{k_1}\cdot\tfrac{A}{\sqrt{k_1}} + \sqrt{k_2}\cdot\tfrac{B}{\sqrt{k_2}}\big)^2 \le (k_1 + k_2)\big(\tfrac{A^2}{k_1} + \tfrac{B^2}{k_2}\big)$, so $\nu \le n_1 + n_2 - 2$. Equality when $A/k_1 = B/k_2$.

| df choice | Value | Effect |
|---|---|---|
| Triola, by hand | $\min(n_1-1, n_2-1)$ | lower bound, so the largest $t_{\alpha/2}$: conservative |
| Welch | Formula 9-1 | close to nominal α |
| $n_1 + n_2 - 2$ with the unpooled SE | upper bound | too liberal when variances and sizes differ |

Word counts: $\nu = 364.26$ vs. Triola's 185, giving critical values 1.966 vs. 1.972. The two choices diverge only when one group is small **and** noisy.

```python
import numpy as np
from scipy import stats

def welch_df(a, b, k1, k2):                     # Formula 9-1, a = s1^2/n1, b = s2^2/n2
    return (a + b)**2 / (a**2 / k1 + b**2 / k2)

nu = welch_df(8632.5**2 / 186, 7301.2**2 / 210, 185, 209)    # word counts
print(round(nu, 2), round(stats.t.ppf(0.975, nu), 3))        # 364.26 1.966 (min rule: df 185)

rng = np.random.default_rng(1); R, n1, n2 = 20_000, 6, 40   # H0 true; group 1 small and noisy
x, y = rng.normal(0, 10, (R, n1)), rng.normal(0, 1, (R, n2))
A, B = x.var(1, ddof=1) / n1, y.var(1, ddof=1) / n2         # ddof=1: sample variances
t = (x.mean(1) - y.mean(1)) / np.sqrt(A + B)
nu = welch_df(A, B, n1 - 1, n2 - 1)                         # scipy's equal_var=False uses this
for name, df in [("min", n1 - 1), ("welch", nu), ("n1+n2-2", n1 + n2 - 2)]:
    print(name, np.mean(abs(t) > stats.t.ppf(0.975, df)))   # 0.049, 0.049, 0.093
```

## In ML

**Mixed models** — Satterthwaite's method gives the approximate df for fixed-effect t-tests in linear mixed models (the default in R's lmerTest), where the SE again combines several variance components.

**Comparing noisy evaluations** — when one model's score comes from 5 seeds and another's from 50, Welch df can fall close to 4 whenever the few-seed term dominates. That model's variance controls how much you can trust the gap, a common trap in benchmark claims.

## Exercises

**Basic** — Compute ν for $n_1 = 40, s_1 = 8$ and $n_2 = 50, s_2 = 10$. (Check: $\nu \approx 88.0$, essentially the upper bound. Why does it land there?)

**Intermediate** — Latency test ($n = 25, s = 40$ vs. $n = 40, s = 15$): ν ≈ 28.3 vs. Triola's 24. Find both one-tailed critical values at α = 0.05. (Check: 1.701 vs. 1.711.) Why is ν so close to 24 even though $n_2 = 40$?

**Advanced** — Show that $\nu = n_1 + n_2 - 2$ exactly when $A/(n_1-1) = B/(n_2-1)$. Then explain why the simulation's third row rejects about 9% of the time instead of 5%.
