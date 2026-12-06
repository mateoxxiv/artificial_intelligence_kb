---
tags:
  - status/seed
  - probability
related:
  - "[[linear-correlation-coefficient]]"
  - "[[regression-line]]"
  - "[[residual-plot]]"
  - "[[predicting-with-regression]]"
  - "[[standard-error-of-estimate]]"
  - "[[measures-of-variation]]"
  - "[[correlation-pitfalls]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-4 (Variación explicada y sin explicar; Figura 10-7; Fórmula 10-5; Ejemplo 1)"
---

> **TL;DR** — Total variation in y splits exactly into explained + unexplained: $\sum(y-\bar y)^2=\sum(\hat y-\bar y)^2+\sum(y-\hat y)^2$. The coefficient of determination $r^2$ is the explained share, and for simple linear regression it equals the square of $r$.

---

## Intuition

Before you know x, your best guess for every y is $\bar y$, and the error is the full distance $y-\bar y$. The regression line moves your guess to $\hat y$. That covers part of the distance (*explained*) and leaves the rest (*unexplained*, the residual). $r^2$ answers: *of all the squared error I had using $\bar y$, how much did the line remove?*

## Mechanics

**One point (Figure 10-7).** For each $(x,y)$:
$$\underbrace{(y-\bar y)}_{\text{total}}=\underbrace{(\hat y-\bar y)}_{\text{explained}}+\underbrace{(y-\hat y)}_{\text{unexplained (residual)}}$$

**The three sums of squares.** Square each deviation and add over all n points: **SST** $=\sum(y-\bar y)^2$ (*total* sum of squares), **SSR** $=\sum(\hat y-\bar y)^2$ (*regression* sum of squares, the explained part), and **SSE** $=\sum(y-\hat y)^2$ (*error* sum of squares, the unexplained part, i.e. the squared residuals). Triola calls them total, explained and unexplained *variation*.

**Summing squares (Formula 10-5).** Squaring both sides and summing *does not* follow from the per-point identity alone, as Triola points out. Expanding gives a cross term:
$$\sum(y-\bar y)^2=\sum(\hat y-\bar y)^2+\sum(y-\hat y)^2+2\sum(\hat y-\bar y)(y-\hat y)$$
The cross term vanishes for least squares. With $e=y-\hat y$ and $\hat y-\bar y=b_1(x-\bar x)$, it is $2b_1\sum(x-\bar x)e=2b_1(\sum xe-\bar x\sum e)=0$, because the normal equations force $\sum e=0$ and $\sum xe=0$ ([[regression-line]], [[residual-plot]]). For any other line the decomposition fails.

**Definition.** $r^2=\dfrac{\text{explained variation}}{\text{total variation}}=1-\dfrac{SSE}{SST}$.

**Why $r^2$ is $r$ squared.** $\sum(\hat y-\bar y)^2=b_1^2\sum(x-\bar x)^2$ and $b_1=r\,s_y/s_x$, so explained $=r^2\frac{s_y^2}{s_x^2}(n-1)s_x^2=r^2(n-1)s_y^2=r^2\cdot SST$.

| Property | Value | Why it matters |
|---|---|---|
| Range | $0\le r^2\le 1$ | 0 means the line equals $\bar y$, 1 means it fits every point |
| Sign | lost | $r=\pm0.9$ both give 0.81, so report $r$ to keep the direction |
| Units | none | it is a proportion, and it doesn't change when you rescale x or y |

**Ej. 1 (pizza → fare):** $r=0.988\Rightarrow r^2=0.976$. About 97.6% of the variation in fares is explained by pizza price, and 2.4% by other factors. It is a sample estimate, so a different sample would give a different value.

```python
import numpy as np
from scipy import stats

x = np.array([.15, .35, 1, 1.25, 1.75, 2]); y = np.array([.15, .35, 1, 1.35, 1.5, 2])
b1 = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean())**2).sum()   # Sxy / Sxx
b0 = y.mean() - b1 * x.mean()
y_hat = b0 + b1 * x
sst = ((y - y.mean())**2).sum()                     # 2.4971  total
ssr = ((y_hat - y.mean())**2).sum()                 # 2.4366  explained
sse = ((y - y_hat)**2).sum()                        # 0.0605  unexplained
print(round(sst, 4), round(ssr, 4), round(sse, 4), np.isclose(ssr + sse, sst))  # True: cross term = 0
print(round(ssr / sst, 3), round(1 - sse / sst, 3))  # 0.976 0.976
print(round(stats.linregress(x, y).rvalue**2, 3))    # 0.976: r squared, same number
```

## In ML

**$R^2$ score** — `sklearn.metrics.r2_score` is $1-SSE/SST$. On *test* data the cross term no longer vanishes, so $R^2$ can be negative, which means the model is worse than predicting $\bar y$ ([[predicting-with-regression]]).

**Explained variance in PCA** — the same "share of total variance" logic ranks principal components. The total splits into orthogonal pieces exactly as SST splits here.

**High $r^2$ ≠ good model** — the pizza data have $r^2=0.976$ yet a widening [[residual-plot]], and a lurking variable (time) drives both series ([[correlation-pitfalls]]). Adding features never lowers training $R^2$, which is why adjusted $R^2$ and held-out evaluation exist.

## Exercises

**Basic** — With $r=-0.6$, what share of the variation in y is unexplained? Can $r^2$ tell you the slope's sign?

**Intermediate** — With SST = 50 and SSE = 12, find $r^2$ and $|r|$. If $b_1<0$, what is $r$?

**Advanced** — Fit a line *not* by least squares (e.g. force $b_0=0$) and show that SST ≠ SSR + SSE in general. Which normal equation breaks?
