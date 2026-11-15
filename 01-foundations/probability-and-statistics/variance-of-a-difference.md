---
tags:
  - status/seed
  - probability
related:
  - "[[random-variable]]"
  - "[[mean-and-variance-of-a-probability-distribution]]"
  - "[[expected-value]]"
  - "[[standard-error-of-the-mean]]"
  - "[[two-proportion-z-test]]"
  - "[[two-mean-t-test]]"
  - "[[independent-vs-dependent-samples]]"
  - "[[binomial-mean-and-variance]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-3 (Fundamentos); also used in §9-2 (Fundamentos) — independent case only (variances add); Triola does not give the covariance term"
  - "Blitzstein, J. K. & Hwang, J. Introduction to Probability, 2nd ed., §7.3 (Covariance and correlation) — general rule Var(X ± Y) = Var X + Var Y ± 2 Cov(X, Y), independently sourced"
---

> **TL;DR** — $\operatorname{Var}(X \pm Y) = \operatorname{Var}X + \operatorname{Var}Y \pm 2\operatorname{Cov}(X,Y)$: for independent variables the variances **add even when you subtract**, and the covariance term is the only thing that can shrink the noise of a difference.

---

## Intuition

Subtract two noisy numbers and the noise does not cancel: each one wobbles on its own, so the gap wobbles by both amounts. Two people each guess a distance with some error. The difference between their guesses is *less* reliable than either guess, not more. Noise can only cancel when the two wobbles move **together**. If both scales in a lab read 2 kg too high on the same day, the difference between them is unaffected. That shared movement is covariance, and it is the whole reason paired designs work.

## Mechanics

**Derivation** — let $\mu_X = E[X]$, $\mu_Y = E[Y]$. Since $E[X - Y] = \mu_X - \mu_Y$, apply the definition of variance:
$$\operatorname{Var}(X - Y) = E\big[((X-\mu_X) - (Y-\mu_Y))^2\big] = \underbrace{E[(X-\mu_X)^2]}_{\operatorname{Var}X} + \underbrace{E[(Y-\mu_Y)^2]}_{\operatorname{Var}Y} - 2\underbrace{E[(X-\mu_X)(Y-\mu_Y)]}_{\operatorname{Cov}(X,Y)}$$
The minus sign survives only in the cross term, because the squared terms are always positive. If $X, Y$ are independent, $E[XY] = E[X]E[Y]$, so $\operatorname{Cov}(X,Y) = 0$ and $\operatorname{Var}(X - Y) = \operatorname{Var}X + \operatorname{Var}Y$.

**Applied to two sample means** — for independent samples, $\operatorname{Var}(\bar x_i) = \sigma_i^2/n_i$ ([[standard-error-of-the-mean]]), so
$$\sigma_{\bar x_1 - \bar x_2} = \sqrt{\frac{\sigma_1^2}{n_1} + \frac{\sigma_2^2}{n_2}}$$
Plug in $s_1, s_2$ and you get the standard error of [[two-mean-t-test]]. Plug in $p_iq_i$ and you get the standard error of [[two-proportion-z-test]]. Triola's word counts: $\sqrt{8632.5^2/186 + 7301.2^2/210} = 809.0$.

| Case | Formula | Why it matters |
|---|---|---|
| General | $\sigma_X^2 + \sigma_Y^2 - 2\rho\,\sigma_X\sigma_Y$ | covariance written as $\rho\,\sigma_X\sigma_Y$ |
| Independent ($\rho = 0$) | $\sigma_X^2 + \sigma_Y^2$ | §9-2 and §9-3: independent samples |
| Positive correlation ($\rho > 0$) | smaller than the sum | §9-4: pairing removes shared noise |
| Linear combination | $a^2\sigma_X^2 + b^2\sigma_Y^2 + 2ab\operatorname{Cov}$ | the general rule; $a=1, b=-1$ gives the above |

```python
import numpy as np

rng = np.random.default_rng(0)
cov = [[100, 80], [80, 100]]                        # sigma = 10 each, rho = 0.8
x, y = rng.multivariate_normal([0, 0], cov, size=200_000).T
print(np.var(x - y))                                # ~40  = 100 + 100 - 2*80 (paired)
print(np.var(x - rng.permutation(y)))               # ~200 = 100 + 100 (pairing broken)
print(np.var(x + y))                                # ~360 = 100 + 100 + 2*80
```

Shuffling $y$ keeps both variances the same but destroys the covariance. The variance of the difference jumps from 40 to 200.

## In ML

**Paired model comparison** — two models scored on the **same** test set make errors on the same hard examples, so their per-example losses are positively correlated. Treating the two accuracies as independent overstates $\operatorname{Var}(\text{acc}_A - \text{acc}_B)$ and hides real differences. Paired tests (McNemar's test, paired t-test on per-example losses, paired bootstrap) use the covariance term; see [[independent-vs-dependent-samples]].

**Variance reduction in simulation and RL** — common random numbers (feed both policies the same random seed) and control variates (subtract a correlated baseline, as in REINFORCE with a baseline) both work by making $\operatorname{Cov} > 0$ in a difference, so the gradient or comparison estimate has lower variance.

**Ensembles** — the same algebra for sums gives the variance of an average of $M$ predictors with correlation $\rho$: $\rho\sigma^2 + (1-\rho)\sigma^2/M$. Random forests decorrelate their trees (feature subsampling) to push $\rho$ down, because averaging can't remove the $\rho\sigma^2$ floor.

## Exercises

**Basic** — $X, Y$ independent, $\sigma_X = 3$, $\sigma_Y = 4$. Find $\sigma_{X-Y}$ and $\sigma_{X+Y}$. (Check: both equal 5.)

**Intermediate** — Same SDs, but $\rho = 0.5$. Find $\sigma_{X-Y}$ (check: $\sqrt{13} \approx 3.61$) and $\sigma_{X+Y}$ (check: $\sqrt{37} \approx 6.08$). Which design benefits, paired measurements of a difference or of a total?

**Advanced** — Prove $\operatorname{Var}(aX + bY) = a^2\operatorname{Var}X + b^2\operatorname{Var}Y + 2ab\operatorname{Cov}(X,Y)$. Then show that $\operatorname{Var}(X - Y) = 0$ exactly when $Y = X + c$ almost surely. Why is the tempting rule $\operatorname{Var}(X-Y) = \operatorname{Var}X - \operatorname{Var}Y$ impossible in general? (Hint: try $\operatorname{Var}X < \operatorname{Var}Y$.)
