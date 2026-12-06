---
tags:
  - status/seed
  - probability
related:
  - "[[multiple-regression]]"
  - "[[adjusted-r-squared]]"
  - "[[linear-correlation-coefficient]]"
  - "[[correlation-pitfalls]]"
  - "[[multiple-testing-problem]]"
  - "[[feature-engineering]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-5 Parte 1 (Determinación de la mejor ecuación de regresión múltiple; Ejemplo 2, Tabla 10-7; recuadro Salarios de la NBA; Ejercicio 17)"
---

> **TL;DR** — The best regression equation is **not** the one with every variable. Keep predictors that make sense, give a significant overall P-value, and raise adjusted $R^2$ substantially. Among highly correlated predictors, keep one.

---

## Intuition

Each extra predictor costs something: data to collect, a degree of freedom, and a risk of fitting noise. It also makes the coefficients harder to interpret. Choosing variables is like packing for a trip with a weight limit. You take what you'll actually use, and if two items do the same job, you take one. Triola says outright that no exact automatic procedure exists. It takes judgment.

## Mechanics

**Triola's guidelines:**
1. **Common sense first.** Exclude variables with no plausible link (the height of the doctor who delivered the daughter). Exclude variables that are just a function of others (total trash weight = the sum of the categories).
2. **Overall significance.** The equation's P-value (the F test in [[multiple-regression]]) must be small.
3. **High [[adjusted-r-squared]] with few variables:**
   - Stop adding when one more variable doesn't raise $R^2_{adj}$ *substantially*.
   - For a fixed number of x's, pick the combination with the largest $R^2_{adj}$.
   - If two predictors are highly correlated with each other, drop the one with the lower $r$ to y. It's redundant (multicollinearity).
4. **Individual tests.** $H_0:\beta_j=0$ via each coefficient's t (Ej. 17). Rejecting it means $x_j$ adds information beyond the others.

**Ej. 2 (Tabla 10-7, household size from trash, n = 62):**

| Predictors | $R^2_{adj}$ | P | Verdict |
|---|---|---|---|
| Yard waste | 0.005 | 0.256 | not significant |
| Plastic, glass, metal, other | 0.672 | 0.000 | highest $R^2_{adj}$ |
| Plastic | 0.556 | 0.000 | best single predictor |
| Plastic + food | 0.551 | 0.000 | food *lowers* $R^2_{adj}$ |

Triola picks **plastic alone**, $\hat y=1.08+1.38x$. Sorting and weighing four categories costs more than the gain from 0.556 to 0.672 is worth. Practical cost is a legitimate criterion.

**Collinearity in practice (NBA box):** minutes played and points scored were highly correlated, and points correlated more with salary, so minutes was dropped. Assists and rebounds weren't significant and were dropped too. The best single predictor, points, still predicted poorly, because popularity was missing: a variable no amount of selection can supply.

```python
import itertools
import numpy as np
import statsmodels.formula.api as smf
# df: Data Set 22 (GARBAGE, n = 62): size, metal, paper, plastic, glass, food, yard, text, other
y, n = df["size"].to_numpy(), len(df)
sst = ((y - y.mean())**2).sum()

def adj_r2(cols):                                         # 1 - (SSE/(n-k-1)) / (SST/(n-1))
    X = np.column_stack([np.ones(n)] + [df[c] for c in cols])
    sse = ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0])**2).sum()
    return 1 - (sse / (n - len(cols) - 1)) / (sst / (n - 1))

for c in (["yard"], ["plastic", "glass", "metal", "other"], ["plastic"], ["plastic", "food"]):
    print(c, round(adj_r2(c), 3))                         # 0.005 | 0.672 | 0.556 | 0.551
cands = ["metal", "paper", "plastic", "glass", "food", "yard", "text", "other"]
for k in (1, 2, 3, 4):                                    # best combination for each k
    best = max(itertools.combinations(cands, k), key=adj_r2)
    print(k, best, round(adj_r2(best), 3))
# plastic 0.556 | + other 0.646 | + glass 0.66 | + metal 0.672: each gain is small
res = smf.ols("size ~ plastic", data=df).fit()           # statsmodels: P-value and coefficients
print(res.params.round(2).tolist(), res.f_pvalue)         # [1.08, 1.38] 2.2e-12 -> P = 0.000
```

## In ML

**Feature selection** — best-subset search (above), forward and backward stepwise, and Lasso (an L1 penalty sets weak $b_j$ to exactly 0) all do this job automatically. Validate the chosen set with cross-validation, not in-sample $R^2_{adj}$ ([[feature-engineering]]).

**Selection inflates significance** — trying many subsets and reporting the winner's P-values is a [[multiple-testing-problem]]. The winner looks better than it will on new data.

**Multicollinearity** — correlated features make individual weights unstable: large SEs and flipping signs, even though predictions stay fine. Use VIF to detect it, and Ridge or dropping features to fix it.

## Exercises

**Basic** — Using Tabla 10-7, why is "plastic + food" worse than "plastic" alone even though it has more information?

**Intermediate** — Two predictors have $r=0.95$ with each other. They have $r=0.60$ and $r=0.55$ with y. Which do you keep, and what happens to the SEs if you keep both?

**Advanced** — With 10 candidate predictors, how many subsets does best-subset search fit? If none truly matter, roughly how many will show P < 0.05?
