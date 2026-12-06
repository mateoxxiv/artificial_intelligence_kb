---
tags:
  - status/seed
  - probability
related:
  - "[[chi-squared-goodness-of-fit-test]]"
  - "[[chi-squared-distribution]]"
  - "[[multiplication-rule]]"
  - "[[conditional-probability]]"
  - "[[two-proportion-z-test]]"
  - "[[hypergeometric-distribution]]"
  - "[[continuity-correction]]"
  - "[[observational-study-vs-experiment]]"
  - "[[correlation-pitfalls]]"
  - "[[p-value]]"
  - "[[hypothesis-test-decision-methods]]"
  - "[[multiple-testing-problem]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §11-3 (Tablas de contingencia; Partes 1–2, Ejemplos 1–5, Tablas 11-1, 11-6, 11-7, 11-8, Figuras 11-5, 11-6, prueba exacta de Fisher)"
---

> **TL;DR** — To test whether two categorical variables are related, compare each cell of the contingency table with $E = (\text{row total})(\text{column total})/n$ using $\chi^2=\sum (O-E)^2/E$, df = (r − 1)(c − 1), right-tailed.

---

## Intuition

A contingency table cross-classifies each subject by two categorical variables, such as treatment group × infected. The question is whether knowing one variable tells you anything about the other. If the variables are independent, every column should have the same row proportions. Infection rates would look the same in every treatment group, apart from sampling noise. The test measures how far the table is from that "no relationship" table.

It is the [[chi-squared-goodness-of-fit-test]] applied to a two-way table. The "claimed distribution" is independence, built from the table's own margins.

## Mechanics

**Expected counts, derived**: under H0, the [[multiplication-rule]] for independent events gives P(row i and column j) = P(row i)·P(column j). Estimate each probability from the margins and multiply by n:
$$E_{ij} = n\cdot\frac{R_i}{n}\cdot\frac{C_j}{n} = \frac{R_i\,C_j}{n}$$

**df, derived**: there are rc cells, minus 1 because the counts add up to n, minus (r − 1) + (c − 1) estimated marginal probabilities. That leaves rc − 1 − (r − 1) − (c − 1) = (r − 1)(c − 1). This is the $k-1-m$ rule from goodness of fit. Equivalently, once the margins are fixed, only (r − 1)(c − 1) cells are free.

| Item | Rule | Note |
|---|---|---|
| H0 / H1 | independent / dependent | rejecting H0 shows association, not causation |
| Requirements | random data, counts, every **E ≥ 5** | no rule for O, no normality needed |
| Tail | right only | as in every Pearson χ² test |
| Homogeneity test | same formulas | separate samples with fixed group sizes; H0: equal proportions |
| 2×2 with E < 5 | Fisher's exact test | exact P from the [[hypergeometric-distribution]] |

**Independence vs. homogeneity**: the difference is the sampling design, not the math. For independence, one sample is classified by both variables. For homogeneity, separate samples are drawn from each population, with column totals fixed in advance (for example 800 vs. 400 interviews), and you test whether they share the same proportions.

**Worked examples** (verified):

| Data | χ² | df | Critical value / P | Decision |
|---|---|---|---|---|
| Echinacea, 2×3 (first-cell E = 178·103/207 = 88.570) | 2.925 | 2 | 5.991; P = 0.232 | fail to reject: infection looks independent of treatment |
| Nurse Gilbert's shifts × deaths, 2×2, α = 0.01 | 86.481 | 1 | P ≈ 1e-20 | reject: association (not proof of causation) |
| Interviewer gender × agreement, homogeneity | 6.529 | 1 | P = 0.011 | reject equal proportions |

For a 2×2 table, χ² = z² from the [[two-proportion-z-test]]. For the gender data, z = −2.555 and z² = 6.529.

```python
import numpy as np
from scipy import stats
from statsmodels.stats.contingency_tables import Table
O = np.array([[88, 48, 42], [15, 4, 10]])            # echinacea: infected? x treatment
# Manual: E = (row total)(column total)/n as an outer product
E = np.outer(O.sum(1), O.sum(0)) / O.sum()           # E[0,0] = 178*103/207 = 88.570
chi2 = ((O - E) ** 2 / E).sum()                      # 2.925
df = (O.shape[0] - 1) * (O.shape[1] - 1)             # (r-1)(c-1) = 2
p = stats.chi2.sf(chi2, df)                          # 0.232
# SciPy: chi2, p, df, E in one call
chi2_s, p_s, df_s, E_s = stats.chi2_contingency(O, correction=False)  # 2.925 0.232 2
# statsmodels: no Yates by default, plus per-cell detail scipy lacks
t = Table(O)
t.test_nominal_association().statistic               # 2.925
t.standardized_resids    # [[-0.23, 1.52, -1.25], [0.23, -1.52, 1.25]]: sign = direction
gender = np.array([[560, 308], [240, 92]])           # 2x2 trap: scipy's default Yates != Triola
stats.chi2_contingency(gender)[0]                    # 6.184 (Yates-corrected)
stats.chi2_contingency(gender, correction=False)[0]  # 6.529 (Triola)
stats.fisher_exact(gender).pvalue                    # 0.011, exact 2x2 alternative
```

## In ML

**Feature screening**: testing each categorical feature against the label (`SelectKBest(chi2)`) keeps the features associated with the target. A large n makes tiny associations significant, so rank features by an effect size such as Cramér's V, $\sqrt{\chi^2/(n(\min(r,c)-1))}$.

**Fairness audits**: a contingency table of predicted outcome × protected group checks whether outcome rates differ across groups. That is a homogeneity test of demographic parity.

**A/B/n tests**: comparing conversion counts across several variants is a 2×k homogeneity test. When it rejects, follow up with pairwise tests and correct for the [[multiple-testing-problem]].

## Exercises

**Basic**: Compute every E for the gender table from its margins and check them against Minitab's 578.67, 289.33, 221.33 and 110.67.

**Intermediate**: Show algebraically that for any 2×2 table, χ² equals z² from the pooled two-proportion test. Why is χ² right-tailed when z is two-tailed?

**Advanced**: The Gilbert test rejects H0 decisively, yet Triola says it couldn't be used as proof at trial. Name two non-causal explanations (for example, confounding by shift type) that would produce the same table.
