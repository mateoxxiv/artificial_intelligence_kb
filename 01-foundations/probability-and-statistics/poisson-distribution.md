---
tags:
  - status/growing
  - probability
related:
  - "[[probability-distributions]]"
  - "[[binomial-distribution]]"
  - "[[poisson-approximation-to-binomial]]"
  - "[[exponential-distribution]]"
domain: probability
sources:
  - "Triola, Estadística 11e, §5-5 (Distribución de Poisson)"
  - "https://mml-book.github.io/book/mml-book.pdf"
  - "https://www.packtpub.com/"
  - "https://www.khanacademy.org/math/statistics-probability"
---

> **TL;DR** — Counts rare independent events in a fixed interval. PMF = λ^k · e^{−λ} / k!. Signature property: E[X] = Var(X) = λ — a necessary check, not a definition (other distributions can share it). Use this equality as a diagnostic.

---

## Intuition

Poisson answers: "I know events arrive at an average rate of λ per hour. How likely am I to see exactly k arrivals in the next hour?" It's the limiting case of Binomial when you chop the interval into infinitely many tiny sub-intervals — which is also why it can serve as a [[poisson-approximation-to-binomial|shortcut for a large-n, small-p binomial]].

The key diagnostic: in Poisson data, the mean should equal the variance. If your count data has variance much greater than mean (overdispersion), Poisson is the wrong model.

**Tiny example: a rare event is many tiny chances, and that forces mean = variance.** A shop gets 2 customers per hour on average. Cut the hour into n small slices, and say each slice has a chance 2/n of one customer. The count is then Binomial(n, 2/n): the mean is always n × 2/n = 2, and the variance is n × p × (1 − p) = 2 × (1 − p).

| Slices n | Chance per slice p | P(0 customers) | Mean | Variance |
|---|---|---|---|---|
| 6 (10 minutes) | 1/3 | 0.0878 | 2 | 1.333 |
| 60 (minutes) | 1/30 | 0.1308 | 2 | 1.933 |
| 3600 (seconds) | 1/1800 | 0.1353 | 2 | 1.999 |
| Poisson(2) | → 0 | e⁻² ≈ 0.1353 | 2 | 2 |

The thinner the slices, the smaller p, so the factor (1 − p) gets close to 1 and the variance climbs up to the mean. In the limit, the binomial becomes Poisson(2) and mean = variance = 2 exactly. That is why the one parameter λ is both the mean and the variance.

## Mechanics

**PMF** (derived from Binomial limit: n→∞, p→0, np=λ):
$$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \quad k = 0, 1, 2, \ldots$$

$$E[X] = \lambda \qquad \text{Var}(X) = \lambda \qquad \sigma = \sqrt{\lambda}$$

(Triola §5-5 writes the rate as $\mu$; $\mu = \lambda$. The distribution has just **one** parameter — the mean — hence $\sigma=\sqrt{\mu}$.)

**Four requirements.** (1) $x$ = number of occurrences in an interval (time, distance, area, volume…); (2) occurrences are random; (3) independent of each other; (4) uniformly distributed over the interval.

**Contrast with the [[binomial-distribution|binomial]].** Binomial depends on *two* parameters ($n, p$) and $x$ is capped at $n$; Poisson depends on *one* ($\mu$) and $x$ has **no upper bound** ($0,1,2,\dots$).

**Overdispersion diagnostic:** if Var(X) >> E[X], data is not Poisson (use Negative Binomial).

**Goodness of fit.** To test whether counts are Poisson, compare *observed* frequencies to *expected* ones, $N\cdot P(x)$. Triola's earthquake data (93 quakes in 100 years → $\mu=0.93$) matches its Poisson expected frequencies closely, so Poisson is a good model there.

```python
import numpy as np
from math import factorial
from scipy.stats import poisson

lam = 3.0
k = np.arange(30)                    # truncate the infinite support; tail is negligible
pmf = np.array([lam**i * np.exp(-lam) / factorial(i) for i in k])
print(pmf[0].round(4), pmf.sum().round(6))   # 0.0498 1.0  (P(X=0) = e^-3)
mean = np.sum(k * pmf)                       # 3.0
var = np.sum((k - mean)**2 * pmf)            # 3.0 → E[X] = Var(X) = lam
print(mean.round(4), var.round(4))

# SciPy equivalent
print(poisson.pmf(0, lam).round(4), poisson.mean(lam), poisson.var(lam))  # 0.0498 3.0 3.0

# Overdispersion diagnostic on data: Var/Mean should be ~1 for Poisson
rng = np.random.default_rng(0)
samples = rng.poisson(lam=lam, size=100_000)
print(round(samples.var(ddof=1) / samples.mean(), 2))  # ~1.0
```

> Runnable: [[code/foundations/poisson_distribution.py]]

## In ML

**NLP word counts.** Word frequency per document roughly follows Poisson for rare words. The simplest language models assume Poisson word generation — more sophisticated models (unigram, n-gram) refine this.

**Anomaly detection.** If you know the expected rate λ of some event (normal server requests, API calls), you can flag time windows where the observed count is in the tail of Poisson(λ). P(X=0) for Poisson(3) = e^{-3} ≈ 0.05 — no events in a window where 3 are expected is already unusual.

**Poisson regression.** When the target is a count (number of accidents, purchases, page views), use Poisson regression instead of linear regression — it avoids negative predictions and has the right distributional assumption.

## Exercises

**Basic** — Compute P(X=0) for Poisson(3). Interpret what it means in a server request monitoring context.

**Intermediate** — Explain why Var = E is a diagnostic for Poisson. What does overdispersion (Var >> E) imply about the data generation process?

**Advanced** — Give two examples from ML where Poisson is the appropriate model and two where it is not. For the non-examples, what alternative distribution would you use?
