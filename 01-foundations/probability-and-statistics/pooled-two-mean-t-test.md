---
tags:
  - status/seed
  - probability
related:
  - "[[two-mean-t-test]]"
  - "[[welch-satterthwaite-degrees-of-freedom]]"
  - "[[variance-of-a-difference]]"
  - "[[chi-squared-distribution]]"
  - "[[student-t-distribution]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[type-i-and-type-ii-errors]]"
  - "[[statistical-power]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-3 Parte 2 (Método alternativo: se supone que σ1 = σ2 y se agrupan las varianzas muestrales)"
  - "Moser, B. K. & Stevens, G. R. (1992). Homogeneity of Variance in the Two-Sample Means Test. The American Statistician 46(1)."
---

> **TL;DR** — If σ1 = σ2, merge both samples' squared deviations into one estimate $s_p^2$ and get an **exact** t test with df $= n_1 + n_2 - 2$. It has slightly more power than Welch, but it can badly miss its α when the variances differ **and** the sample sizes differ, so it is not the default.

---

## Intuition

If two groups truly share the same spread, each sample variance is a noisy estimate of the **same** number. Averaging them gives a better estimate, just as averaging two thermometers beats reading one. The bigger sample is more reliable, so it gets more weight. But if the spreads really differ, the average describes neither group. When the small group is the noisy one, the average is dragged toward the quiet group, the noise is underestimated, and the test cries wolf.

## Mechanics

**Requirements** — (1) σ1, σ2 unknown but **assumed equal**; (2) independent samples ([[independent-vs-dependent-samples]]); (3) simple random samples; (4) both $n_i > 30$, or normal populations.

**Derivation** — sample $i$ has a sum of squares $SS_i = (n_i - 1)s_i^2$, and for normal data $SS_i/\sigma^2 \sim \chi^2_{n_i-1}$. The samples are independent, so χ²'s add: $(SS_1 + SS_2)/\sigma^2 \sim \chi^2_{n_1+n_2-2}$ ([[chi-squared-distribution]]). Dividing by that df gives an unbiased estimate of the common σ²:
$$s_p^2 = \frac{(n_1-1)s_1^2 + (n_2-1)s_2^2}{(n_1-1) + (n_2-1)}$$
This is a df-weighted average. Put it into both terms of the SE from [[variance-of-a-difference]]. The numerator is normal and the denominator is a single scaled χ² independent of it, so the statistic is **exactly** $t_{n_1+n_2-2}$. Welch's version is only approximately t ([[welch-satterthwaite-degrees-of-freedom]]).

| Item | Pooled | Welch ([[two-mean-t-test]]) |
|---|---|---|
| SE | $\sqrt{s_p^2/n_1 + s_p^2/n_2}$ | $\sqrt{s_1^2/n_1 + s_2^2/n_2}$ |
| df | $n_1 + n_2 - 2$ (the maximum) | between $\min(n_i) - 1$ and $n_1 + n_2 - 2$ |
| Distribution | exact t, if σ1 = σ2 | approximate t, any σ's |
| CI | $(\bar x_1 - \bar x_2) \pm t_{\alpha/2}\,\text{SE}$ | same form |

Word counts, pooled: $s_p = 7954.1$, SE $= 800.9$, $t = -0.682$, df 394, $P = 0.4954$, 95% CI $-2121.1$ to $1028.1$. That is nearly identical to Welch, because the samples are large and similar in size.

**When it breaks** — under H0, with true type I error at nominal α = 0.05:

```python
import numpy as np
from scipy import stats

def pooled_p(x, y):                                  # manual pooled t, one test per row
    n1, n2 = x.shape[1], y.shape[1]
    sp2 = ((n1 - 1) * x.var(1, ddof=1) + (n2 - 1) * y.var(1, ddof=1)) / (n1 + n2 - 2)
    t = (x.mean(1) - y.mean(1)) / np.sqrt(sp2 / n1 + sp2 / n2)
    return 2 * stats.t.sf(np.abs(t), n1 + n2 - 2)    # exact t_{n1+n2-2} if sigma1 = sigma2

rng = np.random.default_rng(2)
for n1, sd1, n2, sd2 in [(10, 1, 10, 1), (20, 3, 20, 1), (10, 3, 40, 1), (40, 3, 10, 1)]:
    x, y = rng.normal(0, sd1, (20_000, n1)), rng.normal(0, sd2, (20_000, n2))
    p_pool = pooled_p(x, y)                          # same as ttest_ind(equal_var=True)
    assert np.allclose(p_pool, stats.ttest_ind(x, y, axis=1, equal_var=True).pvalue)
    p_welch = stats.ttest_ind(x, y, axis=1, equal_var=False).pvalue
    print(n1, sd1, n2, sd2, np.mean(p_pool < 0.05), np.mean(p_welch < 0.05))
# pooled: 0.051, 0.055, 0.256 (noisy small group), 0.001 (noisy big group); welch ≈ 0.05 throughout
```

With equal n the pooled test survives unequal variances. With unequal n it doesn't. The direction depends on which group is noisy.

**Triola's policy** — don't pre-test σ1 = σ2 (with the §9-5 F test) to decide. Moser & Stevens show that rarely pays, so default to Welch. The pooled method is still taught because random assignment from one population makes equal σ plausible, and its extra df give a bit more power and a narrower CI ([[statistical-power]]).

## In ML

**Regression with a group dummy** — OLS of $y$ on a 0/1 group indicator gives a slope t-statistic **identical** to the pooled t. One-way ANOVA generalizes it to $k$ groups. Both inherit the equal-variance assumption, which is why heteroskedasticity-robust SEs exist.

**A/B tests with unbalanced traffic** — a 90/10 split where the small arm's metric is noisier is exactly the 0.258 row. Use Welch.

## Exercises

**Basic** — $n_1 = 40$, $\bar x_1 = 52$, $s_1 = 8$; $n_2 = 50$, $\bar x_2 = 48$, $s_2 = 10$. Compute $s_p^2$, SE, and t. (Check: $s_p^2 = 84.05$, SE $= 1.945$, $t = 2.06 > 1.987$ with df 88.) Compare with Welch's $t = 2.11$.

**Intermediate** — Latency ($n = 25$, $s = 40$ vs. $n = 40$, $s = 15$, difference 17 ms): pooled $t \approx 2.44$ vs. Welch $2.04$. Which one is too optimistic, and why?

**Advanced** — For $(n_1, \sigma_1, n_2, \sigma_2) = (10, 3, 40, 1)$, compute the value the pooled SE² estimates, $\tfrac{(n_1-1)\sigma_1^2 + (n_2-1)\sigma_2^2}{n_1+n_2-2}\big(\tfrac1{n_1} + \tfrac1{n_2}\big)$, and the true $\sigma_1^2/n_1 + \sigma_2^2/n_2$. (Check: 0.3125 vs. 0.925.) Use the ratio to explain the 0.258 rate. Then show that the two agree for any σ's when $n_1 = n_2$.
