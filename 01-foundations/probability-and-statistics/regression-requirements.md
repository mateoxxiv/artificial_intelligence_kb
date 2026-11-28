---
tags:
  - status/seed
  - probability
related:
  - "[[regression-line]]"
  - "[[residual-plot]]"
  - "[[influential-points]]"
  - "[[scatterplot]]"
  - "[[histogram]]"
  - "[[normal-quantile-plot]]"
  - "[[assessing-normality]]"
  - "[[correlation-hypothesis-test]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[pooled-two-mean-t-test]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-3 (Requisitos; Ejemplo 1 Verificación de requisitos; Análisis completo de regresión)"
---

> **TL;DR** — Fitting a least-squares line needs no assumptions. *Trusting* it for inference needs the formal model: for each x, y is normal, with the **same SD**, and with a mean **on one line**. Check this with the scatterplot, the [[residual-plot]], and a residual normality check.

---

## Intuition

The formulas for $b_0, b_1$ will happily fit a line to a parabola, a funnel, or a cloud dominated by one point. The requirements are what turn "a line" into "the right line, with honest uncertainty." Picture a vertical slice of the scatterplot at each x. The formal model says every slice is a bell curve, all the bells have the same width, and their centers line up on a straight line.

## Mechanics

**Simplified requirements (what Triola asks you to check):**
1. The paired $(x, y)$ data are a random sample of quantitative data.
2. The [[scatterplot]] shows points that roughly follow a straight line.
3. Outliers are removed only if they are known errors. Otherwise, assess their effect ([[influential-points]]).

**Formal requirements, which items 2–3 approximate.** The model is $y=\beta_0+\beta_1x+\varepsilon$ with $\varepsilon\sim N(0,\sigma^2)$ independently. For each fixed x:

| Formal requirement | Breaks when… | How to check |
|---|---|---|
| **Linear**: the means of y lie on one line | Curved pattern | Scatterplot, curve in the [[residual-plot]] |
| **Equal SD** for every x | Points hug the line in one region and spread out in another | Fan or funnel in the residual plot |
| **Normal** y at each x | Skewed or heavy-tailed residuals | [[histogram]] or [[normal-quantile-plot]] of the residuals |
| **Independent** observations | Time trends, clustering | Residuals plotted in time order |

**Robustness:** Triola notes that the methods are not much affected if normality and equal SDs only hold approximately. Linearity and independence are the critical ones. A wrong shape biases *every* prediction, and dependence makes the uncertainty look smaller than it is.

**Why the residuals, not y?** The y values *should* change with x. Only what is left after removing the line, $e=y-\hat y$, is supposed to look like pure noise. So all three checks are run on residuals.

**Complete regression analysis (Triola's 4 steps):**
1. Scatterplot: straight-line pattern and no outliers. If there are outliers, compare the results with and without them.
2. Residual plot: no pattern and no widening or narrowing.
3. Histogram or normal quantile plot of the residuals: approximately normal.
4. Check for any pattern caused by time.

**Ej. 1 (pizza):** SRS assumed, the scatterplot is linear, and there are no outliers, so the simplified requirements are met. The residual plot still widens, which the simplified checklist misses ([[residual-plot]]).

## In ML

**OLS diagnostics in practice** — `statsmodels` reports exactly these checks. When the equal-SD requirement fails (heteroskedasticity), the coefficients are still unbiased but the standard errors are wrong, so robust (HC) standard errors are used. This is the same move as switching from the [[pooled-two-mean-t-test]] to Welch's.

**Prediction vs. inference** — a model used *only* to predict, and judged on a held-out set, needs mainly linearity and a stable distribution. Normality matters for p-values and intervals, not for the point predictions.

**Independence and leakage** — time-ordered data (sales, sensor logs) have autocorrelated residuals. A random train/test split then overstates accuracy, which is step 4 showing up in ML.

## Exercises

**Basic** — For each failure (curve, funnel, skewed residuals, time trend), name the requirement it violates.

**Intermediate** — You fit price ~ size for apartments. The residual spread grows with size. Which requirement fails? Would modelling log(price) help, and why?

**Advanced** — Show that the least-squares formulas themselves never use normality. Which later results (the t test for the slope, prediction intervals) do need it, and which of those does a large n rescue?
