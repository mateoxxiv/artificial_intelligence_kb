---
tags:
  - status/seed
  - probability
related:
  - "[[percentiles]]"
  - "[[data-types-and-levels-of-measurement]]"
  - "[[linear-correlation-coefficient]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[choosing-a-hypothesis-test]]"
  - "[[sign-test]]"
  - "[[wilcoxon-signed-ranks-test]]"
  - "[[wilcoxon-rank-sum-test]]"
  - "[[kruskal-wallis-test]]"
  - "[[spearman-rank-correlation]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §13-1 (Repaso y preámbulo: ventajas y desventajas de los métodos no paramétricos, Tabla 13-2 de eficiencia, Rangos, Ejemplo 1 de rangos empatados)"
---

> **TL;DR**: Replace each value with its position in the sorted list (1, 2, …, n), giving tied values the **mean** of the positions they occupy. Under H0 the ranks are just a shuffle of 1…n whatever the population's shape, which is what makes rank tests distribution-free.

---

## Intuition

A race result says who came 1st, 2nd and 3rd, not by how many seconds. Ranking throws away the distances and keeps only the order. That is a loss: Triola's first disadvantage of nonparametric methods is that they "waste information". It also buys two things. An outlier can only be "last"; it can't be 100× bigger than everything else. And the ranks of *any* continuous population look the same, so a test built on them needs no normality. Parametric tests assume a population shape (normal, with μ and σ). **Nonparametric** (distribution-free) tests do not, and §13-3 to §13-6 all run on ranks.

## Mechanics

**Definition.** Sort the data. The rank of a value is its position in that sorted list. **Ties**: give each tied value the mean of the positions the group occupies. Example 1: 4, 5, 5, 5, 10, 11, 12, 12 holds positions 1 to 8. The three 5s occupy positions 2, 3 and 4, so each gets 3. The two 12s occupy 7 and 8, so each gets 7.5. Ranks: **1, 3, 3, 3, 5, 6, 7.5, 7.5**.

**Why ranks are distribution-free.** If all n values come from the same continuous population, every ordering is equally likely. The ranks are then a uniformly random permutation of 1, …, n, *whatever the population looks like*. So any statistic built from ranks, like a sum of ranks in one group, has a null distribution that depends only on the sample sizes and can be tabulated once for every population.

**The moments every rank test uses.** From $\sum_{i=1}^n i=\frac{n(n+1)}{2}$ and $\sum i^2=\frac{n(n+1)(2n+1)}{6}$, one rank R drawn at random has
$$E[R]=\frac{n+1}{2},\qquad \operatorname{Var}(R)=\frac{(n+1)(2n+1)}{6}-\frac{(n+1)^2}{4}=\frac{n^2-1}{12}.$$
These give the mean and standard error of the z statistics in §13-3 to §13-5. Mean ranks keep the total at n(n + 1)/2 (36 for n = 8), but ties **shrink** the variance (4.94 vs. 5.25 in Example 1). That is why large-sample formulas have a tie correction.

| Property | Value / rule | Why it matters |
|---|---|---|
| Invariance | any increasing transform (log, √) leaves ranks unchanged | the test result does not depend on the scale |
| Outliers | the largest value gets rank n whether it is 9 or 9,000 | robust; Pearson r is not |
| Level of measurement | needs only ordering | works on ordinal data ([[data-types-and-levels-of-measurement]]) |
| Cost (Table 13-2, efficiency vs. the parametric test when the data *are* normal) | sign 0.63; Wilcoxon signed-ranks, rank-sum, Kruskal–Wallis 0.95; rank correlation 0.91; runs: no comparison | 0.91 means 100 observations do the work of 91. These values are the asymptotic relative efficiencies 2/π, 3/π and 9/π² |

```python
import numpy as np
from scipy import stats
x = np.array([4, 5, 5, 5, 10, 11, 12, 12])
# Manual: rank = position in sorted order; ties share the mean position
pos = np.empty(len(x)); pos[np.argsort(x, kind="stable")] = np.arange(1, len(x) + 1)
ranks = np.array([pos[x == v].mean() for v in x])  # [1, 3, 3, 3, 5, 6, 7.5, 7.5]
print(ranks, stats.rankdata(x))                    # SciPy default method="average" agrees
print(ranks.sum(), ranks.var(), (8**2 - 1) / 12)   # 36.0 = n(n+1)/2; 4.94 < 5.25: ties shrink variance
print(stats.rankdata(np.log(x)))                   # same ranks: a monotone transform changes nothing
# Outlier: make the 8th value of 1..8 into 800
y = np.arange(1, 9.0); y_out = y.copy(); y_out[-1] = 800
print(np.corrcoef(y, y_out)[0, 1], stats.spearmanr(y, y_out)[0])  # Pearson 0.583, Spearman 1.0
```

## In ML

**AUC is a rank statistic.** ROC-AUC equals the Mann–Whitney U of the scores divided by n₊·n₋ ([[wilcoxon-rank-sum-test]]): the probability that a random positive gets a higher score than a random negative. That is why AUC ignores calibration. Only the order of the scores matters.

**Rank-based feature transforms.** `QuantileTransformer` and Kaggle's "rank-gauss" replace values by their ranks (then map them to a normal), taming skew and outliers before linear models or neural nets. Spearman correlation ([[spearman-rank-correlation]]) screens features for *monotone* relationships that Pearson's [[linear-correlation-coefficient]] would underrate.

**Comparing models across datasets.** Accuracies on different datasets are not on a common scale, so Demšar (2006) ranks the models within each dataset and compares mean ranks (the Friedman test, then Nemenyi). This is the Kruskal–Wallis idea for repeated measures.

## Exercises

**Basic**: Rank 2, 7, 7, 3, 9, 7 by hand and check the sum equals n(n + 1)/2. (Answer: 1, 4, 4, 2, 6, 4.)

**Intermediate**: Derive Var(R) = (n² − 1)/12 for untied ranks. Then compute it for Example 1 with ties and explain why it is smaller.

**Advanced**: The sign test's efficiency is 2/π ≈ 0.637 while Wilcoxon's is 3/π ≈ 0.955. Both are used on paired differences. Which information does each one discard, and why does keeping the ranks of |d| recover almost everything that the t test uses?
