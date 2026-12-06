---
tags:
  - status/seed
  - probability
related:
  - "[[regression-line]]"
  - "[[regression-requirements]]"
  - "[[residual-plot]]"
  - "[[scatterplot]]"
  - "[[correlation-pitfalls]]"
  - "[[linear-correlation-coefficient]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-3 Parte 2 (Valores atípicos y puntos influyentes; Ejemplo 5)"
  - "Montgomery, Peck & Vining, Introduction to Linear Regression Analysis, Ch. 6 (leverage and Cook's distance)"
---

> **TL;DR** — An **outlier** is far from the other points. An **influential point** changes the regression line a lot. Test for influence by fitting with and without the point. Points far out *horizontally* (high leverage) are the usual suspects.

---

## Intuition

Least squares squares the residuals, so a point the line misses badly costs a lot, and the line bends toward it to reduce that cost. How far the line can bend depends on *where* the point sits. A point near $\bar x$ is like a weight at the pivot of a seesaw: it shifts the line up or down a little but can't tilt it. A point far out in x is a weight at the end of the seesaw: it can rotate the whole line.

## Mechanics

**Definitions (Triola):**
- **Outlier**: a point that lies far from the other points in the scatterplot.
- **Influential point**: a point that strongly affects the graph of the regression line.
- **Test**: fit the line with the point and without it. If the line changes considerably, the point is influential.

The two ideas overlap but are not the same. A y-outlier near $\bar x$ can have a large residual and little influence. A point far out in x that lies *on* the line is far from the others but does not move the line.

**Leverage (independently sourced; Triola doesn't give a formula).** In simple regression, how much $\hat y_i$ depends on its own $y_i$ is measured by
$$h_i=\frac{1}{n}+\frac{(x_i-\bar x)^2}{\sum (x_j-\bar x)^2},$$
which grows with the horizontal distance from $\bar x$. Influence is roughly leverage × residual size. Cook's distance combines the two into one number.

| Point type | Residual | Leverage | Moves the line? |
|---|---|---|---|
| y-outlier near $\bar x$ | Large | Low | A little (shifts the intercept) |
| Far x, on the trend | Small | High | No, it actually *firms up* the slope |
| Far x, off the trend | Large | High | **Yes, strongly** |

**Ej. 5 (pizza):** add $(x=2.00, y=-20.00)$, a fare of −\$20 (people get paid to ride). The slope goes from 0.945 to **−4.05**, and r goes from 0.988 to **−0.385**. One point out of seven reverses the relationship, so it is both an outlier and influential. Here x = 2.00 has fairly high leverage ($h\approx0.48$ in the original six), and the residual is huge.

```python
import numpy as np
import statsmodels.api as sm

x = np.array([.15, .35, 1, 1.25, 1.75, 2]); y = np.array([.15, .35, 1, 1.35, 1.5, 2])
x7, y7 = np.append(x, 2), np.append(y, -20)               # add the -$20 fare
print(round(np.polyfit(x, y, 1)[0], 3), round(np.polyfit(x7, y7, 1)[0], 2))  # 0.945 -4.05
print(round(np.corrcoef(x7, y7)[0, 1], 3))                # -0.385: one point flips r
h = 1 / len(x) + (x - x.mean())**2 / ((x - x.mean())**2).sum()   # leverage h_i
print(np.round(h, 2))   # [0.49 0.36 0.17 0.18 0.33 0.47]: the ends have the most leverage
infl = sm.OLS(y7, sm.add_constant(x7)).fit().get_influence()   # statsmodels diagnostics
print(np.round(infl.hat_matrix_diag, 2))   # [0.47 0.36 0.16 0.14 0.23 0.32 0.32] (7 points)
print(np.round(infl.cooks_distance[0], 2))  # [0.06 0.01 0.01 0.02 0.09 0.27 1.19]: last one > 1
```

**Policy:** remove a point only if it is a *known error*. Otherwise, report the results with and without it ([[regression-requirements]]).

## In ML

**Data cleaning and label errors** — one mislabeled extreme example can tilt a linear model. Influence functions (Koh & Liang, 2017) generalize Cook's distance to find which training points drive a neural network's prediction.

**Robust losses** — Huber or absolute-error loss grows linearly instead of quadratically for large residuals, which caps how much one point can pull the line. RANSAC goes further and fits only on consensus inliers.

**Scale and leverage** — features with extreme values give those rows high leverage. Clipping, log transforms, and [[feature-scaling]] reduce how much a few rows dominate the fit.

## Exercises

**Basic** — For the original six pizza points, which x has the smallest leverage? Explain using the formula.

**Intermediate** — Add $(1.08, 3.00)$ (near $\bar x$, large y) to the pizza data. Predict whether the slope or the intercept changes more, then verify.

**Advanced** — Show that $\sum h_i = 2$ in simple regression. What does that imply about average leverage as n grows, and why do small samples like n = 6 make influence so dangerous?
