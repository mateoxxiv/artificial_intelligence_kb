---
tags:
  - status/seed
  - probability
related:
  - "[[linear-correlation-coefficient]]"
  - "[[correlation-hypothesis-test]]"
  - "[[scatterplot]]"
  - "[[regression-requirements]]"
  - "[[residual-plot]]"
  - "[[predicting-with-regression]]"
  - "[[influential-points]]"
  - "[[least-squares]]"
  - "[[derivatives-and-partial-derivatives]]"
  - "[[optimization]]"
  - "[[z-score]]"
  - "[[linear-regression]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-3 Partes 1–2 (Fórmulas 10-3 y 10-4; Ejemplos 1–3; Cambio marginal; Residuos y la propiedad de los mínimos cuadrados, Figura 10-6)"
  - "Galton, F. (1886). Regression towards Mediocrity in Hereditary Stature. J. Anthropological Institute 15."
---

> **TL;DR** — The regression line $\hat y = b_0 + b_1x$ is the line that minimizes the sum of squared residuals. Setting the derivatives to zero gives $b_1 = r\,s_y/s_x$ and $b_0 = \bar y - b_1\bar x$, so the line always passes through $(\bar x, \bar y)$.

---

## Intuition

Correlation tells you *how strongly* two variables move together. Regression turns that into a *rule*: given x, what y should I expect? The relationship is probabilistic, not deterministic like inches = 12·feet. A father's height does not fix his son's height, so the line describes the **average** y at each x. "Best" means something precise: the vertical misses (**residuals** $y - \hat y$) are as small as possible in total squared size. Squaring makes large misses expensive and turns the problem into a smooth bowl with exactly one bottom.

## Mechanics

Here x is the **explanatory** (predictor) variable and y is the **response**. $b_0, b_1$ are sample estimates of the population $\beta_0, \beta_1$, and a different sample would give a slightly different line.

**Derivation (Triola omits it; it only needs calculus).** Minimize $\text{SSE}(b_0,b_1)=\sum (y_i-b_0-b_1x_i)^2$:
- $\partial/\partial b_0 = -2\sum e_i = 0 \Rightarrow \bar y = b_0 + b_1\bar x$. The residuals sum to 0, and the line passes through $(\bar x,\bar y)$.
- $\partial/\partial b_1 = -2\sum x_ie_i = 0$. Substituting $b_0$ gives $\sum(x_i-\bar x)(y_i-\bar y) = b_1\sum(x_i-\bar x)^2$, so $b_1 = S_{xy}/S_{xx}$.
- Since $r = S_{xy}/\sqrt{S_{xx}S_{yy}}$ and $s_y/s_x=\sqrt{S_{yy}/S_{xx}}$, this becomes $b_1 = r\,s_y/s_x$ (Fórmula 10-3). Expanding the sums gives Triola's $n\sum xy - \sum x\sum y$ form.
- The Hessian $2\begin{pmatrix} n & \sum x\\ \sum x & \sum x^2\end{pmatrix}$ is positive definite unless all the x values are equal, so this stationary point is the unique minimum. This is the scalar version of the normal equations in [[least-squares]].

| Property | Formula | Why it matters |
|---|---|---|
| Slope | $b_1 = r\,s_y/s_x$ | Has the same sign as $r$. It is $r$ rescaled into y-units per x-unit |
| Intercept | $b_0=\bar y-b_1\bar x$ | Anchors the line at the centroid |
| Marginal change | $\Delta\hat y = b_1\,\Delta x$ | Predicted change in y per **one unit** of x. Not causal |
| Standardized form | $\hat z_y = r\,z_x$ | $\lvert r\rvert<1$ pulls predictions toward the mean, which is Galton's "regression" |
| Residuals | $\sum e_i = 0,\ \sum x_ie_i=0$ | Residuals are uncorrelated with x by construction |
| Rounding | 3 significant digits | Triola's rule for $b_0, b_1$ |

**Pizza/subway (Ej. 1–2):** $r=0.987811$, $s_y=0.706694$, $s_x=0.738693$. So $b_1=0.945$, $b_0=1.058333-0.945(1.083333)=0.0346$, and $\hat y=0.0346+0.945x$. Marginal change: each extra \$1 on a pizza slice predicts +\$0.945 on the subway fare. **Figure 10-6:** for $(1,4),(2,24),(4,8),(5,32)$ the line is $\hat y=5+4x$. The residuals are $-5, 11, -13, 7$, and SSE $=364$. No other line gets a smaller sum.

```python
import numpy as np
from scipy import stats

x = np.array([.15, .35, 1, 1.25, 1.75, 2]); y = np.array([.15, .35, 1, 1.35, 1.5, 2])
r = np.corrcoef(x, y)[0, 1]                          # 0.987811
b1 = r * y.std(ddof=1) / x.std(ddof=1)               # Formula 10-3: r * sy / sx (ddof=1: sample s)
b0 = y.mean() - b1 * x.mean()                        # line passes through (x-bar, y-bar)
e = y - (b0 + b1 * x)                                # residuals
print(round(b0, 4), round(b1, 3))                    # 0.0346 0.945
print(np.isclose(e.sum(), 0), np.isclose((x * e).sum(), 0))   # True True: normal equations
res = stats.linregress(x, y)                         # SciPy: same fit in one call
print(round(res.intercept, 4), round(res.slope, 3))  # 0.0346 0.945
```

## In ML

**Linear regression is this, generalized** — with p features, the same calculus gives $\hat\beta=(X^\top X)^{-1}X^\top y$. Minimizing MSE is the same as minimizing SSE, and [[gradient-descent]] reaches the same minimum iteratively.

**Regression to the mean** — $\hat z_y = r z_x$ explains why the top performers in one round score closer to average in the next. Ignoring it produces fake "treatment effects" in A/B tests that target extreme users.

**The slope is a scale-dependent coefficient** — $b_1$ changes when the units change, but $r$ does not. That is why [[feature-scaling]] matters for comparing or regularizing coefficients.

## Exercises

**Basic** — With $r=0.6$, $s_x=2$, $s_y=10$, $\bar x=5$, $\bar y=40$, find the line and the marginal change.

**Intermediate** — Show that regressing x on y gives slope $r\,s_x/s_y$. When are the two lines identical, and why are they different otherwise?

**Advanced** — Prove that $\sum e_i=0$ fails if you force the line through the origin ($b_0=0$). What does that do to the [[residual-plot]]?
