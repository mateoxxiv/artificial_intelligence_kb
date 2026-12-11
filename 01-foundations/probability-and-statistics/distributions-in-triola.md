---
tags:
  - status/seed
  - probability
related:
  - "[[probability-distributions]]"
  - "[[choosing-a-hypothesis-test]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[sampling-distribution]]"
  - "[[central-limit-theorem]]"
  - "[[test-statistic]]"
domain: probability
sources:
  - "Triola, Estadística 11e, Ch. 5–13 (cross-chapter synthesis of every distribution the book uses; built from the vault's per-chapter notes)"
---

> **TL;DR**: Triola uses two families of distributions. **Data models** (Ch. 5–6) describe the raw observations. **Sampling distributions** of test statistics (Ch. 7–13) describe how a statistic varies under H0. To pick one, ask "what am I modeling: the data, or a statistic computed from them?"

---

## Intuition

A binomial describes **how many** girls are born, which is a model of the data. A t distribution describes **how far x̄ wanders from μ** when σ is estimated, which is a model of a statistic you computed. The first answers "what values can I observe?"; the second answers "how surprising is my test statistic?". The CLT and a few exact identities connect the two families.

## Mechanics

**A. Data models (Ch. 5–6)**

| Distribution | Recognize it when… | Triola use | Note |
|---|---|---|---|
| Binomial | n fixed, independent trials, 2 outcomes, constant p, counting successes | §5-3: births, survey yes/no; the sign test's null | [[binomial-distribution]] |
| Poisson | counting **rare** events in an interval of time or space | §5-5: earthquakes per year; approximation to the binomial (n large, p small) | [[poisson-distribution]], [[poisson-approximation-to-binomial]] |
| Hypergeometric | drawing **without replacement** from a small finite population | §5-4: lotteries, defective items in a batch; behind the rank-sum variance | [[hypergeometric-distribution]] |
| Uniform | continuous, every value in [a, b] equally likely | §6-2: probability = width × height; §13-4 Ex. 1 | [[uniform-distribution]] |
| Normal | continuous, symmetric, bell-shaped; or the target of the CLT | §6-2 to §6-6: heights, IQ; approximation to the binomial | [[normal-distribution]], [[standard-normal-distribution]] |

**B. Sampling distributions of test statistics (Ch. 7–13)**

| Distribution                | Recognize it when…                                                | Triola tests and intervals                                                                                                                 | Note                                  |
| --------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------- |
| z (standard normal)         | proportions, means with **σ known**, or any large-n approximation | [[one-proportion-z-test]], [[two-proportion-z-test]], [[one-mean-z-test]], CI for p; sign test (n > 25), both Wilcoxon z                   | [[standard-normal-distribution]]      |
| t, df = n − 1 (or Welch df) | means with **σ unknown** (estimated by s)                         | [[one-mean-t-test]], [[two-mean-t-test]], [[pooled-two-mean-t-test]], paired t, [[correlation-hypothesis-test]], CI for μ                  | [[student-t-distribution]]            |
| χ²                          | a **variance**, or observed vs. expected **counts**               | [[chi-squared-test-for-variance]], CI for σ², [[chi-squared-goodness-of-fit-test]], [[chi-squared-test-of-independence]], [[mcnemar-test]] | [[chi-squared-distribution]]          |
| F, two df                   | a **ratio** of two variance estimates                             | [[f-test-for-two-variances]], [[one-way-anova]], [[two-way-anova]]                                                                         | [[f-distribution]]                    |
| Binomial(n, ½)              | signs of differences, small n                                     | [[sign-test]] (Table A-7, n ≤ 25)                                                                                                          | [[exact-binomial-test]]               |
| Wilcoxon signed-rank        | signed ranks of paired differences, small n                       | [[wilcoxon-signed-ranks-test]] (Table A-8, n ≤ 30)                                                                                         | [[wilcoxon-signed-rank-distribution]] |
| Rank-sum (Mann–Whitney)     | the rank sum of one of two independent samples                    | [[wilcoxon-rank-sum-test]]; Triola uses only its z approximation                                                                           | [[rank-transformation]]               |

**How the families connect.** These identities explain why some tables agree with each other:

| Relationship | Consequence |
|---|---|
| Binomial → normal as n grows (np, nq ≥ 5) | the z tests for proportions and the sign test's z ([[normal-approximation-to-binomial]]) |
| Any population → normal x̄ ([[central-limit-theorem]]) | the "or n > 30" escape in the t and z requirements |
| t → z as df → ∞ | t critical values approach 1.96 for large samples |
| z² ~ χ²(1), and χ²(k) = a sum of k squared z's | χ² tests on counts are squared z's added up |
| t² ~ F(1, df) | ANOVA with k = 2 equals the pooled t test |
| F = (χ²₁/d₁)/(χ²₂/d₂) | why F needs two df and is right-tailed |

```python
import numpy as np
from scipy import stats
print(stats.t.ppf(0.975, [5, 30, 1000]), stats.norm.ppf(0.975))  # 2.571 2.042 1.962 -> 1.960
print(stats.norm.ppf(0.975)**2, stats.chi2.ppf(0.95, 1))         # 3.841 3.841: z^2 = chi2(1)
print(stats.t.ppf(0.975, 27)**2, stats.f.ppf(0.95, 1, 27))       # 4.210 4.210: t^2 = F(1, df)
```

## In ML

**Data models become likelihoods.** Binomial/Bernoulli gives cross-entropy, normal gives MSE, Poisson gives Poisson regression for counts. Choosing the data distribution is choosing the loss ([[probability-distributions]]).

**Sampling distributions become evaluation.** t, z and χ² are behind confidence intervals for metrics, A/B tests and feature screening (`f_classif` uses F, `chi2` uses χ²). The rank distributions are behind AUC and model comparisons across datasets.

## Exercises

**Basic**: For each, name the distribution: (a) number of defective chips when 5 are drawn from a box of 20; (b) emails per minute; (c) testing σ = 2 for a normal population.

**Intermediate**: Check numerically that z² = χ²(1) and t² = F(1, df) at α = 0.05. Why does squaring turn a two-tailed test into a right-tailed one?

**Advanced**: The sign test uses Binomial(n, ½), but the one-proportion z test approximates a Binomial(n, p₀). Explain when the two tests give the same answer, and why the sign test is restricted to p = ½.
