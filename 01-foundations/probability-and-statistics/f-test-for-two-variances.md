---
tags:
  - status/seed
  - probability
related:
  - "[[f-distribution]]"
  - "[[chi-squared-test-for-variance]]"
  - "[[robust-tests-for-equal-variances]]"
  - "[[choosing-a-two-means-method]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[assessing-normality]]"
  - "[[one-tailed-vs-two-tailed-tests]]"
  - "[[hypothesis-test-decision-methods]]"
  - "[[independent-vs-dependent-samples]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-5 Parte 1 (Prueba F para comparar varianzas; Ejemplo 1, Figura 9-6, Tabla A-5; Ejercicio 24)"
---

> **TL;DR** — To test σ1 = σ2, put the **larger** sample variance on top: $F = s_1^2/s_2^2$ with df $(n_1-1, n_2-1)$. Large F means unequal spread. The test is valid only for truly normal populations. It is **not** robust, even less so than the [[chi-squared-test-for-variance]].

---

## Intuition

Equal population spreads should give sample variances that are close, so their ratio should be near 1. If the ratio is far above 1, the spreads probably differ. The "larger on top" convention is a bookkeeping trick: the ratio is then always ≥ 1, so only the **right** tail of the [[f-distribution]] matters and Table A-5 only needs right-tail values. Why care about variation? Quality is consistency. Mazda's gearboxes were all close to target, while Ford's merely met spec, and the low-variation product needed fewer warranty repairs.

## Mechanics

**Requirements** — (1) independent populations ([[independent-vs-dependent-samples]]); (2) simple random samples; (3) **both populations normal**, strictly. Check with histograms, normal quantile plots, and outliers ([[assessing-normality]]).

**Test statistic** — under H0, $s_1^2/s_2^2 \sim F_{n_1-1,\,n_2-1}$, because the σ's cancel in the pivot. Claims about σ's are restated as claims about σ²'s.

| Test | Table A-5 tail area | Note |
|---|---|---|
| Two-tailed, α | α/2 in the right tail | P-value $= 2\,P(F > F_{\text{obs}})$ |
| One-tailed, α | α in the right tail | only if H1 claims the larger-$s^2$ population varies more; otherwise you can't reject |
| CI for $\sigma_1^2/\sigma_2^2$ | — | $\Big(\frac{F}{F_{\alpha/2}(d_1,d_2)},\; F \cdot F_{\alpha/2}(d_2,d_1)\Big)$ |

**Why "larger on top" is an exact two-tailed test** — rejecting when $\max/\min > F_{\alpha/2}$ is the union of $s_a^2/s_b^2 > F_{\alpha/2}(d_a,d_b)$ and $s_a^2/s_b^2 < 1/F_{\alpha/2}(d_b,d_a)$. By the reciprocal property, that second bound is exactly the left-tail critical value. So the trick drops no probability.

**Quarters (Ejemplo 1)** — pre-1964 $s = 0.08700$ g, post-1964 $s = 0.06194$ g, $n = 40$ each, α = 0.05, H0: σ1 = σ2.
$F = 0.08700^2/0.06194^2 = 1.9729 > F_{0.025}(39, 39) = 1.8907$, so reject, P = 0.0368. The weight variation differs. The 95% CI for σ1/σ2 is 1.02 to 1.93, which excludes 1.

```python
from scipy import stats

s1, s2, n1, n2 = 0.08700, 0.06194, 40, 40          # pre-1964 has the larger s
F = s1**2 / s2**2                                  # larger variance on top
d1, d2 = n1 - 1, n2 - 1
crit = stats.f.ppf(1 - 0.025, d1, d2)              # Table A-5, alpha/2 in right tail
p = 2 * stats.f.sf(F, d1, d2)                      # two-tailed
print(round(F, 4), round(crit, 4), round(p, 4))    # 1.9729 1.8907 0.0368
lo = F / stats.f.ppf(0.975, d1, d2)                # CI for sigma1^2 / sigma2^2
hi = F * stats.f.ppf(0.975, d2, d1)
print(round(lo**0.5, 2), round(hi**0.5, 2))        # 1.02 1.93  (CI for sigma1/sigma2)
# SciPy and statsmodels have no F test for two variances: stats.f is all you need
```

**Non-robustness** — true Type I error at nominal 0.05, H0 true, $n = 20$ each, 20 000 runs: normal 0.053, $t_5$ 0.160, exponential 0.266, uniform 0.006. Heavy tails inflate $s^2$ erratically, so the F test mistakes tail shape for a difference in spread. The t test averages that noise away by the CLT. The F test doesn't, because $s^2$'s variance depends on the population's kurtosis. This is why [[robust-tests-for-equal-variances]] exist.

## In ML

**Don't pre-test before pooling** — using this F test to decide between pooled and Welch distorts α ([[choosing-a-two-means-method]]). Report Welch instead.

**Heteroskedasticity checks** — Goldfeld–Quandt splits regression residuals into two groups and runs this F test on them. Real residuals are rarely normal, so prefer Brown–Forsythe or Breusch–Pagan.

## Exercises

**Basic** — $n_1 = 16$, $s_1 = 12$; $n_2 = 21$, $s_2 = 8$. Test σ1 = σ2 at α = 0.05. (Check: F = 2.25, critical value $F_{0.025}(15,20) = 2.573$, fail to reject; P ≈ 0.091.)

**Intermediate** — Build the 95% CI for σ1/σ2 in the quarters example by hand from Table A-5 (or `stats.f.ppf`). Explain why it excludes 1 exactly when the two-tailed test rejects.

**Advanced** — H1 says the **post**-1964 coins vary more, but post-1964 has the smaller $s$. What is the right-tailed P-value of the claim (check: ≈ 0.98), and why does Triola's convention make the decision immediate?
