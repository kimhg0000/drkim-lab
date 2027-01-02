---
title: "How Many Participants Do You Need? Power Analysis with G*Power"
slug: stat-33-power-sample-size
deck: "A power analysis answers the sample-size question before data collection. With α = .05 and 80% power, a two-group t-test for d = 0.50 needs 64 per group (128 in total) and d = 0.20 needs 394 (788). A three-group ANOVA for f = 0.25 needs 159, a five-predictor regression for f² = 0.15 needs 92, and a correlation of r = .30 needs 84. At N = 60 a true d = 0.30 reaches p < .05 only 20.8% of the time, and the studies that do come out at a mean d of 0.67."
category: statistics
date: 2027-01-02
image: assets/img/og-stat-33.png
hero: assets/img/fig-stat-33-power-curve.png
cover: assets/img/cover-stat-33.jpg
image_alt: "Power curves for an independent-samples t-test at two-tailed α = .05. Power rises with participants per group for d = 0.2, 0.5 and 0.8; a dashed line marks power .80, and dots mark the per-group n that reaches it: 26 for d = 0.8, 64 for d = 0.5 and 394 for d = 0.2."
cover_alt: "Power curves by effect size for a two-group t-test, with dots at 26, 64 and 394 participants per group where power crosses .80"
tags: sample size, statistical power, G*Power, effect size, Cohen's d, winner's curse, Type M error, attrition, graduate statistics
---

Part 32 put blanks into a survey and watched a regression slope move. This note starts one step earlier: before any data exist, how many people does the study need? "A hundred or two hundred should be fine" is the usual answer, and it hides everything a reviewer will ask about.

A hundred participants is not useless. Whether it is enough depends on what you are trying to detect. With 100 people split into two groups, a large effect is almost always found, a medium one is found about seven times in ten, and a small one is missed four times out of five. Power analysis is how you know which of those you are buying before you spend the money.

Earlier steps: [Part 8]({{ROOT}}posts/stat-08-p-values/) covers the p-value, [Part 9]({{ROOT}}posts/stat-09-t-tests/) the t-test, [Part 10]({{ROOT}}posts/stat-10-anova/) ANOVA, [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) the map for choosing an analysis, and [Part 32]({{ROOT}}posts/stat-32-missing-data-multiple-imputation/) missing data and multiple imputation.

## Two errors, and the power to miss a real effect

A hypothesis test can go wrong in two directions. A Type I error (α) is a significant result when nothing is there; a Type II error (β) is a non-significant result when something real is there. α is fixed at .05 by convention, so the part a researcher can plan is β.

Power is 1 − β, the probability of detecting an effect that exists. The usual target is .80, which still means one real effect in five is missed. Test a true d = 0.30 with 100 participants (50 per group) and power is .318: 68 percent of real effects of that size go undetected.

The same 100 participants give power .697 for d = 0.50 and .977 for d = 0.80. A hundred people will reliably show you a large effect, sometimes show a medium one, and mostly hide a small one.

## The four inputs to a sample-size calculation

Four quantities determine the sample size: the significance level α, the target power 1 − β, the effect size, and whether the test is two-tailed or one-tailed.

The effect size is a standardized difference: Cohen's d for two means, f for three or more groups, f² for regression, r for correlation. Cohen's conventional labels are d = .20/.50/.80, f = .10/.25/.40, f² = .02/.15/.35 and r = .10/.30/.50 for small, medium and large.

A two-tailed test looks in both directions; a one-tailed test looks in one and needs slightly fewer people, at the price of a directional prediction that has to be stated before the data are seen. Social-science studies are almost always two-tailed.

## The numbers, checked against G*Power

G*Power is a free program that takes the test, α, power and effect size and returns the sample size. The figures here were computed directly in Python from the noncentral t and F distributions, which is the same calculation G\*Power 3.1 runs in its corresponding modules; the results match its standard outputs (Faul et al., 2007, 2009).

Start with the independent-samples t-test. Table 1 gives the participants needed per group for d = 0.20, 0.50 and 0.80 at two-tailed α = .05.

| d | 80% power | 90% power |
| --- | --- | --- |
| 0.20 | 394 | 527 |
| 0.50 | 64 | 86 |
| 0.80 | 26 | 34 |

For a medium effect (d = 0.50) you need 64 per group, 128 in total. Raising power to .90 takes 86 per group, 172 in total, 34 percent more people. A small effect (d = 0.20) needs 394 per group, 788 in total. "A hundred or two hundred" is roughly enough for one medium effect and nothing else.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-33-power-curve.png" alt="Power curves for an independent-samples t-test at two-tailed α = .05, for d = 0.2 (teal), 0.5 (gold) and 0.8 (blue). A dashed horizontal line marks power .80. The blue curve crosses it at 26 participants per group, the gold at 64, and the teal at 394." width="1760" height="980" loading="lazy">
</figure>

The curves show the shape of the trade. d = 0.20 does not cross .80 until 394 people per group, while d = 0.50 crosses at 64. Power rises with n on every curve, but the smaller the effect, the steeper the price of each extra percent.

The other common tests behave in the same way. Table 2 gives the total sample size for a medium effect in a one-way ANOVA with three groups, a multiple regression with five predictors, and a correlation.

| Analysis | Effect size | Total N |
| --- | --- | --- |
| t-test | d = .50 | 128 |
| ANOVA | f = .25 | 159 |
| Regression | f² = .15 | 92 |
| Correlation | r = .30 | 84 |

A three-group ANOVA with f = .25 needs 159 participants (53 per group), a five-predictor regression with f² = .15 needs 92, and a correlation of r = .30 needs 84. Small effects push those numbers up sharply: f = .10 needs 969, f² = .02 needs 647, and r = .10 needs 782. Large effects pull them down to 66, 43 and 29.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-33-sample-by-test.png" alt="Grouped bar chart of total sample size on a log scale for four tests and three effect sizes at 80% power, two-tailed α = .05. t-test: 788, 128, 52. ANOVA (three groups): 969, 159, 66. Five-predictor regression: 647, 92, 43. Correlation: 782, 84, 29." width="1760" height="1010" loading="lazy">
</figure>

The same "medium" effect ranges from 84 participants for a correlation to 159 for a three-group ANOVA. If a study will run several analyses, the recruitment target is set by the most demanding one; the others share the same sample.

## Dropout: how many to recruit

Part 32 found that listwise deletion left 301 of 600 students because the rest had at least one blank. The N from a power analysis is the number who enter the analysis, not the number you recruit. Non-response, dropout and careless responding all come out of the final sample.

The formula is a division, not an addition: recruit N ÷ (1 − attrition). With 20 percent dropout, 128 ÷ 0.80 = 160. Multiplying 128 by 1.20 gives 154, and after 20 percent leaves you have 123, below the target.

| Attrition | t-test | ANOVA |
| --- | --- | --- |
| 0% | 128 | 159 |
| 10% | 143 | 177 |
| 15% | 151 | 188 |
| 20% | 160 | 199 |
| 25% | 171 | 212 |
| 30% | 183 | 228 |

Table 3 inflates the t-test target (128) and the ANOVA target (159) for attrition. At 30 percent dropout they become 183 and 199. The five-predictor regression (92) becomes 115 at 20 percent, and the correlation (84) becomes 105. Write both numbers into the budget: the analytical sample and the recruitment target.

## When a small study reaches p < .05: the winner's curse

Significance means "hard to attribute to chance," not "large." In a small sample only the lucky large fluctuations cross p < .05, so the studies that do cross it report effects that are too big. This is the winner's curse.

Take a true d = 0.30 tested with N = 60 (30 per group). Power is 20.8 percent. To reach p < .05 in that design the estimated d has to exceed 0.517. Across 200,000 simulated studies, the ones that reached significance had a mean d of 0.667, 2.2 times the truth. Sixteen percent of them exceeded 0.80 and the 95th percentile was 0.935. The sign flipped (a Type S error) in 0.47 percent of significant studies, about one in 213.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-33-type-m.png" alt="Left: histogram of estimated Cohen's d among studies that reached p < .05 at N = 60, with the true d = 0.30, the significance boundary at 0.52 and the mean of significant estimates at 0.67. Right: mean d among significant studies by total N — 0.67 at N = 60, 0.49 at 120, 0.38 at 240 and 0.34 at 350, against a true d of 0.30." width="1760" height="1030" loading="lazy">
</figure>

More participants shrink the exaggeration. At N = 350 (power 79.9 percent) the mean significant estimate is 0.338, 1.13 times the truth. Gelman and Carlin (2014) call the inflated magnitude a Type M error and the wrong sign a Type S error, and recommend planning for both. A significant result in a low-power study is a reason to doubt its size, not to celebrate it.

## Four traps

::: warning
Sample size is decided before the data are seen. Power computed after the fact from the p-value is the p-value in another notation.
:::

**Reporting post hoc power.** Power computed from the observed effect size tracks the p-value almost one to one: p = .04 gives about .82, p = .20 about .30. It adds no information. For data already collected, report the smallest effect the sample could detect instead.

**Treating Cohen's benchmarks as the effect size.** d = 0.5 is a convention, not a measurement. Fields differ in how large their effects are, and a medium effect in psychology is not a medium effect in medicine. Take the estimate from prior studies or a pilot; use the benchmark only when nothing else exists.

**Adding the attrition rate.** Twenty percent means dividing by 0.80, not multiplying by 1.20. Recruiting 154 for a target of 128 leaves 123 and drops power below .80. In surveys, panels and follow-ups, assume a conservative rate.

**Planning on one analysis when there are several.** With three outcomes or three primary hypotheses, α has to be split (Bonferroni and its relatives) or a multiplicity adjustment planned. Set N by the most demanding analysis and give the same sample to the rest. "Keep collecting until it is significant" is not a sample-size plan.

## The two sentences

Part 33 put numbers on the sample-size question. An independent-samples t-test for d = 0.50 at α = .05 and power .80 needs 64 per group (128 total); d = 0.20 needs 394 per group (788). A three-group ANOVA for f = .25 needs 159, a five-predictor regression for f² = .15 needs 92, and a correlation of r = .30 needs 84. At 20 percent attrition, 128 becomes a recruitment target of 160. At N = 60 with a true d = 0.30, the studies that reached p < .05 averaged 0.67.

> **1.** Sample size is set by α, power (usually .80), effect size and tail. For a medium effect (d = .50) a t-test needs 64 per group; for a small effect (d = .20) it needs 394.

> **2.** The N from a power analysis is the analyzable sample. Inflate for dropout by dividing by (1 − attrition), and treat a significant effect from a low-power study as inflated until shown otherwise.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The previous note, [Part 32]({{ROOT}}posts/stat-32-missing-data-multiple-imputation/), followed blank survey answers through listwise deletion, mean imputation and MICE. The t-test is in [Part 9]({{ROOT}}posts/stat-09-t-tests/), ANOVA in [Part 10]({{ROOT}}posts/stat-10-anova/), and the p-value in [Part 8]({{ROOT}}posts/stat-08-p-values/).

## Sources

- Anderson, S. F., Kelley, K., & Maxwell, S. E. (2017). Sample-size planning for more accurate statistical power: A method adjusting sample effect sizes for publication bias and uncertainty. *Psychological Science, 28*(11), 1547–1562. https://doi.org/<wbr>10.1177/<wbr>0956797617723724
- Brysbaert, M., & Stevens, M. (2018). Power analysis and effect size in mixed effects models: A tutorial. *Journal of Cognition, 1*(1), 9. https://doi.org/<wbr>10.5334/<wbr>joc.10
- Button, K. S., Ioannidis, J. P. A., Mokrysz, C., Nosek, B. A., Flint, J., Robinson, E. S. J., & Munafò, M. R. (2013). Power failure: Why small sample size undermines the reliability of neuroscience. *Nature Reviews Neuroscience, 14*(5), 365–376. https://doi.org/<wbr>10.1038/<wbr>nrn3475
- Champely, S. (2020). *pwr: Basic functions for power analysis* (R package version 1.3-0) [Computer software]. https://CRAN.R-project.org/<wbr>package=pwr
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Cohen, J. (1992). A power primer. *Psychological Bulletin, 112*(1), 155–159. https://doi.org/<wbr>10.1037/<wbr>0033-2909.112.1.155
- Cumming, G. (2014). The new statistics: Why and how. *Psychological Science, 25*(1), 7–29. https://doi.org/<wbr>10.1177/<wbr>0956797613504966
- Faul, F., Erdfelder, E., Lang, A.-G., & Buchner, A. (2007). G\*Power 3: A flexible statistical power analysis program for the social, behavioral, and biomedical sciences. *Behavior Research Methods, 39*(2), 175–191. https://doi.org/<wbr>10.3758/<wbr>BF03193146
- Faul, F., Erdfelder, E., Buchner, A., & Lang, A.-G. (2009). Statistical power analyses using G\*Power 3.1: Tests for correlation and regression analyses. *Behavior Research Methods, 41*(4), 1149–1160. https://doi.org/<wbr>10.3758/<wbr>BRM.41.4.1149
- Gelman, A., & Carlin, J. (2014). Beyond power calculations: Assessing Type S (sign) and Type M (magnitude) errors. *Perspectives on Psychological Science, 9*(6), 641–651. https://doi.org/<wbr>10.1177/<wbr>1745691614551642
- Ioannidis, J. P. A. (2005). Why most published research findings are false. *PLoS Medicine, 2*(8), e124. https://doi.org/<wbr>10.1371/<wbr>journal.pmed.0020124
- Lakens, D. (2022). Sample size justification. *Collabra: Psychology, 8*(1), 33267. https://doi.org/<wbr>10.1525/<wbr>collabra.33267
- Lakens, D., & Evers, A. W. M. (2014). Sailing from the seas of chaos into the corridor of stability: Practical recommendations to increase the informational value of studies. *Perspectives on Psychological Science, 9*(3), 278–292. https://doi.org/<wbr>10.1177/<wbr>1745691614528520
- Maxwell, S. E. (2004). The persistence of underpowered studies in psychological research: Causes, consequences, and remedies. *Psychological Methods, 9*(2), 147–163. https://doi.org/<wbr>10.1037/<wbr>1082-989X.9.2.147
- Munafò, M. R., Nosek, B. A., Bishop, D. V. M., Button, K. S., Chambers, C. D., Percie du Sert, N., Simonsohn, U., Wagenmakers, E.-J., Ware, J. J., & Ioannidis, J. P. A. (2017). A manifesto for reproducible science. *Nature Human Behaviour, 1*, 0021. https://doi.org/<wbr>10.1038/<wbr>s41562-016-0021
- Open Science Collaboration. (2015). Estimating the reproducibility of psychological science. *Science, 349*(6251), aac4716. https://doi.org/<wbr>10.1126/<wbr>science.aac4716
- Perugini, M., Gallucci, M., & Costantini, G. (2018). Safeguard power as a protection against imprecise power estimates. *Perspectives on Psychological Science, 13*(3), 319–332. https://doi.org/<wbr>10.1177/<wbr>1745691617742052
- Simmons, J. P., Nelson, L. D., & Simonsohn, U. (2011). False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science, 22*(11), 1359–1366. https://doi.org/<wbr>10.1177/<wbr>0956797611417632

## Software note

Every sample size and power value was computed in Python 3 with scipy 1.18 (`scipy.stats.nct` for the t-tests and correlations, `scipy.stats.ncf` for ANOVA and regression). For the independent-samples t-test the alternative is noncentral t with df = 2n − 2 and noncentrality d√(n/2) and the rejection region is two-tailed at α = .05; the minimum n per group was found by scanning integers (d = 0.20: 394 at power .80 and 527 at .90; d = 0.50: 64 and 86; d = 0.80: 26 and 34). For the one-way ANOVA the noncentrality is N f² with df1 = k − 1 = 2 and df2 = N − 3, and N is rounded up to a multiple of the number of groups (f = .10: 969; f = .25: 159; f = .40: 66). For the five-predictor regression it is N f² with df1 = 5 and df2 = N − 6 (f² = .02: 647; .15: 92; .35: 43). For the correlation, t = r√(N − 2)/√(1 − r²) is compared with the two-tailed critical t at df = N − 2 with noncentrality r√(N − 2)/√(1 − r²), which gives 781, 84 and 28 for r = .10, .30 and .50; G\*Power's exact bivariate-normal routine returns 782, 84 and 29 (Faul et al., 2009), and the one-person difference comes from its exact r-scale distribution. Published G\*Power reference values are quoted for the correlation row.

The attrition table applies ceil(N ÷ (1 − rate)) to the 128 and 159 targets. The winner's-curse simulation draws 200,000 studies per condition with a fixed seed: n per group of 30, 60, 120 and 175 (total N 60, 120, 240, 350), x ~ N(0, 1), y ~ N(0.30, 1), pooled-variance two-sided t-test at α = .05, and d = (mean difference)/pooled SD. A study is kept if p < .05; Type M is the mean d among kept studies divided by 0.30, and Type S is the share of kept studies with a negative sign. The simulated significance share matches the analytic noncentral-t power (20.83 vs 20.79 percent at N = 60; 79.73 vs 79.91 at N = 350).

In R, the `pwr` package (Champely, 2020) gives the same quantities with `pwr.t.test(d = .5, power = .8, type = "two.sample")`, `pwr.anova.test(k = 3, f = .25, power = .8)`, `pwr.f2.test(u = 5, f2 = .15, power = .8)` and `pwr.r.test(r = .3, power = .8)`; the correlation routine uses Fisher's z approximation and returns 85 rather than 84. In G\*Power the four modules are t tests → Means: Two independent groups, F tests → ANOVA: Fixed effects, omnibus, one-way, F tests → Linear multiple regression: Fixed model, R² deviation from zero, and Exact → Correlation: Bivariate normal model. In SPSS there is no full power module; use the Python or R tools above, or the menus for sensitivity analysis. The theoretical backing for the conventional benchmarks is Cohen (1988, 1992); Lakens (2022) is the clearest short guide to justifying a sample in a paper, and Gelman and Carlin (2014) the reference for Type M and Type S errors.
