---
title: "Meta-Analysis: How to Read Fourteen Studies as One Number"
slug: stat-30-meta-analysis
deck: "Part 29 recovered a causal effect inside one study. This note pools fourteen. Across 1,796 simulated students the smaller studies reported the larger effects: a fixed-effect model gives g = 0.43 and a random-effects model g = 0.51 (95% CI 0.34 to 0.67, I² = 59.0%, τ = 0.22). Egger's intercept is 2.30 (p = .023); restoring three unpublished small studies brings the pooled estimate to 0.45 and the intercept to 1.26 (p = .168)."
category: statistics
date: 2026-12-30
image: assets/img/og-stat-30.png
hero: assets/img/fig-stat-30-forest.png
cover: assets/img/cover-stat-30.jpg
image_alt: "Forest plot of fourteen simulated studies with Hedges' g and 95% confidence intervals, plus two pooled diamonds. Fixed effect g = 0.43 (0.34 to 0.53); random effects g = 0.51 (0.34 to 0.67). Five small studies in gold sit at the top, all above 0.72; the nine larger ones in teal spread from −0.01 to 0.83."
cover_alt: "Forest plot of fourteen studies with gold small studies at the top reporting larger effects, teal larger studies below, and fixed and random-effects diamonds at the bottom"
tags: meta-analysis, effect size, Hedges g, heterogeneity, random effects, publication bias, funnel plot, Egger test, APA reporting
---

Part 29 recovered a causal effect inside a single study. This note widens the lens to a pile of them. Suppose fourteen studies each reported how much a career counselling programme raised students' career preparation behaviour. Which number should you believe?

One study reports 0.15 and another reports 1.2. The smaller the sample, the more the number swings. Meta-analysis is the method for turning that scatter into one estimate, and for asking how much of the scatter is real.

Earlier steps: [Part 8 on p-values]({{ROOT}}posts/stat-08-p-values/) and [Part 9 on t-tests]({{ROOT}}posts/stat-09-t-tests/) cover the building blocks, [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) is the map for choosing an analysis, and [Part 29]({{ROOT}}posts/stat-29-instrumental-variables/) used an instrument inside one study. For a published example from vocational psychology, see [Career Adaptability Across 90 Studies]({{ROOT}}posts/career-adaptability-meta-analysis/).

## Every study speaks its own units

Studies measure the outcome on different scales: a five-point rating here, a 100-point test there. You cannot add those numbers or average them. Divide the difference between the two group means by the pooled standard deviation and the units drop out. That ratio is Cohen's d.

Cohen's d runs a little high when samples are small. Hedges' g applies a small-sample correction: g = J × d, with J = 1 − 3/(4df − 1). A study with 32 students (df = 30) has J = 0.975, which turns d = 1.158 into g = 1.129.

The fourteen simulated studies cover 1,796 students, with samples from 32 to 392. Each study's standard error comes from sqrt((n1+n0)/(n1n0) + g²/(2(n1+n0))). The smallest study has SE 0.38; the largest 0.10.

## Giving more weight to larger studies

Take the plain average of the fourteen g values and you get 0.59. That treats a 32-student study and a 392-student study as equally informative. Meta-analysis instead weights each study by its precision. Under the fixed-effect model, w = 1/SE².

The largest study (392 students, SE 0.10) takes 22.3 percent of the fixed-effect weight. The smallest (32 students) takes 1.6 percent, and the five small studies together take 11.2 percent. Weighted this way, the fixed-effect pooled estimate is g = 0.43 (SE 0.05, 95% CI 0.34 to 0.53, z = 9.01, p < .001).

| Model | Fixed effect | Random effects |
| --- | --- | --- |
| Pooled g | 0.43 | 0.51 |
| Standard error | 0.05 | 0.08 |
| 95% CI | 0.34 to 0.53 | 0.34 to 0.67 |
| z | 9.01 | 6.13 |
| p | <.001 | <.001 |

Table 1 puts the two models side by side. Up to this point the analysis has not allowed for the possibility that the fourteen studies were estimating fourteen different effects. The fixed-effect model assumes one true effect shared by all.

## Studies do not share one true effect

Cochran's Q checks that assumption. It adds up, with the same weights, how far each study's g sits from the fixed-effect pooled value. Here Q = 31.72 on 13 degrees of freedom, p = .003, so the hypothesis of one shared effect is rejected.

I² turns that into a share: 59.0 percent of the observed variation lies between studies rather than within them. The DerSimonian and Laird estimate of τ², the variance of the true effects, is 0.049, so τ = 0.22. The true effects were drawn from a normal distribution with mean 0.45 and standard deviation 0.20, so the estimate is close to what was planted.

| Statistic | Value | Meaning |
| --- | --- | --- |
| Cochran's Q | 31.72 | df = 13 |
| p for Q | .003 | heterogeneity |
| I² | 59.0% | share of variance |
| τ² | 0.049 | between-study variance |
| τ | 0.22 | standard deviation |

Table 2 collects the heterogeneity statistics. When Q runs well past its degrees of freedom and I² passes 50 percent, a model that assumes a single true effect is hard to defend.

## Random effects and a prediction interval

The random-effects model lets each study have its own true effect. It replaces the weight with w* = 1/(SE² + τ²). Adding τ² to the denominator shrinks the penalty on imprecise, small studies. The weight of the largest study falls from 22.3 to 11.5 percent and the smallest study's weight rises from 1.6 to 3.5 percent. The five small studies together go from 11.2 to 22.1 percent.

The random-effects pooled estimate is g = 0.51 (SE 0.08, 95% CI 0.34 to 0.67, z = 6.13, p < .001). It is larger than the fixed-effect 0.43 and its interval is wider, because the weights have spread out and the small studies with large effects now carry more of the total.

A prediction interval answers a different question. Here the 95 percent prediction interval runs from −0.01 to 1.02. It describes where the effect of the next study would plausibly fall, and because it includes zero that next study could show no effect at all. When the question is what to expect from a new evaluation rather than what the average effect is, the prediction interval is the more useful number (Higgins, Thompson, & Spiegelhalter, 2009).

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-30-forest.png" alt="Forest plot of fourteen simulated studies. Five small studies in gold, at the top, give g = 1.21 (0.55 to 1.87), 0.86 (0.32 to 1.40), 0.72 (0.04 to 1.39), 0.85 (0.25 to 1.44) and 1.13 (0.38 to 1.88). Nine larger studies in teal spread from −0.01 to 0.83. Two diamonds at the bottom mark the fixed effect 0.43 (0.34 to 0.53) and the random effects 0.51 (0.34 to 0.67), with a dashed vertical line at 0.51 and a solid line at 0." width="1884" height="1979" loading="lazy">
</figure>

Figure 1 places the fourteen studies and their 95 percent intervals on one plot. The five gold studies are the small ones, all above 0.7. The nine teal studies spread from −0.01 to 0.83. The two diamonds at the bottom are the fixed-effect and random-effects pooled estimates.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-30-weights.png" alt="Dumbbell chart of the percentage weight each study receives under fixed and random effects, sorted by sample size. The largest study, 392 students, moves from 22.3 to 11.5 percent; the smallest, 32 students, moves from 1.6 to 3.5 percent. The five small studies together rise from 11.2 to 22.1 percent." width="1752" height="1229" loading="lazy">
</figure>

Figure 2 shows how the weights move. For the large studies near the top, the gold fixed-effect dot sits to the right of the teal random-effects dot; for the small studies near the bottom it is the other way round. As the five small studies' share rises from 11.2 to 22.1 percent, the largest study's share falls from 22.3 to 11.5 percent.

## Publication bias: the funnel plot and Egger's test

The fourteen studies were built to mimic publication bias. The five with n ≤ 60 were redrawn until the result was significant (p < .05), and three small studies with non-significant results were left unpublished. Their g values are 0.10, −0.09 and 0.24, with p values of .745, .732 and .506.

A funnel plot puts the effect size on the horizontal axis and the standard error on a reversed vertical axis. Small, imprecise studies scatter widely; with no bias the scatter forms a symmetric funnel around the pooled value. In Figure 3 the five gold small studies all sit on the right, and the lower left is empty.

Egger's regression turns the asymmetry into a test. It regresses each study's g divided by its SE on 1/SE. An intercept of zero means small and large studies point the same way; a large positive intercept means small studies claim larger effects. Here the intercept is 2.30 (SE 0.88, t(12) = 2.61, p = .023) and the slope is 0.05 (SE 0.16, t = 0.34, p = .743). The 95 percent confidence interval for the intercept, 0.38 to 4.22, excludes zero.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-30-funnel.png" alt="Funnel plot with Hedges' g on the x-axis and standard error on a reversed y-axis. A grey funnel centred on the pooled 0.51 widens downward. Five gold small studies cluster on the right at g between 0.72 and 1.21, teal larger studies sit near the centre, and three open red squares mark the unpublished studies at g = 0.10, −0.09 and 0.24. A gold dashed Egger line slopes to the right." width="1780" height="1229" loading="lazy">
</figure>

In Figure 3 the studies sit inside the grey band around the pooled 0.51. The open red squares are the three unpublished studies and the gold dashed line is the Egger regression. Because the small studies cluster to the upper right, the line leans that way.

Restore the three missing studies and the picture changes. With 17 studies the random-effects estimate falls from 0.51 to 0.45 (95% CI 0.30 to 0.60). Egger's intercept shrinks from 2.30 to 1.26 (t(15) = 1.45, p = .168) and is no longer significant, and the slope falls to 0.19 (t = 1.13). I² is 56.0 percent and τ is 0.22. The pooled estimate moves 0.05 points, but the fact that studies large enough to move it were never published is itself the size of the bias.

| Version | 14 studies | 17 studies |
| --- | --- | --- |
| Random-effects g | 0.51 | 0.45 |
| 95% CI | 0.34 to 0.67 | 0.30 to 0.60 |
| Egger intercept | 2.30 | 1.26 |
| p for intercept | .023 | .168 |
| I² | 59.0% | 56.0% |

Table 3 sets the two versions side by side. In a meta-analysis, publication bias is something to check, not a gate to pass. Egger's test has little power when there are few studies, and a non-significant result is not evidence that bias is absent (Sterne & Egger, 2005).

## Four traps

::: warning
A meta-analysis is not the act of collecting studies. It is the act of re-measuring their numbers on one common ruler.
:::

**Averaging effect sizes without weights.** The plain mean of the fourteen g values is 0.59, different from both the fixed-effect 0.43 and the random-effects 0.51. It gives the imprecise small studies the same say as the rest, which is worst when heterogeneity is high.

**Reporting only the fixed-effect model.** When Q and I² are large, a single shared effect cannot be assumed. With I² above 50 percent, make random effects the default and report the prediction interval.

**Skipping the bias check.** Look at the funnel plot, Egger's regression, and how the estimate moves when small studies are removed or restored. Methods such as trim-and-fill produce an adjusted estimate, not a solution; report the adjusted value alongside the original.

**Counting one study several times.** A sample reported under several outcome variables is still one sample. Count independent samples, and when several effect sizes come from the same study, model their within-study correlation.

## The two sentences

Part 30 pooled effect sizes across studies. In the fourteen simulated studies the fixed-effect estimate was g = 0.43 and the random-effects estimate g = 0.51, with I² = 59.0 percent and τ = 0.22. Restoring three unpublished small studies moved the pooled estimate to 0.45 and removed the significance of Egger's intercept.

> **1.** A meta-analysis turns each study's result into an effect size, weights it by precision, and combines the weights into one number.

> **2.** With fourteen studies, fixed effects gave 0.43 and random effects 0.51 (I² = 59.0%); three missing small studies pulled the estimate to 0.45 and the Egger intercept from 2.30 to 1.26.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The previous note, [Part 29]({{ROOT}}posts/stat-29-instrumental-variables/), recovered a causal effect with an instrument. For a real meta-analysis in vocational psychology, see [Career Adaptability Across 90 Studies]({{ROOT}}posts/career-adaptability-meta-analysis/). The next note, [Part 31]({{ROOT}}posts/stat-31-survival-analysis/), follows 500 students for 24 months to a first job with survival analysis.

## Sources

- Borenstein, M., Hedges, L. V., Higgins, J. P. T., & Rothstein, H. R. (2009). *Introduction to meta-analysis*. Wiley. https://doi.org/<wbr>10.1002/<wbr>9780470743386
- Cochran, W. G. (1954). The combination of estimates from different experiments. *Biometrics, 10*(1), 101–129. https://doi.org/<wbr>10.2307/<wbr>3001666
- DerSimonian, R., & Laird, N. (1986). Meta-analysis in clinical trials. *Controlled Clinical Trials, 7*(3), 177–188. https://doi.org/<wbr>10.1016/<wbr>0197-2456(86)90046-2
- Egger, M., Davey Smith, G., Schneider, M., & Minder, C. (1997). Bias in meta-analysis detected by a simple, graphical test. *BMJ, 315*(7109), 629–634. https://doi.org/<wbr>10.1136/<wbr>bmj.315.7109.629
- Hedges, L. V. (1981). Distribution theory for Glass's estimator of effect size and related estimators. *Journal of Educational Statistics, 6*(2), 107–128. https://doi.org/<wbr>10.3102/<wbr>10769986006002107
- Higgins, J. P. T., & Thompson, S. G. (2002). Quantifying heterogeneity in a meta-analysis. *Statistics in Medicine, 21*(11), 1539–1558. https://doi.org/<wbr>10.1002/<wbr>sim.1186
- Higgins, J. P. T., Thompson, S. G., Deeks, J. J., & Altman, D. G. (2003). Measuring inconsistency in meta-analyses. *BMJ, 327*(7414), 557–560. https://doi.org/<wbr>10.1136/<wbr>bmj.327.7414.557
- Higgins, J. P. T., Thompson, S. G., & Spiegelhalter, D. J. (2009). A re-evaluation of random-effects meta-analysis. *Journal of the Royal Statistical Society: Series A, 172*(1), 137–159. https://doi.org/<wbr>10.1111/<wbr>j.1467-985X.2008.00552.x
- Sterne, J. A. C., & Egger, M. (2005). Regression methods to detect publication and other bias in meta-analysis. In H. R. Rothstein, A. J. Sutton, & M. Borenstein (Eds.), *Publication bias in meta-analysis* (pp. 99–110). Wiley. https://doi.org/<wbr>10.1002/<wbr>0470877701.ch6
- Viechtbauer, W. (2010). Conducting meta-analyses in R with the metafor package. *Journal of Statistical Software, 36*(3), 1–48. https://doi.org/<wbr>10.18637/<wbr>jss.v036.i03

## Software note

The simulation and every estimate are implemented directly in numpy and scipy. The dataset has 17 hypothetical studies with a fixed seed (4642): true effects for the fourteen published studies and the three unpublished ones are drawn from a normal distribution with mean 0.45 and standard deviation 0.20, and within each study two normal samples generate the raw data from which Cohen's d and Hedges' g are computed. The five published studies with n ≤ 60 were redrawn until their two-sided p was below .05 and positive; the three omitted studies were redrawn until p was at least .10. The fixed-effect model uses w = 1/SE², Cochran's Q is the weighted sum of squared deviations from the pooled value, I² is (Q − df)/Q, and τ² is the DerSimonian and Laird moment estimate (Q − df)/(Σw − Σw²/Σw). Random-effects weights are 1/(SE² + τ²); the 95 percent prediction interval is the pooled estimate plus or minus the t quantile with k − 2 degrees of freedom times sqrt(τ² + SE²). Egger's test is the unweighted regression of g/SE on 1/SE, with the t test on its intercept at k − 2 degrees of freedom. For the 17-study comparison the same formulas are applied with the three missing studies restored. The seed is 4642 and the full script accompanies the post. In R, the metafor package (Viechtbauer, 2010) and the meta package cover all of this with `rma` and `metagen`; in Stata 16 or later, `meta set` and `meta summarize`; in Python, `statsmodels.stats.meta_analysis.combine_effects`. Borenstein, Hedges, Higgins and Rothstein (2009) is the standard textbook introduction.
