---
tags:
  - status/seed
  - probability
related:
  - "[[one-way-anova]]"
  - "[[multiple-testing-problem]]"
  - "[[addition-rule]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[type-i-and-type-ii-errors]]"
  - "[[statistical-power]]"
  - "[[p-value]]"
  - "[[five-number-summary-and-boxplots]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §12-2 Parte 2 (Identificación de las medias diferentes; Prueba de comparación múltiple de Bonferroni; Ejemplo con Tabla 12-1 y resultados de SPSS)"
---

> **TL;DR** — After [[one-way-anova]] rejects "all means equal", test every pair with a t test that uses **MS(error)** and df = N − k. Then multiply each P-value by the number of pairs m = k(k − 1)/2, or equivalently test at α/m, so that the whole family of tests still has a false-alarm rate ≤ α.

---

## Intuition

ANOVA is a smoke alarm: it says there is a fire somewhere, but not in which room. Checking every room is a set of pairwise tests, and every extra check adds another chance of a false alarm ([[multiple-testing-problem]]). Bonferroni makes each check stricter, so that the total false-alarm budget across all of them stays at α.

## Mechanics

**Step 1: pairwise t with a shared variance.** Equal variances are already an ANOVA requirement, so the best estimate of σ² is MS(error), which pools all N values instead of only the two groups being compared:
$$t=\frac{\bar x_i-\bar x_j}{\sqrt{MS_{err}\left(\frac1{n_i}+\frac1{n_j}\right)}},\qquad df=N-k$$

**Step 2: adjust.** Either P_adj = min(1, m·P), or reject only when P < α/m (critical t at α/m).

**Why it works**, from the [[addition-rule]] (union bound): $P(\text{any false rejection})\le\sum_{i=1}^m P(\text{reject } H_{0i})=m\cdot\frac{\alpha}{m}=\alpha$. This holds for **any** dependence between the tests, which is why it is safe but conservative.

**Crash tests (k = 3, m = 3, MS_err = 19.889, df = 27)**: critical |t| at α/3 is 2.552, not 2.052.

| Pair | t | raw P | P × 3 | Decision |
|---|---|---|---|---|
| compact vs. midsize | 1.304 | 0.2034 | **0.610** | no difference |
| compact vs. large | 2.858 | 0.0081 | **0.024** | **differs** |
| midsize vs. large | 1.554 | 0.1318 | 0.395 | no difference |

Only compact vs. large differs. Note that "not significant" pairs do not prove that the means are equal ([[type-i-and-type-ii-errors]]).

| Option (Triola's list) | Idea |
|---|---|
| Informal | side-by-side [[five-number-summary-and-boxplots]], or non-overlapping CIs |
| Range tests (Duncan, SNK) | find subsets of means that do not differ from one another |
| Multiple comparisons (Bonferroni, Tukey, Scheffé, Dunnett, LSD) | pairwise tests adjusted for the number of tests |

```python
import numpy as np
from itertools import combinations
from scipy import stats
g = [np.array([44, 43, 44, 54, 38, 43, 42, 45, 44, 50]),  # compact
     np.array([41, 49, 43, 41, 47, 42, 37, 43, 44, 34]),  # midsize
     np.array([32, 37, 38, 45, 37, 33, 38, 45, 43, 42])]  # large
N, k = sum(map(len, g)), len(g); m = k * (k - 1) // 2
ms_err = sum(((s - s.mean()) ** 2).sum() for s in g) / (N - k)  # 19.889
for i, j in combinations(range(k), 2):
    se = np.sqrt(ms_err * (1 / len(g[i]) + 1 / len(g[j])))       # MS_err, not a per-pair s_p
    t = (g[i].mean() - g[j].mean()) / se
    p = 2 * stats.t.sf(abs(t), N - k)                           # df = N - k = 27
    print(i, j, round(t, 3), round(min(1, m * p), 3))           # 0.610, 0.024, 0.395
# Note: ttest_ind + multipletests(method="bonferroni") would pool only the 2 groups (df 18) and differ
```

## In ML

**Comparing many models**: after k models are evaluated, claiming "model 3 beats model 1" from one of m pairwise tests at α overstates the evidence. Bonferroni-adjusted P-values (`statsmodels` `multipletests`) are the minimal honest fix. Demšar (2006) recommends a Friedman test plus a post-hoc test for comparing classifiers across datasets.

**Conservative vs. powerful**: Bonferroni ignores the correlation between pairs, which share groups. Tukey's HSD (`pairwise_tukeyhsd`) uses that structure and gives P_adj = 0.021, 0.405 and 0.282 here: the same decision with less lost [[statistical-power]]. With hundreds of tests (features, genes), people switch to the false discovery rate (Benjamini–Hochberg).

## Exercises

**Basic**: With k = 5 groups and α = 0.05, how many pairs are there, and what per-test α does Bonferroni use?

**Intermediate**: A pair has raw P = 0.03 with k = 4. Is it significant after Bonferroni? Explain why MS(error) with df N − k gives more power than a separate pooled t for just that pair.

**Advanced**: Can ANOVA reject while *no* Bonferroni pair is significant? Construct or describe such a case, and explain it with the union bound and with what F actually tests (a contrast that is not a simple pair difference).
