---
tags:
  - status/seed
  - probability
related:
  - "[[f-distribution]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[standard-error-of-the-mean]]"
  - "[[chi-squared-distribution]]"
  - "[[bonferroni-multiple-comparison-test]]"
  - "[[multiple-testing-problem]]"
  - "[[dummy-variables-in-regression]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[choosing-a-hypothesis-test]]"
  - "[[experimental-design-principles]]"
  - "[[kruskal-wallis-test]]"
  - "[[two-way-anova]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §12-2 (ANOVA de un factor; Requisitos, Ejemplo 1 con Tabla 12-1, Figura 12-2, Tabla 12-2, Fórmulas 12-1 a 12-8)"
---

> **TL;DR** — To test H0: μ₁ = μ₂ = … = μₖ, estimate σ² twice, once from how far apart the **sample means** are and once from the spread **inside** each sample. Under H0 both estimate the same σ², so F = between/within ≈ 1. A large F means the means are too spread out to be chance. The test is right-tailed with df (k − 1, N − k).

---

## Intuition

Three car sizes, ten crash tests each. The group means differ a bit, but data always wobble. Are the differences bigger than the wobble? ANOVA uses the noise inside each group as the yardstick for noise. If the means are scattered more than that yardstick predicts, the factor (car size) matters. Running three separate t tests instead would inflate the false-alarm rate to as much as 1 − 0.95³ = 0.143 ([[multiple-testing-problem]]). ANOVA asks one question with one α.

## Mechanics

**Notation.** **k** = number of groups being compared (car sizes: k = 3). **nᵢ** = number of values in group i (10 crash tests each; written **n** when all groups are the same size). **N** = Σnᵢ = total number of values (30). x̄ᵢ and sᵢ² are the mean and variance of group i, and $\bar{\bar x}$ is the grand mean of all N values.

**Two estimates of σ² (equal n).** By the [[standard-error-of-the-mean]], Var(x̄) = σ²/n, so **n·s²ₓ̄** estimates σ², but only if all μᵢ are equal. The pooled variance **s²ₚ = mean of the sᵢ²** estimates σ² whether or not H0 holds, because shifting a group does not change its variance. Then F = n·s²ₓ̄ / s²ₚ.

**General n (Formulas 12-1 to 12-8).** The total variation splits exactly into two parts. The cross term vanishes because $\sum_j(x_{ij}-\bar x_i)=0$ within each group.
$$\underbrace{\sum(x-\bar{\bar x})^2}_{SS_{total}}=\underbrace{\sum n_i(\bar x_i-\bar{\bar x})^2}_{SS_{tr}}+\underbrace{\sum(n_i-1)s_i^2}_{SS_{err}},\qquad F=\frac{MS_{tr}}{MS_{err}}=\frac{SS_{tr}/(k-1)}{SS_{err}/(N-k)}$$
Under H0 with normal data, $SS_{tr}/\sigma^2\sim\chi^2_{k-1}$ and $SS_{err}/\sigma^2\sim\chi^2_{N-k}$, and the two are independent. Their ratio, each divided by its df, is the definition of $F_{k-1,\,N-k}$ ([[f-distribution]]). If H0 is false, $E[MS_{tr}]=\sigma^2+\sum n_i(\mu_i-\bar\mu)^2/(k-1)>\sigma^2$. Only large F counts as evidence, so the test is **right-tailed**.

| Item | Rule |
|---|---|
| H0 / H1 | all μᵢ equal / **at least one** differs (ANOVA does not say which) |
| Requirements | ≈ normal (else [[kruskal-wallis-test]], §13-5); equal σ (Box: with equal n, the largest variance can be up to 9× the smallest); SRS; independent samples; one factor |
| df | numerator k − 1, denominator N − k (equal n: k(n − 1)) |
| Critical value | $F_\alpha$ with df (k − 1, N − k), **right tail only** (Table A-5 or `stats.f.ppf(1 - α, k - 1, N - k)`); reject if F > $F_\alpha$ |
| k = 2 | F = t² of the [[pooled-two-mean-t-test]] |

**Table 12-2**: adding 10 to sample 1 leaves s²ₚ = 2.333 unchanged, but n·s²ₓ̄ jumps from 0.333 to 120.333. F goes from 0.143 to 51.57 and P from 0.869 to 0.0000118. With df (2, 9), the critical value is $F_{0.05}$ = 4.2565: set A is not in the critical region, set B is. (Triola prints 0.1428 and 51.5721 because it rounds s²ₓ̄ to 0.0833 first. The exact F is 1/7.) F responds only to the means.

**Crash tests (Table 12-1)**: x̄ = 44.7, 42.1, 39.0 g; SS_tr = 162.87, SS_err = 537.0; MS = 81.43 / 19.89. F = 4.094 with df (2, 27) and critical value 3.354, so **P = 0.028 < 0.05: reject**. The means are not all equal. To find which ones differ, use [[bonferroni-multiple-comparison-test]].

```python
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
# Long format: one row per crash test, one column for the factor (what ols expects)
df = pd.DataFrame({"y": [44, 43, 44, 54, 38, 43, 42, 45, 44, 50,     # compact
                         41, 49, 43, 41, 47, 42, 37, 43, 44, 34,     # midsize
                         32, 37, 38, 45, 37, 33, 38, 45, 43, 42],    # large
                   "size": np.repeat(["compact", "midsize", "large"], 10)})
# Manual: n_i, mean_i, s_i^2 per group, then Formulas 12-2 and 12-3
grp = df.groupby("size")["y"].agg(["count", "mean", "var"])
N, k = len(df), len(grp)                                             # N = 30 values in total, k = 3 groups
ss_tr = (grp["count"] * (grp["mean"] - df["y"].mean()) ** 2).sum()  # 162.87, between
ss_err = ((grp["count"] - 1) * grp["var"]).sum()                     # 537.0, within
F = (ss_tr / (k - 1)) / (ss_err / (N - k))                           # 81.43 / 19.89 = 4.094
p = stats.f.sf(F, k - 1, N - k)                                      # 0.028, right tail only
f_crit = stats.f.ppf(1 - 0.05, k - 1, N - k)                         # 3.354: all of α in the right tail
print(F > f_crit, p < 0.05)                                          # True True: both methods reject
# statsmodels: ANOVA is a regression of y on the k - 1 dummies that C() builds
model = ols("y ~ C(size)", data=df).fit()
print(anova_lm(model))   # C(size) row: df 2, SS 162.87, MS 81.43, F 4.094, P 0.028
print(model.params)      # Intercept 44.7 = compact mean; large -5.7, midsize -2.6 = gaps
```

## In ML

**ANOVA is regression on dummies**: regress y on k − 1 [[dummy-variables-in-regression]] columns, and the overall F of the [[multiple-regression]] equals the ANOVA F. SS_tr is the explained sum of squares and SS_err the residual sum of squares. The same decomposition gives R².

**Feature screening**: scikit-learn's `f_classif` computes this F for every numeric feature against the class label. A large F means the class means of that feature are well separated relative to the noise inside each class.

**A/B/n and hyperparameter sweeps**: comparing a continuous metric across k variants or k configurations (with several seeds each) is one F test first. Pairwise comparisons only come after it, with a correction.

## Exercises

**Basic**: Samples {2, 4, 6}, {5, 7, 9}, {8, 10, 12}. Compute n·s²ₓ̄, s²ₚ and F, then decide at α = 0.05 (critical value F₂,₆ = 5.143).

**Intermediate**: For k = 2, prove that the ANOVA F equals the square of the pooled t. Why does a two-tailed t test become a right-tailed F test?

**Advanced**: Derive $E[MS_{tr}]$ under H1. Then explain what goes wrong when n is unequal *and* the smaller group has the larger variance, and why Welch's ANOVA (`statsmodels` `anova_oneway(use_var="unequal")`, F = 3.85 and P = 0.040 here) is the fix.
