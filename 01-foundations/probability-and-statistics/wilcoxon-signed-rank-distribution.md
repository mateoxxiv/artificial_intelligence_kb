---
tags:
  - status/seed
  - probability
related:
  - "[[wilcoxon-signed-ranks-test]]"
  - "[[rank-transformation]]"
  - "[[binomial-distribution]]"
  - "[[sign-test]]"
  - "[[central-limit-theorem]]"
  - "[[normal-approximation-to-binomial]]"
  - "[[critical-values-and-z-alpha]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §13-3 (Tabla A-8 and the z formula for n > 30; Triola gives neither the name nor the derivation)"
  - "Conover, Practical Nonparametric Statistics, 3rd ed., §5.7 and Table A12"
---

> **TL;DR**: Under H0, each rank i joins the + sum on a fair coin flip, so T⁺ = Σ i·Bᵢ. Its distribution has no closed form. You **count** the subsets of {1, …, n} that sum to s with a one-line recursion. It is symmetric about n(n + 1)/4 and becomes normal as n grows. Table A-8 is this distribution, tabulated.

---

## Intuition

The [[sign-test]] flips n coins and **counts** heads, which gives the [[binomial-distribution]]. The Wilcoxon test flips the same coins, but coin i is worth **i points**. Flipping heads on coin 9 adds 9, on coin 1 only 1. The total T⁺ can be anything from 0 (all tails) to 1 + 2 + … + n (all heads). Many sign patterns reach middle totals and only one reaches each extreme, so the extremes are rare. That rarity is what Table A-8 measures. Triola prints the table but never names the distribution behind it, because before computers it could only be counted, not written as a formula.

**Tiny example: why the extremes are rare.** Take n = 3, so the ranks are 1, 2, 3. Each rank gets a + or − sign by a fair coin, which gives 2³ = 8 equally likely patterns. T⁺ adds up the ranks that got a +:

| Signs on ranks 1, 2, 3 | − − − | + − − | − + − | − − + | + + − | + − + | − + + | + + + |
|---|---|---|---|---|---|---|---|---|
| T⁺ | **0** | 1 | 2 | 3 | 3 | 4 | 5 | **6** |

Only one pattern (all −) gives T⁺ = 0, and only one (all +) gives 6. So each extreme has probability 1/8. The middle value 3 has two routes: rank 3 alone, or ranks 1 and 2 together. As n grows, the middle sums gain many routes, but each extreme keeps exactly one. For n = 10, T⁺ = 0 has probability 1/1024 ≈ 0.001, against 0.039 at the peak. The "n = 3 by hand" counts and the recursion in Mechanics do this counting for any n. With n = 3, even the most extreme result has a two-tailed P-value of 2/8 = 0.25, so no n = 3 sample can reject H0 at α = 0.05.

## Mechanics

**Model.** T⁺ = Σᵢ i·Bᵢ, with Bᵢ ~ Bernoulli(½) independent, for ranks without ties. All 2ⁿ sign patterns are equally likely.

**Mean and variance** (each term has E = i/2 and Var = i²/4, and independent variances add):
$$E[T^+]=\sum_{i=1}^n\frac i2=\frac{n(n+1)}{4},\qquad \operatorname{Var}(T^+)=\sum_{i=1}^n\frac{i^2}{4}=\frac{n(n+1)(2n+1)}{24}$$

**pmf.** $P(T^+=s)=c_n(s)/2^n$, where $c_n(s)$ = number of subsets of {1, …, n} summing to s. Rank n is either out of the subset or in it:
$$c_n(s)=c_{n-1}(s)+c_{n-1}(s-n),\qquad c_0(0)=1$$
Equivalently, $c_n(s)$ is the coefficient of $x^s$ in $\prod_{i=1}^n(1+x^i)$.

**n = 3 by hand.** The subsets {}, {1}, {2}, {3}, {1,2}, {1,3}, {2,3}, {1,2,3} sum to 0, 1, 2, 3, 3, 4, 5, 6. So the counts for s = 0…6 are **1, 1, 1, 2, 1, 1, 1**, out of 8.

| Shape feature | Value | Why |
|---|---|---|
| Support | s = 0, 1, …, n(n + 1)/2 | all signs − to all signs + |
| Symmetry | about n(n + 1)/4 | flipping every sign maps s to n(n + 1)/2 − s |
| Small n | lumpy plateau. n = 4: 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1 | few patterns spread over many sums |
| Large n | bell-shaped, tending to the normal ([[central-limit-theorem]] for a sum of independent terms) | n = 10: peak 0.039 at 27–28; P(T ≤ 8) is 0.0244 exact vs. 0.0264 normal |
| Ties | the exact pmf no longer applies | mean ranks such as 2.5 fall between support points |

**Critical values.** As with any discrete test, the left-tail critical value is the **largest c with P(T ≤ c) ≤ α/2** (two-tailed). A plain quantile `ppf` rounds the wrong way. Exact values at α = 0.05, two-tailed, against Triola's Table A-8:

| n | 5 | 6 | 8 | 9 | 10 | 20 | 30 |
|---|---|---|---|---|---|---|---|
| Exact, strict | none | 0 | 3 | 5 | 8 | 52 | 137 |
| Triola A-8 | * | 1 | 4 | 6 | 8 | 52 | 137 |

n = 5 has no critical value: even T = 0 has probability 1/32 = 0.031 > 0.025. For n = 6, 8 and 9, Triola prints the value whose tail is **closest** to α/2, so "reject if T ≤ 6" at n = 9 really has α ≈ 0.055.

```python
import numpy as np
def wilcoxon_pmf(n):                                 # P(T+ = s), s = 0..n(n+1)/2
    c = np.zeros(n * (n + 1) // 2 + 1); c[0] = 1     # c_0: only the empty sum, 0
    for i in range(1, n + 1):
        c[i:] = c[i:] + c[:-i]                       # c_i(s) = c_{i-1}(s) + c_{i-1}(s - i)
    return c / 2**n
def wilcoxon_crit(n, alpha=0.05, tails=2):
    ok = np.where(np.cumsum(wilcoxon_pmf(n)) <= alpha / tails)[0]
    return int(ok.max()) if ok.size else None        # None: no T can reject (A-8 shows *)
p = wilcoxon_pmf(10)
print(np.allclose(p, p[::-1]), np.cumsum(p)[8])      # True (symmetric), 0.0244
print([wilcoxon_crit(n) for n in (5, 9, 10, 30)])    # [None, 5, 8, 137]
```

**Software.** SciPy has no public object for it. `stats.wilcoxon` uses it internally for exact P-values. R exposes it as `dsignrank` / `psignrank` / `qsignrank`, and `qsignrank` has the same rounding as `ppf`.

## In ML

**Exact null distributions by counting.** The recursion is subset-sum dynamic programming, the same trick behind exact permutation tests and the Mann–Whitney (rank-sum) distribution. When a null distribution has no formula, enumerate or count it.

**Weighted coin sums.** A sum of independent, differently weighted ±1 terms also appears in Rademacher complexity and random-sign (sign-flip) permutation tests. Their mean, variance and CLT limit follow the same algebra as T⁺.

## Exercises

**Basic**: Use the recursion to get the n = 4 counts from n = 3. Write the n = 3 row and the same row shifted right by 4, then add them. Check that the total is 2⁴ = 16.

**Intermediate**: Derive Var(T⁺) = n(n + 1)(2n + 1)/24 using Σi² = n(n + 1)(2n + 1)/6. Then find the exact P(T⁺ ≤ 3) for n = 6.

**Advanced**: Prove the symmetry P(T⁺ = s) = P(T⁺ = n(n + 1)/2 − s) with a bijection on sign patterns. Then explain why ties break it.
