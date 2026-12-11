---
tags:
  - status/seed
  - probability
related:
  - "[[binomial-distribution-requirements]]"
  - "[[central-limit-theorem]]"
  - "[[normal-approximation-to-binomial]]"
  - "[[assessing-normality]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[confidence-interval-for-proportion]]"
  - "[[confidence-interval-for-mean]]"
  - "[[confidence-interval-for-variance]]"
  - "[[one-proportion-z-test]]"
  - "[[one-mean-z-test]]"
  - "[[one-mean-t-test]]"
  - "[[chi-squared-test-for-variance]]"
  - "[[two-proportion-z-test]]"
  - "[[two-mean-t-test]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[choosing-a-two-means-method]]"
  - "[[f-test-for-two-variances]]"
  - "[[robust-tests-for-equal-variances]]"
  - "[[correlation-hypothesis-test]]"
  - "[[exact-binomial-test]]"
  - "[[paired-t-test]]"
  - "[[chi-squared-goodness-of-fit-test]]"
  - "[[chi-squared-test-of-independence]]"
  - "[[fishers-exact-test]]"
  - "[[one-way-anova]]"
domain: probability
sources:
  - "Triola, Estadística 11e, Ch. 6–12 (§6-6 conditions; Requisitos sections of §7-2 to §10-2, §9-4, §11-2, §11-3, §12-2)"
---

> **TL;DR** — Every Triola procedure needs a random sample. Beyond that, the requirements depend on the parameter: proportions need enough successes and failures, means need normality *or* large n (the CLT rescues them), variances need strict normality (nothing rescues them), and χ² count tests need every expected count E ≥ 5.

---

## Intuition

A test statistic is only useful if you know its distribution under H0. The requirements are exactly the conditions that make the textbook distribution (z, t, χ², F) correct. They come in three layers. **Design**: how the data were collected. Randomness and independence matter, and no formula can fix a bad sample. **Shape**: what the population looks like. **Size**: how much data you have, since a large n can sometimes replace a shape assumption. The question to ask is always: *what approximation am I relying on, and what makes it hold?*

## Mechanics

| Procedure | Design | Shape / size | Robust to non-normality? |
|---|---|---|---|
| Binomial → normal: [[normal-approximation-to-binomial]] | binomial conditions | np ≥ 5, nq ≥ 5 (two conditions, not npq) | n/a (counts) |
| p, small n: [[exact-binomial-test]] | SRS + binomial conditions | none: any n (the fallback when np < 5) | n/a |
| p: CI, [[one-proportion-z-test]] | SRS + binomial conditions | np ≥ 5, nq ≥ 5 (p̂ for the CI, claimed p₀ for the test) | n/a (counts) |
| p₁ − p₂: [[two-proportion-z-test]] | 2 independent SRS | ≥ 5 successes and ≥ 5 failures in each | n/a |
| μ: [[one-mean-z-test]] / [[one-mean-t-test]] | SRS (σ known / unknown) | normal **or** n > 30 | Yes (mild), not to outliers |
| μ₁ − μ₂: [[two-mean-t-test]] | 2 independent SRS | both normal **or** both n > 30 | Yes (mild) |
| [[pooled-two-mean-t-test]] | same as above + σ₁ = σ₂ | same | Yes, unless unequal n *and* unequal σ |
| μ₁ = … = μₖ: [[one-way-anova]] | k independent SRS, one factor | all ≈ normal (else [[kruskal-wallis-test]]), equal σ | Yes (mild); equal σ can vary up to 9× in variance with equal n (Box) |
| Median, paired median or p = 0.5: [[sign-test]] | SRS only | none (distribution-free); n > 25 for the z version | n/a (only signs are used) |
| Paired median or one median: [[wilcoxon-signed-ranks-test]] | SRS of pairs (or of values vs. a claimed median) | differences ≈ **symmetric**; no normality; n > 30 for the z version | Yes to outliers (ranks); not to strong skew |
| Two independent medians: [[wilcoxon-rank-sum-test]] | 2 independent SRS, **each n > 10** (else exact tables) | none (distribution-free); ordinal data allowed | Yes to outliers; reads as a median test only if both shapes are alike |
| Row, column and interaction effects: [[two-way-anova]] | independent SRS, two factors, **balanced** (equal n per cell) | each cell ≈ normal, equal σ | Yes (mild); with n = 1 per cell, no interaction must be assumed |
| μ_d: [[paired-t-test]] | SRS of matched pairs (dependent samples) | differences normal **or** pairs n > 30 | Yes (mild) |
| σ: [[chi-squared-test-for-variance]] | SRS | **strictly** normal, any n | **No** |
| σ₁/σ₂: [[f-test-for-two-variances]] | 2 independent SRS | **both strictly** normal | **No** |
| ρ: [[correlation-hypothesis-test]] | SRS of paired data | bivariate normal, linear, outliers checked | Moderately |
| β₀, β₁: [[regression-requirements]] | SRS of paired data | for each x: normal y, equal SD, means on one line | Yes for normality and equal SD; no for linearity, independence |
| Fit: [[chi-squared-goodness-of-fit-test]] | random sample, frequency counts | every **E ≥ 5** (no rule for O) | n/a (counts) |
| Independence / homogeneity: [[chi-squared-test-of-independence]] | one random sample (independence) or fixed-size independent samples (homogeneity) | every **E ≥ 5**; a 2×2 table with E < 5 → [[fishers-exact-test]] | n/a (counts) |

**Why proportions need np ≥ 5.** x is binomial. The z statistic treats it as normal, and that is only accurate when the distribution is not piled against 0 or n ([[normal-approximation-to-binomial]]). The test uses p₀ because the H0 distribution is the one being approximated.

**Why means are robust.** Var(x̄) = σ²/n holds for any population, and by the [[central-limit-theorem]] x̄ becomes approximately normal as n grows. The shape assumption is only needed when n is too small for the CLT to take over.

**Why variances are not.** For any population,
$$\operatorname{Var}(s^2) = \sigma^4\left(\frac{2}{n-1} + \frac{\kappa}{n}\right),$$
where κ is the excess kurtosis (κ = 0 for normal data). The χ² and F tables assume κ = 0. With heavy tails, s² varies more than the table expects, and a larger n does not remove that mismatch. It only shrinks both sides proportionally, so the ratio of true to assumed variance stays at 1 + (n−1)κ/(2n) → 1 + κ/2.

```python
# Type I error at nominal 0.05: exponential data (kurtosis 6), n = 40, 20 000 runs
import numpy as np; from scipy import stats
rng = np.random.default_rng(0); n = 40
x = rng.exponential(1.0, (20000, n))                 # true mu = 1, sigma = 1
t = (x.mean(1) - 1) / (x.std(1, ddof=1) / np.sqrt(n))
print(np.mean(np.abs(t) > stats.t.ppf(0.975, n-1)))  # 0.071: close to 0.05 (CLT)
chi = (n-1) * x.var(1, ddof=1)
lo, hi = stats.chi2.ppf([0.025, 0.975], n-1)
print(np.mean((chi < lo) | (chi > hi)))              # 0.298: six times too many
```

**When requirements fail**: use a nonparametric test, the bootstrap, or [[robust-tests-for-equal-variances]]. If the data are paired, switch to a paired method ([[independent-vs-dependent-samples]]).

## In ML

**Comparing models** — two accuracies measured on the *same* test set are paired, not independent, so the [[two-proportion-z-test]] is invalid there. Use McNemar's test instead. Cross-validation folds share training data, which breaks independence and makes naive t-tests on fold scores overconfident.

**A/B tests on heavy-tailed metrics** — revenue per user is highly skewed. A t-test on means is still fine at large n (CLT). A test on variance or tail spread is not.

**Regression diagnostics** — OLS inference inherits these requirements: normal residuals for small n, constant variance (the pooled-t assumption), and independent observations. Heteroskedasticity-robust standard errors are the regression version of switching from the pooled test to Welch's.

## Exercises

**Basic** — n = 25, 3 successes, H0: p = 0.2. Check the requirements for the [[one-proportion-z-test]]. Which one fails?

**Intermediate** — n = 18, a skewed histogram with one outlier. You want both a CI for μ and a CI for σ. Which is safer to report, and why does n = 200 help one but not the other?

**Advanced** — Using the Var(s²) formula, compute the ratio of true to χ²-assumed variance of s² for exponential data (κ = 6) as n → ∞. Then explain why the simulated Type I error stays well above 0.05 at any n.
