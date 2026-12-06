---
tags:
  - status/seed
  - probability
related:
  - "[[coefficient-of-determination]]"
  - "[[regression-line]]"
  - "[[residual-plot]]"
  - "[[measures-of-variation]]"
  - "[[unbiased-and-biased-estimators]]"
  - "[[prediction-interval]]"
  - "[[regression-requirements]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-4 (Error estándar de la estimación; Fórmula 10-6; Ejemplo 2)"
---

> **TL;DR** — $s_e=\sqrt{\sum(y-\hat y)^2/(n-2)}$ is the standard deviation of the points *around the regression line*. It divides by $n-2$ because two parameters ($b_0, b_1$) were estimated from the same data.

---

## Intuition

The ordinary standard deviation $s$ measures how far values sit from their mean. $s_e$ asks the same question with the regression line as the "center": typically, how far is a point above or below its prediction? A small $s_e$ means the points hug the line, and a large one means they scatter. It is in the units of y, so "fares miss the line by about 12 cents" is a direct reading.

## Mechanics

**Definition.**
$$s_e=\sqrt{\frac{\sum(y-\hat y)^2}{n-2}}=\sqrt{\frac{SSE}{n-2}}$$

**Shortcut (Formula 10-6).** It needs no $\hat y$ values, only sums and the coefficients:
$$s_e=\sqrt{\frac{\sum y^2-b_0\sum y-b_1\sum xy}{n-2}}$$
*Where it comes from:* $SSE=\sum e\,(y-b_0-b_1x)=\sum ey-b_0\sum e-b_1\sum ex=\sum ey$, because $\sum e=\sum ex=0$. Then $\sum ey=\sum y^2-b_0\sum y-b_1\sum xy$.

**Why $n-2$.** Residuals obey two linear constraints ($\sum e=0$, $\sum xe=0$), so only $n-2$ of them are free. This is the same logic as $n-1$ for $s$, where $\sum(x-\bar x)=0$ costs one degree of freedom. Under the formal [[regression-requirements]], $E[SSE]=(n-2)\sigma^2$, so $s_e^2$ is an unbiased estimator of the error variance $\sigma^2$ ([[unbiased-and-biased-estimators]]). With $n=2$ the line passes through both points, SSE = 0, and $s_e$ is undefined, which is correct because you have no information about scatter.

| Measure | Center | Divisor | Constraints used |
|---|---|---|---|
| $s$ ([[measures-of-variation]]) | $\bar y$ | $n-1$ | 1 |
| $s_e$ | $\hat y$ | $n-2$ | 2 |

**Ej. 2 (pizza → fare):** $n=6$, $\sum y^2=9.2175$, $\sum y=6.35$, $\sum xy=9.4575$, $b_0=0.034560171$, $b_1=0.94502138$. Then
$s_e=\sqrt{(9.2175-0.2194571-8.9375396)/4}=\sqrt{0.0151258}=0.123$. Keep many decimals in $b_0,b_1$, because the numerator is a small difference of large numbers.

```python
import numpy as np
import statsmodels.api as sm

x = np.array([.15, .35, 1, 1.25, 1.75, 2]); y = np.array([.15, .35, 1, 1.35, 1.5, 2])
n = len(x)
b1, b0 = np.polyfit(x, y, 1)                         # 0.94502138, 0.034560171
se = np.sqrt(((y - (b0 + b1 * x))**2).sum() / (n - 2))   # definition: SSE / (n - 2)
print(round(se, 3))                                  # 0.123
# Formula 10-6 shortcut: only sums and the coefficients
se_short = np.sqrt(((y**2).sum() - b0 * y.sum() - b1 * (x * y).sum()) / (n - 2))
print(round(se_short, 3))                            # 0.123
b0r, b1r = 0.03, 0.95                                # coarsely rounded coefficients
print(round(np.sqrt(((y**2).sum() - b0r * y.sum() - b1r * (x * y).sum()) / (n - 2)), 3))  # 0.103: off by 16%
fit = sm.OLS(y, sm.add_constant(x)).fit()            # statsmodels: s_e = sqrt(MSE of residuals)
print(round(fit.mse_resid ** 0.5, 3))                # 0.123
```

## In ML

**RMSE** — $s_e$ is RMSE with a degrees-of-freedom correction. Training RMSE divides by $n$ and is biased low. The bias grows with the number of parameters $p$, and the correct divisor is $n-p$.

**Noise floor** — $s_e$ estimates the irreducible error $\sigma$ in the bias–variance decomposition. No model can predict below it on new data.

**Uncertainty heads** — models that output a mean *and* a variance (Gaussian NLL loss) learn a per-input $s_e$. That is the fix when the [[residual-plot]] fans out and one global $s_e$ is wrong.

## Exercises

**Basic** — With SSE = 18 and $n=11$, compute $s_e$.

**Intermediate** — Relate $s_e$ to $r^2$: show $s_e^2=\frac{(1-r^2)\,SST}{n-2}$, and evaluate it for the pizza data.

**Advanced** — With $b_0=0.03, b_1=0.95$, Formula 10-6 gives 0.103 instead of 0.123, yet the definition $\sqrt{\sum(y-\hat y)^2/(n-2)}$ with those same coefficients can never go *below* 0.123. Why? Which identity in the shortcut's derivation stops holding?
