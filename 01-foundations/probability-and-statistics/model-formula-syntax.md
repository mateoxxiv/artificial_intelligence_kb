---
tags:
  - status/seed
  - probability
related:
  - "[[statsmodels]]"
  - "[[multiple-regression]]"
  - "[[mathematical-modeling]]"
  - "[[dummy-variables-in-regression]]"
  - "[[choosing-the-best-regression-equation]]"
  - "[[one-hot-encoding]]"
domain: probability
sources:
  - "https://patsy.readthedocs.io/en/latest/formulas.html"
  - "https://www.statsmodels.org/stable/example_formulas.html"
  - "Wilkinson & Rogers (1973). Symbolic Description of Factorial Models for Analysis of Variance. Applied Statistics 22(3)."
---

> **TL;DR** — In a model formula such as `"y ~ x1 * x2"`, the symbols `+ : * **` don't do arithmetic. They say **which columns go into the model**. To do real math on a column (square it, sum two of them), wrap it in `I()`.

---

## Intuition

A formula is a shopping list for the design matrix, not an equation to evaluate. `+` means "also put this in the basket", not "add the numbers". This notation (Wilkinson–Rogers, used by R, patsy and [[statsmodels]]) lets you describe a model in one line and leave the column building to the library. The one trap is expecting `**2` to square a variable. It doesn't: it's a list instruction too.

## Mechanics

**Example data (3 rows):** x1 = 1, 2, 3; x2 = 4, 5, 6; x3 = 1, 0, 2. Each formula builds these columns, plus an intercept column of 1s:

| Formula | Columns built | Model |
|---|---|---|
| `y ~ x1 + x2` | x1 = 1, 2, 3; x2 = 4, 5, 6 | $b_0+b_1x_1+b_2x_2$, a separate $b$ per variable |
| `y ~ x1:x2` | x1·x2 = 4, 10, 18 | $b_0+b_1x_1x_2$, **only** the product |
| `y ~ x1 * x2` | x1, x2, x1·x2 | $b_0+b_1x_1+b_2x_2+b_3x_1x_2$ |
| `y ~ (x1 + x2 + x3)**2` | x1, x2, x3, x1·x2 = 4, 10, 18, x1·x3 = 1, 0, 6, x2·x3 = 4, 0, 12 | all main effects plus every **pair**, **no squares** |
| `y ~ x1**2` | x1 only | "x1 with itself" adds nothing new |

**`I()` switches back to arithmetic.** `I` stands for *identity*: compute what's inside as plain Python and use the result as **one** column.

| Formula | Columns built |
|---|---|
| `y ~ I(x1**2)` | x1² = 1, 4, 9 |
| `y ~ I(x1 + x2)` | one column, 5, 7, 9: both variables forced to share one $b$ |
| `y ~ I(x1 * x2)` | one column, 4, 10, 18, with no main effects |

**Other operators:** `- 1` removes the intercept; `C(g)` codes a category as c − 1 [[dummy-variables-in-regression|dummies]]; `np.log(x)` and other functions are applied directly ([[mathematical-modeling]]).

**What an interaction means.** With y = plant growth, x1 = water, x2 = sun: in `water + sun`, an extra unit of water adds $b_1$ whatever the sun. In `water * sun`, it adds $\partial\hat y/\partial x_1=b_1+b_3\,\text{sun}$, so water helps more on sunny days when $b_3>0$.

```python
import pandas as pd, patsy
df = pd.DataFrame({"x1": [1, 2, 3], "x2": [4, 5, 6], "x3": [1, 0, 2]})
print(patsy.dmatrix("(x1 + x2 + x3)**2", df))   # 7 columns, no x1²
print(patsy.dmatrix("x1 + I(x1**2)", df))       # Intercept, x1, x1² = 1, 4, 9
df["x1_sq"] = df.x1 ** 2                        # same as I(x1**2), built in pandas
# after fitting: res.model.exog_names lists the columns used
```

## In ML

**Design matrix = feature engineering** — a formula is a compact feature pipeline. `sklearn.preprocessing.PolynomialFeatures(degree=2)` builds the same products *plus* the squares. `OneHotEncoder` plays the role of `C()` ([[one-hot-encoding]]).

**Interactions must be explicit in linear models** — a linear model can't discover that water matters more with sun unless you add `water:sun`. Trees and neural nets learn such interactions by themselves.

**Column counts explode** — `(x1 + … + xk)**2` adds $\binom{k}{2}$ products. With many variables, that brings overfitting and collinearity, so prune with [[choosing-the-best-regression-equation]] or regularize.

## Exercises

**Basic** — Write the columns that `y ~ x1 * x3` builds for the 3-row example.

**Intermediate** — How many columns, including the intercept, does `(x1 + x2 + x3 + x4)**2` build? And `(x1 + x2 + x3 + x4)**3`?

**Advanced** — Show that `y ~ I(x1 + x2)` is the [[multiple-regression]] `y ~ x1 + x2` with the restriction $\beta_1=\beta_2$. How would you use `compare_f_test` to test that restriction?
