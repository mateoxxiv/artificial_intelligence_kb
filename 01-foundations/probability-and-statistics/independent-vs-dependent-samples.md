---
tags:
  - status/seed
  - probability
related:
  - "[[variance-of-a-difference]]"
  - "[[two-mean-t-test]]"
  - "[[paired-t-test]]"
  - "[[two-proportion-z-test]]"
  - "[[experimental-designs-for-controlling-variables]]"
  - "[[one-mean-t-test]]"
  - "[[standard-error-of-the-mean]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §9-3 Parte 1 (definitions; Ejemplos 1–3; Fundamentos)"
---

> **TL;DR** — Two samples are **dependent** when each value has a specific partner in the other sample (same subject twice, or a natural pair); pairing leaves the signal $\bar x - \bar y$ unchanged but cancels between-subject noise, so it changes the **standard error** and therefore the test.

---

## Intuition

Ask one question of the data: *does each value in sample 1 have a partner in sample 2?* If the rows could be shuffled without losing information, the samples are independent. If shuffling would destroy something (which "after" belongs to which "before"), they are dependent. A person compared with themselves acts as their own control, so all the ways people differ from each other drop out of the comparison. Different people in each group can't cancel that way.

## Mechanics

**Definitions** — *Independent*: values from one sample are not related, paired, or associated with values from the other. *Dependent (paired)*: each pair is two measurements on the same subject (before/after), or on two units tied by an inherent relationship (husband/wife, twins).

| Triola example | Type | Why |
|---|---|---|
| Words per day, 186 men vs. 210 women | independent | different people, no pairing |
| 67 students weighed in September and April | dependent | same student in both columns |
| Croup: 46 children low humidity vs. 46 high | **independent** | equal sizes and side-by-side columns are **not** pairing |

**Why the formula changes** — the signal is identical, because the mean of the differences equals the difference of the means: $\bar d = \bar y - \bar x$. Only the noise differs. By [[variance-of-a-difference]],
$$s_d^2 = s_x^2 + s_y^2 - 2\,s_{xy}$$
The independent test assumes $s_{xy} = 0$ and uses $\sqrt{s_1^2/n_1 + s_2^2/n_2}$ ([[two-mean-t-test]]). The paired test computes $s_d$ from the differences, so the covariance is built in, and runs a one-sample test on the $d_i$: $t = \bar d/(s_d/\sqrt n)$, df $= n - 1$ pairs ([[paired-t-test]]).

**Worked** — weights before 70, 80, 90 and after 72, 83, 91. Signal $= 2$ either way. $s_x^2 = 100$, $s_y^2 = 91$, $s_{xy} = 95$, so $s_d^2 = 100 + 91 - 190 = 1$.

```python
import numpy as np
from scipy import stats

before = np.array([70, 80, 90]); after = np.array([72, 83, 91])
d = after - before                                       # paired: work on differences
se_paired = d.std(ddof=1) / np.sqrt(len(d))              # ddof=1: sample s_d
t_paired = d.mean() / se_paired
print(round(se_paired, 3), round(t_paired, 2), round(2 * stats.t.sf(t_paired, len(d) - 1), 3))
# 0.577 3.46 0.074  (df = n - 1 = 2)
se_ind = np.sqrt(after.var(ddof=1) / 3 + before.var(ddof=1) / 3)  # ignores s_xy
print(round(se_ind, 2), round(d.mean() / se_ind, 2))     # 7.98 0.25
print(stats.ttest_rel(after, before))                    # t = 3.46, df = 2, P = 0.074
print(stats.ttest_ind(after, before, equal_var=False))   # t = 0.25, P = 0.81 (Welch df)
```

Same data, a 14× larger t: the independent SE (7.98) includes the 10 kg spread between people, and the paired SE (0.577) doesn't.

**You can't swap them** — independent test on paired data: drops a positive covariance, inflates the SE, and loses power. Paired test on independent data: there is no true partner, so $d_i$ depends on arbitrary row order and means nothing.

## In ML

**Same test set = paired** — two models scored on the same examples share the hard and easy cases, so their per-example errors are correlated. Use paired tests (McNemar, paired t on per-example losses, paired bootstrap). Treating the accuracies as independent hides real gains; see [[two-proportion-z-test]] for the independent case.

**Within-subject designs** — user studies, A/A/B tests on the same users, and before/after model rollouts are matched-pairs designs ([[experimental-designs-for-controlling-variables]]). They need far fewer subjects for the same power.

**Leakage of dependence** — splitting by row when one patient or user contributes several rows creates hidden dependence between train and test. Independence is a property of the sampling unit, not of the row.

## Exercises

**Basic** — Classify each: (a) blood pressure of 30 patients before and after a drug; (b) salaries of 50 engineers vs. 50 nurses; (c) heights of 20 husbands and their wives; (d) two models' accuracies on separate test sets.

**Intermediate** — Before 60, 65, 70, 75, 80; after 61, 67, 70, 77, 81. Run both tests. (Check: paired $t = 3.21$, df $= 4$, $P = 0.033$; Welch $t = 0.24$, $P = 0.82$.) Which design detects the change, and which covariance term explains it?

**Advanced** — Reverse the "after" column to 91, 83, 72 so the heaviest becomes the lightest. Compute $s_{xy}$ and $s_d$. Show that the paired SE now **exceeds** the independent SE. What does that say about when pairing helps?
