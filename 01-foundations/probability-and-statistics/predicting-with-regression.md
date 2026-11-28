---
tags:
  - status/seed
  - probability
related:
  - "[[regression-line]]"
  - "[[regression-requirements]]"
  - "[[correlation-hypothesis-test]]"
  - "[[residual-plot]]"
  - "[[measures-of-center]]"
  - "[[correlation-pitfalls]]"
  - "[[supervised-learning]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-3 Parte 1 (Uso de la ecuación de regresión para efectuar predicciones; Figura 10-5; Ejemplo 4, Tabla 10-5)"
---

> **TL;DR** — Plug x into $\hat y=b_0+b_1x$ **only if** the line fits the scatterplot, $r$ shows a significant linear correlation, and x is inside the range of the data. Otherwise, the best prediction of y is $\bar y$, whatever the x.

---

## Intuition

A regression equation always returns a number, even when it has no business doing so. Triola's Figure 10-5 adds a gate before you use it: *is this a good model?* If not, x carries no usable information about y. The honest prediction is then the one you would make knowing nothing about x: the average of y.

## Mechanics

**Strategy (Figure 10-5).** The regression equation is a good model when all three hold:
1. The regression line on the scatterplot fits the points well.
2. $r$ indicates a linear correlation ([[correlation-hypothesis-test]]).
3. The x value is not far outside the sample's range. Going beyond it is **extrapolation**, and it can give badly wrong predictions.

If all three hold, $\hat y=b_0+b_1x$. If not, predict $\bar y$.

**Why $\bar y$ is the fallback.** Without x, choose the constant c that minimizes $\sum(y_i-c)^2$. Setting $-2\sum(y_i-c)=0$ gives $c=\bar y$. It is also what regression reduces to when $r=0$: $b_1=r\,s_y/s_x=0$ and $b_0=\bar y$. A non-significant $r$ means the data can't tell $b_1$ apart from 0, so you fall back to that case.

**Why extrapolation fails.** The data only show that the relationship is linear *where you have data*. Outside that range the true curve can bend, saturate, or reverse. The line has no information there, and the uncertainty grows with $(x-\bar x)^2$ (prediction intervals, §10-4).

**Ej. 4 (Tabla 10-5):**

| | Pizza → fare | World Series runs → fare |
|---|---|---|
| Fit on scatterplot | Good | Poor |
| $r$ (P-value) | 0.988 (0.00022) | −0.332 (0.520) |
| x in range? | \$2.25 vs. max \$2.00, close enough | 33 vs. 38–85, close enough |
| Prediction | $\hat y=0.0346+0.945(2.25)=\$2.16$ | $\bar y=\$1.06$ |

**Reality check (Triola):** fares come in multiples of \$0.25, so \$2.25 is more realistic than \$2.16. And \$1.06 ignores that fares rise over time: the latest fare, \$2.00, is a better guess. Both points show that the model can't see context it wasn't given. Here the hidden variable is *time* ([[correlation-pitfalls]]).

```python
import numpy as np
fare = np.array([.15, .35, 1, 1.35, 1.5, 2]); pizza = np.array([.15, .35, 1, 1.25, 1.75, 2])
runs = np.array([82, 45, 59, 42, 85, 38])
b1, b0 = np.polyfit(pizza, fare, 1)
print(round(b0 + b1 * 2.25, 2))   # 2.16 -> good model, use y-hat
print(round(fare.mean(), 2))      # 1.06 -> runs model fails, use y-bar
```

## In ML

**The $\bar y$ baseline** — every regression model should beat "predict the mean." $R^2$ measures exactly that: $R^2\le 0$ on test data means the model is worse than $\bar y$.

**Extrapolation = out-of-distribution inputs** — tree models freeze at the edge of the training range, and linear models extend their trend without limit. Neither is reliable beyond the data, so monitor input drift in production.

**Gating predictions** — in production, check the input range or the model's confidence before trusting an output, and fall back to a simple baseline otherwise. This is Figure 10-5 as a system design.

## Exercises

**Basic** — With $\hat y=0.0346+0.945x$, predict the fare for a \$1.50 slice. Which of the three conditions do you need to check?

**Intermediate** — With $r=0.30$ and $n=10$, is the linear correlation significant at α = 0.05 (critical r = 0.632)? What do you predict for any x?

**Advanced** — Is predicting the fare for a \$5.00 slice extrapolation? Name two real mechanisms that could break the linear trend there.
