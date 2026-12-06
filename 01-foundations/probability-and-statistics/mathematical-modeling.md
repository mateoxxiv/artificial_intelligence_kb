---
tags:
  - status/seed
  - probability
related:
  - "[[regression-line]]"
  - "[[multiple-regression]]"
  - "[[coefficient-of-determination]]"
  - "[[adjusted-r-squared]]"
  - "[[residual-plot]]"
  - "[[scatterplot]]"
  - "[[predicting-with-regression]]"
  - "[[exponent-log-root-properties]]"
  - "[[statsmodels]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-6 Elaboración de modelos (modelos genéricos de la TI-83/84; reglas para un buen modelo; Ejemplos 1–2, Tabla 10-9; Gordon, 'Modeling the U.S. Population')"
---

> **TL;DR** — To model a curved relationship, match the scatterplot's shape to a generic family (linear, quadratic, logarithmic, exponential, power), compare $R^2$ without overreading small gaps, and reject any model whose past or future predictions are absurd. Every family is fitted with **linear** regression after a transformation.

---

## Intuition

A straight line is one lens. Some data curve, like population growing faster each decade. A mathematical model is a function chosen to describe such data. You pick the *shape* first by eye, then let least squares tune its numbers. Gordon puts it this way: the best choice "requires not only calculations but also judgment."

## Mechanics

**Generic models (TI-83/84) and how each becomes linear regression:**

| Model       | Equation      | Linearized form         | Fit by                                          | [[statsmodels]] formula |
| ----------- | ------------- | ----------------------- | ----------------------------------------------- | ----------------------- |
| Linear      | $y=a+bx$      | as is                   | [[regression-line]]                             | `y ~ x`                 |
| Quadratic   | $y=ax^2+bx+c$ | linear in $x$ and $x^2$ | [[multiple-regression]] with $x_1=x$, $x_2=x^2$ | `y ~ x + I(x**2)`       |
| Logarithmic | $y=a+b\ln x$  | linear in $\ln x$       | regress y on $\ln x$                            | `y ~ np.log(x)`         |
| Exponential | $y=ab^x$      | $\ln y=\ln a+x\ln b$    | regress $\ln y$ on x                            | `np.log(y) ~ x`         |
| Power       | $y=ax^b$      | $\ln y=\ln a+b\ln x$    | regress $\ln y$ on $\ln x$                      | `np.log(y) ~ np.log(x)` |

The log rules come from [[exponent-log-root-properties]]. "Linear regression" means linear **in the coefficients**, not in x. That is why curves fit the same machinery. In `smf.ols`, `I()` is required, because `**` inside a formula means interaction power. For log-y models, back-transform: $a=e^{b_0}$, and predict with `np.exp(res.predict(new))`.

**Triola's three rules:** (1) **look for a pattern** in the [[scatterplot]] that matches a generic shape; (2) **compare $R^2$**, ignoring small gaps like 0.984 vs. 0.989 (SSE is another criterion, Ej. 19); (3) **reflect**: predict past, future and missing values, and discard models that give unrealistic results.

**Ej. 1 (Tabla 10-9, US population, year coded 1800 → 1, …, 2000 → 11):** a curve rules out linear. The quadratic has the highest $R^2=0.9992$: $\hat y=2.77x^2-6.00x+10.01$. For 2020 ($x=12$), it predicts **337 million** (Census projection: 336). Rule 3 warns about 1492 ($x=-14.4$): the model gives **671 million**, which is absurd. Extrapolation again ([[predicting-with-regression]]). Coding the years keeps $x^2$ small, which avoids round-off problems. **Ej. 2:** 99.92% of the variation in population is explained by the quadratic in year.

**A trap Triola doesn't mention.** The TI fits exponential and power models on the **log scale**, so their $R^2$ measures the fit of $\ln y$, not y. Comparing that with the quadratic's $R^2$ isn't fair. Independently computed:

| Model | $R^2$ on its fitting scale | $R^2$ on y | SSE on y (lower = better) | 2020 prediction |
|---|---|---|---|---|
| Linear | 0.925 | 0.925 | 6,642 | 264: below 2000's 281, absurd |
| Quadratic | 0.9992 | 0.9992 | **73** | 336 |
| Exponential | 0.963 (ln y) | 0.806 | 17,087 | 592: absurd |
| Power | 0.976 (ln y) | 0.956 | 3,880 | 270: below 2000's 281, absurd |

**SSE, $\sum(y-\hat y)^2$, the lower the better (Ej. 19).** Compute it on the **original y** for every model, so all of them are measured in the same units, million². The data are the same for all models, so SST = 88,024 is shared, and ranking by SSE is the same as ranking by $R^2$ on y ($R^2=1-SSE/SST$). Neither one penalizes the quadratic's extra coefficient. For that, use $s_e=\sqrt{SSE/(n-p)}$ or [[adjusted-r-squared]].

```python
import numpy as np

x = np.arange(1, 12)                                      # coded year: 1800 -> 1, ..., 2000 -> 11
y = np.array([5, 10, 17, 31, 50, 76, 106, 132, 179, 227, 281])   # Tabla 10-9, millions
sst = ((y - y.mean())**2).sum()                           # 88,024: shared by every model
r2 = lambda y_hat: 1 - ((y - y_hat)**2).sum() / sst       # R2 measured on the original y

c = np.polyfit(x, y, 2)                                   # quadratic: regression on x and x^2
print(c.round(2), round(r2(np.polyval(c, x)), 4))         # [ 2.77 -6.   10.01] 0.9992
print(np.polyval(c, [12, -14.4]).round(1))                # [336.4 670.2] (2020, 1492!)
# Triola's 337 and 671 come from plugging in the rounded coefficients

b1, b0 = np.polyfit(x, np.log(y), 1)                      # exponential: ln y = ln a + x ln b
a, b = np.exp(b0), np.exp(b1)
print(round(a, 2), round(b, 2))                           # 5.24 1.48 (48% growth per 20 years)
ln_fit = 1 - ((np.log(y) - b0 - b1 * x)**2).sum() / ((np.log(y) - np.log(y).mean())**2).sum()
print(round(ln_fit, 3), round(r2(a * b**x), 3))           # 0.963 on ln y vs 0.806 on y
```

## In ML

**Feature transformations** — adding $x^2$, $\ln x$ or interactions lets a linear model fit curves. It's the classic route to nonlinearity before trees and neural nets, and every extra power raises the overfitting risk ([[adjusted-r-squared]]).

**Compare models on the same scale** — log-target models (prices, counts) must be scored after transforming back. Otherwise RMSE and $R^2$ aren't comparable with untransformed models.

**Time series need their own tools** — Triola's data are periodic, not random samples, so the errors are correlated and the §10-4 intervals don't apply. Forecasting uses ARIMA, state-space models or growth curves (logistic population models).

## Exercises

**Basic** — Use the quadratic to estimate the 1870 population ($x=4.5$). Is it plausible?

**Intermediate** — Show how $y=ab^x$ with $a=5.24$, $b=1.48$ implies a constant percentage growth per 20 years. Why does that overshoot after 1900?

**Advanced** — Fit a cubic to Tabla 10-9. Its $R^2$ must be ≥ 0.9992. Why? Then argue from rule 3 why a higher-degree polynomial is usually *worse* for 2020.

$$\hat y = e^{-1.8435 + 0.0577x} = e^{-1.8435}\cdot e^{0.0577x} = e^{-1.8435}\cdot\left(e^{0.0577}\right)^{x}$$