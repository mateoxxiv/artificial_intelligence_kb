---
tags:
  - status/seed
  - probability
related:
  - "[[one-proportion-z-test]]"
  - "[[test-statistic]]"
  - "[[p-value]]"
  - "[[hypothesis-test-decision-methods]]"
  - "[[confidence-interval-for-proportion]]"
  - "[[margin-of-error]]"
  - "[[normal-approximation-to-binomial]]"
  - "[[binomial-mean-and-variance]]"
  - "[[variance-of-a-difference]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-2 (Ejemplos 1–2; Fundamentos)"
---

> **TL;DR** — To compare two proportions, test $H_0: p_1 = p_2$ with $z = (\hat p_1 - \hat p_2)/\sqrt{\bar p\bar q/n_1 + \bar p\bar q/n_2}$ using the **pooled** $\bar p$, but estimate $p_1 - p_2$ with an interval that uses the **separate** $\hat p_1, \hat p_2$.

---

## Intuition

Two groups, two success rates. Is the gap between $\hat p_1$ and $\hat p_2$ real, or just sampling noise? If H0 is true, both groups share one rate, so the best estimate of it comes from merging the samples into one big sample. That merged rate sets the noise level for the test. An interval makes no such claim, so it keeps the two rates separate.

## Mechanics

**Notation** — $\hat p_i = x_i/n_i$, $\hat q_i = 1 - \hat p_i$. Pooled: $\bar p = (x_1 + x_2)/(n_1 + n_2)$, $\bar q = 1 - \bar p$.

**Requirements** — (1) two **independent** simple random samples (not paired); (2) in each sample, at least 5 successes and at least 5 failures.

**Derivation** — each $\hat p_i$ is approximately $N(p_i,\ p_iq_i/n_i)$ ([[normal-approximation-to-binomial]]). For independent variables the variances of a difference **add** ([[variance-of-a-difference]]):
$$\sigma^2_{\hat p_1 - \hat p_2} = \frac{p_1q_1}{n_1} + \frac{p_2q_2}{n_2}$$
Under H0, $p_1 = p_2$, so replace both with $\bar p$ to get the test's standard error. For the interval, plug in $\hat p_1, \hat p_2$ and solve $|z| \le z_{\alpha/2}$ for $p_1 - p_2$:
$$(\hat p_1 - \hat p_2) \pm E, \qquad E = z_{\alpha/2}\sqrt{\frac{\hat p_1\hat q_1}{n_1} + \frac{\hat p_2\hat q_2}{n_2}}$$

| Goal | Standard error | Why |
|---|---|---|
| Test $H_0: p_1 = p_2$ | pooled $\bar p\bar q$ | computed as if H0 is true |
| CI for $p_1 - p_2$ | separate $\hat p_i\hat q_i$ | no equality assumed |

**Worked, airbags** (deaths 41/11,541 with, 52/9,853 without; H1: $p_1 < p_2$, α = 0.05): $\bar p = 0.004347$, $z = -1.91$, $P = 0.0281$ (exact 0.0280) < 0.05, and $-1.91 < -1.645$. Reject H0: the death rate is lower with airbags. 90% CI: $-0.00323 < p_1 - p_2 < -0.000218$, excludes 0. (90% matches a one-tailed α = 0.05.)

**Two warnings** — (1) The CI is **not** equivalent to the test (different SEs), so test with P-value or critical value, estimate with the CI. (2) Do not test equality by checking whether two separate CIs overlap. That rule is too conservative and has less power.

```python
import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep

x = np.array([41, 52]); n = np.array([11541, 9853])    # with airbags, without
p1, p2 = x / n
pb = x.sum() / n.sum()                                 # pooled: H0 says one shared rate
z = (p1 - p2) / np.sqrt(pb * (1 - pb) * (1 / n[0] + 1 / n[1]))
print(f"{pb:.6f} {z:.3f} {stats.norm.cdf(z):.4f}")    # 0.004347 -1.912 0.0280 (left tail)
se_ci = np.sqrt(p1 * (1 - p1) / n[0] + p2 * (1 - p2) / n[1])   # CI: separate p-hats
e = stats.norm.ppf(0.95) * se_ci                       # 90% CI <-> one-tailed alpha 0.05
print(round(p1 - p2 - e, 6), round(p1 - p2 + e, 6))    # -0.003232 -0.000218
print(proportions_ztest(x, n, alternative="smaller"))  # pooled SE by default: -1.912 0.0280
print(confint_proportions_2indep(x[0], n[0], x[1], n[1],
                                 method="wald", alpha=0.10))  # "wald" = Triola's unpooled CI
```

## In ML

**A/B testing** — conversion rate of variant A vs. B is exactly this test; the pooled $z$ is what most A/B calculators run ([[statistical-power]] sets the sample size).

**Comparing classifiers** — accuracies of two models on **different** test sets fit here. On the **same** test set the samples are paired, so the independence requirement fails (use McNemar's test).

## Exercises

**Basic** — Salk trial: polio in 33 of 200,000 vaccinated vs. 115 of 200,000 placebo. Test $p_1 < p_2$ at α = 0.01. (Check: $z \approx -6.74$.)

**Intermediate** — Build the 95% CI for the Salk difference. Explain why its SE is slightly different from the test's SE.

**Advanced** — Show with numbers that two individual 95% CIs can overlap while the two-proportion test still rejects H0. Why does the overlap rule lose power?
