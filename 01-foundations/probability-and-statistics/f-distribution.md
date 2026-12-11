---
tags:
  - status/seed
  - probability
related:
  - "[[chi-squared-distribution]]"
  - "[[student-t-distribution]]"
  - "[[f-test-for-two-variances]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[one-way-anova]]"
  - "[[sampling-distribution]]"
  - "[[cdf-and-quantiles]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-5 Parte 1 (Distribución F, Figura 9-5, Tabla A-5; Ejercicio 23)"
  - "Casella, G. & Berger, R. L. Statistical Inference, 2nd ed., §5.3 (Snedecor's F)"
---

> **TL;DR** — The F distribution is the law of a **ratio of two independent variance estimates**, $F = (U_1/d_1)/(U_2/d_2)$ with $U_i \sim \chi^2_{d_i}$. It is right-skewed, never negative, centered near 1, and needs two df: numerator and denominator.

---

## Intuition

Draw two samples from normal populations with the **same** σ and divide one sample variance by the other. Each $s^2$ is a noisy estimate of the same σ², so the ratio wobbles around 1. It can't go below 0, but it can shoot far above 1 when the bottom variance happens to come out small. That is why the curve has a long right tail. Repeat the experiment many times and the histogram of $s_1^2/s_2^2$ is the F distribution. Small samples give noisy variances and a wide F. Large samples give a curve pinched tightly around 1.

**Tiny example: why F is never negative, sits near 1 and leans right.** Take three samples of size 3. A = 2, 4, 6 and B = 3, 5, 7 both have s² = 4. C = 1, 4, 7 has s² = 9.

| Ratio | F | Reading |
|---|---|---|
| A / B = 4 / 4 | 1 | same spread: F sits at 1 |
| A / C = 4 / 9 | 0.44 | top spread smaller: F is squeezed between 0 and 1 |
| C / A = 9 / 4 | 2.25 | top spread bigger: F is free to run past 1 |

Rows 2 and 3 are the same disagreement, just flipped (2.25 = 1/0.44). Yet 0.44 sits only 0.56 below 1, while 2.25 sits 1.25 above it. Every "smaller on top" case is packed into the short stretch from 0 to 1. Every "bigger on top" case spreads over the endless stretch from 1 to ∞. That is the long right tail. Both variances are squares, so neither they nor their ratio can be negative. With equal σ, "top bigger" and "bottom bigger" are equally likely, so half of all F values fall below 1 when both df are equal.

## Mechanics

For normal data, $(n_i-1)s_i^2/\sigma_i^2 \sim \chi^2_{n_i-1}$ ([[chi-squared-distribution]]). Divide each χ² by its df to get $s_i^2/\sigma_i^2$, then take the ratio. If the samples are independent:
$$\frac{s_1^2/\sigma_1^2}{s_2^2/\sigma_2^2} \sim F_{n_1-1,\;n_2-1}$$
Under H0: σ1 = σ2 the σ's cancel and $s_1^2/s_2^2$ itself is F. This is a **pivot**: a known law that doesn't depend on unknown parameters.

| Property | Formula | Why it matters |
|---|---|---|
| Support | $F \ge 0$ | ratio of squares |
| Mean | $\frac{d_2}{d_2-2}$ ($d_2 > 2$) | slightly above 1, tends to 1 as $d_2 \to \infty$ |
| Order matters | $F_{d_1,d_2} \ne F_{d_2,d_1}$ | Table A-5: column $d_1$ (numerator), row $d_2$ |
| Reciprocal | $1/F \sim F_{d_2,d_1}$, so $F_{d_1,d_2}^{\text{left }\alpha} = 1/F_{d_2,d_1}^{\text{right }\alpha}$ | left-tail critical values from a right-tail table (Exercise 23) |
| Link to t | $T \sim t_\nu \Rightarrow T^2 \sim F_{1,\nu}$ | a two-tailed t test is an F test |

```python
from scipy import stats

print(stats.f.mean(5, 20))                            # 1.111 = 20/18
print(stats.f.ppf(0.025, 10, 20), 1 / stats.f.ppf(0.975, 20, 10))  # both 0.2925
print(stats.t.ppf(0.975, 15) ** 2, stats.f.ppf(0.95, 1, 15))       # both 4.543
print(stats.f.ppf(0.975, 39, 39))                     # 1.8907, the §9-5 coin test
```

The reciprocal property follows directly from the definition: flip the ratio and you swap the roles of the two χ²'s. The $t^2$ link follows too: $t = Z/\sqrt{U/\nu}$, so $t^2 = (Z^2/1)/(U/\nu)$ and $Z^2 \sim \chi^2_1$.

## In ML

**ANOVA and regression F statistics** — "between-group variance / within-group variance" ([[one-way-anova]]) and the regression overall-significance test ("explained / residual mean square") are both F ratios. Every `F-statistic` line in a `statsmodels` OLS summary comes from this distribution.

**Feature selection** — scikit-learn's `f_classif` and `f_regression` (in `SelectKBest`) rank features by a one-way ANOVA F or a $t^2 = F_{1,n-2}$ statistic.

## Exercises

**Basic** — Find the right-tail 0.05 critical value of $F_{8,12}$, then the **left**-tail 0.05 value using only right-tail lookups. (Check: 2.849; $1/F_{12,8}^{0.05} = 1/3.284 = 0.3045$.)

**Intermediate** — Use simulation to check that $s_1^2/s_2^2$ from two normal samples ($n_1 = 11$, $n_2 = 21$, equal σ) matches $F_{10,20}$: compare the empirical 95th percentile with `stats.f.ppf(0.95, 10, 20)`.

**Advanced** — Prove that $T^2 \sim F_{1,\nu}$. Then explain why a **one**-tailed t test has no F equivalent.
