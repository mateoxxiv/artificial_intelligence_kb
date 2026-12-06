---
tags:
  - status/seed
  - probability
related:
  - "[[chi-squared-distribution]]"
  - "[[chi-squared-test-for-variance]]"
  - "[[frequency-distribution]]"
  - "[[uniform-distribution]]"
  - "[[poisson-distribution]]"
  - "[[normal-approximation-to-binomial]]"
  - "[[one-proportion-z-test]]"
  - "[[null-and-alternative-hypotheses]]"
  - "[[test-statistic]]"
  - "[[p-value]]"
  - "[[hypothesis-test-decision-methods]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[assessing-normality]]"
  - "[[normal-quantile-plot]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §11-2 (Bondad de ajuste; Ejemplo 1, últimos dígitos de pesos, Tabla 11-2, Figura 11-2, Tabla A-4)"
  - "Chernoff & Lehmann (1954), 'The use of maximum likelihood estimates in χ² tests for goodness of fit', Annals of Mathematical Statistics 25(3)"
---

> **TL;DR** — To test whether category counts follow a claimed distribution, use $\chi^2 = \sum (O-E)^2/E$ with df = k − 1. The test is always right-tailed, and it needs every **expected** count E ≥ 5.

---

## Intuition

You have a one-way frequency table: counts in k categories. Someone claims the counts come from a specific distribution (uniform, Poisson, fixed proportions). If the claim is true, you can compute how many items *should* fall in each category. Real samples never match exactly, so the question is: is the gap between what you saw and what you expected too large to be chance?

A small gap gives a small χ² and a large P-value, which means a good fit. A large gap gives a large χ² and a small P-value, so you reject the claimed distribution. Only large values count against H0, so the test is right-tailed. "If the P is low, the null must go."

## Mechanics

**Setup**: O = observed count, E = expected count under H0, k = categories, n = ΣO. Equal probabilities give $E = n/k$. Otherwise $E_i = np_i$. E does not need to be a whole number: 33 rolls of a die give E = 5.5 per face.

**Requirements**: (1) random sample; (2) the data are frequency counts; (3) every **E ≥ 5**. There is no rule for O. The cutoff exists because the χ² law below is a large-sample approximation.

**Where the statistic comes from (k = 2)**: $O_1 \sim \text{Bin}(n,p)$, so by the [[normal-approximation-to-binomial]], $z^2 = (O_1-np)^2/[np(1-p)] \approx \chi^2_1$. Since $O_2-E_2 = -(O_1-E_1)$:
$$\frac{(O_1-E_1)^2}{np}+\frac{(O_2-E_2)^2}{n(1-p)} = (O_1-np)^2\,\frac{1}{np(1-p)} = z^2.$$
So Pearson's sum is exactly a squared z-score. For general k, it adds k squared standardized deviations, which are tied by one constraint, $\sum(O-E)=0$. That costs one degree of freedom, so the sum follows $\chi^2_{k-1}$ approximately.

| Property  | Formula                   | Why it matters                                     |
| --------- | ------------------------- | -------------------------------------------------- |
| Statistic | $\chi^2=\sum ((O-E)^2/E)$ | dividing by E scales each gap by its expected size |
| df        | $k-1$                     | the counts must add up to n                        |
| Tail      | right only                | a perfect fit gives χ² = 0                         |
| Validity  | all $E \ge 5$             | merge sparse categories otherwise                  |

**Worked example: last digits of weights** (80 NHANES weights, α = 0.05). People who report their own weight round it, so too many end in 0. Weights measured on a scale should have uniform last digits. Claim (H1): the digits are *not* equally likely. H0: $p_0=\dots=p_9$, so E = 80/10 = 8.

| Digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| O | 7 | 14 | 6 | 10 | 8 | 4 | 5 | 6 | 12 | 8 |

$\chi^2 = 90/8 = 11.250 < \chi^2_{0.05,\,9} = 16.919$, P ≈ 0.259. We fail to reject H0. There is not enough evidence that the digits are unequal, which is consistent with weights that were actually measured.

```python
import numpy as np
from scipy import stats
O = np.array([7, 14, 6, 10, 8, 4, 5, 6, 12, 8])      # last digits 0-9, n = 80
# Manual: E from the claimed distribution, then Pearson's sum
E = np.full(len(O), O.sum() / len(O))                # uniform claim: E = n/k = 8
chi2 = ((O - E) ** 2 / E).sum()                      # 11.25
df = len(O) - 1                                      # k - 1 = 9
crit = stats.chi2.ppf(0.95, df)                      # Table A-4: 16.919
p = stats.chi2.sf(chi2, df)                          # right tail: 0.259
# SciPy: same numbers; unequal claims go in f_exp = n * p (must add up to n)
res = stats.chisquare(O, f_exp=E)                    # statistic 11.25, pvalue 0.259
```

**Continuous distributions** (independently sourced; Triola §11-2 covers counts only): bin the data into k intervals, then compute O per bin and $E = n \cdot P(\text{bin})$ from the claimed curve. Use **equal-probability bins** (edges at the quantiles, so every $E = n/k$). Each parameter estimated from the data costs one df: $df = k-1-m$, e.g. $k-3$ for a normal fit with $\bar x, s$. Weaknesses: the result depends on the arbitrary bins, binning discards within-bin information (low power), E ≥ 5 forces wide tail bins, and with raw-data estimates the true df lies between $k-1-m$ and $k-1$ (Chernoff–Lehmann). Use χ² when the data are already grouped or discrete. Otherwise prefer:

| Tool | Best for |
|---|---|
| Shapiro–Wilk | normality (most powerful) |
| Anderson–Darling | any distribution, sensitive in the tails |
| Kolmogorov–Smirnov | a fully specified distribution, or two samples |
| [[normal-quantile-plot]] | always look first: shows *how* the fit fails ([[assessing-normality]]) |

## In ML

**Data and label drift**: comparing the category counts in production (predicted classes, a categorical feature) with the training proportions is a goodness-of-fit test with $E_i = n\,p_i^{\text{train}}$. Monitoring tools use exactly this. With millions of rows, though, every tiny shift becomes "significant", so report an effect size (such as Cramér's V or PSI) as well.

**Checking a model's distributional assumptions**: binning count data and testing it against a fitted [[poisson-distribution]] checks whether Poisson regression is reasonable. If a parameter is estimated from the data, subtract one more df for each parameter.

**Data forensics**: the last-digit check and Benford's-law tests find fabricated or self-reported data. Use them to audit a dataset before you trust it.

## Exercises

**Basic**: A die is rolled 60 times: 8, 12, 9, 11, 6, 14. Test whether it is fair at α = 0.05 (df = 5, critical value 11.071).

**Intermediate**: For the k = 2 case, show algebraically that the χ² test and the two-tailed [[one-proportion-z-test]] give the same P-value. Why does a two-tailed z-test become a right-tailed χ² test?

**Advanced**: The fit looks *too* good: χ² ≈ 0.4 with df = 9. What does the left tail tell you (consider Mendel's pea data)? Separately, simulate the test with E = 1 per cell. What happens to the real Type I error rate, and why?
