---
tags:
  - status/seed
  - probability
related:
  - "[[regression-line]]"
  - "[[multiple-regression]]"
  - "[[standard-error-of-estimate]]"
  - "[[prediction-interval]]"
  - "[[coefficient-of-determination]]"
  - "[[adjusted-r-squared]]"
  - "[[regression-requirements]]"
  - "[[residual-plot]]"
  - "[[mathematical-modeling]]"
  - "[[logistic-regression]]"
  - "[[supervised-learning-algorithms]]"
domain: probability
sources:
  - "https://www.statsmodels.org/stable/index.html"
  - "Seabold & Perktold (2010). Statsmodels: Econometric and Statistical Modeling with Python. Proc. SciPy."
  - "Breiman (2001). Statistical Modeling: The Two Cultures. Statistical Science 16(3)."
---

> **TL;DR** — statsmodels is Python's library for **statistical inference**. It fits a model and reports how uncertain every number is (SE, t, P-value, CI, F, diagnostics): the questions Triola asks. scikit-learn asks a different question: how well does the model predict new data?

---

## Intuition

Fitting a line gives you $b_0$ and $b_1$. Then the real questions start: is the slope different from 0? How wide is the interval for a new $\hat y$? Do the residuals meet the [[regression-requirements]]? scikit-learn returns the coefficients and stops there. statsmodels returns a **results object** that answers all of those questions. In Breiman's "two cultures", statsmodels serves the *data-modeling* culture (explain and test) and scikit-learn the *algorithmic* one (predict).

## Mechanics

**Two ways to fit.** The formula API, `smf.ols("y ~ x", df)`, adds the intercept and the [[dummy-variables-in-regression|dummies]] for you. The array API, `sm.OLS(y, sm.add_constant(X))`, needs `add_constant`: without it you fit a line through the origin.

**The results object, mapped to Triola:**

| Attribute | Triola concept |
|---|---|
| `params`, `bse`, `tvalues`, `pvalues`, `conf_int()` | $b_j$, their SEs, the t test of $H_0:\beta_j=0$, CIs |
| `rsquared`, `rsquared_adj` | [[coefficient-of-determination]], [[adjusted-r-squared]] |
| `ess`, `ssr`, `centered_tss` | SSR (explained), **SSE** (residuals, despite the name), SST |
| `mse_resid` | $s_e^2$, so $s_e$ = `np.sqrt(res.mse_resid)` ([[standard-error-of-estimate]]) |
| `fvalue`, `f_pvalue` | overall F test of [[multiple-regression]] |
| `get_prediction(new).summary_frame(alpha=0.05)` | `obs_ci_*` = [[prediction-interval]], `mean_ci_*` = CI for the mean |
| `resid`, `fittedvalues`, `get_influence()` | [[residual-plot]], [[influential-points]] (Cook's distance) |

**Models (all with the same formula syntax):** linear (`ols`, `wls`, `gls`, `glsar`, robust `rlm`, `quantreg`); GLMs (`glm` with a family, plus `logit` ([[logistic-regression]]), `probit`, `mnlogit`, `poisson` ([[poisson-distribution]]), `negativebinomial`); grouped data (`mixedlm`, `gee`); survival (`phreg`); smooth curves (`bs()` splines, `glmgam`).

**Nonlinear curves with `ols`.** OLS only needs the model to be linear in the **coefficients**, so you can transform x or y inside the formula ([[mathematical-modeling]]):

| Model | Formula | Back to y |
|---|---|---|
| Quadratic $y=c+bx+ax^2$ | `y ~ x + I(x**2)` | as is. `I()` is required: in a formula, `**` means interaction power |
| Logarithmic $y=a+b\ln x$ | `y ~ np.log(x)` | as is |
| Exponential $y=ab^x$ | `np.log(y) ~ x` | $a=e^{b_0}$, $b=e^{b_1}$; predict with `np.exp(res.predict(new))` |
| Power $y=ax^b$ | `np.log(y) ~ np.log(x)` | $a=e^{b_0}$, $b=b_1$ |
| Unknown smooth shape | `y ~ bs(x, df=4)` | as is |

For log-y models, `rsquared` and `ssr` are measured on ln y. To compare them with the other models, use SSE on y: `((df.y - np.exp(res.fittedvalues))**2).sum()`. Models that are nonlinear in the coefficients, such as logistic growth $K/(1+e^{-r(x-x_0)})$, need `scipy.optimize.curve_fit` instead.

**Beyond regression (`statsmodels.stats`, `tsa`):** t and z tests (`weightstats`), [[confidence-interval-for-proportion|Wilson intervals]] (`proportion_confint`), power and sample size (`stats.power`), P-value corrections for the [[multiple-testing-problem]] (`multipletests`), heteroscedasticity tests (`het_breuschpagan`), VIF for multicollinearity, ANOVA tables (`anova_lm`), Q-Q plots (`sm.qqplot`), and time series (`ARIMA`).

```python
import pandas as pd, statsmodels.formula.api as smf
df = pd.DataFrame({"pizza": [.15, .35, 1, 1.25, 1.75, 2],
                   "fare":  [.15, .35, 1, 1.35, 1.50, 2]})   # Triola Ch. 10
res = smf.ols("fare ~ pizza", df).fit()
print(res.params)                           # b0 = 0.0346, b1 = 0.945
print(res.rsquared, res.mse_resid ** 0.5)   # r² = 0.976, s_e = 0.123
pred = res.get_prediction(pd.DataFrame({"pizza": [2.25]}))
print(pred.summary_frame(alpha=0.05))       # ŷ = 2.16, PI (1.72, 2.60), CI (1.88, 2.44)
```

## In ML

**Diagnose before you deploy** — a model can score well on a test set while breaking its own assumptions. statsmodels' residual tests, VIF and influence measures catch leakage-like outliers and collinear features that cross-validation hides.

**Interpretable baselines** — when stakeholders ask "*why* does price go up?", a statsmodels summary with CIs answers that. A gradient-boosted model can't. A common workflow is to explain with statsmodels and predict with scikit-learn ([[supervised-learning-algorithms]]).

**A/B testing and experiments** — the `proportions_ztest`, power and `multipletests` functions are the standard toolkit for product experiments. That's inference, not prediction.

## Exercises

**Basic** — Using the pizza fit, which attribute gives SSE? Compute $s_e$ from it by hand, with $n-2$ df.

**Intermediate** — Fit `fare ~ pizza - 1` (no intercept). Why does its `rsquared` jump, and why isn't it comparable with the model that has an intercept?

**Advanced** — Show that `res.fvalue` equals `res.tvalues["pizza"]**2` for one predictor. Then explain why that equality fails once there are two predictors.
