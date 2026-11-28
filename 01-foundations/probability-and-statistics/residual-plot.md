---
tags:
  - status/seed
  - probability
related:
  - "[[regression-line]]"
  - "[[regression-requirements]]"
  - "[[influential-points]]"
  - "[[scatterplot]]"
  - "[[normal-quantile-plot]]"
  - "[[histogram]]"
  - "[[correlation-pitfalls]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-3 Parte 2 (Gráficas residuales; Ejemplo 6 y las tres gráficas residuales de Minitab)"
---

> **TL;DR** — A residual plot graphs $(x,\ y-\hat y)$ around a horizontal line at 0. A good model leaves a **patternless band of constant width**. A curve means the relationship is not linear, and a fan means the spread is not constant.

---

## Intuition

On a scatterplot the line's trend dominates the picture, so small systematic misses are hard to see. A residual plot "tilts the line flat": it subtracts the fitted trend and zooms in on what is left. If the model captured everything systematic, what remains is noise, scattered evenly above and below 0 at every x. Any shape you can see is structure the line missed.

## Mechanics

**Construction:** keep the scatterplot's x axis, put the residual $y-\hat y$ on the vertical axis, draw a reference line at 0, and plot each $(x_i, e_i)$.

**Why a pattern means something.** The least-squares equations force $\sum e_i=0$ and $\sum x_ie_i=0$ ([[regression-line]]). So the residuals have mean 0 and **zero linear correlation with x by construction**. A residual plot can never show a straight tilt. Any pattern it shows is something the line *cannot* represent: curvature or changing spread.

| Pattern | Meaning | Requirement violated |
|---|---|---|
| Random horizontal band | Good model | None |
| U-shape or arch | Relationship is curved | Linearity |
| Fan or funnel (widening or narrowing) | Spread changes with x | Equal SD (homoscedasticity) |
| One isolated point far from 0 | Outlier in y | Check [[influential-points]] |
| Runs or waves in time order | Dependent errors | Independence |

These are Triola's three Minitab plots: the left one is good, the middle one shows a curve, and the right one widens.

**Pizza/subway (Ej. 6):** for the first point, $\hat y=0.0346+0.945(0.15)=0.17635$, and the residual is $0.15-0.17635=-0.02635$. That gives the plotted point $(0.15,-0.02635)$. The full set of residuals ($-0.026, -0.015, 0.020, 0.134, -0.188, 0.075$) gets **wider** from left to right. Even with $r=0.988$, the line may not be a good model. The scatterplot looked fine, and only the residual plot showed this. With n = 6, treat it as a warning, not proof.

```python
import numpy as np
x = np.array([.15, .35, 1, 1.25, 1.75, 2]); y = np.array([.15, .35, 1, 1.35, 1.5, 2])
b1, b0 = np.polyfit(x, y, 1)
resid = y - (b0 + b1 * x)
print(np.round(resid, 4))   # [-0.0263 -0.0153  0.0204  0.1342 -0.1883  0.0754]
# plt.scatter(x, resid); plt.axhline(0) -> band widens to the right
```

**Companion checks:** a [[histogram]] or [[normal-quantile-plot]] of the residuals (normality), and residuals plotted against time order (independence).

## In ML

**Residuals vs. fitted values** — with many features, plot $e$ against $\hat y$ instead of against one x. It is the standard first diagnostic in `statsmodels` and in regression model cards.

**Error analysis by segment** — plotting residuals against a feature that is *not* in the model shows whether the model is missing it. A trend there means that variable carries signal, which is a direct guide for feature engineering.

**Heteroskedasticity → loss choice** — a fan suggests modelling log(y), using weighted least squares, or predicting the variance as well (heteroscedastic neural network heads).

## Exercises

**Basic** — For $\hat y=5+4x$ and the points $(1,4),(2,24),(4,8),(5,32)$, compute the residuals and sketch the residual plot.

**Intermediate** — Fit a line to $y=x^2$ for $x=-3,\dots,3$. Predict the residual-plot shape before computing it, and then check.

**Advanced** — Prove that a residual plot from least squares always has zero sample correlation between x and e. Why does this make it a better curvature detector than the scatterplot?
