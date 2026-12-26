---
title: "Multilevel Modeling (HLM): When Your Data Come in Clusters"
slug: stat-25-multilevel-modeling
deck: "Parts 1 to 24 treated each row as an independent observation. This note puts students inside classes: 750 simulated students in 30 classes, an intraclass correlation of .385, random intercepts and slopes, and the centering choice that separates within-student from between-class effects."
category: statistics
date: 2026-12-25
image: assets/img/og-stat-25.png
hero: assets/img/fig-stat-25-spaghetti.png
cover: assets/img/cover-stat-25.jpg
image_alt: "Thirty teal class-level regression lines over faint grey scatter points. A bold solid line marks the multilevel average slope of 3.95, and a dashed coral line marks the OLS slope of 2.74 that ignores class."
cover_alt: "Class-level regression lines fan out over 750 simulated students, with a bold multilevel average line and a dashed OLS line"
tags: multilevel modeling, HLM, intraclass correlation, random intercept, random slope, centering, mixed model, APA reporting
---

Parts 1 to 24 treated one relationship at a time: a correlation, a slope, a prediction. This note changes the unit of analysis. In a class of twenty-five students, the twenty-five scores share a teacher, a department climate and a friendship group, so they do not carry twenty-five independent pieces of evidence. The same thing happens when four measurements are taken on the same person: the measurements are nested in the person.

The model for data like this is the multilevel model, also called a hierarchical linear model (HLM) or a mixed model. Level 1 is the student or the occasion; level 2 is the class or the person. The vocabulary is the same in education, counselling and organisational research.

Earlier steps: [Part 12]({{ROOT}}posts/stat-12-simple-linear-regression/) introduced the simple regression line, [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) is the map for choosing an analysis, and [Part 24]({{ROOT}}posts/stat-24-network-analysis/) drew variables as a network. This note asks one question: when students are nested in classes, what happens to the estimate and to its standard error?

## Twenty-five students in one class are not independent

Ordinary least squares assumes that the residuals are independent. Within a class they are not: students share the same teacher and the same room, so their residuals move together. The coefficient itself usually stays close to the truth. The standard error does not. It shrinks, the t value grows, the p value falls, the confidence interval narrows, and the Type I error rate climbs above the nominal 5%.

The dataset here is simulated: 30 classes with 25 students each, 750 students in total. The level-1 predictor X is career decision self-efficacy on a 1 to 5 scale, the outcome Y is career preparation behaviour, and the level-2 predictor W is the class's career guidance climate (1 to 5). The planted values are a within-class slope of 4.0, a between-class slope of 1.5 and a class-climate effect of 5.0.

## The empty model and the intraclass correlation

With no predictors, the model has one random intercept per class:

Y_ij = β0 + u0j + eij

u0j is class j's deviation from the grand intercept, eij is the student's residual. With class-level variance τ0² and within-class variance σ², the intraclass correlation (ICC) is

ICC = τ0² / (τ0² + σ²)

In this dataset τ0² = 69.78 and σ² = 111.60, so ICC = .385. Thirty-eight and a half per cent of the variance in career preparation behaviour sits between classes.

An ICC also reduces the amount of information in the sample. The design effect is 1 + (cluster size − 1) × ICC. With classes of 25 and ICC .385, that is 1 + 24 × .385 = 10.23. The effective sample size is the nominal 750 divided by 10.23, which is 73.3. The dataset looks like 750 students but carries the independent information of about 73.

At ICC .05 the same classes of 25 still give a design effect of 2.2 and an effective n of 341. "The ICC is small, so ignore it" is not a safe rule (Bliese, 2000; Snijders & Bosker, 2012).

## Random intercepts and random slopes

If each class has its own starting point, let the intercept vary by class. If the effect of X also differs by class, let the slope vary too. The model becomes

Y_ij = β0 + β1 X_ij + u0j + u1j X_ij + eij

where u0j has variance τ0², u1j has variance τ1² and the residual has variance σ². Centring X at each class's mean and fitting this model by REML gives β1 = 3.95, SE 0.72, t = 5.49, p < .001. The variance components are in Table 1.

| Component | Estimate | SD |
| --- | --- | --- |
| Intercept τ0² | 70.21 | 8.38 |
| Slope τ1² | 6.40 | 2.53 |
| Residual σ² | 101.0 | 10.05 |
| ICC | .41 | - |

The slope variance is τ1² = 6.40, SD 2.53. Classes sit around the average slope of 3.95 and a class one SD up or down is near 6.5 or 1.4. A likelihood-ratio test against the same model without the random slope gives χ²(1) = 4.51, p = .034. There is evidence that the slope differs across classes.

Figure 1 draws the 30 fitted class lines. The bold solid line is the multilevel average slope, 3.95. The dashed coral line is the single OLS slope that ignores class, 2.74. Same data, and the dashed line is flattened while the class lines fan out above and below it.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-25-spaghetti.png" alt="Thirty thin teal regression lines, one per class, over faint grey points of 750 students. The lines differ in height and slope. A bold black line shows the multilevel average slope of 3.95 and a dashed coral line shows the OLS slope of 2.74." width="2409" height="1202" loading="lazy">
</figure>

## What OLS and the multilevel model disagree about

Now look at the level-2 predictor W, class career guidance climate. OLS treats the 750 students as independent and estimates a coefficient of 5.88 with SE 0.76, t = 7.70, p < .001 and a 95% CI of 4.38 to 7.38.

The random-intercept model returns the same coefficient, 5.88, but with SE 2.35, t = 2.50, p = .012 and a 95% CI of 1.28 to 10.48. The estimate is unchanged. The interval is more than three times wider, because OLS counted 750 students where the multilevel model counts 30 classes.

| | OLS | Multilevel |
| --- | --- | --- |
| Estimate b | 5.88 | 5.88 |
| Standard error | 0.76 | 2.35 |
| t | 7.70 | 2.50 |
| p | < .001 | .012 |
| 95% CI | 4.38 to 7.38 | 1.28 to 10.48 |

If the true effect of W were zero, the naive OLS test would reject at about 52% of the time when using a 5% threshold. The standard-error ratio is 0.325, so the naive t is about 3.1 times too large. A p value below .001 from the pooled rows is not evidence that survives the clustering.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-25-ols-vs-hlm.png" alt="Left: coefficient 5.88 for both OLS and the multilevel model, with a 95% CI of 4.38 to 7.38 for OLS and 1.28 to 10.48 for the multilevel model. Right: standard error bars of 0.76 for OLS and 2.35 for the multilevel model, with t values 7.70 and 2.50." width="2183" height="1144" loading="lazy">
</figure>

Adding W also lowers the ICC from .385 in the empty model to .343. Part of the between-class variance is accounted for by career guidance climate. That is what a level-2 predictor buys you.

Figure 3 plots the design effect against the ICC for classes of 10, 25 and 50. With classes of 25, an ICC of .05 gives a design effect of 2.2 and an effective sample of 341; at the observed ICC of .385 the design effect is 10.23 and the effective sample is 73.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-25-design-effect.png" alt="Design effect against ICC for classes of 10, 25 and 50 students. For 25 students the design effect is 2.2 at ICC .05 and 10.23 at the observed ICC of .385, where the effective sample is 73." width="2489" height="1150" loading="lazy">
</figure>

## Centring: grand mean or group mean

Where you put the zero of X changes what the intercept means and what the slope counts. On a 1 to 5 scale, "self-efficacy of zero" is not a student anyone can picture.

Grand-mean centring subtracts the overall mean from X. The intercept becomes the outcome at the average student's self-efficacy. Group-mean centring subtracts each class's mean instead: the intercept is the outcome at that class's own average, and the slope counts only within-class differences between students.

| Centring | Estimate (SE) | Reads as |
| --- | --- | --- |
| Grand mean | 3.91 (0.54) | Two effects mixed |
| Group mean | 4.03 (0.55) | Within-student effect |
| Class mean added | 1.01 (2.73) | Between-class effect |

In Table 3 the grand-mean coefficient of 3.91 sits between the within-student slope of 4.03 and the between-class slope of 1.01. It is a weighted average of the two, not a clean estimate of either. OLS with grand-mean centring and no multilevel structure gives 2.74, an even stronger mixture.

A random intercept pulls the estimate towards the within-student slope, 3.91, because the class means are absorbed by the random effect. That does not tell you the between-class slope. To get it, use group-mean centring and add the class mean back at level 2. Then 4.03 and 1.01 separate (Enders & Tofighi, 2007; Hofmann & Gavin, 1998).

The between-class slope of 1.01 has SE 2.73 and is not significant (p = .71). At the student level, one point of self-efficacy goes with 4.03 points of career preparation behaviour. At the class level, a higher average self-efficacy does not reliably predict a higher class outcome in this dataset.

## Fixed effects or random effects

One way to handle class differences is to put in a dummy for each class. That is a fixed effect: 29 extra parameters, and the conclusion applies to those 30 classes only. Generalising to other classes is not supported.

A random effect treats the 30 classes as a sample from a population. Their differences are summarised by one variance τ0² = 69.78. Instead of 29 dummies there is one variance parameter. The cost is that the variance needs many clusters to be estimated well: Maas and Hox (2005) recommend at least 30 groups for the random part, and 30 classes is not generous.

Use fixed effects when the specific classes are the object of interest; use random effects when the question is about a population of classes. The random-effect estimates (BLUPs) also shrink towards the overall mean. In this dataset the class with the highest raw mean deviation, +16.5, has a BLUP intercept of +13.5; the lowest, -23.6, shrinks to -19.1.

## Four traps

::: warning
Read the ICC and the variance components before you interpret the coefficients.
:::

**Dismissing a small ICC.** At ICC .05 with classes of 25 the design effect is still 2.2 and the effective n drops from 750 to 341. Smallness depends on the cluster size. And if the ICC is essentially zero, the pool of students can stand on its own.

**Reading a grand-mean coefficient as a within-student effect.** It mixes the within and between slopes. Decide whether the research question is about students or classes first, then use group-mean centring and a class-mean predictor to separate them.

**Adding a random intercept but no random slope.** When the slope differs across classes, the random-intercept standard errors are also wrong. Check the slope variance with a likelihood-ratio test before dropping it.

**Trusting variance components from few clusters.** With fewer than about 20 classes, the intervals for τ0² and τ1² are very wide. Use REML and check the degrees-of-freedom correction: Satterthwaite or Kenward-Roger. If clusters are really few, a fixed-effect or cluster-robust alternative is worth considering (McNeish et al., 2017).

## The two sentences

Parts 1 to 24 looked at the structure between variables. This note looked at data nested in classes. In a sample of 750 students the ICC was .385 and the design effect 10.23, which leaves the effective sample at 73. The class-climate coefficient was 5.88 in both OLS and the multilevel model, but the standard error was 0.76 in one and 2.35 in the other.

> **1.** When observations are clustered, OLS underestimates the standard error. With ICC .385 and a design effect of 10.23, 750 students carry the information of about 73.

> **2.** Put class differences into the model as random intercepts and slopes, then use group-mean centring to separate the within-student effect from the between-class effect.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The next note, [Part 26]({{ROOT}}posts/stat-26-propensity-score-matching/), turns to propensity score matching for observational data.

## Sources

- Bates, D., Mächler, M., Bolker, B., & Walker, S. (2015). Fitting linear mixed-effects models using lme4. *Journal of Statistical Software, 67*(1), 1–48. https://doi.org/<wbr>10.18637/<wbr>jss.v067.i01
- Bliese, P. D. (2000). Within-group agreement, non-independence, and reliability: Implications for data aggregation and analysis. In K. J. Klein & S. W. J. Kozlowski (Eds.), *Multilevel theory, research, and methods in organizations* (pp. 349–381). Jossey-Bass.
- Enders, C. K., & Tofighi, D. (2007). Centering predictor variables in cross-sectional multilevel models: A new look at an old issue. *Psychological Methods, 12*(2), 121–138. https://doi.org/<wbr>10.1037/<wbr>1082-989X.12.2.121
- Hofmann, D. A., & Gavin, M. B. (1998). Centering decisions in hierarchical linear models: Implications for research in organizations. *Journal of Management, 24*(5), 623–641. https://doi.org/<wbr>10.1177/<wbr>014920639802400504
- Hox, J. J., Moerbeek, M., & van de Schoot, R. (2017). *Multilevel analysis: Techniques and applications* (3rd ed.). Routledge.
- Kenward, M. G., & Roger, J. H. (1997). Small sample inference for fixed effects from restricted maximum likelihood. *Biometrics, 53*(3), 983–997. https://doi.org/<wbr>10.2307/<wbr>2533558
- Maas, C. J. M., & Hox, J. J. (2005). Sufficient sample sizes for multilevel modeling. *Methodology, 1*(3), 86–92. https://doi.org/<wbr>10.1027/<wbr>1614-2241.1.3.86
- McNeish, D., Stapleton, L. M., & Silverman, R. D. (2017). On the unnecessary ubiquity of hierarchical linear modeling. *Psychological Methods, 22*(1), 114–140. https://doi.org/<wbr>10.1037/<wbr>met0000078
- Nakagawa, S., & Schielzeth, H. (2013). A general and simple method for obtaining R² from generalized linear mixed-effects models. *Methods in Ecology and Evolution, 4*(2), 133–142. https://doi.org/<wbr>10.1111/<wbr>j.2041-210x.2012.00261.x
- Raudenbush, S. W., & Bryk, A. S. (2002). *Hierarchical linear models: Applications and data analysis methods* (2nd ed.). Sage.
- Satterthwaite, F. E. (1946). An approximate distribution of estimates of variance components. *Biometrics Bulletin, 2*(6), 110–114. https://doi.org/<wbr>10.2307/<wbr>3002019
- Snijders, T. A. B., & Bosker, R. J. (2012). *Multilevel analysis: An introduction to basic and advanced multilevel modeling* (2nd ed.). Sage.

## Software note

The analysis is a direct REML implementation over 30 class-level 25 × 25 blocks, with the fixed effects profiled out of the restricted likelihood and the variance components optimised over a log-Cholesky parameterisation. The same model in R is `lmer(y ~ xw + (1 + xw || class))` from lme4 (Bates et al., 2015), with p values from lmerTest; in Stata, `mixed y xw || class: xw, noconstant`; in Mplus, `TYPE = TWOLEVEL`. The seed is 8 and the full script accompanies the post. Design effects use the formula from Snijders and Bosker (2012); the ICC follows Bliese (2000).
