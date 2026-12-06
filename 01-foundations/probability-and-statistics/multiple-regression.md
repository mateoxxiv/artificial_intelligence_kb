---
tags:
  - status/seed
  - probability
related:
  - "[[regression-line]]"
  - "[[regression-requirements]]"
  - "[[coefficient-of-determination]]"
  - "[[adjusted-r-squared]]"
  - "[[choosing-the-best-regression-equation]]"
  - "[[dummy-variables-in-regression]]"
  - "[[standard-error-of-estimate]]"
  - "[[f-distribution]]"
  - "[[linear-regression]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-5 Parte 1 (Ecuación de regresión múltiple; Requisitos; Ejemplo 1, Tabla 10-6; Valor P)"
---

> **TL;DR** — Multiple regression fits $\hat y=b_0+b_1x_1+\dots+b_kx_k$ by least squares. Each $b_j$ is the change in $\hat y$ per unit of $x_j$ **with the other x's held fixed**, and the overall P-value tests $H_0:\beta_1=\dots=\beta_k=0$.

---

## Intuition

One predictor gives a line through a cloud of points. Two predictors give a **plane** through a 3-D cloud, and k predictors give a hyperplane. Least squares still picks the surface with the smallest SSE. What's new is the *meaning* of a slope. A daughter's height depends on both parents, and the mother's coefficient answers: *for two families with the same father's height, how much taller is the daughter per extra inch of mother?* It is a **partial** effect, not the raw association.

## Mechanics

**Model.** Population: $y=\beta_0+\beta_1x_1+\dots+\beta_kx_k+\varepsilon$, with errors $\varepsilon\sim N(0,\sigma)$ independent ([[regression-requirements]]). The sample estimates are $b_0,\dots,b_k$. Triola leaves the computation to software. The idea is the same as [[regression-line]]: minimize SSE, so the residuals satisfy $k+1$ normal equations, $\sum e=0$ and $\sum x_je=0$ for each j. In matrix form, $X^\top e=0\Rightarrow b=(X^\top X)^{-1}X^\top y$.

**Degrees of freedom.** $k+1$ constraints leave $n-(k+1)$ free residuals, so $s_e^2=SSE/(n-k-1)$ ([[standard-error-of-estimate]]).

**Overall significance.** $H_0:\beta_1=\dots=\beta_k=0$ (no x helps) against "at least one $\beta_j\ne0$":
$$F=\frac{SSR/k}{SSE/(n-k-1)}\quad\text{with }(k,\ n-k-1)\text{ df}\qquad([[f-distribution]])$$
With $k=1$ this is $t^2$ of the slope test. Rejecting says the equation is useful. It does **not** say which x's matter.

**Ej. 1 (Tabla 10-6, n = 20):** daughter height on mother ($x_1$) and father ($x_2$):
$\hat y=7.5+0.707x_1+0.164x_2$, with $R^2=0.675$, adjusted $R^2=0.637$, F = 17.67 and P = 0.000. For a 63-in mother and a 69-in father, $\hat y=7.5+0.707(63)+0.164(69)=63.4$ in.

| Fit | Mother's slope | $R^2$ |
|---|---|---|
| Mother only | 0.736 | 0.643 |
| Mother + father | 0.707 | 0.675 |

The mother's slope **changes** when the father enters, because it now means "holding father fixed." The two predictors are slightly correlated, so some credit shifts between them. These two fits were independently computed from Tabla 10-6.

```python
import numpy as np
from scipy import stats
import statsmodels.api as sm

# Tabla 10-6 (n = 20): heights in inches
mom = np.array([63, 67, 64, 60, 65, 67, 59, 60, 58, 72, 63, 67, 62, 69, 63, 64, 63, 64, 60, 65])
dad = np.array([64, 65, 67, 72, 72, 72, 67, 71, 66, 75, 69, 70, 69, 62, 66, 76, 69, 68, 66, 68])
y = np.array([58.6, 64.7, 65.3, 61.0, 65.4, 67.4, 60.9, 63.1, 60.0, 71.1,
              62.2, 67.2, 63.4, 68.4, 62.2, 64.7, 59.6, 61.0, 64.0, 65.4])
X = np.column_stack([np.ones(len(y)), mom, dad])          # column of 1s -> intercept b0
b = np.linalg.lstsq(X, y, rcond=None)[0]                  # solves X^T X b = X^T y
n, k = X.shape[0], X.shape[1] - 1
sse = ((y - X @ b)**2).sum(); sst = ((y - y.mean())**2).sum()
r2 = 1 - sse / sst
F = ((sst - sse) / k) / (sse / (n - k - 1))               # overall test, H0: b1 = b2 = 0
print(b.round(3), round(r2, 3), round(F, 2), stats.f.sf(F, k, n - k - 1))
# [7.454 0.707 0.164] 0.675 17.67 7.1e-05 (Minitab: P = 0.000)
print(round(b @ [1, 63, 69], 1))   # 63.3 (Triola gets 63.4 from the rounded coefficients)
fit = sm.OLS(y, X).fit()                                  # statsmodels: same numbers + full table
print(fit.params.round(3), round(fit.rsquared_adj, 3), round(fit.fvalue, 2))  # ... 0.637 17.67
```

## In ML

**Linear regression with many features** — [[linear-regression]] in ML *is* multiple regression. Every feature weight is a partial effect, which is why weights flip or shrink when correlated features are added.

**The normal equations at scale** — $(X^\top X)^{-1}$ is exact but costs $O(k^3)$, and it fails when features are collinear. That's why large models use gradient descent or QR decomposition, and Ridge adds $\lambda I$ to make $X^\top X$ invertible.

**Causation warning** — Triola repeats the §10-3 errors: a partial effect is still not a causal effect. Unmeasured confounders bias every $b_j$.

## Exercises

**Basic** — Use Ej. 1 to predict a daughter's height for a 66-in mother and a 72-in father. Which extra check would Figure 10-5 ask for?

**Intermediate** — With $n=20$, $k=2$ and $R^2=0.675$, show that $F=\frac{R^2/k}{(1-R^2)/(n-k-1)}$ gives 17.67.

**Advanced** — When does adding $x_2$ leave $b_1$ unchanged? (Hint: correlation between $x_1$ and $x_2$.) Prove it with the normal equations for centered variables.
