---
tags:
  - status/seed
  - probability
related:
  - "[[wilcoxon-signed-rank-distribution]]"
  - "[[rank-transformation]]"
  - "[[sign-test]]"
  - "[[paired-t-test]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[measures-of-center]]"
  - "[[one-mean-t-test]]"
  - "[[normal-approximation-to-binomial]]"
  - "[[wilcoxon-rank-sum-test]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[choosing-a-hypothesis-test]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §13-3 (Prueba de rangos con signo de Wilcoxon para datos pareados; procedimiento de 8 pasos, Tabla 13-4, Ejemplos 1 y 2, Fundamentos)"
---

> **TL;DR**: Rank the absolute paired differences, put each difference's sign back on its rank, and compare the + and − rank sums. Under H0 (median difference = 0) they should split n(n + 1)/2 roughly in half. Unlike the [[sign-test]], big differences count more.

---

## Intuition

The [[sign-test]] counts only who won each pair. Wilcoxon also asks **by how much**, using ranks instead of raw sizes so that one huge difference can't dominate. If April and September weights were really the same, gains and losses would be equally likely at every size, so the ranks 1…n would land on the + and − sides like fair coin flips. Instead, the 7 losses hold the big ranks (9, 8, 7) and the 2 gains hold only small ones (2.5, 2.5). That lopsided split of **rank mass** is the evidence.

## Mechanics

**Two uses.** (1) Paired data: H0 is that the differences have median 0 ([[independent-vs-dependent-samples]]). (2) One population median: H0 is median = M₀. Use d = x − M₀ and the same procedure ([[measures-of-center]]).

**Requirements.** The pairs are an SRS. The distribution of the differences is approximately **symmetric** (mirror-image histogram). Normality is **not** required. Symmetry is what makes the median testable here: around a center of 0, a + at any size is as likely as a −.

**The 8-step procedure (Table 13-4, weights).**

| Step | Action | Weights example |
|---|---|---|
| 1 | d = first − second; **discard d = 0** | d = 1, 1, −4, −3, ~~0~~, −1, −5, −8, −3, −1 |
| 2 | Rank \|d\|, ties get the mean rank ([[rank-transformation]]) | the four \|d\| = 1 share ranks 1–4, so each gets 2.5 |
| 3 | Attach the sign of d to each rank | 2.5, 2.5, −7, −5.5, −2.5, −8, −9, −5.5, −2.5 |
| 4 | Sum the + ranks, and take the absolute value of the − sum | 5 and 40 |
| 5 | **T = the smaller sum** | T = 5 |
| 6 | n = number of nonzero d | n = 9 |
| 7 | n ≤ 30: T with Table A-8. n > 30: z (below) | critical value 6 (α = 0.05, two-tailed) |
| 8 | Reject if **T ≤ critical value**; one-tailed tests treated as left-tailed, as in the [[sign-test]] | 5 ≤ 6, so reject: students gained weight |

**Decision rule (step 7).** The ranks sum to n(n + 1)/2 (45 here), so under H0 each side should get about n(n + 1)/4 (22.5). The further T falls below that, the stronger the evidence.
- **n ≤ 30**: Table A-8, which tabulates the [[wilcoxon-signed-rank-distribution]]. Reject if T ≤ the critical value.
- **n > 30**: that distribution is close to normal, with the mean and SD derived in the distribution note:
$$z=\frac{T-\frac{n(n+1)}{4}}{\sqrt{\frac{n(n+1)(2n+1)}{24}}}$$
For n = 9 Triola's Table A-8 prints 6. The exact strict cutoff is 5, so "reject if T ≤ 6" has α ≈ 0.055 ([[wilcoxon-signed-rank-distribution]]). T = 5 rejects under either rule.

**Same data, three tests (weights).** Sign test: P = 0.180, fail to reject. **Wilcoxon: P = 0.043, reject.** Paired t: P = 0.032, reject. Ranks recover most of the magnitude information that the signs discard (efficiency 0.95 vs. 0.63, the asymptotic values 3/π and 2/π).

**Temperatures (Ex. 2, median < 98.6 °F).** n = 106 − 15 ties = 91, so use z. T = 661 against a mean of 2093 and an SD of 252.7 gives **z = −5.67**, P ≈ 0. Reject, the same conclusion as the sign test.

```python
import numpy as np
from scipy import stats
sep = np.array([67, 53, 64, 74, 67, 70, 55, 74, 62, 57])
apr = np.array([66, 52, 68, 77, 67, 71, 60, 82, 65, 58])
d = sep - apr
d = d[d != 0]                                    # step 1: drop the zero
r = stats.rankdata(np.abs(d))                    # step 2: rank |d|, ties -> mean rank
signed = np.sign(d) * r                          # step 3: [2.5, 2.5, -7, -5.5, -2.5, -8, -9, -5.5, -2.5]
t_pos, t_neg = r[d > 0].sum(), r[d < 0].sum()    # step 4: 5.0 and 40.0
T, n = min(t_pos, t_neg), len(d)                 # steps 5-6: T = 5, n = 9
print(T <= 6, stats.wilcoxon(sep, apr).pvalue)   # steps 7-8: True, P = 0.043 -> reject
z = (T - n*(n+1)/4) / np.sqrt(n*(n+1)*(2*n+1)/24)
print(round(z, 2))                               # -2.07 (only for n > 30; shown for the formula)
```

## In ML

**Comparing two models across datasets.** Demšar (2006) makes the Wilcoxon signed-rank test the default for "is model A better than B over N datasets?". It uses the size of each per-dataset gap (unlike the sign test), but in ranks, so one dataset with a huge gap can't decide the result alone (unlike the paired t).

**Paired evaluation on the same items.** Two models scored on the same prompts, folds or images give paired differences. Per-item metrics are often skewed or bounded (BLEU, latency, 0–10 judge scores), so Wilcoxon is a safer default than the paired t.

**Before/after monitoring.** A model update evaluated on the same users or queries is paired data. Wilcoxon on the per-unit differences tests "did the metric shift?" without assuming normal deltas.

## Exercises

**Basic**: Differences 3, −1, 4, −2, 5, 6. Compute the signed ranks, T⁺, T⁻ and T, and check that T⁺ + T⁻ = n(n + 1)/2.

**Intermediate**: One-median use: test H0 median = 50 for 41, 56, 62, 38, 70, 65, 59, 68 at α = 0.05, two-tailed. Find d, the ties, T and n, and decide with Table A-8. (Answer: T = 7, n = 8, critical value 4, so fail to reject.)

**Advanced**: Why does the median test need the symmetry requirement when the sign test does not? Build a skewed population with median 0 where Wilcoxon rejects too often.
