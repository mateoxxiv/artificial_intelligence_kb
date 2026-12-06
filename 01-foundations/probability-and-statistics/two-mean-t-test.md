---
tags:
  - status/seed
  - probability
related:
  - "[[one-mean-t-test]]"
  - "[[variance-of-a-difference]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[welch-satterthwaite-degrees-of-freedom]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[student-t-distribution]]"
  - "[[hypothesis-test-decision-methods]]"
  - "[[confidence-interval-for-mean]]"
  - "[[two-proportion-z-test]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-3 Parte 1 (Ejemplos 4–5; Fundamentos)"
---

> **TL;DR** — To compare two independent means with unknown, possibly unequal σ's (the default case), use $t = \big((\bar x_1 - \bar x_2) - (\mu_1 - \mu_2)\big)/\sqrt{s_1^2/n_1 + s_2^2/n_2}$, where each sample keeps **its own** variance, and an approximate t distribution.

---

## Intuition

Two groups, two averages, and a gap between them. Is the gap bigger than what random sampling alone would produce? The noise of the gap comes from **both** groups, so their uncertainties add. Each group contributes noise in proportion to its own spread and inversely to its own size. A small, scattered group dominates the noise. This is the [[one-mean-t-test]] logic applied to a difference instead of a single mean.

## Mechanics

**Requirements** — (1) σ1, σ2 unknown, **no** equality assumed; (2) the samples are independent ([[independent-vs-dependent-samples]]); (3) both are simple random samples; (4) $n_1 > 30$ and $n_2 > 30$, or both populations are normal. The test is robust to mild non-normality but not to outliers.

**Derivation** — $\bar x_i$ has variance $\sigma_i^2/n_i$, and the samples are independent, so by [[variance-of-a-difference]] $\operatorname{Var}(\bar x_1 - \bar x_2) = \sigma_1^2/n_1 + \sigma_2^2/n_2$. Standardize the difference and replace each $\sigma_i$ with $s_i$ to get the statistic in the TL;DR. Unlike the one-sample case, the denominator is a weighted sum of **two** χ² pieces with different weights, so the statistic is only **approximately** t (the Behrens–Fisher problem). The df choice handles that approximation.

| Item | Formula | Why it matters |
|---|---|---|
| Standard error | $\sqrt{s_1^2/n_1 + s_2^2/n_2}$ | separate variances; no pooling |
| df (Triola, by hand) | smaller of $n_1 - 1,\ n_2 - 1$ | conservative: larger critical value |
| df (software) | Formula 9-1 ([[welch-satterthwaite-degrees-of-freedom]]) | more exact; between min and $n_1 + n_2 - 2$ |
| CI for $\mu_1 - \mu_2$ | $(\bar x_1 - \bar x_2) \pm t_{\alpha/2}\,\text{SE}$ | same SE, so equivalent to the test |

**Equivalence** — the P-value, critical-value, and CI methods use the same distribution and the same SE, so they always agree ([[hypothesis-test-decision-methods]]). H0 $\mu_1 = \mu_2$ is rejected exactly when the CI excludes 0. Compare [[two-proportion-z-test]], where the SEs differ and equivalence fails.

**Worked: do men talk as much as women?** Men $n = 186$, $\bar x = 15{,}668.5$, $s = 8632.5$; women $n = 210$, $\bar x = 16{,}215.0$, $s = 7301.2$. H0 $\mu_1 = \mu_2$, H1 $\mu_1 \ne \mu_2$, α = 0.05. SE $= 809.0$, $t = -546.5/809.0 = -0.676$. Critical values ±1.972 (df 185), so the statistic is not in the critical region; $P = 0.4998$ (df 364.26). Fail to reject. The 95% CI is $-2141.9 < \mu_1 - \mu_2 < 1048.9$ (software, Welch df: $-2137.4$ to $1044.4$). It contains 0, so there is no significant difference.

```python
import numpy as np
from scipy import stats

x1, s1, n1 = 15668.5, 8632.5, 186                      # men
x2, s2, n2 = 16215.0, 7301.2, 210                      # women
a, b = s1**2 / n1, s2**2 / n2
se = np.sqrt(a + b)                                    # unpooled SE: no sigma1 = sigma2
t = (x1 - x2) / se
df_min = min(n1 - 1, n2 - 1)                           # Triola by hand: conservative 185
print(round(se, 1), round(t, 3), round(stats.t.ppf(0.975, df_min), 3))  # 809.0 -0.676 1.973
e = 1.972 * se             # book reads Table A-3 at df 200 -> 1.972 (exact df 185: 1.973)
print(round(x1 - x2 - e, 1), round(x1 - x2 + e, 1))    # -2141.9 1048.9
nu = (a + b)**2 / (a**2 / (n1 - 1) + b**2 / (n2 - 1))  # Formula 9-1 (Welch-Satterthwaite)
e_w = stats.t.ppf(0.975, nu) * se
print(round(nu, 2), round(2 * stats.t.sf(abs(t), nu), 4))  # 364.26 0.4998
print(round(x1 - x2 - e_w, 1), round(x1 - x2 + e_w, 1))    # -2137.4 1044.4
r = stats.ttest_ind_from_stats(x1, s1, n1, x2, s2, n2,
                               equal_var=False)        # Welch: uses nu, NOT the min rule
print(r)                                               # t = -0.676, P = 0.4998
```

## In ML

**A/B testing a continuous metric** — latency, revenue per user, or session length in control vs. treatment. Variants often change the **spread**, not just the mean, so Welch is the safe default over the pooled test ([[pooled-two-mean-t-test]]).

**Comparing models across independent runs** — scores from separate seeds or separate test sets are independent samples. Scores on the **same** test set are paired, and this test is the wrong one.

## Exercises

**Basic** — $n_1 = 40$, $\bar x_1 = 52$, $s_1 = 8$; $n_2 = 50$, $\bar x_2 = 48$, $s_2 = 10$. Test $\mu_1 = \mu_2$ at α = 0.05 with Triola's df. (Check: SE $= 1.897$, $t = 2.11 > 2.023$, reject.)

**Intermediate** — Latency A/B test: variant A $n = 25$, $\bar x = 212$ ms, $s = 40$; variant B $n = 40$, $\bar x = 195$, $s = 15$. Test the claim that A is slower at α = 0.05. (Check: $t = 2.04 > 1.711$ with df 24; Welch one-sided $P \approx 0.026$.) Which group dominates the SE, and why?

**Advanced** — Explain why the statistic is not exactly t-distributed when $\sigma_1 \ne \sigma_2$. Then argue why df $= \min(n_1 - 1, n_2 - 1)$ can only make the test **more** conservative than the Welch df.
