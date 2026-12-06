---
tags:
  - status/seed
  - probability
related:
  - "[[linear-correlation-coefficient]]"
  - "[[student-t-distribution]]"
  - "[[one-mean-t-test]]"
  - "[[p-value]]"
  - "[[hypothesis-test-decision-methods]]"
  - "[[one-tailed-vs-two-tailed-tests]]"
  - "[[statistical-significance]]"
  - "[[multiple-testing-problem]]"
  - "[[correlation-pitfalls]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-2 Parte 2 (Prueba formal de hipótesis; Tabla A-6; Ejemplos 4, 5, 7, 8)"
  - "Casella, G. & Berger, R. L. Statistical Inference, 2nd ed., §11.3 (t test for the slope)"
---

> **TL;DR** — To test H0: ρ = 0, use $t = r\sqrt{(n-2)/(1-r^2)}$ with df $n-2$. Table A-6's critical $r$ is the same test solved for $r$. With small $n$ you need a huge $|r|$; with large $n$ a tiny $|r|$ is "significant".

---

## Intuition

Even when two variables are unrelated, a sample will show some $r \ne 0$ by chance, and with few pairs chance can produce big values. With 6 pairs and ρ = 0 there is a 5% chance that $|r| > 0.811$. The test asks whether the observed $r$ is too far from 0 to blame on that wobble. The factor $\sqrt{n-2}$ rewards more data. The factor $\sqrt{1-r^2}$ is the unexplained scatter around the line, which makes the estimate noisier.

## Mechanics

**Requirements** — a simple random sample of paired quantitative data; a roughly linear [[scatterplot]]; outliers removed if they are errors, otherwise $r$ is computed with and without them. Formally, $(x, y)$ is **bivariate normal**: $y$ is normal for each fixed $x$, and vice versa.

**Hypotheses** — H0: ρ = 0 (no linear correlation); H1: ρ ≠ 0. One-tailed versions are H1: ρ > 0 (right tail) or ρ < 0 (left tail) ([[one-tailed-vs-two-tailed-tests]]).

**Why t with $n-2$ df** — regress $y$ on $x$ (§10-3). The slope's t statistic algebraically equals $r\sqrt{n-2}/\sqrt{1-r^2}$. Under bivariate normality with ρ = 0, it is exactly $t_{n-2}$ ([[student-t-distribution]]). Two df are spent estimating the line's intercept and slope, just as one is spent on $\bar x$ in the [[one-mean-t-test]].

**Where Table A-6 comes from** — set $|t| = t_{\alpha/2}$ and solve for $r$: $r_c = t_{\alpha/2}/\sqrt{t_{\alpha/2}^2 + n - 2}$.

| $n$ | 4 | 6 | 10 | 30 | 62 | 100 | 1000 |
|---|---|---|---|---|---|---|---|
| $r_c$ (α = 0.05) | 0.950 | 0.811 | 0.632 | 0.361 | 0.250 | 0.197 | 0.062 |

**Pizza vs. subway (Ejemplos 7–8)** — $r = 0.988$, $n = 6$. By critical value, $|0.988| > 0.811$, so reject H0. By P-value, $t = 12.692$ (Triola's 12.793 comes from the rounded $r$), df 4, $P = 0.00022$. There is sufficient evidence to support a linear correlation.

**Paper vs. glass (Ejemplo 5)** — $r = 0.117$, $n = 62$: $|0.117| < 0.254$ (Table A-6; exact 0.250), $t = 0.91$, $P = 0.365$. Fail to reject: there is not sufficient evidence of a linear correlation.

```python
import numpy as np
from scipy import stats

x = np.array([0.15, 0.35, 1.00, 1.25, 1.75, 2.00])   # pizza
y = np.array([0.15, 0.35, 1.00, 1.35, 1.50, 2.00])   # subway
n, r = len(x), np.corrcoef(x, y)[0, 1]               # r = 0.9878 (unrounded)
t = r * np.sqrt((n - 2) / (1 - r**2))                # test statistic, df = n - 2
p = 2 * stats.t.sf(abs(t), n - 2)                    # two-tailed P (replaces Table A-3)
t_c = stats.t.ppf(1 - 0.05 / 2, n - 2)               # 2.776
r_c = t_c / np.sqrt(t_c**2 + n - 2)                  # critical r (Table A-6)
print(round(t, 3), round(p, 5), round(r_c, 3))       # 12.692 0.00022 0.811
print(abs(r) > r_c, p < 0.05)                        # True True -> reject H0
r_sp, p_sp = stats.pearsonr(x, y)                    # SciPy: same r and P in one call
print(round(r_sp, 4), round(p_sp, 5))                # 0.9878 0.00022
```

Software uses the same t: `stats.pearsonr(x, y)` returns $r$ and this P-value. Rejecting H0 means "a nonzero **linear** association". It says nothing about strength, cause, or nonlinear structure ([[correlation-pitfalls]]).

## In ML

**Big data makes everything significant** — with $n = 10^6$ rows, $r_c \approx 0.002$. Every feature "correlates significantly" with the target, so rank features by $|r|$ or $r^2$ (effect size), not by P-value ([[statistical-significance]]).

**Screening many features** — testing 500 features at α = 0.05 yields about 25 false "correlated" features under the null. Correct with Bonferroni or Benjamini–Hochberg ([[multiple-testing-problem]]).

## Exercises

**Basic** — $n = 20$, $r = -0.52$. Test H0: ρ = 0 at α = 0.05 with both methods. (Check: $r_c = 0.444$, $t = -2.58$, $P \approx 0.019$, reject.)

**Intermediate** — How many pairs do you need before $r = 0.20$ becomes significant at α = 0.05? Use the $r_c$ formula. (Check: $n = 97$.) What does $r^2$ say about that "significant" result?

**Advanced** — Derive $r_c = t/\sqrt{t^2+n-2}$ from the t statistic. Then simulate 20 000 samples of $n = 10$ from independent normals and confirm the rejection rate with $r_c = 0.632$ is about 0.05.
