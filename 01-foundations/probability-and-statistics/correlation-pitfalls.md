---
tags:
  - status/seed
  - probability
related:
  - "[[linear-correlation-coefficient]]"
  - "[[correlation-hypothesis-test]]"
  - "[[common-misuses-of-statistics]]"
  - "[[observational-study-vs-experiment]]"
  - "[[experimental-design-principles]]"
  - "[[scatterplot]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-2 (Errores comunes en las correlaciones; propiedades 4–5; Figura 10-2d)"
  - "Robinson, W. S. (1950). Ecological Correlations and the Behavior of Individuals. American Sociological Review 15(3)."
  - "Anscombe, F. J. (1973). Graphs in Statistical Analysis. The American Statistician 27(1)."
---

> **TL;DR** — A correlation coefficient is easy to compute and easy to misread. It doesn't show **cause**, it gets **inflated** by averages, it misses **curves**, and one **outlier** can rewrite it. Always look at the scatterplot first.

---

## Intuition

$r$ compresses a whole cloud of points into one number. Compression throws information away. Four very different clouds (Anscombe's quartet) can share the same $r = 0.82$. Each pitfall below is a way the discarded information comes back to bite you: a hidden third variable, the variation you averaged away, the shape you didn't look at, or the single point that dominates the sums.

## Mechanics

| Pitfall | What goes wrong | Example |
|---|---|---|
| Correlation ≠ causation | a **lurking variable** drives both | pizza and subway prices both follow NYC inflation |
| Averaged data | averaging removes individual noise, so $r$ grows (**ecological correlation**) | income vs. schooling: 0.4 for individuals, 0.7 for regional averages |
| Nonlinearity | $r$ measures only straight-line fit | height vs. time of a thrown ball: symmetric data give $r = 0$ despite exact dependence |
| Outliers | one point dominates $\sum z_x z_y$ | adding (10, 0.2) to the pizza data turns $r = 0.988$ into $-0.267$ |

**Why averages inflate $r$** — write each value as a group effect plus individual noise. Averaging $m$ people per group divides the noise variance by $m$ but leaves the group effect alone. The signal-to-noise ratio rises, and so does $r$. In a simulation with 50 regions of 40 people, $r$ is 0.56 for individuals and 0.96 for regional means. The individual-level relationship hasn't changed at all.

**Why the parabola gets $r = 0$** — $h = 20t - 5t^2$ rises then falls symmetrically around $t = 2$. The quadrant-I/III products on the way up cancel the II/IV products on the way down. "No **linear** correlation" doesn't mean "no relationship".

```python
import numpy as np

def r(x, y):                                          # Formula 10-2 via z-scores
    zx = (x - x.mean()) / x.std(ddof=1); zy = (y - y.mean()) / y.std(ddof=1)
    return (zx * zy).sum() / (len(x) - 1)

x = np.array([0.15, 0.35, 1.00, 1.25, 1.75, 2.00])
y = np.array([0.15, 0.35, 1.00, 1.35, 1.50, 2.00])
print(round(r(x, y), 3))                              # 0.988
print(round(r(np.append(x, 10), np.append(y, 0.2)), 3))   # -0.267: one outlier flips the sign
t = np.linspace(0, 4, 20)                             # symmetric around t = 2
print(round(r(t, 20 * t - 5 * t**2), 3))              # 0.0: exact curve, no linear correlation
```

**Causation needs design** — only a randomized experiment breaks the link between a lurking variable and the treatment ([[observational-study-vs-experiment]], [[experimental-design-principles]]). Teacher evaluations correlate with grades, but the Duke study showed the grade *expectation* changes the evaluation, so the arrow points the other way.

## In ML

**Spurious features and shortcut learning** — a model trained on observational data learns every correlation it can, including lurking-variable shortcuts. The classic case is a pneumonia model that learned the hospital's scanner tag rather than the disease. It fails when deployment breaks that correlation (distribution shift).

**Aggregated metrics** — dashboards correlating per-team averages (e.g., hours of training vs. team accuracy) overstate the individual-level effect. This is ecological correlation again, and Simpson's paradox is its extreme form ([[scatterplot]]).

## Exercises

**Basic** — Countries' chocolate consumption correlates with Nobel prizes per capita. Name a plausible lurking variable.

**Intermediate** — Generate $y = x^2$ for $x$ in $[-3, 3]$ and compute $r$. Then restrict to $x$ in $[0, 3]$ and recompute. Explain the change using quadrants.

**Advanced** — Let $x_{ij} = g_i + e_{ij}$, $y_{ij} = g_i + f_{ij}$, with $\operatorname{Var}(g) = 1$ and noise variance σ² in both. Show the individual correlation is $1/(1+\sigma^2)$ and the correlation of group means of size $m$ is $1/(1+\sigma^2/m)$.
