---
tags:
  - status/seed
  - probability
related:
  - "[[independent-vs-dependent-samples]]"
  - "[[two-mean-t-test]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[welch-satterthwaite-degrees-of-freedom]]"
  - "[[one-mean-z-test]]"
  - "[[paired-t-test]]"
  - "[[multiple-testing-problem]]"
  - "[[type-i-and-type-ii-errors]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-3 Parte 2 (Figura 9-3)"
  - "Moser, B. K. & Stevens, G. R. (1992). Homogeneity of Variance in the Two-Sample Means Test. The American Statistician 46(1)."
  - "Zimmerman, D. W. (2004). A note on preliminary tests of equality of variances. British Journal of Mathematical and Statistical Psychology 57(1)."
---

> **TL;DR** — For two independent means, use **Welch's unpooled t** unless you are told otherwise. Known σ's (z) almost never happen, and equal σ's (pooled) should come from the study design, never from a preliminary variance test on the same data.

---

## Intuition

Each method answers the same question (is $\mu_1 - \mu_2$ zero?) but makes a different bet about the noise. *Known σ*: the noise is given to you. *Equal σ*: one shared noise level, estimated from both samples. *Unknown and unequal*: each group gets its own noise estimate. The safest bet is the one that assumes the least, and it costs almost nothing in power. Choosing the bet **after** looking at the data is like deciding the rules of a game halfway through.

## Mechanics

```mermaid
flowchart TD
    A[Two samples, compare means] --> B{Values paired?}
    B -- yes --> P[Paired t on differences, §9-4]
    B -- no --> C{σ1, σ2 known?}
    C -- yes --> Z[Normal z, SE from σ's. Almost never happens]
    C -- no --> D{σ1 = σ2 justified by design?}
    D -- yes --> T2[Pooled t, df = n1+n2−2]
    D -- no / unsure --> W[Welch t, unpooled SE. DEFAULT]
```

| Method | SE | Distribution | df |
|---|---|---|---|
| σ's known | $\sqrt{\sigma_1^2/n_1 + \sigma_2^2/n_2}$ | exact normal (Table A-2) | none |
| Pooled ([[pooled-two-mean-t-test]]) | $\sqrt{s_p^2/n_1 + s_p^2/n_2}$ | exact t if σ1 = σ2 | $n_1 + n_2 - 2$ |
| Welch ([[two-mean-t-test]]) | $\sqrt{s_1^2/n_1 + s_2^2/n_2}$ | approximate t | min rule or [[welch-satterthwaite-degrees-of-freedom]] |

**Known-σ branch** — the same argument as [[one-mean-z-test]]: no σ is estimated, so nothing adds extra uncertainty. $(\bar x_1 - \bar x_2) - (\mu_1 - \mu_2)$ divided by the true SE is exactly $N(0,1)$ for normal populations. The CI is $(\bar x_1 - \bar x_2) \pm z_{\alpha/2}\,\text{SE}$. The other requirements are the same as Welch's.

**Don't pre-test** — "run an F test (§9-5) for σ1 = σ2; pool if it doesn't reject" sounds rigorous, but the final test's α is no longer 0.05. The F test has low power for small samples, so it fails to detect unequal variances in exactly the cases where pooling does the most damage. Simulated true Type I error at nominal 0.05, with H0 true:

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(3); n1, n2 = 10, 40                    # sd 1.5 vs. 1
x, y = rng.normal(0, 1.5, (40_000, n1)), rng.normal(0, 1, (40_000, n2))
F = x.var(1, ddof=1) / y.var(1, ddof=1)
p_F = 2 * np.minimum(stats.f.cdf(F, n1 - 1, n2 - 1), stats.f.sf(F, n1 - 1, n2 - 1))
p_pool = stats.ttest_ind(x, y, axis=1, equal_var=True).pvalue
p_welch = stats.ttest_ind(x, y, axis=1, equal_var=False).pvalue
p_two_step = np.where(p_F < 0.05, p_welch, p_pool)
print([np.mean(p < 0.05) for p in (p_pool, p_welch, p_two_step)])  # 0.120, 0.052, 0.085
```

The two-step rule gives 0.085. That is better than always pooling, but still well above the 0.052 you'd get by simply always using Welch. This is a [[multiple-testing-problem]] in disguise: two tests on the same data, with the second chosen by the first.

## In ML

**Default policies in experimentation platforms** — mature A/B systems fix the test in advance (usually Welch, or a z-test once $n$ is huge, where all three branches converge). They never switch methods per experiment based on the observed variances.

**Garden of forking paths** — choosing the test, outlier rule, or metric after seeing the data inflates false positives even without deliberate p-hacking. The same applies to picking an evaluation metric after seeing which one favors your model.

## Exercises

**Basic** — Pick the method: (a) the same 30 users' latency before and after a release; (b) two factories with machine-certified σ's; (c) an A/B test with 1,000 vs. 200 users; (d) random assignment of identical mice to two diets. Justify (d) carefully.

**Intermediate** — σ1 = 15, σ2 = 12 known; $n_1 = 36$, $\bar x_1 = 105$; $n_2 = 49$, $\bar x_2 = 100$. Test $\mu_1 = \mu_2$ at α = 0.05. (Check: SE $= 3.03$, $z = 1.65$, $P = 0.099$: fail to reject.)

**Advanced** — In the simulation, the F test detects unequal variances only about 39% of the time. Explain why the two-step error (0.085) lies between the pooled (0.120) and Welch (0.052) rates, and why raising the F test's power (larger $n_1$) pushes it toward 0.05.
