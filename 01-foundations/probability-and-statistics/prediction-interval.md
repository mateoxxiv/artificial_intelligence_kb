---
tags:
  - status/seed
  - probability
related:
  - "[[standard-error-of-estimate]]"
  - "[[predicting-with-regression]]"
  - "[[confidence-interval]]"
  - "[[point-estimate]]"
  - "[[margin-of-error]]"
  - "[[student-t-distribution]]"
  - "[[regression-requirements]]"
  - "[[residual-plot]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-4 (Intervalos de predicción; Ejemplo 3; Ejercicio 26)"
---

> **TL;DR** — A prediction interval $\hat y\pm E$ brackets an **individual** future y at $x_0$, with $E=t_{\alpha/2}\,s_e\sqrt{1+\frac1n+\frac{(x_0-\bar x)^2}{S_{xx}}}$, where $S_{xx}=\sum(x-\bar x)^2$ (Triola writes this term as $\frac{n(x_0-\bar x)^2}{n\sum x^2-(\sum x)^2}$). The "1" covers the new point's own scatter, and the last term makes the interval widen as $x_0$ moves away from $\bar x$.

---

## Intuition

$\hat y=\$2.16$ is a [[point-estimate]], and on its own it says nothing about its accuracy. A *confidence interval* estimates a **parameter** (the mean fare at x = 2.25). A *prediction interval* estimates a **variable** (one actual fare). One fare is harder to pin down than an average of fares, so the prediction interval is always wider. Two things are uncertain: where the true line is, and how far one point will fall from it.

## Mechanics

**Requirements.** At each x, y is normal around the line with the same variance ([[regression-requirements]]). Degrees of freedom are $n-2$.

**Where the formula comes from.** The prediction error is $y_0-\hat y_0$. The new $y_0$ is independent of the sample, so the variances add:
$$\operatorname{Var}(y_0-\hat y_0)=\underbrace{\sigma^2}_{\text{new point}}+\underbrace{\sigma^2\Big(\tfrac1n+\tfrac{(x_0-\bar x)^2}{S_{xx}}\Big)}_{\operatorname{Var}(\hat y_0):\ \text{line uncertainty}}$$
$\operatorname{Var}(\hat y_0)$ comes from writing $\hat y_0=\bar y+b_1(x_0-\bar x)$: $\operatorname{Var}(\bar y)=\sigma^2/n$, $\operatorname{Var}(b_1)=\sigma^2/S_{xx}$, and the two are uncorrelated. Replacing σ with $s_e$ turns z into t with $n-2$ df. Triola writes the last term as $\frac{n(x_0-\bar x)^2}{n\sum x^2-(\sum x)^2}$, which is the same thing because $S_{xx}=\sum x^2-(\sum x)^2/n$.

| Interval | Targets | Radicand |
|---|---|---|
| Prediction | one y at $x_0$ | $1+\frac1n+\frac{(x_0-\bar x)^2}{S_{xx}}$ |
| Confidence (Ej. 26) | mean of y at $x_0$ | $\frac1n+\frac{(x_0-\bar x)^2}{S_{xx}}$ |

As $n\to\infty$ the CI shrinks to zero width, but the PI shrinks only to $\pm z\sigma$: more data can't remove a single point's noise.

**Ej. 3 (pizza → fare, $x_0=2.25$, 95%):** $t_{0.025,4}=2.776$, $s_e=0.12298700$, $\bar x=1.0833333$, $\sum x=6.50$, $\sum x^2=9.77$.
$E=2.776(0.122987)\sqrt{1+\frac16+\frac{6(1.1666667)^2}{6(9.77)-6.50^2}}=2.776(0.122987)(1.2905606)=0.441$
$\Rightarrow 1.72<y<2.60$, which matches Minitab's (1.7202, 2.6015). The interval is wide because $n=6$, and $x_0=2.25$ is past the largest x (2.00).

```python
import numpy as np
from scipy import stats
import statsmodels.api as sm

x = np.array([.15, .35, 1, 1.25, 1.75, 2]); y = np.array([.15, .35, 1, 1.35, 1.5, 2])
n, x0 = len(x), 2.25
b1, b0 = np.polyfit(x, y, 1)
se = np.sqrt(((y - b0 - b1 * x)**2).sum() / (n - 2))      # 0.122987
t = stats.t.ppf(0.975, n - 2)                             # 2.776 (Table A-3)
lev = 1 / n + (x0 - x.mean())**2 / ((x - x.mean())**2).sum()   # line uncertainty
y0 = b0 + b1 * x0                                         # 2.1609
E_pi = t * se * np.sqrt(1 + lev)                          # one new fare: 0.441
E_ci = t * se * np.sqrt(lev)                              # mean fare (Ej. 26)
print(round(y0 - E_pi, 4), round(y0 + E_pi, 4))           # 1.7202 2.6015
print(round(y0 - E_ci, 2), round(y0 + E_ci, 2))           # 1.88 2.44
fit = sm.OLS(y, sm.add_constant(x)).fit()                 # statsmodels: both intervals at once
frame = fit.get_prediction(np.array([[1, x0]])).summary_frame(alpha=0.05)
print(frame[["mean_ci_lower", "mean_ci_upper", "obs_ci_lower", "obs_ci_upper"]].round(4))
# mean_ci: 1.8823 2.4394 | obs_ci (prediction interval): 1.7202 2.6015
```

## In ML

**Prediction vs. confidence in model outputs** — epistemic uncertainty (the line term, which shrinks with data) vs. aleatoric uncertainty (the "1", which doesn't). Ensembles and Bayesian nets estimate the first, and variance heads estimate the second.

**Conformal prediction** — gives distribution-free prediction intervals with guaranteed coverage, without the normality and equal-variance assumptions. It is the modern fix when the [[residual-plot]] fans out.

**Extrapolation shows up as width** — $(x_0-\bar x)^2$ is leverage. Intervals that widen away from the training data put [[predicting-with-regression]]'s "don't extrapolate" warning into numbers.

## Exercises

**Basic** — Recompute the pizza 95% PI at $x_0=\bar x$. Why is it the narrowest possible?

**Intermediate** — Build a 99% PI at $x_0=2.25$ ($t_{0.005,4}=4.604$). Compare its width with the 95% one.

**Advanced** — Derive $\operatorname{Cov}(\bar y,b_1)=0$. What would happen to the PI formula if the errors were correlated (e.g. time series)?
