---
tags:
  - status/seed
  - probability
related:
  - "[[chi-squared-test-of-independence]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[exact-binomial-test]]"
  - "[[normal-approximation-to-binomial]]"
  - "[[continuity-correction]]"
  - "[[paired-t-test]]"
  - "[[chi-squared-distribution]]"
  - "[[two-proportion-z-test]]"
  - "[[concluding-hypothesis-tests-in-plain-language]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[choosing-a-hypothesis-test]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §11-4 (Prueba de McNemar para datos pareados; Tabla 11-9, Ejemplo 1, Tabla 11-10, pares discordantes)"
---

> **TL;DR** — For a 2×2 table of **paired** yes/no outcomes, ignore the pairs that agree and test whether the two kinds of disagreement (b and c) are equally common: $\chi^2 = (|b-c|-1)^2/(b+c)$, df = 1, right-tailed.

---

## Intuition

Each subject gives two results: left eye and right eye, protected hip and unprotected hip, or before and after. The [[chi-squared-test-of-independence]] needs independent observations, but the two results of one subject are not independent. A person prone to fractures is prone in both hips.

Subjects whose two results **agree** (cured by both, or fractured on neither side) say nothing about which treatment is better: both treatments gave the same result. All of the evidence is in the **discordant pairs**, where one treatment worked and the other didn't. If the treatments are equivalent, a discordant pair is equally likely to go either way, like a fair coin. McNemar's test asks whether that coin is fair.

## Mechanics

|                  | X: cured              | X: not cured          |
| ---------------- | --------------------- | --------------------- |
| **Y: cured**     | a (agree)             | **b** (only Y worked) |
| **Y: not cured** | **c** (only X worked) | d (agree)             |

The total number of **subjects** is a + b + c + d, not the number of eyes or hips.

**Derivation**: under H0, given n = b + c discordant pairs, b ~ Bin(n, ½). Using the [[normal-approximation-to-binomial]], $z = \dfrac{b - n/2}{\sqrt{n/4}} = \dfrac{b-c}{\sqrt{b+c}}$, so $z^2 = \dfrac{(b-c)^2}{b+c} \sim \chi^2_1$. Triola's −1 is a [[continuity-correction]]: b − c = 2b − n moves in steps of 2, so half a step is 1 (equivalently, 0.5 on b). Subtracting it from |b − c| before squaring gives Triola's formula:
$$\chi^2 = \frac{(|b-c|-1)^2}{b+c} \qquad \text{(uncorrected: } (b-c)^2/(b+c)\text{)}$$

| Item | Rule |
|---|---|
| H0 / H1 | b and c occur in the same proportion / in different proportions |
| Requirements | random sample, paired frequency counts, nominal data classified two ways, **b + c ≥ 10** |
| Tail, df | right only, df = 1 (Table A-4: 3.841 at α = 0.05) |
| Uses only | the discordant cells b and c; a and d drop out |
| Small b + c | exact binomial test on b with p = ½ ([[exact-binomial-test]]) |

**Hip protectors (Table 11-10)**: 309 no fracture on either side, 2 fractured on both, b = 10 fractured only on the unprotected side, c = 15 fractured only on the protected side. Then χ² = (|10 − 15| − 1)²/25 = **0.640** < 3.841, P = 0.424, so you fail to reject H0. The data do not show that protectors help. That is weaker than showing they don't help ([[concluding-hypothesis-tests-in-plain-language]]). The pasted text says the P-value "indica que se debe rechazar", which is a typo: P > 0.05 means *don't* reject.

```python
import numpy as np
from scipy import stats
from statsmodels.stats.contingency_tables import mcnemar
table = np.array([[309, 10], [15, 2]])               # hip protectors: [[a, b], [c, d]]
b, c = table[0, 1], table[1, 0]                      # only the discordant cells matter
# Manual: Triola's corrected statistic, chi2 with df = 1
chi2 = (abs(b - c) - 1) ** 2 / (b + c)               # 0.640
p = stats.chi2.sf(chi2, df=1)                        # 0.424
# SciPy: exact version, b ~ Bin(b + c, 1/2)
p_exact = stats.binomtest(b, n=b + c, p=0.5).pvalue  # 0.424
# statsmodels: default exact=True returns the binomial P and statistic = min(b, c) = 10
res = mcnemar(table, exact=False, correction=True)   # these flags reproduce Triola: 0.640, 0.424
```

## In ML

**Comparing two classifiers on one test set**: b = items only model A gets right and c = items only model B gets right. Dietterich (1998) recommends McNemar's test here. Two accuracies on the *same* items are paired, so the [[two-proportion-z-test]] is invalid ([[independent-vs-dependent-samples]]).

**Before/after evaluations**: did a prompt change, a fine-tune or a safety patch flip outputs from fail to pass more often than from pass to fail? Overall accuracy can stay the same while b and c are large, and that churn is worth reporting by itself.

**Why the agreements are ignored**: if two models share 9,000 correct answers, those items say nothing about which model is better. A large test set where the models disagree on only 20 items is a small experiment.

## Exercises

**Basic**: Before/after a campaign, 200 people answer "would buy" yes/no: 120 yes→yes, 30 no→yes, 15 yes→no, 35 no→no. Find b and c, compute χ² and decide at α = 0.05.

**Intermediate**: Show that without the −1, McNemar's χ² equals z² for the paired-proportion difference $\hat p_Y-\hat p_X=(b-c)/N$. Why do a and d not appear in the variance?

**Advanced**: Model A beats B on 6 items, B beats A on 1, and they agree on 9,993. Is b + c ≥ 10 satisfied? Run the exact binomial test instead and explain why a 6-to-1 split can still fail to be significant.
