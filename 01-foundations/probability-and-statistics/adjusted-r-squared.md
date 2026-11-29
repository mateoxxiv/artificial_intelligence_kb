---
tags:
  - status/seed
  - probability
related:
  - "[[coefficient-of-determination]]"
  - "[[multiple-regression]]"
  - "[[choosing-the-best-regression-equation]]"
  - "[[standard-error-of-estimate]]"
  - "[[unbiased-and-biased-estimators]]"
  - "[[measures-of-variation]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-5 Parte 1 (R² y R² ajustada; Fórmula 10-7; Ejemplo 1)"
---

> **TL;DR** — $R^2$ never goes down when you add a predictor, even a useless one. Adjusted $R^2=1-\frac{n-1}{n-(k+1)}(1-R^2)$ charges a price for each predictor, so it rises **only if** the new variable earns its place. Use it to compare equations with different numbers of x's.

---

## Intuition

Add a column of random noise to a regression and $R^2$ still creeps up. Least squares will always find *some* tiny slope that fits the noise a little. If you judge models by $R^2$, the winner is always "include everything." Adjusted $R^2$ is like a fee per variable: a predictor has to remove more unexplained variation than an average useless variable would.

## Mechanics

**Why $R^2$ can't fall.** With $k$ predictors, least squares minimizes SSE. Add $x_{k+1}$: one choice is $b_{k+1}=0$, which reproduces the old SSE exactly. The new minimum can only be **lower or equal**. SST doesn't change, so $R^2=1-SSE/SST$ can only rise.

**Where the adjustment comes from.** $R^2$ compares raw sums. Compare unbiased variance estimates instead, each divided by its df ([[standard-error-of-estimate]], [[measures-of-variation]]):
$$R^2_{adj}=1-\frac{SSE/(n-k-1)}{SST/(n-1)}=1-\frac{s_e^2}{s_y^2}=1-\frac{n-1}{n-(k+1)}\,(1-R^2)\quad\text{(Formula 10-7)}$$
Adding a variable lowers SSE but also lowers $n-k-1$. $R^2_{adj}$ rises only when SSE falls *proportionally more* than the df. The exact condition is that the new variable's $|t|>1$ (F > 1).

| Property | $R^2$ | $R^2_{adj}$ |
|---|---|---|
| Adding any x | never decreases | can decrease |
| Range | [0, 1] | can be **negative** (worse than $\bar y$ after the penalty) |
| Meaning | share of variation explained | $1-s_e^2/s_y^2$, a variance comparison |
| Use | describing one fit | comparing fits with different k |

**Ej. 1 (heights, n = 20, k = 2):** $R^2_{adj}=1-\frac{19}{17}(1-0.675)=0.637$, matching Minitab. Independently computed from Tabla 10-6:

| Predictors | $R^2$ | $R^2_{adj}$ |
|---|---|---|
| Father only | 0.100 | 0.050 |
| Mother only | 0.643 | 0.624 |
| Mother + father | 0.675 | 0.637 |

Adding the father raises $R^2$ by 0.032 but $R^2_{adj}$ only by 0.013. Most of what he adds, the mother already covers.

```python
def adj_r2(r2: float, n: int, k: int) -> float:
    return 1 - (n - 1) / (n - k - 1) * (1 - r2)   # penalty grows with k, shrinks with n
print(round(adj_r2(0.675, 20, 2), 3))   # 0.637
print(round(adj_r2(0.675, 20, 15), 3))  # -0.544: same R², 15 predictors -> worse than y-bar
```

## In ML

**Overfitting in one number** — the $R^2$ trap is training error always improving with model size. Adjusted $R^2$ is an early, closed-form fix. AIC and BIC are stronger relatives, and ML usually uses held-out data or cross-validation instead.

**Test-set $R^2$ is the honest version** — `r2_score` on unseen data already penalizes useless features, because noise fitted in training doesn't carry over. It can go negative for the same reason $R^2_{adj}$ can.

**Small n, many features** — the penalty $\frac{n-1}{n-k-1}$ blows up as $k\to n-1$. That's the regime (genomics, text) where regularization (Ridge, Lasso) becomes mandatory.

## Exercises

**Basic** — With $R^2=0.80$, $n=30$ and $k=4$, compute $R^2_{adj}$.

**Intermediate** — For what value of $R^2$ is $R^2_{adj}=0$ when $n=10$ and $k=3$? Interpret it.

**Advanced** — Show that adding one predictor raises $R^2_{adj}$ exactly when its partial F statistic exceeds 1 (equivalently $|t|>1$). Why is that a much weaker bar than significance at α = 0.05?
