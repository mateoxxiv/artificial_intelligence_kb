---
tags:
  - status/seed
  - probability
related:
  - "[[requirements-of-inference-procedures]]"
  - "[[distributions-in-triola]]"
  - "[[choosing-a-two-means-method]]"
  - "[[test-statistic]]"
  - "[[one-tailed-vs-two-tailed-tests]]"
  - "[[one-proportion-z-test]]"
  - "[[exact-binomial-test]]"
  - "[[one-mean-z-test]]"
  - "[[one-mean-t-test]]"
  - "[[chi-squared-test-for-variance]]"
  - "[[two-proportion-z-test]]"
  - "[[two-mean-t-test]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[paired-t-test]]"
  - "[[f-test-for-two-variances]]"
  - "[[correlation-hypothesis-test]]"
  - "[[multiple-regression]]"
  - "[[chi-squared-goodness-of-fit-test]]"
  - "[[chi-squared-test-of-independence]]"
  - "[[fishers-exact-test]]"
  - "[[chi-squared-distribution]]"
  - "[[student-t-distribution]]"
  - "[[f-distribution]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[one-way-anova]]"
domain: probability
sources:
  - "Triola, Estadística 11e, Ch. 8–12 (§8-3 to §8-6, §9-2 to §9-5, §10-2, §10-5, §11-2, §11-3, §12-2)"
---

> **TL;DR** — Pick the test from three questions: **what kind of data** (counts or measurements), **which parameter** (p, μ, σ, ρ, or a whole distribution), and **how many samples**. The answer fixes the statistic, and the statistic's distribution (z, t, χ², F, or an exact one) fixes the critical values.

---

## Intuition

Every test in Triola follows one script: a statistic that measures how far the data are from H0, plus the distribution that statistic follows when H0 is true. The tests differ only in *what* they measure. Proportions and means are centers, so their statistics are signed distances (z, t) that can be one- or two-tailed. Variances and fit are about squared discrepancies, so their statistics (χ², F) are non-negative and usually right-tailed. Read the question first, and the test follows.

## Mechanics

**One family**: all four distributions are built from standard normals Z, which is why the classic tests assume normal data or a large n.
$$\chi^2_k=\textstyle\sum_{i=1}^k Z_i^2,\qquad t_k=\dfrac{Z}{\sqrt{\chi^2_k/k}},\qquad F_{a,b}=\dfrac{\chi^2_a/a}{\chi^2_b/b},\qquad t_k^2=F_{1,k}$$

| Question (parameter) | Statistic | Distribution, df | Tails | Note |
|---|---|---|---|---|
| One proportion p | $(\hat p-p_0)/\sqrt{p_0q_0/n}$ | z | L / R / 2 | [[one-proportion-z-test]] |
| One p, np < 5 | count of successes x | binomial (exact) | L / R / 2 | [[exact-binomial-test]] |
| One mean μ, σ known | $(\bar x-\mu_0)/(\sigma/\sqrt n)$ | z | L / R / 2 | [[one-mean-z-test]] |
| One mean μ, σ unknown | $(\bar x-\mu_0)/(s/\sqrt n)$ | t, n − 1 | L / R / 2 | [[one-mean-t-test]] |
| One σ or σ² | $(n-1)s^2/\sigma_0^2$ | χ², n − 1 | L / R / 2 | [[chi-squared-test-for-variance]] |
| Two proportions | $(\hat p_1-\hat p_2)/\sqrt{\bar p\bar q(1/n_1+1/n_2)}$ | z | L / R / 2 | [[two-proportion-z-test]] |
| Two means, independent | $(\bar x_1-\bar x_2)/\sqrt{s_1^2/n_1+s_2^2/n_2}$ | t, Welch ν or min(n₁−1, n₂−1) | L / R / 2 | [[two-mean-t-test]] |
| Two means, σ₁ = σ₂ | uses pooled $s_p^2$ | t, n₁ + n₂ − 2 | L / R / 2 | [[pooled-two-mean-t-test]] |
| Two means, paired | $\bar d/(s_d/\sqrt n)$ | t, n − 1 (pairs) | L / R / 2 | [[paired-t-test]] |
| Median, paired median, or p = 0.5 (no normality) | x = less frequent sign | Bin(n, ½): Table A-7 if n ≤ 25, else z | L (one-tailed) / 2 | [[sign-test]] |
| Paired median or one median, using magnitudes (no normality) | T = smaller signed-rank sum | Table A-8 if n ≤ 30, else z | L (one-tailed) / 2 | [[wilcoxon-signed-ranks-test]] |
| Two independent medians (no normality, or ordinal data) | $z=(R-\mu_R)/\sigma_R$, R = rank sum of sample 1 | z (each n > 10) | L / R / 2 | [[wilcoxon-rank-sum-test]] |
| Three or more means | MS_tr / MS_err | F, (k − 1, N − k) | R | [[one-way-anova]] |
| Means across two factors | MS_effect / MS_err (interaction first) | F, (effect df, ab(n − 1)) | R | [[two-way-anova]] |
| Two variances | $s_1^2/s_2^2$, larger on top | F, (n₁ − 1, n₂ − 1) | R (α/2 if two-sided) | [[f-test-for-two-variances]] |
| Correlation ρ = 0 | $r\sqrt{(n-2)/(1-r^2)}$ | t, n − 2 | 2 (usually) | [[correlation-hypothesis-test]] |
| Regression, all β = 0 | MSR / MSE | F, (k, n − k − 1) | R | [[multiple-regression]] |
| Counts vs. claimed distribution | $\sum(O-E)^2/E$ | χ², k − 1 | R | [[chi-squared-goodness-of-fit-test]] |
| Two categorical variables / groups | $\sum(O-E)^2/E$ | χ², (r − 1)(c − 1) | R | [[chi-squared-test-of-independence]] |
| 2×2 table, some E < 5 | table itself | hypergeometric (exact) | R / 2 | [[fishers-exact-test]] |

**Decision path**: (1) Counts in categories → χ² for one or two variables (exact tests when E < 5). Yes/no outcomes in one or two groups → z for proportions. (2) Measurements → center (μ: z or t) or spread (σ: χ² for one sample, F for two). (3) Two samples → independent or paired ([[independent-vs-dependent-samples]]). (4) Relationship between two measurements → t for ρ, F for a whole regression. Before you trust the table above, check the requirements of the chosen row in [[requirements-of-inference-procedures]].

**scipy map**: `ttest_1samp`, `ttest_ind(equal_var=False)`, `ttest_rel`, `binomtest`, `chisquare`, `chi2_contingency(correction=False)`, `fisher_exact`, `pearsonr`. For a single variance or for F you compute the statistic by hand and use `stats.chi2` / `stats.f`. For proportions, use `statsmodels`' `proportions_ztest`.

## In ML

**Model comparison**: two models on the same test set give paired results. Use a paired t on per-example losses, or McNemar's test (an exact or χ² test on the 2×2 table of disagreements), not two independent-sample tests.

**Monitoring and drift**: categorical features or predicted classes → χ² goodness of fit against the training proportions. Numeric features → t for a mean shift and F (or Levene's test) for a spread change, adding KS for a whole-distribution shift.

**Feature screening and A/B tests**: χ² independence for a categorical feature × label. A two-proportion z test for conversion with two variants. χ² homogeneity for A/B/n.

## Exercises

**Basic**: Name the test, distribution and df for each case: (a) 25 bolts, is σ > 0.1 mm? (b) 500 voters × 4 regions × party choice; (c) before/after blood pressure for 12 patients.

**Intermediate**: Show $t_k^2=F_{1,k}$ from the definitions above. Then explain why a two-tailed t test equals a right-tailed F test.

**Advanced**: Which rows of the table survive non-normal data at large n, and which do not? Explain each answer by naming the CLT, or noting that it does not apply.
