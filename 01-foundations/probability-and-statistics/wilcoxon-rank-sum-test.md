---
tags:
  - status/seed
  - probability
related:
  - "[[rank-transformation]]"
  - "[[wilcoxon-signed-ranks-test]]"
  - "[[two-mean-t-test]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[hypergeometric-distribution]]"
  - "[[data-types-and-levels-of-measurement]]"
  - "[[kruskal-wallis-test]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[choosing-a-hypothesis-test]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §13-4 (Prueba de la suma de rangos de Wilcoxon para dos muestras independientes; Tabla 13-5, Ejemplo 1, Ejercicio 1)"
---

> **TL;DR**: Pool two **independent** samples, rank everything together, and add up the ranks of sample 1. If the populations are the same, that sum R should be near n₁(N + 1)/2. A z far from 0 means one sample holds too many of the high (or low) ranks. It is the same test as Mann–Whitney U, and U/(n₁n₂) is exactly ROC-AUC.

---

## Intuition

Line up 25 cars by stopping distance without looking at which group each came from. If 4- and 6-cylinder cars stop the same way, the two groups should be **mixed** along the line, so each group's share of the ranks matches its share of the cars. If one group crowds the front of the line, its rank sum is unusually small. Unlike the [[wilcoxon-signed-ranks-test]], nothing is paired: the samples are [[independent-vs-dependent-samples|independent]], and the ranking runs over the **combined** data. Triola's mnemonic: **ISR**, "**I**ndependiente: **S**uma de **R**angos".

**Tiny example: why a rank sum is a test about medians.** Put A = 1, 2, 3 and B = 4, 5, 6 in one line and rank them. A gets ranks 1, 2, 3, so R_A = 6. If A and B were the same, they would be mixed and each would get about half of the total 1 + … + 6 = 21, so R_A ≈ 10.5 = μ_R = n₁(N + 1)/2.

| Line | R_A | Reading |
|---|---|---|
| A A A B B B | **6**, far below 10.5 | A sits at the bottom, so A's middle value is lower: different medians |
| A B B A A B | **10**, close to 10.5 | the groups interleave, so their middles are similar: no difference |

Now change B to 4, 5, **1000**. The line is still A A A B B B, so R_A is still 6. B's **mean** jumps from 5 to 336, but its **median** stays 5. The rank sum moves with the median and ignores the mean, because both ranks and the median depend only on **order**. z only measures how far R is from 10.5 in SD units. (This holds when both groups have a similar shape. Otherwise a rejection only says that one group tends to have bigger values.)

## Mechanics

**Hypotheses.** H0: the two populations have equal medians. H1: different medians (or greater / less for one tail). Formally the test checks "same distribution". It reads as a median test only when the two shapes are alike.

**Requirements.** Two independent SRSs, **each with n > 10** (for the normal approximation; smaller samples need exact tables). No normality needed, and it works on **ordinal** data ([[data-types-and-levels-of-measurement]]).

**Procedure.** (1) Combine the samples and rank all N = n₁ + n₂ values, ties getting the mean rank ([[rank-transformation]]). (2) R = sum of the ranks of either sample, called sample 1. (3) Compute z and compare it with Table A-2.
$$\mu_R=\frac{n_1(N+1)}{2},\qquad \sigma_R=\sqrt{\frac{n_1n_2(N+1)}{12}},\qquad z=\frac{R-\mu_R}{\sigma_R}$$

**Where μ_R and σ_R come from.** Under H0, sample 1's ranks are a random draw of n₁ of the ranks 1…N **without replacement**. One rank has mean (N + 1)/2 and variance (N² − 1)/12, so $E[R]=n_1(N+1)/2$. Drawing without replacement multiplies the variance by the finite-population factor (N − n₁)/(N − 1) = n₂/(N − 1), the same factor as in the [[hypergeometric-distribution]]:
$$\operatorname{Var}(R)=n_1\frac{N^2-1}{12}\cdot\frac{n_2}{N-1}=\frac{n_1n_2(N+1)}{12}$$

**Mann–Whitney U.** U₁ = R₁ − n₁(n₁ + 1)/2 counts the pairs (x from sample 1, y from sample 2) with x > y, ties counting ½. It is R shifted by a constant, so the test is identical. Dividing by n₁n₂ gives P(X > Y) + ½P(X = Y).

**Stopping distances (Table 13-5).** 4-cyl: n₁ = 13, R₁ = 180.5. 6-cyl: n₂ = 12, R₂ = 144.5 (check: 180.5 + 144.5 = 325 = 25·26/2).

| Quantity | Value |
|---|---|
| μ_R = 13·26/2 | 169 |
| σ_R = √(13·12·26/12) | 18.385 |
| z = (180.5 − 169)/18.385 | **0.63**, inside ±1.96, so fail to reject (P = 0.53) |
| Swap the samples (R = 144.5, μ_R = 156) | z = −0.63, same conclusion |
| U = 180.5 − 91 = 89.5, U/156 | 0.574: a 4-cyl car stops farther than a 6-cyl car 57% of the time, close to the 50% of H0 |

```python
import numpy as np
from scipy import stats
cyl4 = np.array([136, 146, 139, 131, 137, 144, 133, 144, 129, 144, 130, 140, 135])
cyl6 = np.array([131, 129, 127, 146, 155, 122, 143, 133, 128, 146, 139, 136])
n1, n2 = len(cyl4), len(cyl6); N = n1 + n2
ranks = stats.rankdata(np.concatenate([cyl4, cyl6]))  # step 1: rank the COMBINED data
R = ranks[:n1].sum()                                   # step 2: 180.5
mu, sd = n1 * (N + 1) / 2, np.sqrt(n1 * n2 * (N + 1) / 12)  # 169, 18.385
z = (R - mu) / sd                                      # step 3: 0.63
print(R, round(z, 2), 2 * stats.norm.sf(abs(z)))       # 180.5 0.63 0.53 -> fail to reject
print(stats.ranksums(cyl4, cyl6))                      # z 0.626, P 0.532: Triola's formula
U = R - n1 * (n1 + 1) / 2                              # 89.5
print(U, stats.mannwhitneyu(cyl4, cyl6).statistic, U / (n1 * n2))  # 89.5 89.5 0.574
```

**SciPy functions for the two Wilcoxon tests.**

| Function | Design | Returns | Use it for |
|---|---|---|---|
| `stats.ranksums(x, y)` | independent | z, P (0.626, 0.532) | **matching Triola**: the same z formula, no corrections |
| `stats.mannwhitneyu(x, y)` | independent | U, P (89.5, 0.549) | real work: tie and continuity corrections, exact P for small samples, the U that AUC uses |
| `stats.wilcoxon(x, y)` | **paired** | T, P | the [[wilcoxon-signed-ranks-test]] only |

`wilcoxon` on two independent samples of equal length runs **without any warning** but answers the wrong question. On paired data the mistake goes the other way: Triola's student weights give P = 0.043 with `wilcoxon` but 0.623 with `mannwhitneyu`, because ignoring the pairing buries the within-student change under the between-student spread.

## In ML

**ROC-AUC is Mann–Whitney U.** With positives as sample 1 and model scores as the data, AUC = U/(n₊n₋): the probability that a random positive outscores a random negative. `roc_auc_score` on Table 13-5 (4-cyl as positives) gives 0.574, the same number. So AUC only depends on the **ranking** of scores, and its significance against 0.5 is this test.

**Comparing two independent groups of runs.** Accuracy from 10 seeds of model A vs. 10 seeds of model B, or latencies from two server builds: the groups are independent and often skewed. Rank-sum is a safer default than the [[two-mean-t-test]], and it loses little (efficiency 0.95).

**Drift detection.** Comparing a feature's values this week against a reference window is a two-sample question. A rank-sum test (or its AUC form) flags a shift without assuming normal data.

## Exercises

**Basic**: Triola Ex. 1: two samples of 12 uniform integers from 1–1000 (STATDISK vs. TI). Which test should **not** be used, t or rank-sum, and why? (`mannwhitneyu` gives P = 0.089 here.)

**Intermediate**: Derive μ_R and σ_R from "a random subset of n₁ ranks without replacement". Then show that using sample 2 as "sample 1" gives z with the opposite sign and the same |z|.

**Advanced**: Build two populations with **equal medians** but different shapes (e.g., one symmetric, one skewed) where the rank-sum test rejects often. What does the test really compare?
