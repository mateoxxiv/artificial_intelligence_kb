---
tags:
  - status/seed
  - probability
related:
  - "[[scatterplot]]"
  - "[[z-score]]"
  - "[[measures-of-variation]]"
  - "[[cauchy-schwarz-inequality]]"
  - "[[variance-of-a-difference]]"
  - "[[correlation-hypothesis-test]]"
  - "[[correlation-pitfalls]]"
  - "[[parameter-vs-statistic]]"
  - "[[feature-engineering]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-2 Parte 1 y Fundamentos (Fórmulas 10-1 y 10-2, Tablas 10-2 a 10-4, Figuras 10-2 y 10-4; Ejemplos 1–3, 6)"
---

> **TL;DR** — Pearson's $r = \frac{\sum z_x z_y}{n-1}$ is the average product of paired z-scores. It runs from −1 to 1 and measures how tightly paired data hug a **straight line**, nothing else.

---

## Intuition

Standardize both variables so each is measured in "standard deviations from its own mean". Then draw axes through $(\bar x, \bar y)$, which splits the [[scatterplot]] into four quadrants. Points in quadrants I and III (both above average, or both below) give a **positive** product $z_x z_y$. Points in II and IV give a **negative** one. If an upward line dominates, the positives win and $r > 0$. If a downward line dominates, $r < 0$. A shapeless cloud cancels out to $r \approx 0$. Dividing by $n-1$ turns the sum into an average, so $r$ doesn't grow just because you collected more pairs.

## Mechanics

Write $z_x = (x-\bar x)/s_x$ ([[z-score]]) and expand Formula 10-2. Every form below is the same number:
$$r = \frac{\sum z_x z_y}{n-1} = \frac{\sum (x-\bar x)(y-\bar y)}{(n-1)s_x s_y} = \frac{s_{xy}}{s_x s_y} = \frac{n\sum xy - \sum x \sum y}{\sqrt{n\sum x^2 - (\sum x)^2}\,\sqrt{n\sum y^2 - (\sum y)^2}}$$
The last one (Formula 10-1) multiplies the top and bottom by $n(n-1)$ and uses $\sum(x-\bar x)^2 = \sum x^2 - (\sum x)^2/n$. Keep $\sum x^2$ and $(\sum x)^2$ apart. $r$ is a **statistic**; its population counterpart is ρ ([[parameter-vs-statistic]]).

**Why $-1 \le r \le 1$** — $r$ is the cosine of the angle between the centered vectors $\mathbf{x}-\bar x$ and $\mathbf{y}-\bar y$, so [[cauchy-schwarz-inequality]] bounds it. Equality holds only when one centered vector is a multiple of the other, meaning the points lie exactly on a line.

| Property | Statement | Why |
|---|---|---|
| Range | $-1 \le r \le 1$ | Cauchy–Schwarz |
| Units | unchanged by $x \to ax+b$ with $a > 0$ (sign flips if $a < 0$) | z-scores absorb scale and shift |
| Symmetry | $r(x,y) = r(y,x)$ | product commutes; no "response" variable |
| Linear only | parabola $h = 20t - 5t^2$ on symmetric $t$: $r = 0$ | measures straight-line fit |
| Outliers | one point can flip the sign | squared-scale sums |
| Explained variation | $r^2$ = share of $y$'s variation explained by the linear fit | proved in §10-4 |

**Pizza vs. subway fare (Table 10-2)** — $n = 6$, $\sum x = 6.50$, $\sum y = 6.35$, $\sum x^2 = 9.77$, $\sum y^2 = 9.2175$, $\sum xy = 9.4575$:
$r = 15.47 / (\sqrt{16.37}\sqrt{14.9825}) = 0.988$. By z-scores: $\sum z_x z_y = 4.93905$, $/5 = 0.988$. Then $r^2 = 0.976$: about 98% of the variation in fares is explained by the linear relationship with pizza prices. Round $r$ to three decimals, and only at the end.

```python
import numpy as np
from scipy import stats

x = np.array([0.15, 0.35, 1.00, 1.25, 1.75, 2.00])   # pizza
y = np.array([0.15, 0.35, 1.00, 1.35, 1.50, 2.00])   # subway
n = len(x)
# Formula 10-1: only sums, no means needed
num = n * (x * y).sum() - x.sum() * y.sum()                       # 15.47
den = np.sqrt(n * (x**2).sum() - x.sum()**2) * np.sqrt(n * (y**2).sum() - y.sum()**2)
print(round(num, 2), round(num / den, 4))                         # 15.47 0.9878
# Formula 10-2: mean product of z-scores (ddof=1: sample s, NumPy defaults to ddof=0)
zx = (x - x.mean()) / x.std(ddof=1)
zy = (y - y.mean()) / y.std(ddof=1)
print(round((zx * zy).sum(), 5), round((zx * zy).sum() / (n - 1), 4))   # 4.93905 0.9878
r, p = stats.pearsonr(x, y)                  # SciPy: r plus the P-value of H0: rho = 0
print(round(r, 4), round(r**2, 3))           # 0.9878 0.976
```

## In ML

**Feature screening and multicollinearity** — a correlation matrix (`df.corr()`) flags redundant features. Two features with $|r| \approx 1$ make linear-model coefficients unstable ([[feature-engineering]]). It catches only **linear** redundancy, though: mutual information catches the rest.

**Cosine similarity** — embeddings are compared with $\cos\theta = \mathbf{u}\cdot\mathbf{v}/(\lVert\mathbf{u}\rVert\lVert\mathbf{v}\rVert)$. Pearson's $r$ is exactly cosine similarity after mean-centering each vector.

## Exercises

**Basic** — Compute $r$ by Formula 10-1 for (1, 2), (2, 4), (3, 5), (4, 8). (Check: $r = 0.981$.)

**Intermediate** — Convert the pizza prices to cents and the fares to pesos at 4000 COP/USD. Predict $r$ without computing, then check. What happens if you use $-x$?

**Advanced** — Prove Formula 10-2 equals Formula 10-1. Then prove $|r| = 1$ exactly when all points lie on a non-horizontal, non-vertical line.
