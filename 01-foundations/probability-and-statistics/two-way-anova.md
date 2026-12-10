---
tags:
  - status/seed
  - probability
related:
  - "[[one-way-anova]]"
  - "[[f-distribution]]"
  - "[[model-formula-syntax]]"
  - "[[dummy-variables-in-regression]]"
  - "[[multiple-regression]]"
  - "[[experimental-design-principles]]"
  - "[[requirements-of-inference-procedures]]"
  - "[[choosing-a-hypothesis-test]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §12-3 (ANOVA de dos factores; Tablas 12-3, 12-4, 12-5, Figuras 12-3 y 12-4, Ejemplos 1 y 2)"
---

> **TL;DR**: When data are classified by two factors, test the **interaction** first: F = MS_AB / MS_err. If it is significant, stop, because neither factor has a single effect. If not, test the row factor and the column factor, each with its own F against the same MS_err.

---

## Intuition

Peanut butter is good, jelly is good, and together they are better. Ketchup is good and ice cream is good, but together they are bad. When two factors **interact**, the effect of one depends on the level of the other, so "the effect of ketchup" has no single answer. Two-way ANOVA is not one-way ANOVA run twice. It also checks whether the factors combine additively. In an **interaction plot** (cell means of one factor, one line per level of the other), parallel lines mean no interaction and crossing or fanning lines mean interaction.

## Mechanics

**Notation.** Factor A (rows) has **a** levels and factor B (columns) has **b** levels. Each of the a·b **cells** holds **n** values (a *balanced* design), so N = abn. Triola's Table 12-3: type (foreign, domestic) × size (compact, midsize, large), with n = 3, so N = 18. Write x̄ᵢ. for a row mean, x̄.ⱼ for a column mean, x̄ᵢⱼ for a cell mean, and $\bar{\bar x}$ for the grand mean.

**Model and decomposition.** $x_{ijk}=\mu+\alpha_i+\beta_j+\gamma_{ij}+\varepsilon_{ijk}$. Without interaction ($\gamma_{ij}=0$), each cell mean is predicted by row effect + column effect. The interaction is whatever that additive prediction misses: $\bar x_{ij}-\bar x_{i\cdot}-\bar x_{\cdot j}+\bar{\bar x}$. With a balanced design the cross terms cancel, as in [[one-way-anova]]:
$$SS_{tot}=\underbrace{bn\sum_i(\bar x_{i\cdot}-\bar{\bar x})^2}_{SS_A}+\underbrace{an\sum_j(\bar x_{\cdot j}-\bar{\bar x})^2}_{SS_B}+\underbrace{n\sum_{ij}(\bar x_{ij}-\bar x_{i\cdot}-\bar x_{\cdot j}+\bar{\bar x})^2}_{SS_{AB}}+\underbrace{\sum(x-\bar x_{ij})^2}_{SS_{err}}$$
Each MS = SS/df estimates σ² under its own H0, and MS_err estimates σ² whatever is true. Every F is therefore MS_effect / MS_err, **right-tailed** ([[f-distribution]]).

| Source | df | F | Crash tests (Table 12-3) |
|---|---|---|---|
| Interaction A×B | (a − 1)(b − 1) = 2 | MS_AB / MS_err | 7.389 / 21.611 = **0.34**, P = 0.717 (F₀.₀₅ = 3.885) |
| Row A (type) | a − 1 = 1 | MS_A / MS_err | 117.556 / 21.611 = **5.44**, P = 0.038 (F₀.₀₅ = 4.747) |
| Column B (size) | b − 1 = 2 | MS_B / MS_err | 77.389 / 21.611 = **3.58**, P = 0.060 (F₀.₀₅ = 3.885) |
| Error | ab(n − 1) = 12 | n/a | SS = 259.33 |

**Procedure (Figure 12-4).** (1) Test H0 of no interaction. If P ≤ α, **stop**: report cell means, not main effects. (2) Otherwise test H0 of equal row means and H0 of equal column means. Here the interaction is absent, type matters (reject) and size does not (fail to reject).

**Requirements.** Each cell ≈ normal; equal σ; SRS of quantitative data; independent samples; two factors; **balanced** (equal n per cell). In this example the cell variances run from 1.0 to 46.3, about 46× and far past Box's 9× rule for one-way ANOVA. Triola waves it through because n = 3 makes variance tests weak. You should be skeptical.

**One observation per cell (Table 12-5).** With n = 1 there is no within-cell variation, so SS_err = 0 and the interaction cannot be tested. You must **assume** no interaction, and the interaction term becomes the error term with (a − 1)(b − 1) = 2 df: type F = 6 / 4.5 = 1.33 (P = 0.368), size F = 46.5 / 4.5 = 10.33 (P = 0.088).

```python
import numpy as np, pandas as pd
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
y = [44, 54, 43, 41, 49, 47, 32, 45, 42,     # foreign: compact x3, midsize x3, large x3
     43, 44, 42, 43, 37, 34, 37, 38, 33]     # domestic
df = pd.DataFrame({"y": y, "type": np.repeat(["foreign", "domestic"], 9),
                   "size": np.tile(np.repeat(["compact", "midsize", "large"], 3), 2)})
# Manual: the error term is the spread around each CELL mean
cell_mean = df.groupby(["type", "size"])["y"].transform("mean")
ms_err = ((df["y"] - cell_mean) ** 2).sum() / (2 * 3 * (3 - 1))  # 259.33 / 12 = 21.611
# statsmodels: * means main effects + interaction (type + size + type:size)
model = ols("y ~ C(type) * C(size)", data=df).fit()
print(anova_lm(model, typ=2))  # interaction F 0.342 P 0.717; type 5.440 P 0.038; size 3.581 P 0.060
# One-way on size alone: F 2.96, P 0.082. Type's variance stays in the error term.
print(anova_lm(ols("y ~ C(size)", data=df).fit()))
```

## In ML

**The second factor buys power.** A one-way ANOVA on size gives P = 0.082. The two-way model removes type's 117.6 from the error term, and P drops to 0.060. This is **blocking** ([[experimental-design-principles]]): explain a nuisance factor so the noise yardstick shrinks.

**Feature interactions.** `C(a) * C(b)` is a [[multiple-regression]] on [[dummy-variables-in-regression]] plus their products ([[model-formula-syntax]]). A linear model only finds an interaction you spell out. Trees and neural nets learn interactions on their own, and this test tells you whether one is real.

**Factorial hyperparameter sweeps.** Learning rate × batch size is a two-way design with seeds as replicates. A significant interaction means you can't tune one knob while holding the other fixed. Tune them jointly.

## Exercises

**Basic**: Using the table, decide each of the three tests at α = 0.05 by the critical-value method. Which decision is closest to the line?

**Intermediate**: Compute SS_A and SS_B by hand from the row means (44.1, 39.0), column means (45.0, 41.8, 37.8) and grand mean 41.56, then recover SS_AB from the six cell means.

**Advanced**: Show that the cross terms in the decomposition vanish only when the design is balanced. Then explain why `anova_lm(typ=1)` and `typ=2` give different SS for unbalanced data.
