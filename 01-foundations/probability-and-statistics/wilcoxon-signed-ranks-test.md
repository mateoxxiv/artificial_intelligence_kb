---
tags:
  - status/seed
  - probability
related:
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

**Where the z comes from (n > 30).** The ranks sum to n(n + 1)/2 (45 here), so under H0 each side should get about n(n + 1)/4 (22.5). More precisely, rank i joins the + sum with probability ½, independently: T⁺ = Σ i·Bᵢ with Bᵢ ~ Bernoulli(½). So E = Σ i/2 = n(n + 1)/4 and Var = Σ i²/4 = n(n + 1)(2n + 1)/24:
$$z=\frac{T-\frac{n(n+1)}{4}}{\sqrt{\frac{n(n+1)(2n+1)}{24}}}$$
**The Wilcoxon signed-rank distribution (behind Table A-8).** Triola never names it. It is neither binomial (coin i adds i, not 1) nor normal (only approximately, for large n). Under H0 all 2ⁿ sign patterns are equally likely, so
$$P(T^+=s)=\frac{c_n(s)}{2^n},\qquad c_n(s)=c_{n-1}(s)+c_{n-1}(s-n),\quad c_0(0)=1,$$
where $c_n(s)$ counts the subsets of the ranks {1, …, n} that sum to s. The recursion says "rank n is either out of the + sum or in it". Equivalently, $c_n(s)$ is the coefficient of $x^s$ in $\prod_{i=1}^{n}(1+x^i)$. For n = 3, the subsets {}, {1}, {2}, {3}, {1,2}, {1,3}, {2,3}, {1,2,3} sum to 0, 1, 2, 3, 3, 4, 5, 6, so the counts for s = 0…6 are 1, 1, 1, 2, 1, 1, 1, out of 8.

| Shape feature | Value | Why |
|---|---|---|
| Support | s = 0, 1, …, n(n + 1)/2 | from all signs − to all signs + |
| Symmetry | about n(n + 1)/4 | flipping every sign turns T⁺ = s into n(n + 1)/2 − s |
| Mean, SD | n(n + 1)/4 and √(n(n + 1)(2n + 1)/24) | from T⁺ = Σ i·Bᵢ |
| Small n | a lumpy plateau. n = 4: counts 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1 | few patterns spread over many sums |
| Growing n | bell-shaped, tending to the normal (CLT for a sum of independent terms) | n = 10: 56 values, peak 0.039 at 27–28; P(T ≤ 8) is 0.0244 exact vs. 0.0264 normal |
| Ties | the exact pmf assumes **no** ties | mean ranks like 2.5 fall between support points, so the table is approximate then |

```python
import numpy as np
def wilcoxon_pmf(n):                                 # P(T+ = s), s = 0..n(n+1)/2
    c = np.zeros(n * (n + 1) // 2 + 1); c[0] = 1     # c_0: only the empty sum, 0
    for i in range(1, n + 1):
        c[i:] = c[i:] + c[:-i]                       # c_i(s) = c_{i-1}(s) + c_{i-1}(s - i)
    return c / 2**n
p = wilcoxon_pmf(10); cdf = np.cumsum(p)
print(np.allclose(p, p[::-1]), cdf[8])               # True (symmetric), 0.0244
print(max(np.where(cdf <= 0.025)[0]))                # 8 = Table A-8 for n = 10, two-tailed 0.05
```

Table A-8 lists the largest c with P(T ≤ c) ≤ α/2 from this pmf, or the value whose tail is closest to α/2. For n = 9, P(T ≤ 5) = 0.0195 and P(T ≤ 6) = 0.0273. A strict α/2 = 0.025 cutoff would be **5**. Triola's Table A-8 prints 6, so "reject if T ≤ 6" actually has α ≈ 0.055. T = 5 rejects under either rule.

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

**Intermediate**: Derive E[T⁺] = n(n + 1)/4 and Var(T⁺) = n(n + 1)(2n + 1)/24 from T⁺ = Σ i·Bᵢ. Then use z for Triola's temperature numbers.

**Advanced**: Why does the median test need the symmetry requirement when the sign test does not? Build a skewed population with median 0 where Wilcoxon rejects too often.
