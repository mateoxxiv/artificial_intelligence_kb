---
tags:
  - status/seed
  - probability
related:
  - "[[f-test-for-two-variances]]"
  - "[[two-mean-t-test]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[measures-of-variation]]"
  - "[[five-number-summary-and-boxplots]]"
  - "[[type-i-and-type-ii-errors]]"
  - "[[statistical-power]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-5 Parte 2 (Métodos alternativos: conteo de cinco, prueba Levene-Brown-Forsythe; Ejercicios 21–22)"
  - "McGrath, R. N. & Yeh, A. B. (2005). A Quick, Compact, Two-Sample Dispersion Test: Count Five. The American Statistician 59(1)."
  - "Brown, M. B. & Forsythe, A. B. (1974). Robust Tests for the Equality of Variances. JASA 69(346)."
  - "Shoemaker, L. H. (2003). Fixing the F Test for Equal Variances. The American Statistician 57(2)."
---

> **TL;DR** — To compare spread without assuming normality, turn each value into its **distance from the center**, then compare those distances. Levene–Brown–Forsythe runs a two-mean t test on $|x - \text{median}|$. Count Five checks whether one sample owns ≥ 5 of the most extreme deviations.

---

## Intuition

Variance is "how far values fall from the center". The [[f-test-for-two-variances]] squares those distances, so a few heavy-tail points dominate it, and its null distribution relies on normality. The fix: measure the distances first, then ask a question about **means** (or ranks) of distances. Means of distances are covered by the CLT and are far less sensitive to tail shape. The question "which group spreads more?" becomes "which group has larger typical deviations?"

## Mechanics

**Levene–Brown–Forsythe (modified Levene)** — in each sample replace every $x$ by $|x - \tilde x|$, using the sample **median** $\tilde x$. Then run the independent-samples t test for equal means ([[two-mean-t-test]] or the [[pooled-two-mean-t-test]]) on the transformed values. A significant difference in mean absolute deviation means a difference in variation. Using the median instead of the mean (Levene's 1960 original) keeps skewed data from biasing the deviations.

**Count Five** (equal $n$) — compute $|x - \bar x|$ within each sample. Count how many deviations in sample 1 exceed **every** deviation in sample 2, and vice versa. If either count is ≥ 5, conclude that the population has the larger variance. Under H0 the most extreme points are equally likely to come from either sample, so a run of 5 has probability about $2 \cdot (1/2)^5 = 0.0625$, a bit less for finite $n$.

| Method | Transform | Comparison | Needs normality? |
|---|---|---|---|
| F test | $s^2$ | ratio $s_1^2/s_2^2$ | yes, strictly |
| Brown–Forsythe | $\lvert x - \tilde x\rvert$ | t test on means | no |
| Count Five | $\lvert x - \bar x\rvert$ | extreme count ≥ 5 | no (equal $n$) |

**Simulation** — nominal α = 0.05, $n = 20$ per group, 20 000 runs. True Type I error under H0:

| Population | F | Brown–Forsythe | Count Five |
|---|---|---|---|
| Normal | 0.053 | 0.040 | 0.052 |
| $t_5$ | 0.160 | 0.039 | — |
| Exponential | 0.266 | 0.049 | 0.036 |

Power when σ1 = 2σ2 (normal): F 0.84, Brown–Forsythe 0.70, Count Five 0.67. Robustness costs a little power when the data really are normal. That is the usual trade-off ([[statistical-power]]).

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(0)
x, y = rng.exponential(size=20), rng.exponential(size=20)
dx, dy = np.abs(x - np.median(x)), np.abs(y - np.median(y))   # median, not mean
n1, n2 = len(dx), len(dy)                                     # pooled t on the deviations
sp2 = ((n1 - 1) * dx.var(ddof=1) + (n2 - 1) * dy.var(ddof=1)) / (n1 + n2 - 2)
t = (dx.mean() - dy.mean()) / np.sqrt(sp2 / n1 + sp2 / n2)
print(t**2, 2 * stats.t.sf(abs(t), n1 + n2 - 2))   # Brown-Forsythe by hand: F = t^2 = 2.204, P = 0.1459
print(stats.levene(x, y, center="median"))         # same F = 2.204, P = 0.1459
print(stats.levene(x, y, center="mean").pvalue)    # 0.0285: Levene's 1960 original, skew-biased
```

## In ML

**Checking assumptions in experiments** — when an A/B metric is skewed (revenue, latency), use `stats.levene(..., center="median")` rather than an F test to ask whether a variant changes variability, for example tail latency.

**Model stability across seeds** — to ask whether one training recipe is less seed-sensitive than another, compare spreads of per-seed scores with Brown–Forsythe. Benchmark scores are rarely normal, and with few seeds an F test is fragile.

## Exercises

**Basic** — Sample A: 2, 4, 6, 8, 30; B: 9, 10, 10, 11, 12. Compute the absolute deviations from each median. (Check: A → 4, 2, 0, 2, 24; B → 1, 0, 0, 1, 2.)

**Intermediate** — Run Brown–Forsythe on the quarter weights (Data Set 20) and compare its P with the F test's 0.0368. Which would you trust if a normal quantile plot showed one outlier?

**Advanced** — Derive Count Five's approximate α for equal, large $n$. Then explain why the rule breaks when $n_1 \ne n_2$. (Hint: the bigger sample is more likely to hold the extremes even under H0.)
