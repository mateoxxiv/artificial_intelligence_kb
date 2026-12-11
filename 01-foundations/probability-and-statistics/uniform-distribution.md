---
tags:
  - status/seed
  - probability
related:
  - "[[probability-density-function]]"
  - "[[standard-normal-distribution]]"
  - "[[cdf-and-quantiles]]"
  - "[[monte-carlo-simulation]]"
  - "[[three-methods-of-assigning-probability]]"
  - "[[triola-estadistica]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §6-2 (Distribuciones uniformes, Ejemplos 1–2)"
---

> **TL;DR** — The continuous uniform on $[a,b]$ is a flat rectangle of height $1/(b-a)$, so every probability is just **width × height**. It is the simplest case of "area = probability."

---

## Intuition

"Any value in the range is equally likely." That is the continuous version of a fair die. Because the curve is flat, the density is a rectangle, and you never need calculus: every probability is the area of a smaller rectangle.

Triola uses it as a teaching bridge before the normal. The normal's bell is hard to measure, but the *principle* is identical: find the area of the region you care about.

**Tiny example: probability = width × height.** The bus comes at a random moment in the next 10 minutes, any moment equally likely. Draw a flat rectangle from 0 to 10. Its total area must be 1, and its width is 10, so its height must be 1/10 = 0.1.

| Question | Width | × Height | = Probability |
|---|---|---|---|
| wait less than 3 min | 3 | 0.1 | 0.3 |
| wait between 4 and 6 min | 2 | 0.1 | 0.2 |
| wait more than 8 min | 2 | 0.1 | 0.2 |
| wait exactly 5 min | 0 | 0.1 | 0 |
| wait between 0 and 10 min | 10 | 0.1 | 1 |

Only the width matters, not where the slice sits: 4 to 6 and 8 to 10 have the same chance. A single exact moment has width 0, so its probability is 0. The average wait is the middle of the range, 5 minutes.

## Mechanics

$X \sim U(a,b)$ has [[probability-density-function|density]]

$$f(x) = \frac{1}{b-a}, \quad a \le x \le b \quad (\text{0 elsewhere})$$

**Where the height comes from.** The rectangle has width $b-a$ and must have area 1, so the height is forced: height $= 1/\text{range}$.

$$P(c \le X \le d) = \underbrace{(d-c)}_{\text{width}} \cdot \underbrace{\frac{1}{b-a}}_{\text{height}} = \frac{d-c}{b-a}$$

**Worked (Newport Power and Light).** Voltage is uniform on [123.0, 125.0] V. Range = 2, so height = 0.5. Then
$P(X > 124.5) = (125.0-124.5)\times 0.5 = 0.25$.

| Property | Formula | Why it matters |
|---|---|---|
| Height | $1/(b-a)$ | forced by total area = 1 |
| Mean | $(a+b)/2$ | the center, by symmetry |
| Variance | $(b-a)^2/12$ | spread grows with the square of the width |
| CDF | $(x-a)/(b-a)$ | a straight line from 0 to 1, see [[cdf-and-quantiles]] |

```python
from scipy.stats import uniform
a, b = 123.0, 125.0                       # voltage ~ U(123.0, 125.0)
height = 1 / (b - a)                      # 0.5   forced by total area = 1
print((b - 124.5) * height)               # 0.25  P(X > 124.5) = width × height
print((a + b) / 2, (b - a) ** 2 / 12)     # 124.0 0.333  mean and variance
V = uniform(loc=a, scale=b - a)           # scipy: loc = a, scale = b − a (NOT b: classic gotcha)
print(V.pdf(124), V.sf(124.5))            # 0.5 0.25
print(V.mean(), V.var())                  # 124.0 0.333
```

## In ML

**The seed of all randomness.** `np.random.rand()` gives $U(0,1)$, and every other distribution is sampled by transforming it. [[cdf-and-quantiles|Inverse transform sampling]] returns $F^{-1}(u)$ for $u \sim U(0,1)$. It also powers [[monte-carlo-simulation]].

**Initialization and search.** Xavier/Glorot *uniform* init draws weights from $U(-r, r)$, with $r$ chosen using the variance formula $(b-a)^2/12$ so that activations keep a stable variance. Random hyperparameter search samples from uniforms (often on a log scale for learning rates).

## Exercises

**Basic** — A bus arrives uniformly between 0 and 20 minutes. Find the height of the density, $P(\text{wait} < 5)$, and the mean wait.

**Intermediate** — Derive $E[X]=(a+b)/2$ and $\text{Var}(X)=(b-a)^2/12$ by integration.

**Advanced** — Glorot uniform uses $U(-r, r)$ with target variance $2/(n_{in}+n_{out})$. Use the variance formula to derive $r = \sqrt{6/(n_{in}+n_{out})}$.
