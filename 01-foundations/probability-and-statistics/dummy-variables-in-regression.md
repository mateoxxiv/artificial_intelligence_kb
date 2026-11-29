---
tags:
  - status/seed
  - probability
related:
  - "[[multiple-regression]]"
  - "[[one-hot-encoding]]"
  - "[[logistic-regression]]"
  - "[[pooled-two-mean-t-test]]"
  - "[[data-types-and-levels-of-measurement]]"
  - "[[bernoulli-distribution]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §10-5 Parte 2 (Variables ficticias o indicadoras; Ejemplo 3, Tabla 10-8)"
---

> **TL;DR** — A dummy (indicator) variable codes a two-category trait as 0/1. As a **predictor**, its coefficient is the vertical gap between two parallel regression surfaces: the group difference with the other x's held fixed. As a **response**, ordinary regression no longer applies, and you need logistic regression.

---

## Intuition

Sex isn't a number, but "is this child a son?" is a yes/no question you can write as 1/0. Put that column into the equation. For daughters (0) the term vanishes. For sons (1) it adds a constant. The result is one equation that behaves like two identical lines, or planes, shifted up or down. The coefficient is the size of the shift.

## Mechanics

**Coding.** 0 = "failure" or reference group, 1 = "success" or the other group. A variable with only two values is *dichotomous*.

**As a predictor.** $\hat y=b_0+b_1x_1+b_2x_2+b_3D$ splits into
$D=0:\ \hat y=b_0+b_1x_1+b_2x_2$ and $D=1:\ \hat y=(b_0+b_3)+b_1x_1+b_2x_2$.
The slopes are the same and the intercepts differ, so $b_3$ is the predicted gap between groups at **any** fixed $x_1,x_2$. Swapping the coding (1 = daughter) flips the sign of $b_3$ and changes nothing else.

**Ej. 3 (Tabla 10-8, n = 20):** $\hat y=25.6+0.377\,\text{mother}+0.195\,\text{father}+4.15\,\text{sex}$ (0 = daughter, 1 = son).
Mother 63 in, father 69 in: daughter $25.6+0.377(63)+0.195(69)=62.8$ in, son $62.8+4.15=67.0$ in. Given the parents' heights, a son is predicted 4.15 in taller than a daughter. (The coefficients were independently checked from Tabla 10-8: 25.588, 0.377, 0.195, 4.148.)

| Dummy's role | Method | Why |
|---|---|---|
| Predictor (x) | multiple regression (this section) | y is still continuous with normal errors |
| Response (y) | [[logistic-regression]] | $\hat y$ must be a probability in [0, 1], and a line escapes that range |
| Category with c > 2 levels | c − 1 dummies | c dummies always sum to 1, which is perfect collinearity with $b_0$ ([[one-hot-encoding]]) |

**Bridge to Ch. 9.** Regress y on the dummy alone: $b_0=\bar y_0$, $b_1=\bar y_1-\bar y_0$, and the slope's t test is *exactly* the [[pooled-two-mean-t-test]]. A two-group comparison is a regression with one dummy.

```python
import statsmodels.formula.api as smf   # df: mother, father, sex (0/1), height
res = smf.ols("height ~ mother + father + sex", data=df).fit()
new = {"mother": [63, 63], "father": [69, 69], "sex": [0, 1]}
print(res.predict(new))   # 62.8 (daughter), 67.0 (son): gap = coef of sex = 4.15
```

## In ML

**One-hot encoding is dummy coding** — categorical features enter linear models as c − 1 indicator columns. Each weight is that category's offset from the dropped baseline.

**Interactions break "parallel"** — add `mother:sex` and the slopes can differ by group. Tree models find such interactions automatically, while linear models need them spelled out.

**Fairness audits** — the coefficient of a protected-attribute dummy, holding other features fixed, is a first (and imperfect) measure of a model's group gap.

## Exercises

**Basic** — Use Ej. 3 to predict a son's height for a 60-in mother and a 72-in father.

**Intermediate** — Recode sex as 1 = daughter, 0 = son. Write the new equation without refitting.

**Advanced** — Prove that regressing y on a single 0/1 dummy gives $b_1=\bar y_1-\bar y_0$, and that its t statistic equals the pooled two-sample t.
