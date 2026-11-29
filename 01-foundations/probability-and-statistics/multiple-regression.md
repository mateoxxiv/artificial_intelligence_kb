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
import statsmodels.formula.api as smf   # df: columns mother, father, daughter
res = smf.ols("daughter ~ mother + father", data=df).fit()
print(res.params)                  # 7.45, 0.707, 0.164
print(res.rsquared, res.rsquared_adj, res.f_pvalue)   # 0.675, 0.637, ~0.0001
print(res.predict({"mother": [63], "father": [69]}))  # 63.4
```

## In ML

**Linear regression with many features** — [[linear-regression]] in ML *is* multiple regression. Every feature weight is a partial effect, which is why weights flip or shrink when correlated features are added.

**The normal equations at scale** — $(X^\top X)^{-1}$ is exact but costs $O(k^3)$, and it fails when features are collinear. That's why large models use gradient descent or QR decomposition, and Ridge adds $\lambda I$ to make $X^\top X$ invertible.

**Causation warning** — Triola repeats the §10-3 errors: a partial effect is still not a causal effect. Unmeasured confounders bias every $b_j$.

## Exercises

**Basic** — Use Ej. 1 to predict a daughter's height for a 66-in mother and a 72-in father. Which extra check would Figure 10-5 ask for?

**Intermediate** — With $n=20$, $k=2$ and $R^2=0.675$, show that $F=\frac{R^2/k}{(1-R^2)/(n-k-1)}$ gives 17.67.

**Advanced** — When does adding $x_2$ leave $b_1$ unchanged? (Hint: correlation between $x_1$ and $x_2$.) Prove it with the normal equations for centered variables.
