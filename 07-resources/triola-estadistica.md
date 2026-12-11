---
tags:
  - status/seed
  - literature
  - probability-and-statistics
type: book
domain: probability
sources:
  - "Triola, Mario F. Estadística. 11ª edición (technology update). Pearson Educación, México, 2013. ISBN 978-607-32-1768-2."
author: "Mario F. Triola"
date_read: "2026-08-02 (in progress; Ch. 7 added 2026-10-17; Ch. 8 §8-2 added 2026-10-28; §8-3 added 2026-11-03; §8-4 added 2026-11-05; §8-5 added 2026-11-07; §8-6 added 2026-11-08; §9-2 added 2026-11-09; §9-3 added 2026-11-15; §9-5 added 2026-11-18; §10-2 added 2026-11-21; §10-3 added 2026-11-28; §10-4 added 2026-11-28; §10-5 added 2026-11-29; §10-6 added 2026-11-29; §11-2 added 2026-12-01)"
---

> [!tip] Quick reference: start here
> - [[distributions-in-triola]]: every distribution in the book, what it models and which tests use it
> - [[choosing-a-hypothesis-test]]: pick the test from the data type, the parameter and the number of samples
> - [[requirements-of-inference-procedures]]: the requirements of every interval and test, side by side

## Summary

*Elementary Statistics* (Spanish edition: *Estadística*) is one of the most widely used introductory statistics textbooks, known for building every technique from real, worked datasets rather than abstract formulas alone. It moves from descriptive statistics and probability through the standard inferential toolkit — estimation, hypothesis testing, regression, and ANOVA — with a strong emphasis on interpreting results, not just computing them. Chapters 1–7 (through §7-3) are captured so far in the chapter-by-chapter map below; Chapters 8–12 will fill in as pages are shared.

---

## Chapter / Class Map

> Provisional — based on this book's well-known standard structure for the 11th edition (technology update). To be confirmed/corrected chapter-by-chapter as we actually read through it.

| Ch  | Topic                                                    | Vault notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| --- | -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Introduction to Statistics                               | [[population-and-sample]], [[parameter-vs-statistic]], [[data-types-and-levels-of-measurement]], [[principles-of-statistical-thinking]], [[statistical-significance]], [[common-misuses-of-statistics]]                                                                                                                                                                                                                                                                                                               |
| 2   | Summarizing and Graphing Data                            | [[frequency-distribution]], [[relative-frequency-distribution]], [[histogram]], [[characteristics-of-data]], [[frequency-polygon]], [[ogive]], [[dot-plot]], [[stem-and-leaf-plot]], [[bar-graph]], [[pareto-chart]], [[pie-chart]], [[scatterplot]], [[time-series-graph]], [[principles-of-effective-graphs]]                                                                                                                                                                                                       |
| 3   | Statistics for Describing, Exploring, and Comparing Data | [[measures-of-center]], [[skewness]], [[weighted-mean]], [[measures-of-variation]], [[chebyshevs-theorem]], [[coefficient-of-variation]], [[z-score]], [[percentiles]], [[quartiles-and-iqr]], [[five-number-summary-and-boxplots]]                                                                                                                                                                                                                                                                                   |
| 4   | Probability                                              | [[probability-fundamentals]], [[sample-space-and-events]], [[three-methods-of-assigning-probability]], [[law-of-large-numbers]], [[complementary-events]], [[addition-rule]], [[multiplication-rule]], [[conditional-probability]], [[monte-carlo-simulation]], [[counting-and-combinatorics]], [[bayes-theorem]], [[odds]]                                                                                                                                                                                           |
| 5   | Discrete Probability Distributions                       | [[random-variable]], [[discrete-probability-distribution]], [[mean-and-variance-of-a-probability-distribution]], [[expected-value]], [[identifying-unusual-results]], [[bernoulli-distribution]], [[binomial-distribution-requirements]], [[binomial-distribution]], [[binomial-mean-and-variance]], [[hypergeometric-distribution]], [[poisson-distribution]], [[poisson-approximation-to-binomial]]                                                                                                                 |
| 6   | Normal Probability Distributions                         | [[normal-distribution]], [[probability-density-function]], [[uniform-distribution]], [[standard-normal-distribution]], [[critical-values-and-z-alpha]], [[cdf-and-quantiles]], [[normal-probabilities-via-standardization]], [[finding-values-from-normal-areas]], [[sampling-distribution]], [[unbiased-and-biased-estimators]], [[bias-correction]], [[central-limit-theorem]], [[standard-error-of-the-mean]], [[probabilities-for-sample-means]], [[normal-approximation-to-binomial]], [[continuity-correction]] |
| 7   | Estimates and Sample Sizes                               | [[point-estimate]], [[confidence-interval]], [[confidence-interval-for-proportion]], [[margin-of-error]], [[interpreting-confidence-intervals]], [[sample-size-for-proportion]], [[adjusted-wald-and-wilson-intervals]], [[estimating-from-published-interval]], [[confidence-interval-for-mean]], [[sample-size-for-mean]], [[estimating-sigma-for-sample-size]], [[chi-squared-distribution]], [[confidence-interval-for-variance]]                                                                                 |
| 8   | Hypothesis Testing                                       | [[null-and-alternative-hypotheses]], [[test-statistic]], [[critical-region-and-significance-level]], [[p-value]], [[one-tailed-vs-two-tailed-tests]], [[type-i-and-type-ii-errors]], [[statistical-power]], [[hypothesis-test-decision-methods]], [[concluding-hypothesis-tests-in-plain-language]], [[multiple-testing-problem]], [[one-proportion-z-test]], [[exact-binomial-test]], [[one-mean-z-test]], [[one-mean-t-test]], [[chi-squared-test-for-variance]]                                                    |
| 9   | Inferences from Two Samples                              | [[two-proportion-z-test]], [[variance-of-a-difference]], [[independent-vs-dependent-samples]], [[two-mean-t-test]], [[welch-satterthwaite-degrees-of-freedom]], [[pooled-two-mean-t-test]], [[choosing-a-two-means-method]], [[f-distribution]], [[f-test-for-two-variances]], [[robust-tests-for-equal-variances]]                                                                                                                                                                                                   |
| 10  | Correlation and Regression                               | [[linear-correlation-coefficient]], [[correlation-hypothesis-test]], [[correlation-pitfalls]], [[regression-line]], [[regression-requirements]], [[predicting-with-regression]], [[influential-points]], [[residual-plot]], [[coefficient-of-determination]], [[standard-error-of-estimate]], [[prediction-interval]], [[multiple-regression]], [[adjusted-r-squared]], [[choosing-the-best-regression-equation]], [[dummy-variables-in-regression]], [[logistic-regression]], [[mathematical-modeling]]              |
| 11  | Multinomial Experiments and Contingency Tables           | [[chi-squared-goodness-of-fit-test]], [[chi-squared-test-of-independence]], [[mcnemar-test]]                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 12  | Analysis of Variance (ANOVA)                             | [[one-way-anova]], [[bonferroni-multiple-comparison-test]], [[two-way-anova]]                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 13  | Nonparametric Statistics                                 | [[rank-transformation]], [[sign-test]], [[wilcoxon-signed-ranks-test]], [[wilcoxon-signed-rank-distribution]], [[wilcoxon-rank-sum-test]]                                                                                                                                                                                                                                                                                                                                                                             |

---

## All Topics at a Glance

**Ch 1 — Introduction to Statistics**
- [[population-and-sample]] — core vocabulary (data, statistics, population, census, sample) and why sample *collection method* matters more than sample size
- [[principles-of-statistical-thinking]] — the four factors (context, source, sampling method, conclusions) to check before trusting any statistical claim, walked through Table 1-1's "Freshman 15" study
- [[statistical-significance]] — a result is significant when it's too unlikely to be chance; statistical vs. practical significance (Atkins diet, MicroSort examples)
- [[parameter-vs-statistic]] — a parameter describes a whole population (μ, σ, p), a statistic describes a sample (x̄, s, p̂); the target of inference vs. the estimate you have (§1-3, senators vs. Literary Digest examples)
- [[data-types-and-levels-of-measurement]] — categorical vs. quantitative, discrete vs. continuous, and the four measurement levels (nominal/ordinal/interval/ratio) that decide which methods are valid (§1-3)
- [[common-misuses-of-statistics]] — §1-4's field guide to how statistics mislead: voluntary-response samples, correlation≠causation, loaded/order-biased questions, misleading percentages, small samples, nonresponse, precise≠accurate, sponsored studies

**Ch 2 — Summarizing and Graphing Data**
- [[frequency-distribution]] — §2-2: grouping raw data into non-overlapping classes and counting each; limits, boundaries, midpoints, width, and the 6-step construction
- [[relative-frequency-distribution]] — §2-2: same table with proportions/percentages instead of counts, for fair comparison across unequal-sized datasets
- [[histogram]] — §2-3: the graphical frequency distribution; why bars touch (boundaries), axis labeling, and reading shape (CVDOT)
- [[characteristics-of-data]] — §2-3/§3: the CVDVT checklist (center, variation, distribution, outliers, time) for describing any dataset
- [[frequency-polygon]] — §2-4: histogram as a line over class midpoints; relative-frequency variant overlays two datasets on one axis
- [[ogive]] — §2-4: line graph of cumulative frequencies over class boundaries; the empirical CDF, answers "how many below X?"
- [[dot-plot]] — §2-4: each value a dot on a number line, stacked for repeats; lossless, reconstructs the raw data
- [[stem-and-leaf-plot]] — §2-4: split each value into stem/leaf; shape like a histogram but lossless, and sorts the data
- [[bar-graph]] — §2-4: bars for qualitative-data frequencies (categorical histogram); multiple bar graph compares datasets
- [[pareto-chart]] — §2-4: bar graph sorted by descending frequency to spotlight the most important categories
- [[pie-chart]] — §2-4: circle sliced by relative frequency; parts-of-a-whole, but Tufte/Triola rate it a weak graph
- [[scatterplot]] — §2-4: paired (x,y) quantitative data; pattern reveals relationships, and can expose hidden clusters (penny example)
- [[time-series-graph]] — §2-4: data over time on the x-axis; reveals trends, the one feature a histogram can't show
- [[principles-of-effective-graphs]] — §2-4: Tufte's design rules (maximize data-ink, no distortion, no chartjunk) for honest graphs

**Ch 3 — Statistics for Describing, Exploring, and Comparing Data**
- [[measures-of-center]] — §3-2: the four measures of center (mean, median, mode, midrange) and the *resistance* axis (outlier sensitivity) that separates them
- [[skewness]] — §3-2: lopsidedness of a distribution; the mean/median/mode ordering as a shape fingerprint, and why mean-vs-median alone can't reliably identify shape
- [[weighted-mean]] — §3-2 Part 2: values counting unequally, Σ(w·x)/Σw; the mean of a frequency distribution as its special case (frequencies as weights)
- [[measures-of-variation]] — §3-3: range, variance, and the standard deviation (both formulas, sample s vs. population σ, why n−1, why not MAD); interpreting s via the range rule (s≈range/4) and the Empirical Rule (68-95-99.7)
- [[chebyshevs-theorem]] — §3-3: the distribution-free "at least 1−1/K²" bound (≥75% within 2 SD, ≥89% within 3); the universal but weaker cousin of the Empirical Rule
- [[coefficient-of-variation]] — §3-3: CV = s/x̄ as a unitless %, for comparing relative spread across different units or very different means (heights vs. weights)
- [[z-score]] — §3-4: value restated as SDs from the mean, $z=(x-\bar{x})/s$; unit-free comparison across distributions and the $|z|>2$ unusual-value rule
- [[percentiles]] — §3-4: rank-based position ($P_k$), the value↔percentile procedures via the locator $L$, and the empirical-CDF connection
- [[quartiles-and-iqr]] — §3-4: $Q_1/Q_2/Q_3$, the outlier-resistant $\text{IQR}=Q_3-Q_1$, and the semi-IQR/midquartile family
- [[five-number-summary-and-boxplots]] — §3-4: min/Q1/median/Q3/max, skeletal vs. modified boxplots, and the $1.5\times\text{IQR}$ outlier fence

**Ch 4 — Probability**
- [[sample-space-and-events]] — §4-2: procedure/outcome/event/simple-event/sample-space vocabulary and the granularity trap (ffm is simple, "2 girls 1 boy" is not)
- [[three-methods-of-assigning-probability]] — §4-2: relative frequency ($s/n$ from data), classical ($s/n$, equally-likely required), and subjective; the equal-likelihood warning and simulation as a practical stand-in
- [[law-of-large-numbers]] — §4-2: relative-frequency estimates converge to the true probability as trials grow; the $1/\sqrt n$ shrink and the gambler's-fallacy caveat
- [[complementary-events]] — §4-2: $\bar A$ = "$A$ doesn't happen", $P(A)+P(\bar A)=1$, and the "at least one" = $1-P(\text{none})$ shortcut (SAT-guessing example)
- [[addition-rule]] — §4-3: $P(A\text{ or }B)=P(A)+P(B)-P(A\cap B)$, disjoint events as the no-overlap special case, the double-counting trap, and the softmax / union-bound connections
- [[multiplication-rule]] — §4-4: $P(A\text{ and }B)=P(A)\cdot P(B\mid A)$, independent vs. dependent events, with/without replacement, the 5% guideline, and the i.i.d.-likelihood / chain-rule (autoregressive) connections
- [[conditional-probability]] — §4-5: $P(B\mid A)=P(A\cap B)/P(A)$, the reduced-sample-space method, confusion of the inverse ($P(B\mid A)\ne P(A\mid B)$), and the base-rate-fallacy / precision-vs-recall connections; also §4-5's "at least one" = $1-P(\text{none})$ (covered in [[complementary-events]])
- [[monte-carlo-simulation]] — §4-6: estimating probability by imitating a procedure with random numbers and counting (birthday problem, 6-streak in coin flips); the intractable-math escape hatch, with the MC-integration / bootstrap / MCMC connections
- [[counting-and-combinatorics]] — §4-7: the five counting rules (fundamental, factorial, permutations, permutations-with-repeats, combinations) picked by *order?* and *repeats?*; $_nP_r$ vs. $_nC_r$, and the binomial-coefficient / combinatorial-explosion connections
- [[bayes-theorem]] — §4-8: **independently sourced** — Triola's §4-8 defers Bayes to its companion website, so this note was written from external references (medical-test / base-rate framing); flips $P(B\mid A)\to P(A\mid B)$ via the prior, resolving §4-5's confusion of the inverse
- [[odds]] — §4-2 Part 2: actual odds against/in-favor vs. payoff odds, the house edge (roulette 37:1 vs. 35:1), and the logit link to logistic regression

**Ch 5 — Discrete Probability Distributions**
- [[random-variable]] — §5-2: a rule assigning one number to each outcome; discrete (counted, countable) vs. continuous (measured, unbroken scale)
- [[discrete-probability-distribution]] — §5-2: the probability of each value of a random variable, the two validity requirements (ΣP(x)=1, 0≤P(x)≤1), and the area=probability histogram
- [[mean-and-variance-of-a-probability-distribution]] — §5-2 (Formulas 5-1 to 5-4): μ, σ², σ as probability-weighted sums; derived from the frequency-table formulas by swapping f/N → P(x)
- [[expected-value]] — §5-2: E = Σ[x·P(x)] = μ, the long-run average outcome, and its use in decision theory (roulette vs. craps bet)
- [[identifying-unusual-results]] — §5-2: the range rule of thumb (μ±2σ) and the rare event rule (P(x or more/fewer) ≤ 0.05); the "or more", not "exactly" subtlety
- [[hypergeometric-distribution]] — §5-4 (& §5-2 Ex. 32): counting successes in n draws *without replacement*, P(x)=C(K,x)C(N−K,n−x)/C(N,n); the without-replacement cousin of the binomial, worked on the Sky Ranch altimeters
- [[binomial-distribution-requirements]] — §5-3: the four conditions that make a procedure binomial (fixed n, independent trials, two categories, constant p), the n/x/p/q notation, and the 5% independence guideline for without-replacement sampling
- [[binomial-distribution]] — §5-3 (Formula 5-5): P(x)=C(n,x)pˣqⁿ⁻ˣ as multiplication-rule × counting; the three calculation methods (formula, technology, Table A-1), extended with E=np, Var=npq and the CLT/ML links
- [[binomial-mean-and-variance]] — §5-4 (Formulas 5-6 to 5-8): the shortcuts μ=np, σ²=npq, σ=√npq (derived as a sum of n Bernoullis), and interpreting them with the range rule np±2√npq to judge unusual counts (Mendel's 428/580 is consistent with 75%)
- [[poisson-distribution]] — §5-5: counts of rare events in an interval, P(x)=μˣe⁻ᵘ/x!, the four requirements, μ and σ=√μ (one parameter), the binomial contrast (no upper bound on x); earthquake goodness-of-fit
- [[poisson-approximation-to-binomial]] — §5-5: when n≥100 and np≤10, approximate a large-n/small-p binomial by Poisson(μ=np); Illinois Pick 3 (0.253 ≈ binomial 0.254)

**Ch 6 — Normal Probability Distributions**
- [[probability-density-function]] — §6-1/§6-2: continuous distributions as density curves; the two requirements (area = 1, f ≥ 0), area = probability, P(X = a) = 0 so ≤ and < coincide, and height ≠ probability
- [[uniform-distribution]] — §6-2 (Ejemplos 1–2): flat rectangle of height 1/(b−a), probability = width × height (voltage 123–125 V, P(>124.5) = 0.25)
- [[standard-normal-distribution]] — §6-1/§6-2 (Ejemplos 3–5): N(0,1), a normal fixed by μ and σ (Fórmula 6-1), Table A-2 left-cumulative Φ(z), and the left / right (1−Φ) / between (Φ(b)−Φ(a)) area patterns (thermometers)
- [[critical-values-and-z-alpha]] — §6-2 (Ejemplos 6–8): area → z (inverse lookup), the special cases 1.645 / 1.96 / 2.575, critical values, and z_α = area α to the right (look up 1−α)
- [[normal-probabilities-via-standardization]] — §6-3 (Fórmula 6-2, Ejemplos 1–2): x → z = (x−μ)/σ keeps the area, so Table A-2 serves every normal; door heights (80 in → 0.9999) and birth weights (2450–4390 g → 0.95)
- [[finding-values-from-normal-areas]] — §6-3 (Ejemplos 3–4, Fig. 6-16): area → z → x = μ + zσ, the four warnings, and the which-direction flowchart; 95% door (73.6 in), birth-weight cutoffs 2489 / 4573 g
- [[sampling-distribution]] — §6-4 (Ejemplos 1–5, Tablas 6-2 to 6-5): the distribution of a statistic over all samples of size n; die simulation for x̄ / s² / p̂ (centers 3.5 / 2.92 / 0.5, s² skewed right), range example {2, 3, 10}, standard error σ/√n, why sample with replacement
- [[unbiased-and-biased-estimators]] — §6-4: E[θ̂] = θ; x̄, s², p̂ unbiased vs. range, s, median biased; Example 4 checked exactly (s² 12.67 = σ², s 2.51 < 3.56, median 5 ≠ 3); "sesgado" = biased vs. "sesgada" = skewed
- [[central-limit-theorem]] — §6-5: x̄ from any population with finite σ tends to N(μ, σ²/n); Triola's usage rule (normal → any n; else n > 30); shape of x̄, not of the data; exponential simulation (skew of x̄ = 2/√n)
- [[standard-error-of-the-mean]] — §6-5: μ_x̄ = μ and σ_x̄ = σ/√n derived from Var(Σxᵢ/n); the √n law; estimated SE s/√n; finite population correction when n > 5% of N
- [[probabilities-for-sample-means]] — §6-5: z for one x vs. z for x̄, the "one individual or a mean?" trap (illustrative elevator example), and the rare-event rule as a proto-p-value

**Ch 7 — Estimates and Sample Sizes**
- [[point-estimate]] — §7-2: a single best guess (p̂ for p, x̄ for μ) and why a point alone gives no accuracy information
- [[confidence-interval]] — §7-2: range that captures the parameter at the stated rate across repeated samples; p̂ ± z·√(p̂q̂/n) worked on Ejemplo 3
- [[confidence-interval-for-proportion]] — §7-2: requirements (SRS, np and nq ≥ 5) and the procedure for a proportion
- [[margin-of-error]] — §7-2: E = z·√(p̂q̂/n), the half-width of the interval, and its 1/√n behavior
- [[interpreting-confidence-intervals]] — §7-2: the 95% belongs to the method, not to any one interval; the common misreadings
- [[sample-size-for-proportion]] — §7-2: n = z²p̂q̂/E² or 0.25z²/E² with no prior, round up
- [[adjusted-wald-and-wilson-intervals]] — §7-2: Wilson score interval as a better-performing alternative (Triola's x = 10, n = 20 example)
- [[estimating-from-published-interval]] — §7-2: recover p̂ and E from a published CI (midpoint and half-width)
- [[confidence-interval-for-mean]] — §7-3: x̄ ± z·σ/√n with σ known; Ejemplo 1 (men's weights, 164.49 < μ < 180.61), rounding rule, and the plausible-values reading
- [[sample-size-for-mean]] — §7-3: n = (zσ/E)², round up; Ejemplo 2 (IQ, E = 3, n = 97) and the four-times rule
- [[estimating-sigma-for-sample-size]] — §7-3: range/4, pilot sample, prior study, and the conservative-error principle
- [[chi-squared-distribution]] — §7-5: $(n-1)s^2/\sigma^2 \sim \chi^2_{n-1}$, why the distribution is skewed and non-negative, and the right-tail-only table (A-4) lookup trap
- [[confidence-interval-for-variance]] — §7-5: the asymmetric $\sigma^2$ and $\sigma$ intervals from the chi-squared critical values, with the voltage example ($0.10 < \sigma < 0.27$ V) and the normality requirement

**Ch 8 — Hypothesis Testing**
- [[null-and-alternative-hypotheses]] — §8-2: H0 with "=", H1 with ≠, <, >; the three-step procedure (Fig. 8-2) and the rule that a claim you want to support goes in H1
- [[test-statistic]] — §8-2: z, t and χ² computed as if H0 is true; the standard error uses the hypothesized value
- [[critical-region-and-significance-level]] — §8-2: rejection region, α, and critical values by tail
- [[p-value]] — §8-2: tail probability under H0, the Fig. 8-5 rules, and the "P is not p" warning
- [[one-tailed-vs-two-tailed-tests]] — §8-2: the H1 sign sets the region (Fig. 8-6)
- [[type-i-and-type-ii-errors]] — §8-2: α and β, RNV/NRNF, and the α–β–n trade-off
- [[statistical-power]] — §8-2 Part 2: 1 − β, what raises power, and the n = 153 design example
- [[hypothesis-test-decision-methods]] — §8-2: P-value, critical-region and confidence-interval routes
- [[concluding-hypothesis-tests-in-plain-language]] — §8-2: Fig. 8-7 wording and why "accept H0" is wrong
- [[multiple-testing-problem]] — §8-2: the Peto zodiac example and family-wise false positives
- [[one-proportion-z-test]] — §8-3 Part 1: $z=(\hat p-p)/\sqrt{pq/n}$, requirements (np, nq ≥ 5 with the claimed p), XSORT 668/726 by all three methods, and why the CI is not equivalent for proportions
- [[exact-binomial-test]] — §8-3 Part 2: P-value as a binomial tail sum, the two-tailed doubling rule, pregnancy guesses 57/104 (exact 0.3776 vs. normal 0.3268)
- [[one-mean-z-test]] — §8-4: $z=(\bar x-\mu_0)/(\sigma/\sqrt n)$ with σ known, requirements and robustness, overloaded-boats example (z = 1.52, P = 0.0643, fail to reject) by all three methods, and why the CI *is* equivalent for means
- [[one-mean-t-test]] — §8-5: $t=(\bar x-\mu_0)/(s/\sqrt n)$ with df = n − 1 when σ is unknown; why t (Z over √(χ²/k), independence needs normal data); boats t = 1.501 by all three methods; Table A-3 P-value ranges; WTC lead (n = 6) where the requirements fail
- [[chi-squared-test-for-variance]] — §8-6: $\chi^2=(n-1)s^2/\sigma_0^2$ with df = n − 1; strict normality requirement (not robust); right-tailed Table A-4 lookups for left/right/two tails; pennies χ² = 18.483 < 23.269, P = 0.0069, 90% CI 0.01385–0.02050 g

**Ch 9 — Inferences from Two Samples**
- [[two-proportion-z-test]] — §9-2: pooled $\bar p$ for testing $p_1=p_2$, separate $\hat p_i$ for the CI of $p_1-p_2$; why the CI is not equivalent, the CI-overlap trap; airbags z = −1.91, P = 0.0281, 90% CI −0.00323 to −0.000218
- [[variance-of-a-difference]] — §9-3 Fundamentos (independent case only; covariance term **independently sourced**): $\operatorname{Var}(X\pm Y)=\operatorname{Var}X+\operatorname{Var}Y\pm 2\operatorname{Cov}$; independent variances add even when subtracting, giving the SE of §9-2 and §9-3; the covariance term is why pairing (§9-4) works
- [[independent-vs-dependent-samples]] — §9-3 Parte 1: dependent = each value has a specific partner (same subject, natural pair); croup 46/46 trap; same signal $\bar d=\bar y-\bar x$, different SE via $-2s_{xy}$; weights t = 3.46 paired vs. 0.25 independent
- [[two-mean-t-test]] — §9-3 Parte 1: Welch (unpooled) t for $\mu_1-\mu_2$, separate $s_i^2/n_i$, df = min($n_1-1,n_2-1$) by hand vs. Formula 9-1 in software; test and CI equivalent; word counts t = −0.676, P = 0.4998, 95% CI −2141.9 to 1048.9
- [[welch-satterthwaite-degrees-of-freedom]] — §9-3 Fórmula 9-1: ν from matching mean and variance of $A+B$ to a scaled χ²; $\min(n_1-1,n_2-1)\le\nu\le n_1+n_2-2$ (Cauchy–Schwarz); word counts ν = 364.26 vs. 185
- [[pooled-two-mean-t-test]] — §9-3 Parte 2: assume σ1 = σ2, pool $s_p^2$ as a df-weighted average, exact t with df $n_1+n_2-2$; Moser–Stevens: don't pre-test, default to Welch; fails when variances and sizes both differ (Type I 0.258 vs. 0.05)
- [[choosing-a-two-means-method]] — §9-3 Figura 9-3: paired? → §9-4; σ's known → z (almost never); σ1 = σ2 by design → pooled; otherwise Welch (default); don't pre-test variances (two-step α 0.085 vs. Welch 0.052)
- [[f-distribution]] — §9-5 Parte 1: ratio of two χ²/df, right-skewed, two df (order matters); reciprocal rule for left-tail values; $t^2=F_{1,\nu}$
- [[f-test-for-two-variances]] — §9-5 Parte 1: larger $s^2$ on top, right-tail Table A-5 (α/2 for two tails); strictly normal populations; quarters F = 1.9729 > 1.8907, P = 0.0368; Type I 0.27 on exponential data
- [[robust-tests-for-equal-variances]] — §9-5 Parte 2: Levene–Brown–Forsythe (t test on $|x-\tilde x|$) and Count Five (≥ 5 extreme deviations); hold α on non-normal data at a small power cost

**Ch 10 — Correlation and Regression**
- [[linear-correlation-coefficient]] — §10-2 Parte 1 y Fundamentos: $r=\sum z_xz_y/(n-1)$ as the average product of z-scores (four-quadrant picture); Formulas 10-1 and 10-2 are equal; $|r|\le1$ by Cauchy–Schwarz; properties (scale, symmetry, linear only, outliers); pizza vs. subway r = 0.988, $r^2$ = 0.976
- [[correlation-hypothesis-test]] — §10-2 Parte 2: H0: ρ = 0, $t=r\sqrt{(n-2)/(1-r^2)}$ with df n − 2 under bivariate normality; Table A-6 as $r_c=t/\sqrt{t^2+n-2}$; pizza t = 12.692, P = 0.00022; paper vs. glass r = 0.117 < 0.254, P = 0.365
- [[correlation-pitfalls]] — §10-2 Errores comunes: correlation ≠ causation (lurking variable), averages inflate r (ecological correlation, 0.4 → 0.7), nonlinear relations with r ≈ 0, one outlier flips the sign
- [[regression-line]] — §10-3 Parte 1: least-squares line $\hat y=b_0+b_1x$, $b_1=r\,s_y/s_x$, $b_0=\bar y-b_1\bar x$ (derived via calculus), marginal change = slope, Galton's regression to the mean; pizza $\hat y=0.0346+0.945x$, Fig. 10-6 SSE = 364
- [[regression-requirements]] — §10-3: simplified (SRS, linear scatterplot, outliers) vs. formal (normal y at each x, equal SD, means on one line), robustness, and the 4-step complete regression analysis
- [[predicting-with-regression]] — §10-3 Parte 1: Figure 10-5 strategy (good fit + significant r + no extrapolation → $\hat y$, else $\bar y$); pizza → \$2.16, World Series runs (r = −0.332, P = 0.520) → \$1.06
- [[influential-points]] — §10-3 Parte 2: outlier vs. influential point, with/without test, leverage; adding (2.00, −20.00) flips the slope 0.945 → −4.05
- [[residual-plot]] — §10-3 Parte 2: plot of $(x, y-\hat y)$; curve = nonlinearity, fan = unequal SD; pizza residuals widen even with r = 0.988
- [[coefficient-of-determination]] — §10-4 Fórmula 10-5: total = explained + unexplained variation (cross term vanishes only for least squares); $r^2$ = explained / total; pizza $r^2$ = 0.976
- [[standard-error-of-estimate]] — §10-4 Fórmula 10-6: $s_e=\sqrt{SSE/(n-2)}$, SD of points around the line; shortcut via $SSE=\sum ey$; n − 2 from two residual constraints; pizza $s_e$ = 0.123
- [[prediction-interval]] — §10-4: $\hat y\pm t_{\alpha/2}s_e\sqrt{1+1/n+(x_0-\bar x)^2/S_{xx}}$ for one future y; PI vs. CI for the mean (Ej. 26); pizza at \$2.25 → (1.72, 2.60)
- [[multiple-regression]] — §10-5 Parte 1: $\hat y=b_0+b_1x_1+\dots+b_kx_k$, each $b_j$ a partial effect (others held fixed); overall F test of $\beta_1=\dots=\beta_k=0$ with df $(k, n-k-1)$; heights $\hat y=7.5+0.707x_1+0.164x_2$, $R^2$ = 0.675, daughter 63.4 in
- [[adjusted-r-squared]] — §10-5 Fórmula 10-7: $R^2$ never decreases as x's are added; $R^2_{adj}=1-\frac{n-1}{n-(k+1)}(1-R^2)=1-s_e^2/s_y^2$ rises only if the new x has $|t|>1$; heights 0.675 → 0.637
- [[choosing-the-best-regression-equation]] — §10-5: common sense, small overall P-value, high $R^2_{adj}$ with few x's, drop one of two highly correlated predictors; trash data (Tabla 10-7) → plastic alone, $\hat y=1.08+1.38x$; NBA salaries box
- [[dummy-variables-in-regression]] — §10-5 Parte 2: a 0/1 predictor shifts parallel surfaces; $b$ = group gap with other x's fixed; son vs. daughter +4.15 in (62.8 vs. 67.0); a dummy *response* needs logistic regression
- [[logistic-regression]] — §10-5 Parte 2 Ej. 4 (existing ML note, Triola example added): $\ln\frac{p}{1-p}$ linear in height, weight, waist, pulse; p = 0.960 vs. 0.00962
- [[mathematical-modeling]] — §10-6: five generic models (linear, quadratic, log, exponential, power), each fitted by linear regression after a transform; three rules (pattern, $R^2$, reflect); US population quadratic $\hat y=2.77x^2-6.00x+10.01$, $R^2$ = 0.9992, 2020 → 337 M, 1492 → 671 M (absurd)

**Ch 11 — Multinomial Experiments and Contingency Tables**
- [[chi-squared-goodness-of-fit-test]] — §11-2: one-way table vs. a claimed distribution; $\chi^2=\sum(O-E)^2/E$, df = k − 1, always right-tailed; E = n/k or np, every E ≥ 5 (no rule for O); last digits of 80 weights, χ² = 11.25 < 16.919, P ≈ 0.259 → consistent with measured weights
- [[chi-squared-test-of-independence]] — §11-3: two-way table; $E=R_iC_j/n$ from the multiplication rule, df = (r − 1)(c − 1), right-tailed, every E ≥ 5; independence (one sample) vs. homogeneity (fixed group sizes) is a design difference, not a math one; 2×2 χ² = z²; echinacea χ² = 2.925 (P = 0.232), nurse Gilbert χ² = 86.481 (association, not causation); scipy's default Yates correction ≠ Triola
- [[mcnemar-test]] — §11-4: 2×2 table of **paired** counts; only the discordant cells b and c matter, $\chi^2=(|b-c|-1)^2/(b+c)$, df = 1, right-tailed, b + c ≥ 10; derived as z² for b ~ Bin(b + c, ½) with a continuity correction; hip protectors χ² = 0.640, P = 0.424 → fail to reject

**Ch 12 — Analysis of Variance**
- [[one-way-anova]] — §12-2: H0 μ₁ = … = μₖ vs. at least one differs; F = between/within, two estimates of σ² (n·s²ₓ̄ vs. s²ₚ); SS_total = SS_tr + SS_err, df (k − 1, N − k), right-tailed; normal ≈, equal σ (Box: up to 9× with equal n); Table 12-2 shift (F 0.143 → 51.57); crash tests F = 4.094, P = 0.028 → reject; k = 2 gives F = t²
- [[bonferroni-multiple-comparison-test]] — §12-2 Parte 2: after ANOVA rejects, pairwise t with MS(error) and df = N − k, P × m or α/m; union-bound justification; compact vs. large P_adj = 0.024 is the only difference; Tukey HSD as the less conservative alternative
- [[two-way-anova]] — §12-3: two factors in a balanced a × b grid; test the interaction first (MS_AB / MS_err) and stop if it is significant; else row and column F tests against the same MS_err; interaction plot (parallel = none); crash tests: interaction 0.34 (P 0.717), type 5.44 (P 0.038, reject), size 3.58 (P 0.060); one observation per cell → assume no interaction and use it as the error term

**Ch 13 — Nonparametric Statistics**
- [[rank-transformation]] — §13-1: rank = position in sorted order; ties get the mean position (4, 5, 5, 5, 10, 11, 12, 12 → 1, 3, 3, 3, 5, 6, 7.5, 7.5); under H0 the ranks are a random permutation of 1…n, so rank tests are distribution-free; E[R] = (n + 1)/2, Var(R) = (n² − 1)/12; efficiency cost (Table 13-2: sign 0.63, Wilcoxon / Kruskal–Wallis 0.95, rank correlation 0.91)
- [[sign-test]] — §13-2: data → + / − signs, zeros dropped, x = less frequent sign ~ Bin(n, ½); three uses: paired data (median of d = 0), nominal data with two categories (p = 0.5), one population median; Table A-7 for n ≤ 25, z = ((x + 0.5) − n/2)/(√n/2) for n > 25, always left-tailed; check first whether the data contradict H1; weights x = 2 > 1 → fail to reject (paired t rejects), XSORT z = −22.60, temperatures z = −4.61
- [[wilcoxon-signed-ranks-test]] — §13-3: the 8-step procedure (d, drop zeros, rank |d|, re-sign, sum + and − ranks, T = smaller sum, n = nonzero d, reject if T ≤ critical value); paired data or one median; requires symmetric differences, not normality; Table A-8 for n ≤ 30, z = (T − n(n + 1)/4)/√(n(n + 1)(2n + 1)/24) above; weights T = 5 ≤ 6 → reject (the sign test did not); temperatures T = 661, z = −5.67
- [[wilcoxon-signed-rank-distribution]] — behind §13-3's Table A-8 (Triola never names it): T⁺ = Σ i·Bᵢ, no closed form, pmf by the subset-count recursion c_n(s) = c_{n−1}(s) + c_{n−1}(s − n); symmetric about n(n + 1)/4, lumpy for small n, normal for large n; exact critical values vs. Table A-8 (n = 5 has none; 6, 8, 9 are printed 1 higher)
- [[wilcoxon-rank-sum-test]] — §13-4: two **independent** samples (mnemonic ISR); rank the combined data, R = rank sum of sample 1; μ_R = n₁(N + 1)/2, σ_R = √(n₁n₂(N + 1)/12), z with Table A-2; each n > 10; equivalent to Mann–Whitney U = R − n₁(n₁ + 1)/2; stopping distances R = 180.5, z = 0.63 → fail to reject; U/(n₁n₂) = ROC-AUC

**Cross-chapter**
- [[requirements-of-inference-procedures]] — Ch. 6–11: the requisitos of every CI and test side by side; the binomial → normal switch and proportions need np, nq ≥ 5 (exact binomial test otherwise), χ² count tests need every E ≥ 5, means are saved by the CLT, variances need strict normality because Var(s²) depends on kurtosis
- [[choosing-a-hypothesis-test]] — Ch. 8–11: pick the test from data type, parameter and number of samples; one table of every statistic, its distribution, df and tails; χ², t and F all built from standard normals ($t_k^2=F_{1,k}$); scipy map
- [[distributions-in-triola]] — Ch. 5–13: every distribution in the book in two families, data models (binomial, Poisson, hypergeometric, uniform, normal) and sampling distributions of test statistics (z, t, χ², F, Binomial(n, ½), Wilcoxon signed-rank, rank-sum), each with a "recognize it when…" cue, its tests and its note; the identities linking them (z² = χ²(1), t² = F(1, df), t → z)

*(remaining chapters to fill in as read — see [[probability-distributions]] for the overview note this book's Ch. 4-6 will extend)*

---

## Key Takeaways

1. **Statistics infers population truths from sample data** — the whole discipline exists because measuring an entire population (a census) is usually impossible or impractical.
2. **Sample collection method matters more than sample size** — the 1936 Literary Digest poll's 2.3 million respondents still produced a confidently wrong prediction, because the sample wasn't randomly drawn from the true population.
3. **Bad sampling is unrecoverable by analysis** — no statistical technique fixes data that wasn't collected properly in the first place.
4. **Four factors gate whether any statistical claim should be trusted** — context, source, sampling method, and conclusions; Table 1-1's Rutgers "Freshman 15" study is used as a single worked example threading through all four.
5. **Context doesn't just add meaning, it determines validity** — the same numbers can support a real statistical procedure (paired student weights) or none at all (arbitrary jersey numbers), depending purely on what they represent.
6. **Statistical significance answers "is this real?", not "does this matter?"** — the Atkins-diet trial's 2.1 lb average loss was statistically significant yet practically useless; the MicroSort examples (13/14 vs. 8/14 girls) show the same distinction from the opposite angle.

## Quotes / Important Passages

> "Si los datos muestrales no se reúnen de forma adecuada, resultarán tan inútiles que ningún grado de tortura estadística podrá salvarlos."
> — Ch. 1, on the necessity of proper sample collection

> "La correlación no implica causalidad."
> — Ch. 1, on the limits of what a statistical conclusion can justify

## My Thoughts

This book is the natural next input for [[probability-fundamentals|T3 (Probability and Statistics)]] in the study roadmap — the vault already has the distributions chapter mostly covered ([[bernoulli-distribution]], [[binomial-distribution]], [[normal-distribution]], [[poisson-distribution]], [[exponential-distribution]], [[beta-distribution]], [[dirichlet-distribution]]) but is missing the inferential half entirely: hypothesis testing, confidence intervals, regression, and ANOVA are all flagged as roadmap gaps and are exactly what Triola's Ch. 7-12 cover. This book is likely to become the primary source for that missing half of T3.

---

## Permanent Notes Created

- [[population-and-sample]] — from Ch. 1: data/statistics/population/census/sample definitions, the Literary Digest 1936 case, why collection method beats sample size
- [[principles-of-statistical-thinking]] — from Ch. 1: the four-factor checklist (context, source, sampling method, conclusions), fully worked through Table 1-1's Rutgers "Freshman 15" study, including the Kiwi Brands and Nightline bias examples
- [[statistical-significance]] — from Ch. 1, §1-2: statistical vs. practical significance (Atkins diet trial), the MicroSort 13/14 vs. 8/14 contrast, and the binomial-probability code reproducing both figures
- [[parameter-vs-statistic]] — from Ch. 1, §1-3: parameter (population) vs. statistic (sample), the μ/x̄, σ/s, p/p̂ convention, and the senators-vs-Literary Digest worked examples
- [[data-types-and-levels-of-measurement]] — from Ch. 1, §1-3: categorical/quantitative, discrete/continuous, and the nominal→ordinal→interval→ratio ladder with the "twice" test
- [[common-misuses-of-statistics]] — from Ch. 1, §1-4: the taxonomy of misuses (voluntary-response, correlation≠causation, loaded questions, misleading percentages, small samples, nonresponse, sponsored studies) plus the four percentage-conversion rules
- [[sampling-methods]] — from Ch. 1, §1-5: the random/SRS/probability-sample distinctions (senators example), the five practical methods (systematic, convenience, stratified, cluster), stratified-vs-cluster mnemonic, and multistage sampling
- [[observational-study-vs-experiment]] — from Ch. 1, §1-5: the two data sources, why only randomized experiments support causation (hormone-therapy case), and the placebo/Hawthorne/experimenter confounding effects
- [[random-sample-vs-simple-random-sample]] — from Ch. 1, §1-5: the individual-chance vs. group-chance distinction, worked through the 4-person A/B/C/D example (Design 1 = SRS, Design 2 = random but not SRS), plus the "simple ≠ replacement" clarification
- [[types-of-observational-studies]] — from Ch. 1, §1-5 Part 2: cross-sectional / retrospective (case-control) / prospective (cohort), split by *when* data is observed, and the backward-from-effect vs. forward-from-cause sampling difference
- [[experimental-design-principles]] — from Ch. 1, §1-5 Part 2: the three pillars — randomization, replication, control (blinding & double-blinding) — worked through the 1954 Salk polio trial
- [[experimental-designs-for-controlling-variables]] — from Ch. 1, §1-5 Part 2: the four designs (completely randomized, randomized block, rigorously controlled, matched pairs) for isolating a treatment from confounding
- [[sampling-error-vs-nonsampling-error]] — from Ch. 1, §1-5 Part 2: unavoidable random sampling error (shrinks with n) vs. fixable nonsampling error (bias/defective instrument/bad recording; n doesn't help)
- [[frequency-polygon]] — from Ch. 2, §2-4: histogram-as-line over class midpoints; relative-frequency variant for overlaying two datasets (Figs. 2-5, 2-6)
- [[ogive]] — from Ch. 2, §2-4: cumulative-frequency line over class boundaries; empirical CDF, "how many below X?" (Fig. 2-7)
- [[dot-plot]] — from Ch. 2, §2-4: stacked dots on a number line; lossless, reconstructs raw data
- [[stem-and-leaf-plot]] — from Ch. 2, §2-4: stem/leaf split; histogram shape plus full data retention and sorting
- [[bar-graph]] — from Ch. 2, §2-4: categorical-data bars; multiple bar graph for comparison (income-by-gender example)
- [[pareto-chart]] — from Ch. 2, §2-4: frequency-sorted bar graph spotlighting the vital few (job-search example)
- [[pie-chart]] — from Ch. 2, §2-4: relative-frequency slices; angle = rel.freq × 360°; the weak-graph caveat
- [[scatterplot]] — from Ch. 2, §2-4: paired (x,y) data and relationships; the penny two-cluster/Simpson's-paradox warning
- [[time-series-graph]] — from Ch. 2, §2-4: values over time reveal trends; the "T" in CVDVT (DJIA example)
- [[principles-of-effective-graphs]] — from Ch. 2, §2-4: Tufte's data-ink/anti-chartjunk rules and the describe/explore/compare conclusion
- [[measures-of-center]] — from Ch. 3, §3-2: mean/median/mode/midrange, the round-off rule, and *resistance* to outliers; the L2-mean vs. L1-median link to MSE/MAE loss
- [[skewness]] — from Ch. 3, §3-2: distribution shape and the mean/median/mode relationship (Fig. 3-2), plus Triola's counterexample showing mean-vs-median can't reliably identify shape
- [[weighted-mean]] — from Ch. 3, §3-2 Part 2: Σ(w·x)/Σw, the GPA example, the mean-from-frequency-distribution special case, and the per-capita-income weighting trap
- [[measures-of-variation]] — from Ch. 3, §3-3: range, variance, standard deviation (Formulas 3-4/3-5, s vs. σ, the n−1 degrees-of-freedom argument, why squaring beats the MAD's absolute value); the range rule of thumb and Empirical Rule for interpreting s; links to z-score standardization and PCA in ML
- [[chebyshevs-theorem]] — from Ch. 3, §3-3: the distribution-free "at least 1−1/K²" bound (≥75% within 2 SD, ≥89% within 3); the universal but weaker cousin of the Empirical Rule
- [[coefficient-of-variation]] — from Ch. 3, §3-3: CV = s/x̄ (unitless %), for comparing variation across different scales/units (heights vs. weights example)
- [[z-score]] — from Ch. 3, §3-4 (Ejemplo 1): standardized value as SDs-from-mean, the height-vs-weight comparison, the $|z|>2$ unusual rule, and the direct line to `StandardScaler` and the standard normal
- [[percentiles]] — from Ch. 3, §3-4 (Ejemplos 2–5): rank-based position, both value↔percentile procedures via the locator $L$, the software-convention caveat, and the 85th-percentile speed-limit rule
- [[quartiles-and-iqr]] — from Ch. 3, §3-4 (Ejemplo 6): $Q_1{=}P_{25}$ etc., IQR as resistant spread, the semi-IQR/midquartile/10–90 family, and RobustScaler in ML
- [[five-number-summary-and-boxplots]] — from Ch. 3, §3-4 (Ejemplos 7–11): the five landmarks, skeletal vs. modified boxplots, the $1.5\times\text{IQR}$ fence, and boxplots-on-shared-scale for group comparison
- [[sample-space-and-events]] — from Ch. 4, §4-2 (Ejemplo 1): procedure/outcome/event/simple-event/sample-space definitions and the granularity trap; sample space as the support of a distribution
- [[three-methods-of-assigning-probability]] — from Ch. 4, §4-2 (Ejemplos 2–9): relative-frequency / classical / subjective, the equal-likelihood warning, simulation, and the Monte-Carlo & Bayesian-prior connections
- [[law-of-large-numbers]] — from Ch. 4, §4-2: relative frequency → true probability, the $1/\sqrt n$ error shrink, the gambler's fallacy, and why Monte Carlo / SGD mini-batches work
- [[complementary-events]] — from Ch. 4, §4-2 (Ejemplo 10): $P(A)+P(\bar A)=1$, the "at least one" shortcut, and the binary-classification / cross-entropy link
- [[addition-rule]] — from Ch. 4, §4-3 (Ejemplos 1–3): $P(A\cup B)=P(A)+P(B)-P(A\cap B)$, disjoint/mutually-exclusive events, the polygraph double-counting example, and the softmax (disjoint classes) & union-bound / Bonferroni links
- [[multiplication-rule]] — from Ch. 4, §4-4 (Ejemplos 1–6): $P(A\cap B)=P(A)\cdot P(B\mid A)$, independent vs. dependent events, with/without replacement (pacemaker example), the 5% guideline, redundancy, and the i.i.d.-factorized-likelihood & language-model chain-rule links
- [[conditional-probability]] — from Ch. 4, §4-5 (Ejemplos 3–4): $P(B\mid A)=P(A\cap B)/P(A)$, the reduced-sample-space intuitive method (polygraph 42/51 vs. 42/57), confusion of the inverse / prosecutor's fallacy, and the base-rate-fallacy & precision-vs-recall links; the "at least one" complement half of §4-5 lives in [[complementary-events]]
- [[monte-carlo-simulation]] — from Ch. 4, §4-6 (Ejemplos 1–3): estimating probability by imitating a procedure with random numbers and counting (gender/coin, birthday-problem, 6-in-a-row streak); the LLN justification and the MC-integration / bootstrap / MCMC / RL-rollout links
- [[counting-and-combinatorics]] — from Ch. 4, §4-7 (Ejemplos 1–7): fundamental counting rule, factorial, permutations ($_nP_r$), permutations with identical items, and combinations ($_nC_r$); the *order?/repeats?* decision, exacta & lottery examples, and the binomial-coefficient (§5-3 bridge) & combinatorial-explosion / TSP links
- [[odds]] — from Ch. 4, §4-2 Part 2 (Ejemplo 13): actual vs. payoff odds, the house edge (roulette), and the logit / logistic-regression connection
- [[random-variable]] — from Ch. 5, §5-2: the outcome→number rule, discrete-countable vs. continuous-measured, and why it decides classification vs. regression / sums vs. integrals
- [[discrete-probability-distribution]] — from Ch. 5, §5-2 (Ejemplos 1–4): P(x) for each value, the two validity requirements, the probability histogram (area=probability), and the softmax/normalization link
- [[mean-and-variance-of-a-probability-distribution]] — from Ch. 5, §5-2 (Ejemplo 5, Formulas 5-1 to 5-4): μ/σ²/σ as probability-weighted sums, the f/N→P(x) derivation, the definitional-vs-shortcut variance, and the empirical-risk / bias-variance link
- [[expected-value]] — from Ch. 5, §5-2 (Ejemplo 8): E = Σ[x·P(x)] = μ as long-run average, the roulette-vs-craps decision, and the empirical-risk / RL-return connection
- [[identifying-unusual-results]] — from Ch. 5, §5-2 (Ejemplos 6–7): range rule of thumb (μ±2σ) and rare event rule (tail P ≤ 0.05), the exactly-vs-or-more subtlety (501/1000 heads), and the hypothesis-testing / anomaly-detection links
- [[hypergeometric-distribution]] — from Ch. 5, §5-4 (worked on §5-2 Ex. 32, Sky Ranch altimeters): without-replacement success count, C(K,x)C(N−K,n−x)/C(N,n), μ=nK/N and the finite population correction; the binomial cousin and the Fisher's-exact-test link
- [[binomial-distribution-requirements]] — from Ch. 5, §5-3 (Ejemplo 1): the four requirements (fixed n / independent / two categories / constant p), the n·x·p·q notation with the "x and p same success" warning, and the 5% guideline; the i.i.d.-assumption link
- [[binomial-distribution]] — enriched from Ch. 5, §5-3 (Ejemplos 1–3, Formula 5-5): P(x)=C(n,x)pˣqⁿ⁻ˣ derived as multiplication-rule × arrangement-counting (pea 0.75³·0.25²×10), the three calculation methods, plus the pre-existing E=np/Var=npq, CLT approximation, and A/B-testing / Bernoulli–Poisson links
- [[binomial-mean-and-variance]] — from Ch. 5, §5-4 (Ejemplos 1–2, Formulas 5-6 to 5-8): μ=np, σ²=npq, σ=√npq as easier shortcuts, derived cleanly as the sum of n independent Bernoullis (the derivation Triola omits), and the range-rule interpretation (Mendel 428/580 inside [414,456] → consistent with 75%); the standard-error-of-a-proportion / accuracy-CI links
- [[poisson-distribution]] — enriched from Ch. 5, §5-5 (Ejemplo 1, earthquakes): P(x)=μˣe⁻ᵘ/x!, the four requirements, one-parameter μ with σ=√μ, the binomial contrast (x unbounded), and observed-vs-expected goodness of fit; the pre-existing E=Var=λ diagnostic and Poisson-regression / NLP links
- [[poisson-approximation-to-binomial]] — from Ch. 5, §5-5 (Ejemplo 2, Illinois Pick 3): approximate a large-n/small-p binomial by Poisson(μ=np) when n≥100 and np≤10 (0.253 ≈ exact 0.254); the same limit that defines the Poisson, plus numerical-stability / rare-event-modeling links
- [[probability-density-function]] — from Ch. 6, §6-1/§6-2: density requirements, area = probability, zero probability for exact values, and the continuous-likelihood / normalizing-flow links
- [[uniform-distribution]] — from Ch. 6, §6-2 (Ejemplos 1–2): height 1/range, width × height, mean/variance, and the U(0,1)-sampling / Glorot-uniform links
- [[standard-normal-distribution]] — from Ch. 6, §6-1/§6-2 (Ejemplos 3–5): Φ(z) and Table A-2, left/right/between areas, symmetry, and the StandardScaler / GELU = xΦ(x) links
- [[critical-values-and-z-alpha]] — from Ch. 6, §6-2 (Ejemplos 6–8): area→z procedure, special z values, critical values, z_α = Φ⁻¹(1−α), and the CI / A/B-test / anomaly-threshold links
- [[normal-probabilities-via-standardization]] — from Ch. 6, §6-3 (Ejemplos 1–2): Formula 6-2, the change-of-variables proof that standardizing preserves area, and the StandardScaler / VAE reparameterization links
- [[finding-values-from-normal-areas]] — from Ch. 6, §6-3 (Ejemplos 3–4, Fig. 6-16): x = μ + zσ as the normal quantile, Triola's four warnings, rounding vs. technology, and the threshold-from-target-rate / prediction-interval links
- [[sampling-distribution]] — from Ch. 6, §6-4: definition, the three die simulations, standard error vs. population SD, enumeration of the range example, with-replacement rationale, bootstrap / test-metric / mini-batch links
- [[unbiased-and-biased-estimators]] — from Ch. 6, §6-4: bias = E[θ̂] − θ, the biased/unbiased table with reasons (linearity, n−1, Jensen), Example 4 recomputed, MSE = bias² + variance
- [[point-estimate]] — from Ch. 7, §7-2: the sample proportion/mean as the best single estimate and the unbiased/minimal-variance sense of "best"
- [[confidence-interval]] — from Ch. 7, §7-2 (Ejemplo 3): p̂ ± E, the Why-it-works derivation, and the coverage simulation
- [[confidence-interval-for-proportion]] — from Ch. 7, §7-2: the procedure and requirements for a proportion
- [[margin-of-error]] — from Ch. 7, §7-2 (Ejemplos 3–4): Formula 7-1 and the margin-as-half-width reading
- [[interpreting-confidence-intervals]] — from Ch. 7, §7-2 (Figura 7-1): correct vs. incorrect readings of a 95% CI
- [[sample-size-for-proportion]] — from Ch. 7, §7-2 (Ejemplo 4): Formulas 7-2 and 7-3 and the worst-case p = 0.5
- [[adjusted-wald-and-wilson-intervals]] — from Ch. 7, §7-2: Wilson score interval and its advantage at small n
- [[estimating-from-published-interval]] — from Ch. 7, §7-2: recovering p̂ and E from a published interval
- [[confidence-interval-for-mean]] — from Ch. 7, §7-3 (Ejemplo 1): x̄ ± z·σ/√n with σ known, the derivation from the standardized mean, requirements, and the rounding rules
- [[sample-size-for-mean]] — from Ch. 7, §7-3 (Ejemplo 2): n = (zσ/E)², the square-root trade-off, and the finite-population note
- [[estimating-sigma-for-sample-size]] — from Ch. 7, §7-3: the three ways to estimate σ before sampling and why errors must be conservative
- [[student-t-distribution]] — from Ch. 7, §7-4: the t distribution with n − 1 degrees of freedom, why replacing σ with s fattens the tails, and the t versus z critical values
- [[bias-correction]] — from Ch. 6, §6-4 (extension): measuring an estimator's habit h = E[θ̂]/θ on a simulated population with a chosen σ ("sugar bag"), dividing real estimates by h (s with n = 5: h = 0.94 = c₄), divide-vs-subtract test, bootstrap alternative

- [[chi-squared-distribution]] — from Ch. 7, §7-5: the chi-squared law of $(n-1)s^2/\sigma^2$, its mean/variance, and the table-lookup pitfall
- [[confidence-interval-for-variance]] — from Ch. 7, §7-5 (Ejemplo 2): the asymmetric variance and SD intervals, rounding, and the normality requirement

- [[central-limit-theorem]] — from Ch. 6, §6-5: statement and conditions, usage-rule table, convergence speed by skewness; examples are illustrative (book's Fig. 6-19 not yet added)
- [[standard-error-of-the-mean]] — from Ch. 6, §6-5: derivation of σ/√n, √n law, FPC (N = 500, n = 50 → 0.950), correlated-data exercise
- [[probabilities-for-sample-means]] — from Ch. 6, §6-5: individual-vs-mean table, elevator example (0.3694 vs. 0.0478), rare-event rule; book's water-taxi and screws examples still to add
- [[normal-approximation-to-binomial]] — from Ch. 6, §6-6: conditions np ≥ 5 and nq ≥ 5 (Triola's threshold vs. 10 in some texts), μ = np, σ = √npq, the six-step procedure, and the Viking River survey (z = −1.48, 0.9306 vs. exact 0.9313)
- [[continuity-correction]] — from Ch. 6, §6-6: x ↔ [x − 0.5, x + 0.5], the at-least / more-than / at-most / fewer-than / exactly boundary table (Fig. 6-22), and the Pew Internet survey for "exactly 2060" (difference of two z-areas)

- [[null-and-alternative-hypotheses]] — from Ch. 8, §8-2: the three-step H0/H1 procedure (Fig. 8-2), the fixed-value H0, and the rule that the claim you want to support goes in H1
- [[test-statistic]] — from Ch. 8, §8-2: z, t and χ² as standardized scores under H0; why the standard error uses the hypothesized value (XSORT z = 3.21)
- [[critical-region-and-significance-level]] — from Ch. 8, §8-2 (Ejemplos 5–6): rejection region, α, and critical values by tail (±1.96, 1.645)
- [[p-value]] — from Ch. 8, §8-2 (Ejemplos 7–8, Fig. 8-5): tail rules, the XSORT P-values (0.0007 / 0.0014), and the "P is not p" warning
- [[one-tailed-vs-two-tailed-tests]] — from Ch. 8, §8-2 (Fig. 8-6): the H1 sign sets the critical region
- [[type-i-and-type-ii-errors]] — from Ch. 8, §8-2 (Tabla 8-1, Ejemplo 10): α and β, RNV/NRNF, and the α–β–n trade-off
- [[statistical-power]] — from Ch. 8, §8-2 Part 2 (Ejemplos 11–12): 1 − β, what raises power, the power table (not reproduced; flagged), and the n = 153 design example
- [[hypothesis-test-decision-methods]] — from Ch. 8, §8-2 (Figs. 8-8, 8-9; Tabla 8-2): P-value, critical-region, and confidence-interval routes
- [[concluding-hypothesis-tests-in-plain-language]] — from Ch. 8, §8-2 (Fig. 8-7, Ejemplo 9): the conclusion table and why "accept H0" is wrong
- [[multiple-testing-problem]] — from Ch. 8, §8-2 (Peto/zodiac box): family-wise false positives; the Bonferroni fix is taught later, in §12-2 ([[bonferroni-multiple-comparison-test]])
- [[one-proportion-z-test]] — from Ch. 8, §8-3 Part 1 (Ejemplos 1–3): requirements, derivation from (x − np)/√npq, getting x from a percentage, XSORT (z = 22.64; book's 22.63 uses rounded p̂) and pregnancy (z = 0.98) examples, the CI-non-equivalence warning
- [[exact-binomial-test]] — from Ch. 8, §8-3 Part 2 (Ejemplo 4): exact tail P-values, doubling rule, 0.3776 vs. 0.3268 (gap = continuity correction), and the binomtest two-sided caveat
- [[one-mean-z-test]] — from Ch. 8, §8-4 (Ejemplos 1–3): requirements (SRS, σ known, normal or n > 30), derivation from Var(x̄) = σ²/n, boats example via P-value / critical value / 90% CI (165.8 < μ < 179.3), the 1 − 2α CI rule, and the rare-event rule
- [[one-mean-t-test]] — from Ch. 8, §8-5 (Ejemplos 1–5): requirements and robustness, Z/√(V/k) derivation, t-distribution properties, boats (t = 1.501, crit 1.685, P = 0.0707, 90% CI 165.54–179.56), women t = 4.408 → P < 0.01, WTC lead failed-requirement case
- [[chi-squared-test-for-variance]] — from Ch. 8, §8-6 (Ejemplos 1–3): requirements, the χ² pivot with σ0, Table A-4 column choice per tail, pennies example by all three methods, and a simulation showing ~27% false rejections for exponential data
- [[two-proportion-z-test]] — from Ch. 9, §9-2 (Ejemplos 1–2): requirements, variance-of-a-difference derivation, pooled vs. separate SE table, airbags by P-value / critical value / 90% CI, the two warnings, Salk polio as an exercise
- [[variance-of-a-difference]] — from Ch. 9, §9-3 (Fundamentos; Triola gives only the independent case, the covariance term is **independently sourced** from Blitzstein & Hwang §7.3): derivation from the definition of variance, independence → Cov = 0, SE of two sample means (word counts 809.0), ρ table, simulation showing pairing cuts Var 200 → 40; paired model comparison, common random numbers / baselines, ensemble ρσ² floor
- [[independent-vs-dependent-samples]] — from Ch. 9, §9-3 Parte 1 (Ejemplos 1–3): definitions, classification table (word counts / Rutgers weights / croup), $s_d^2=s_x^2+s_y^2-2s_{xy}$ derivation of why the SE changes, scipy paired vs. Welch demo, why the tests can't be swapped; same-test-set and row-level-leakage ML links
- [[two-mean-t-test]] — from Ch. 9, §9-3 Parte 1 (Ejemplos 4–5): four requirements, SE from variance-of-a-difference, Behrens–Fisher approximation, df table, method equivalence (vs. §9-2 non-equivalence), men vs. women words by critical value / P-value / CI, scipy ttest_ind_from_stats; A/B latency exercise
- [[welch-satterthwaite-degrees-of-freedom]] — from Ch. 9, §9-3 (Fórmula 9-1, which Triola states but doesn't derive): moment-matching derivation, proof of both bounds with equality cases, df-choice table, simulation showing Type I error 0.049 / 0.049 / 0.093 for min / Welch / n1+n2−2; lmerTest and few-seed benchmark links
- [[pooled-two-mean-t-test]] — from Ch. 9, §9-3 Parte 2: requirements, χ²-additivity derivation of $s_p^2$ and the exact t, pooled vs. Welch table, word counts pooled (t = −0.682, P = 0.4954, CI −2121.1 to 1028.1), simulation of Type I error by n/σ pattern, Moser–Stevens policy; regression-dummy / ANOVA and unbalanced A/B links
- [[choosing-a-two-means-method]] — from Ch. 9, §9-3 Parte 2 (Figura 9-3): Mermaid flowchart with the paired branch added, three-method table, known-σ z branch (folded in), simulation of the F-pretest strategy, Moser–Stevens / Zimmerman; fixed test policy in A/B platforms and garden-of-forking-paths links
- [[f-distribution]] — from Ch. 9, §9-5 (Figura 9-5, Ejercicio 23; derivation **independently sourced** from Casella & Berger): χ²-ratio definition, properties table, reciprocal and $t^2$ links with scipy checks; ANOVA/regression F and `f_classif` links
- [[f-test-for-two-variances]] — from Ch. 9, §9-5 Parte 1 (Ejemplo 1, Ejercicio 24): requirements, larger-on-top convention and proof that it is an exact two-tailed test, CI for σ1²/σ2², quarters example, non-robustness simulation; pre-testing and Goldfeld–Quandt links
- [[robust-tests-for-equal-variances]] — from Ch. 9, §9-5 Parte 2 (Ejercicios 21–22): Brown–Forsythe and Count Five procedures, size/power simulation vs. F, scipy `levene(center='median')` equivalence; skewed A/B metrics and seed-stability links
- [[linear-correlation-coefficient]] — from Ch. 10, §10-2 Parte 1 y Fundamentos (Ejemplos 1–3, 6; Tablas 10-2 a 10-4): z-score quadrant intuition, equivalence of the four formulas for r, Cauchy–Schwarz bound (**independently sourced**), properties table incl. sign flip for negative rescaling, pizza example by both formulas, $r^2$ preview (proved in §10-4); correlation-matrix and cosine-similarity links
- [[correlation-hypothesis-test]] — from Ch. 10, §10-2 Parte 2 (Ejemplos 4, 5, 7, 8): requirements incl. bivariate normality, t statistic with n − 2 df (slope-test link **independently sourced** from Casella & Berger), derivation of Table A-6 critical values, pizza and paper/glass by both methods, one-tailed variants; big-n significance and feature-screening multiple-testing links
- [[correlation-pitfalls]] — from Ch. 10, §10-2 (Errores comunes; Figura 10-2d): causation/lurking variable, ecological correlation with group-mean derivation (Robinson 1950), nonlinearity (parabola r = 0), outlier flip (0.988 → −0.267), Duke teacher-evaluation box; shortcut-learning and aggregated-metric links
- [[regression-line]] — from Ch. 10, §10-3 (Ejemplos 1–3, Fórmulas 10-3/10-4, Figura 10-6, Cambio marginal): calculus derivation of $b_1, b_0$ from SSE (**independently derived**; Triola omits it), residual identities, standardized form $\hat z_y=rz_x$ and Galton; linear-regression / gradient-descent / regression-to-the-mean links
- [[regression-requirements]] — from Ch. 10, §10-3 (Requisitos, Ejemplo 1, Análisis completo de regresión): simplified vs. formal requirements, check table, robustness, why residuals are checked rather than y; HC standard errors and time-series leakage links
- [[predicting-with-regression]] — from Ch. 10, §10-3 (Figura 10-5, Ejemplo 4, Tabla 10-5): three-condition gate, $\bar y$ as the squared-error-optimal fallback, extrapolation; pizza \$2.16 vs. runs \$1.06 and Triola's quarter-multiple / time-trend caveats; mean baseline and OOD links
- [[influential-points]] — from Ch. 10, §10-3 (Valores atípicos y puntos influyentes, Ejemplo 5): definitions, with/without test, leverage $h_i$ and Cook's distance (**independently sourced**, Montgomery et al.), slope 0.945 → −4.05; influence functions and robust-loss links
- [[residual-plot]] — from Ch. 10, §10-3 (Gráficas residuales, Ejemplo 6): construction, proof that residuals are uncorrelated with x by construction, pattern table, pizza residuals widening; residuals-vs-fitted and segment error-analysis links
- [[coefficient-of-determination]] — from Ch. 10, §10-4 (Figura 10-7, Fórmula 10-5, Ejemplo 1): per-point deviation split, proof that the cross term vanishes via the normal equations and that explained/total = $r^2$ (**independently derived**; Triola only states it), properties table; $R^2$ score (negative on test data), PCA explained variance, adjusted-$R^2$ links
- [[standard-error-of-estimate]] — from Ch. 10, §10-4 (Fórmula 10-6, Ejemplo 2): derivation of the shortcut formula, n − 2 degrees of freedom and $E[SSE]=(n-2)\sigma^2$ (**independently sourced**), $s$ vs. $s_e$ table, coefficient-rounding sensitivity; RMSE, irreducible-noise and variance-head links
- [[prediction-interval]] — from Ch. 10, §10-4 (Intervalos de predicción, Ejemplo 3, Ejercicio 26): derivation of the margin of error from $\operatorname{Var}(y_0-\hat y_0)$ (**independently derived**), Triola's form = $(x_0-\bar x)^2/S_{xx}$, PI (1.72, 2.60) vs. CI for the mean (1.88, 2.44); epistemic/aleatoric, conformal-prediction and leverage links
- [[multiple-regression]] — from Ch. 10, §10-5 Parte 1 (Requisitos, Ejemplo 1, Tabla 10-6, Valor P): normal equations $X^\top e=0$ and df n − k − 1 (**independently derived**; Triola uses software only), overall F test, partial-effect meaning shown by the mother's slope 0.736 → 0.707 (**independently computed**); ML linear-regression, normal-equation cost and causation links
- [[adjusted-r-squared]] — from Ch. 10, §10-5 (R² y R² ajustada, Fórmula 10-7, Ejemplo 1): proof that $R^2$ cannot fall, derivation as $1-s_e^2/s_y^2$, the $|t|>1$ rule (**independently sourced**), mother/father/both comparison table (**independently computed**); overfitting, test-set $R^2$ and small-n links
- [[choosing-the-best-regression-equation]] — from Ch. 10, §10-5 (Lineamientos, Ejemplo 2, Tabla 10-7, recuadro NBA, Ejercicio 17): Triola's guidelines, practical-cost argument for plastic alone, multicollinearity; best-subset/stepwise/Lasso, selection-inflated significance and VIF links
- [[dummy-variables-in-regression]] — from Ch. 10, §10-5 Parte 2 (Variables ficticias, Ejemplo 3, Tabla 10-8): parallel-surface interpretation, recoding flips the sign, c − 1 dummies, equivalence with the pooled two-sample t test (**independently derived**), coefficients verified from Tabla 10-8; one-hot, interaction and fairness-audit links
- [[logistic-regression]] — Ch. 10, §10-5 Parte 2 (Regresión logística, Ejemplo 4) added as a worked example to the existing ISLR-sourced ML note; Triola gives no procedure, only the fitted model
- [[mathematical-modeling]] — from Ch. 10, §10-6 (modelos genéricos, reglas, Ejemplos 1–2, Tabla 10-9, Gordon quote): linearizing transforms for every family (**independently derived**), the log-scale $R^2$ trap for exponential/power fits with a four-model comparison table (**independently computed**); feature-transform, same-scale scoring and time-series links
- [[requirements-of-inference-procedures]] — synthesis of the Requisitos sections of Ch. 6–11 (§6-6, §7-2 to §10-2, §9-4, §11-2, §11-3): comparison table of 18 procedures, why np ≥ 5, CLT robustness for means, Var(s²) kurtosis formula for variance non-robustness, t vs. χ² Type I error simulation (0.071 vs. 0.298); paired-classifier, skewed A/B, and regression-diagnostics links
- [[chi-squared-goodness-of-fit-test]] — from Ch. 11, §11-2 (Notación, Requisitos, Figura 11-2, Ejemplo 1, Tabla 11-2): E = n/k vs. np, the E ≥ 5 requirement, the k = 2 identity showing Pearson's sum equals z² (**independently derived**; Triola defers it), the last-digits test χ² = 11.25, P ≈ 0.259 (**independently computed**, because the pasted text was cut off); drift-monitoring, Poisson-fit and data-forensics links
- [[chi-squared-test-of-independence]] — from Ch. 11, §11-3 (Tablas de contingencia, Partes 1–2, Ejemplos 1–5, Tablas 11-1, 11-6 to 11-8, Figuras 11-5 and 11-6, prueba exacta de Fisher): E and df derived from the multiplication rule and the $k-1-m$ rule, independence vs. homogeneity, echinacea / Gilbert / interviewer-gender examples verified with scipy, the Yates `correction=False` trap; feature screening with Cramér's V, fairness audits, A/B/n tests
- [[mcnemar-test]] — from Ch. 11, §11-4 (Tabla 11-9, Requisitos, Ejemplo 1, Tabla 11-10, pares discordantes): why a and d drop out, the statistic derived from the binomial with the −1 as a continuity correction (**independently derived**; Triola only states it), hip protectors verified (P = 0.424, exact binomial P = 0.4244), the book's "se debe rechazar" typo flagged; classifier comparison on one test set (Dietterich 1998) and before/after evaluation links
- [[one-way-anova]] — from Ch. 12, §12-2 (Requisitos, Ejemplo 1, Tabla 12-1, Figura 12-2, Tabla 12-2, Fórmulas 12-1 to 12-8): two estimates of σ², the SS decomposition with the vanishing cross term and the χ²-ratio reason F ~ F(k − 1, N − k) (**independently derived**; Triola only states it), E[MS_tr] under H1; Table 12-1 checked against the book text (F = 4.094, P = 0.028, MS_err = 19.889); Triola's 0.1428 / 51.5721 flagged as rounding (exact 1/7 and 51.571); regression-on-dummies, `f_classif`, A/B/n links
- [[bonferroni-multiple-comparison-test]] — from Ch. 12, §12-2 Parte 2 (Identificación de las medias diferentes, Bonferroni, SPSS output): MS(error)-based pairwise t, P × 3 adjustment reproducing 0.610, the two pairs SPSS shows computed (0.024, 0.395), union-bound proof (**independently sourced**), Tukey HSD comparison and Benjamini–Hochberg pointer
- [[two-way-anova]] — from Ch. 12, §12-3 (Tablas 12-3 to 12-5, Figuras 12-3 and 12-4, Ejemplos 1 and 2): the additive model plus interaction, the four-part SS decomposition and its df (**independently derived**; Triola omits all formulas); both Minitab examples reproduced with statsmodels (F 0.34 / 5.44 / 3.58; 1.33 / 10.33); critical values added; the 46× cell-variance ratio flagged against Box's 9× rule; blocking-power point (one-way size P 0.082 → 0.060)
- [[rank-transformation]] — from Ch. 13, §13-1 (Repaso y preámbulo, Tabla 13-2, Rangos, Ejemplo 1): mean-rank tie rule checked with `rankdata`; why ranks are distribution-free (random permutation under H0) and the rank moments with the tie shrinkage (**independently derived**; Triola only defines ranks); Table 13-2 efficiencies matched to the asymptotic relative efficiencies 2/π, 3/π, 9/π² (**independently sourced**); outlier demo (Pearson 0.583 vs. Spearman 1.0); AUC = Mann–Whitney, rank-gauss, Demšar links
- [[sign-test]] — from Ch. 13, §13-2 (Figura 13-1, Tabla 13-3, Ejemplos 1 to 4, fundamentos del estadístico z): the three uses in one table; Table A-7 critical value derived as the largest c with P(X ≤ c) ≤ α/2; z derived from μ = n/2, σ = √n/2 with the continuity correction; all examples reproduced (exact P = 0.180; z −22.60, −4.61); paired t on Table 13-3 computed (t = −2.53, P = 0.032) to show the cost of discarding magnitudes; model-comparison and LLM-preference-eval links
- [[wilcoxon-signed-ranks-test]] — from Ch. 13, §13-3 (procedimiento de 8 pasos, Tabla 13-4, Ejemplos 1 and 2, Fundamentos): the 8 steps as a table on the weights data; E[T] and Var(T) derived from T⁺ = Σ i·Bᵢ (**independently derived**; Triola only states the z formula); exact null distribution enumerated for n = 9, showing Table A-8's 6 gives α ≈ 0.055 (strict cutoff 5); temperatures z = −5.67 reproduced from T = 661; sign vs. Wilcoxon vs. paired t on one dataset (P 0.180 / 0.043 / 0.032); Demšar and paired-eval links
- [[wilcoxon-signed-rank-distribution]] — from Ch. 13, §13-3 (Tabla A-8 and the n > 30 z formula), split out of the test note: the null distribution of T⁺ (**independently sourced**: Conover §5.7; Triola gives only the table), mean and variance derived, subset-count recursion and generating function, n = 3 enumerated by hand, shape table, a 10-line pmf and critical-value function checked against Table A-8 for n = 5 to 30, and the SciPy (no public object) vs. R (`dsignrank`) note
- [[wilcoxon-rank-sum-test]] — from Ch. 13, §13-4 (Tabla 13-5, Ejemplo 1, Ejercicio 1): μ_R and σ_R derived as a random subset of ranks without replacement, with the finite-population factor n₂/(N − 1) (**independently derived**; Triola only states them); Table 13-5 reproduced (R = 180.5, z = 0.63, P = 0.53, swap gives −0.63); Mann–Whitney U = 89.5 and U/(n₁n₂) = 0.574 checked equal to `roc_auc_score`; `ranksums` vs. `mannwhitneyu` corrections; H0 caveat (same distribution, a median test only for equal shapes)
- [[choosing-a-hypothesis-test]] — synthesis of Ch. 8–11 (§8-3 to §8-6, §9-2 to §9-5, §10-2, §10-5, §11-2, §11-3): decision table of 15 tests, the shared normal-based family of z/t/χ²/F, a four-step decision path, scipy map; paired model comparison / McNemar, drift monitoring, A/B links
- [[distributions-in-triola]] — synthesis of Ch. 5–13, built from the vault's per-chapter notes: two-family table (data models vs. sampling distributions) with recognition cues, Triola uses and links to all 15 distribution and test notes; connecting identities checked numerically (t.ppf → 1.96, z² = χ²(1) = 3.841, t²(27) = F(1, 27) = 4.210); likelihood-as-loss and evaluation links

## Gaps — Notes Still to Create

**§6-5 — The Central Limit Theorem (written 2026-11-05, see Permanent Notes Created; book examples still to add)**
- ✅ [[central-limit-theorem]] — the theorem itself: any population with μ and σ → the distribution of x̄ tends to normal as n grows; Triola's usage rule (normal population → any n; otherwise n > 30; otherwise don't use these methods); the CLT fixes the *shape* of x̄, not of the data; Fig. 6-19 uniform/skewed populations → bell-shaped x̄
- ✅ [[standard-error-of-the-mean]] — μ_x̄ = μ and σ_x̄ = σ/√n, derived from Var(Σxᵢ/n) = nσ²/n²; the √n law (halve the SE → 4× the sample); the finite population correction √((N−n)/(N−1)) when n > 5% of N
- ✅ [[probabilities-for-sample-means]] — applying the CLT: z = (x̄ − μ)/(σ/√n) vs. z = (x − μ)/σ, the "one individual or a mean?" trap (water-taxi/elevator weights), and interpreting results with the rare event rule from [[identifying-unusual-results]]; worked on the 3/4-in screws (z ≈ −1.84, one tail 0.0329, two tails 0.0658 → not unusual; bridge to two-tailed p-values in Ch. 8)

**§6-6 — Normal approximation to the binomial (written, see Permanent Notes Created)**
- ✅ [[normal-approximation-to-binomial]] — when np ≥ 5 and nq ≥ 5, μ = np and σ = √npq; why it works (a binomial is a sum of n Bernoullis, so the CLT applies); Triola's 5 threshold vs. the 10 used in some textbooks (and in [[poisson-approximation-to-binomial]]); when to use the exact formula, a calculator, or Table A-1 instead
- ✅ [[continuity-correction]] — a discrete x becomes the interval x ± 0.5; the boundary table (at least / more than / at most / fewer than / exactly → which boundary and which tail); Figure 6-22. The "exactly x" difference-of-areas method (Pew example, 0.0009 vs. exact 0.00087) was folded in here rather than split out
- Worked examples to link from the notes, not separate notes: the Viking River survey (n = 40,000, p = 0.03, at least 1150 → z = −1.48, 0.9306) and the Pew Internet survey (n = 2822, p = 0.75, exactly 2060)
- Link forward: "unusual" judgments use P(x or more) ≤ 0.05 from [[identifying-unusual-results]]; this is the same logic as the p-value in [[p-value]]

- ✅ [[bayes-theorem]] — **now written** (independently sourced, since Triola §4-8 is web-only): flips $P(B\mid A)\to P(A\mid B)$ with the prior/base rate, resolving §4-5's confusion of the inverse and the forward-links from [[conditional-probability]] / [[bernoulli-distribution]]
- ✅ [[hypothesis-test-decision-methods]] — §8-2 written as ten atomic notes (see Permanent Notes Created); the planned umbrella slug is replaced by this one
- ✅ [[confidence-interval]] / [[confidence-interval-for-mean]] / [[sample-size-for-mean]] — §7-2 and §7-3 estimation and sample size are written (proportion and known-σ mean)
- [[t-interval-for-mean]] — §7-4: confidence intervals for μ when σ is unknown (t distribution, n-1 degrees of freedom); the natural next step after §7-3
- ✅ §10-2 correlation written as [[linear-correlation-coefficient]], [[correlation-hypothesis-test]], [[correlation-pitfalls]] (replaces the planned `correlation-and-regression` umbrella)
- ✅ §10-3 regression written as [[regression-line]], [[regression-requirements]], [[predicting-with-regression]], [[influential-points]], [[residual-plot]]
- ✅ §10-4 variation and prediction intervals written as [[coefficient-of-determination]], [[standard-error-of-estimate]], [[prediction-interval]]
- ✅ §10-5 multiple regression written as [[multiple-regression]], [[adjusted-r-squared]], [[choosing-the-best-regression-equation]], [[dummy-variables-in-regression]]; logistic regression (Ej. 4) folded into the existing [[logistic-regression]] note
- ✅ §10-6 modeling written as [[mathematical-modeling]] — Ch. 10 complete
- ✅ §12-2 one-way ANOVA written as [[one-way-anova]] and [[bonferroni-multiple-comparison-test]] (replaces the planned `analysis-of-variance` umbrella)
- ✅ §12-3 two-way ANOVA written as [[two-way-anova]]
- ✅ §13-1 ranks written as [[rank-transformation]]
- ✅ §13-2 sign test written as [[sign-test]]
- ✅ §13-3 Wilcoxon signed-ranks test written as [[wilcoxon-signed-ranks-test]]
- ✅ §13-4 Wilcoxon rank-sum test written as [[wilcoxon-rank-sum-test]]
- [[kruskal-wallis-test]] — §13-5: rank-based alternative to one-way ANOVA when the populations are far from normal; linked from [[one-way-anova]]
- [[spearman-rank-correlation]] — §13-6: Pearson's r computed on ranks; detects monotone, not just linear, relationships (Table 13-1 universities)
- [[sample-size-for-variance]] — §7-5: Table 7-2 for estimating σ² or σ to within a chosen percentage (Ejemplo 3: 95% confidence, 20% error for σ → n = 48); the complex-formula alternative is replaced by tables and software
- ✅ §11-2 goodness of fit written as [[chi-squared-goodness-of-fit-test]]
- ✅ §11-3 contingency tables written as [[chi-squared-test-of-independence]] (replaces the planned `chi-squared-and-contingency-tables` umbrella); cross-chapter test selection written as [[choosing-a-hypothesis-test]]
- ✅ §11-4 McNemar's test for paired data written as [[mcnemar-test]]
- [[paired-t-test]] — §9-4: $t=\bar d/(s_d/\sqrt n)$ with df = n − 1 pairs; requirements (matched pairs, differences normal or n > 30) already listed in [[requirements-of-inference-procedures]]; linked from [[choosing-a-two-means-method]], [[independent-vs-dependent-samples]] and [[choosing-a-hypothesis-test]]
- [[fishers-exact-test]] — §11-3 (prueba exacta de Fisher): exact P for a 2×2 table with some E < 5, from hypergeometric tail probabilities; already linked from [[choosing-a-hypothesis-test]] and [[hypergeometric-distribution]]
