---
tags:
  - status/seed
  - probability
related:
  - "[[rank-transformation]]"
  - "[[exact-binomial-test]]"
  - "[[binomial-distribution]]"
  - "[[normal-approximation-to-binomial]]"
  - "[[continuity-correction]]"
  - "[[one-proportion-z-test]]"
  - "[[measures-of-center]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[one-tailed-vs-two-tailed-tests]]"
  - "[[paired-t-test]]"
  - "[[wilcoxon-signed-ranks-test]]"
  - "[[statistical-significance]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §13-2 (Prueba del signo; Figura 13-1, Tabla 13-3, Ejemplos 1 a 4, fundamentos del estadístico z)"
---

> **TL;DR**: Turn each observation into a + or a −, drop the zeros, and ask whether one sign is too rare to be a fair coin. The sign test is the [[exact-binomial-test]] with p = 0.5. It needs nothing but a random sample, at the cost of ignoring every magnitude (efficiency 0.63).

---

## Intuition

If two things are really the same, each comparison is a coin flip: "September heavier" is as likely as "April heavier". Ten flips that give 7 tails and 2 heads are a bit lopsided, but not enough to call the coin rigged. The sign test keeps only the direction of each comparison, not the size, so it makes no assumption about the population's shape. That is also its weakness: a 0.1 kg gain counts the same as a 10 kg gain.

## Mechanics

**Three uses, one coin.** Each turns the data into signs whose H0 is "+ and − are equally likely".

| Use                                                    | Sign of each value                     | H0                            | Triola example                                                    |
| ------------------------------------------------------ | -------------------------------------- | ----------------------------- | ----------------------------------------------------------------- |
| **Paired data** ([[independent-vs-dependent-samples]]) | sign of x₁ − x₂; drop pairs with d = 0 | median of the differences = 0 | Ex. 2, weights (Table 13-3): 2 +, 7 −, 1 zero, so n = 9 and x = 2 |
| **Nominal data, two categories** (a proportion)        | + for one category, − for the other    | p = 0.5                       | Ex. 3, XSORT: 668 girls (+), 58 boys (−)                          |
| **Median of one population**                           | sign of x − claimed median; drop ties  | median = M₀                   | Ex. 4, temperatures: 23 +, 68 −, 15 ties at 98.6 °F, so n = 91    |

The sign test handles only **p = 0.5**. For a claim like p = 0.3, use the [[one-proportion-z-test]] or the [[exact-binomial-test]] directly. Half of a population lies below its median, which is why the median version is a p = 0.5 test. It tests the **median**, not the mean ([[measures-of-center]]).

**Notation and statistic.** n = number of + and − signs (zeros excluded). x = count of the **less frequent** sign. Under H0, X ~ Bin(n, 1/2) ([[binomial-distribution]]).

- **n ≤ 25**: compare x, the **smaller of the two sign counts** (2 in Ex. 2, the smaller of 2 + and 7 −), with Table A-7 and reject if **x ≤ critical value**. The table value is the largest c with P(X ≤ c) ≤ α (two-tailed: ≤ α/2). For n = 9: P(X ≤ 1) = 0.0195 ≤ 0.025 but P(X ≤ 2) = 0.090, so c = 1.
- **n > 25**: [[normal-approximation-to-binomial]] with μ = n/2 and σ = √(n/4) = √n/2. Using x + 0.5 ([[continuity-correction]]) moves the smaller count toward the center, which is conservative:
$$z=\frac{(x+0.5)-n/2}{\sqrt n/2}$$
- Because x is always the *smaller* count, z ≤ 0, and every one-tailed test is treated as **left-tailed**.

**Procedure (Figure 13-1).** Assign signs and drop zeros → n, x → **do the data contradict H1?** If they do, stop and fail to reject. Otherwise use n ≤ 25 → Table A-7 or n > 25 → z with Table A-2, and reject if the statistic ≤ the critical value. The contradiction check matters: 58 boys out of 726 is hugely significant, but it **cannot** support H1: p(boy) > 0.5, because 58/726 = 0.08 points the other way. Significance must be in the direction of H1 ([[one-tailed-vs-two-tailed-tests]]).

**Worked results.**
- **Weights (Ex. 2):** x = 2 is greater than c = 1, so fail to reject (exact P = 0.180). The [[paired-t-test]] on the same 10 pairs gives t = −2.53 and P = 0.032, so it rejects. The magnitudes (+8 kg, +5 kg) carry the evidence that the signs throw away.
- **XSORT (Ex. 3):** z = (58.5 − 363) / 13.47 = **−22.60** < −1.645, so reject. XSORT raises the chance of a girl.
- **Temperatures (Ex. 4):** z = (23.5 − 45.5) / 4.77 = **−4.61**, P ≈ 0.000002, so the median is below 98.6 °F. The t test on the same data gives t = −6.61 and P ≈ 8 × 10⁻¹⁰. Both reject, but the sign test is less sensitive.

```python
import numpy as np
from scipy import stats
sep = np.array([67, 53, 64, 74, 67, 70, 55, 74, 62, 57])
apr = np.array([66, 52, 68, 77, 67, 71, 60, 82, 65, 58])
d = sep - apr
d = d[d != 0]                                         # drop the tie (67, 67)
n, x = len(d), min((d > 0).sum(), (d < 0).sum())      # n = 9, x = 2 (two + signs)
p_exact = 2 * stats.binom.cdf(x, n, 0.5)              # 0.180: two-tailed, from Bin(9, 1/2)
crit = max(c for c in range(n) if 2 * stats.binom.cdf(c, n, 0.5) <= 0.05)  # 1 = Table A-7
print(x <= crit, p_exact, stats.binomtest(x, n, 0.5).pvalue)  # False 0.180 0.180: fail to reject
print(stats.ttest_rel(sep, apr))                      # t = -2.53, P = 0.032: the t test rejects
z = lambda x, n: ((x + 0.5) - n / 2) / (np.sqrt(n) / 2)
print(z(58, 726), z(23, 91), stats.norm.cdf(z(23, 91)))  # -22.60, -4.61, P = 2.0e-06
```

## In ML

**Comparing two models across datasets.** Count the datasets on which model A beats model B. Under "equally good" that count is Bin(N, 1/2). Demšar (2006) recommends this sign test as the simplest valid comparison, since accuracies on different datasets aren't on a common scale. Wilcoxon ([[wilcoxon-signed-ranks-test]]) is more powerful.

**Pairwise preference evals.** In LLM A/B evals, judges or humans pick "A better" or "B better" for each prompt. Dropping ties and testing the wins with a sign test is exactly Ex. 3's structure.

**Robust regression checks.** The median of the residuals should be 0. A sign test on the residuals works even with heavy tails that break a t test on their mean.

## Exercises

**Basic**: 20 users rate a new UI against the old one: 14 prefer the new, 4 the old, 2 have no preference. Test H1: the new UI is preferred at α = 0.05 with Table A-7 (n = 18) or the exact binomial.

**Intermediate**: Show that with n = 9 and α = 0.05 two-tailed, the actual Type I error rate of "reject if x ≤ 1" is 0.039, not 0.05. Why can't a discrete test hit α exactly?

**Advanced**: Run Ex. 3 with z but without the 0.5 correction, then with the exact binomial P. Explain why "x + 0.5" is conservative only because x is the smaller count. What would happen if you used the larger count?
