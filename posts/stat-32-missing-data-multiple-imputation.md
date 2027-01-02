---
title: "What Multiple Imputation Does With Blank Survey Answers"
slug: stat-32-missing-data-multiple-imputation
deck: "A simulated survey of 600 university students shows what blank answers do to a regression. Under MAR, listwise deletion gives −0.265 and mean imputation −0.119 against a complete-data slope of −0.376; MICE with 20 imputations returns −0.368 (95% CI −0.447 to −0.289). Under MNAR, none of them is saved."
category: statistics
date: 2027-01-01
image: assets/img/og-stat-32.png
hero: assets/img/fig-stat-32-methods.png
cover: assets/img/cover-stat-32.jpg
image_alt: "Dot-and-whisker plot of the barrier coefficient under MAR: complete data −0.376 (SE 0.027), listwise deletion −0.265 (0.037), mean imputation −0.119 (0.033) and multiple imputation −0.368 (0.040), each with a 95% confidence interval and a dashed line at the complete-data value."
cover_alt: "Barrier coefficient under MAR for complete data, listwise deletion, mean imputation and MICE, with 95% confidence intervals"
tags: missing data, multiple imputation, MICE, Rubin's rules, listwise deletion, mean imputation, MAR, MNAR, APA reporting
---

Part 31 followed people until an event and kept censored time in the calculation. This note turns to a quieter hole in the data: the question a respondent left blank. Survey data arrive with gaps in them, and how those gaps are handled can move a regression coefficient by more than a third.

A student who skips a page, a respondent who stops halfway, a whole item that felt too personal to answer: these are not rare events. Most analyses do one of two things with them. They drop everyone with a blank (listwise deletion) or they fill the blank with the average (mean imputation). Both are simple, and both quietly change the answer.

Earlier steps: [Part 12]({{ROOT}}posts/stat-12-simple-linear-regression/) covers simple linear regression, [Part 13]({{ROOT}}posts/stat-13-regression-types/) the family of regression models, [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) the map for choosing an analysis, and [Part 31]({{ROOT}}posts/stat-31-survival-analysis/) survival analysis with censoring.

## Three ways a value goes missing

Missing data mechanisms are sorted by one question: is the blank explained by values we observed, or by the value that is missing?

**MCAR (missing completely at random).** Missingness is unrelated to anything. If a printing error wiped out one page of a questionnaire, that is close to MCAR.

**MAR (missing at random).** Missingness depends on other variables that were observed. If students with lower career preparation scores skipped more items, then among students whose score is known the blanks are random. The name is misleading: MAR means the blank is random once the observed data are taken into account.

**MNAR (missing not at random).** Missingness depends on the missing value itself. A student who feels high career barriers skips the barrier items. The very fact that the score is high is the reason it is missing, and no observed variable records that.

## The survey: 600 simulated students

The example is a simulated survey of 600 university students. It has career barriers (1–5; mean 3.03, SD 0.66), career decision self-efficacy (1–5; mean 3.45, SD 0.62), career preparation behaviour (1–5; mean 3.03, SD 0.61), year of study (1–4) and sex (56.0 percent women). Barriers correlate −0.370 with self-efficacy and −0.587 with preparation.

Regressing preparation on barriers, self-efficacy, year and sex in the complete data gives the true slopes: −0.376 for barriers (SE 0.027), 0.485 for self-efficacy (SE 0.029), 0.072 for year and 0.041 for female. R² is .563 and the residual SD is 0.407. A one-point higher barrier score goes with 0.376 points less preparation; a one-point higher self-efficacy goes with 0.485 points more.

That model is the benchmark. Now missing values go into the same data.

## What the missingness looks like

Under **MCAR** each of barriers and preparation was blanked independently at 28 percent; realised rates were 31.0 and 28.2 percent.

Under **MAR** the blanks were tied only to observed values. Students with higher self-efficacy were more likely to leave the preparation items blank. Among students whose preparation score was observed, those with higher preparation were more likely to leave the barrier items blank. In both cases the quantity behind the blank was itself observed.

Under **MNAR** the blank was tied to its own value. Students who felt higher barriers skipped the barrier items, and students who felt lower preparation skipped the preparation items. From the outside this looks like MCAR. It is the hardest case.

| Scenario | Barriers (%) | Preparation (%) |
| --- | --- | --- |
| MCAR | 31.0% | 28.2% |
| MAR | 23.2% | 29.5% |
| MNAR | 31.0% | 30.7% |

Across the three scenarios the missing rate on the two variables sits between 23 and 31 percent, and 26.3 (MAR) to 30.8 percent (MNAR) of the 1,200 values are blank. In the MAR scenario 49.8 percent of students (299) miss at least one value, and listwise deletion leaves 301 students (50.2 percent). The analysis says 600 cases and runs on around 300.

## Listwise deletion: the survivors are a different group

Listwise deletion (complete-case analysis) drops every row with a missing value. It is the most common approach and the default in most software.

Under MCAR it is fine. The barrier coefficient is −0.399 (SE 0.038, 95% CI −0.473 to −0.325), which covers the complete-data −0.376. The sample halves and the SE grows from 0.027 to 0.038. Nothing else happens.

Under MAR the 301 survivors are a different sample. The observed barrier mean is 3.11, above the true 3.03, and the observed preparation mean is 2.87, below 3.03. The barrier coefficient comes out at −0.265 (SE 0.037, 95% CI −0.338 to −0.193), 29.4 percent smaller in magnitude than the truth, and its confidence interval does not contain −0.376. Self-efficacy falls to 0.410 from 0.485.

The mechanism decides which people remain, and the remaining people give the regression a different slope.

## Mean imputation: one point, smaller spread

Mean imputation replaces each blank with the observed mean of that variable. It is simple, and the sample stays at 600.

The distribution is the first casualty. Under MAR the SD of barriers falls from 0.662 to 0.577 (12.9 percent) and the SD of preparation from 0.613 to 0.477 (22.3 percent). All 139 missing barrier values sit on the single point 3.11. On a 1–5 scale, a standard deviation moving from 0.66 to 0.58 is information that has gone.

The slope follows the spread down. Under MAR the barrier coefficient is −0.119 (SE 0.033, 95% CI −0.184 to −0.055), 68.2 percent smaller than the truth. Self-efficacy falls from 0.485 to 0.269. Even under MCAR the barrier coefficient is −0.258, 31.5 percent too small. Mean imputation pulls the slope toward zero even when the blanks were random.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-32-methods.png" alt="Dot-and-whisker plot of the barrier coefficient under MAR. Complete data −0.376 with 95% CI −0.429 to −0.323; listwise deletion (n=301) −0.265, CI −0.338 to −0.193; mean imputation (n=600) −0.119, CI −0.184 to −0.055; multiple imputation (MICE, m=20) −0.368, CI −0.447 to −0.289. A dashed line marks the complete-data value; the MICE interval covers it and the other two do not." width="1760" height="980" loading="lazy">
</figure>

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-32-pattern.png" alt="Left panel: missing rate of barriers and preparation in three scenarios — MCAR 31.0% and 28.2%, MAR 23.2% and 29.5%, MNAR 31.0% and 30.7%. Right panel: distribution of the barrier score under MAR after mean imputation (grey histogram) against the complete-data normal curve (green). The 139 missing values make a tall bar at the observed mean 3.11, and the SD falls from 0.662 to 0.577." width="1760" height="1050" loading="lazy">
</figure>

Worse is the standard error. Under MAR mean imputation gives an SE of 0.033 for the barrier slope: smaller than listwise deletion's 0.037 and well below the 0.040 that multiple imputation gets from the same data. The complete-data SE is 0.027. That 0.033 treats 600 answers as if all of them had been observed. With 26 percent of the values blank, it is too small.

## Multiple imputation: fill, analyse, pool

Multiple imputation fills the blanks several times, differently each time, and carries that uncertainty into the analysis.

MICE (multiple imputation by chained equations) fills one variable at a time. For barriers, it regresses the observed barrier scores on the other variables (preparation, self-efficacy, year, sex), draws the coefficients and residual variance from their posterior, and fills each blank with a draw of the predicted value plus noise. Next it does the same for preparation, then alternates between the two. One pass over the variables repeated many times gives one completed dataset. The whole thing is repeated m times; here m = 20.

The 20 completed datasets give 20 barrier slopes. Under MAR they run from −0.417 to −0.312. That spread is not noise to be averaged away. It is the uncertainty the blanks create.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-32-rubin.png" alt="Scatter of the 20 imputed barrier coefficient estimates under MAR, from −0.417 to −0.312, against the shared pooled estimate of −0.368 (solid line) and the truth of −0.376 (dashed line). A shaded band marks the pooled 95% confidence interval −0.447 to −0.289. A small stacked bar shows the variance split: 47.0% within imputations and 53.0% between them." width="1760" height="940" loading="lazy">
</figure>

Rubin's rules combine the m estimates. Their mean is the pooled estimate Qbar. The average of the m analysis variances is the within-imputation variance Ubar, and the spread of the estimates gives the between-imputation variance B. The total variance is T = Ubar + (1 + 1/m) B. The 1 + 1/m is there because the mean of m draws is itself uncertain.

Under MAR the pooled barrier coefficient is −0.368 (SE 0.040, 95% CI −0.447 to −0.289). The complete-data −0.376 is inside the interval. Self-efficacy is 0.499 (SE 0.044, 95% CI 0.410 to 0.588), which contains the truth of 0.485. Mean imputation had pulled the same slope to −0.119.

The pooled SE of 0.040 is larger than the complete-data 0.027, and it should be: half the cases have holes in them. The fraction of missing information is 53.0 percent, so more than half of the variance around the estimate comes from the missingness itself.

Fitting the same model by full-information maximum likelihood (FIML) gives −0.378 (SE 0.038) for barriers and 0.499 (SE 0.037) for self-efficacy. FIML keeps every row and maximises the likelihood under the same MAR assumption; it is the same model as MICE solved in one step, which is why the two answers almost coincide.

| Method | Coefficient | SE |
| --- | --- | --- |
| Truth (complete data) | −0.376 | 0.027 |
| Listwise deletion (n=301) | −0.265 | 0.037 |
| Mean imputation (n=600) | −0.119 | 0.033 |
| Multiple imputation (MICE, m=20) | −0.368 | 0.040 |
| FIML | −0.378 | 0.038 |

## When the blanks are MNAR

All of the good news so far rests on the MAR assumption. Under MNAR the picture changes.

In the MNAR scenario the observed barrier mean is 2.72 against a true 3.03, 0.31 points lower, and the observed preparation mean is 3.31 against 3.03, 0.28 points higher. On a 1–5 scale that is not small. Students with high barriers skipped the barrier items, so the survivors look lower on barriers than they are.

The self-efficacy coefficient falls from 0.485 to 0.351 with listwise deletion, 0.335 with MICE and 0.336 with FIML. MICE assumes MAR, so when the blank depends on its own value none of these methods fixes the bias. The barrier coefficient happens to look fine at −0.377, close to −0.376, but that is two biases cancelling rather than a recovery.

MAR cannot be tested from the data. When MNAR is plausible, the honest thing is a sensitivity analysis: fix how far the missing cases might sit from the observed mean and report how far the estimate moves (a delta adjustment), or include the variable that drives the blank in a pattern-mixture model.

| Scenario | Listwise | MICE |
| --- | --- | --- |
| MCAR | −0.399 | −0.396 |
| MAR | −0.265 | −0.368 |
| MNAR | −0.377 | −0.397 |

## Four traps

::: warning
A missing value is not a value. The moment a blank becomes a zero, a mean or one person's answer, it becomes data.
:::

**Dropping every incomplete row.** Fine under MCAR. Under MAR, −0.265 against −0.376, with a confidence interval that leaves the truth out.

**Treating mean imputation as a cheap multiple imputation.** It shrinks the SD by 13 to 22 percent, pulls the barrier slope down by as much as 68 percent, and makes the SE too small. A proper multiple imputation uses m = 20 or more draws, each one uncertain.

**Coding missing as zero or "no".** A blank turned into a zero drags means, proportions and slopes in that direction. A missing value is not a measured zero either.

**Believing the MAR assumption has been checked.** It cannot be tested from the data, and the results here would not survive MNAR. When missingness matters, show with a sensitivity analysis where the conclusion would break.

## The two sentences

Part 32 put blanks into a 600-student survey. Under MAR, listwise deletion gave a barrier slope of −0.265 (29.4 percent too small) and mean imputation −0.119 (68.2 percent too small), while MICE with 20 imputations gave −0.368 (SE 0.040, 95% CI −0.447 to −0.289) and FIML −0.378 (SE 0.038). Under MNAR, MICE still put the self-efficacy slope at 0.335 against a true 0.485.

> **1.** Under MCAR listwise deletion is harmless, but under MAR the surviving rows are a different sample and the slope moves. Mean imputation shrinks the spread and the standard error and pulls the slope toward zero.

> **2.** Multiple imputation fills the blanks m = 20 times and pools the within- and between-imputation variance by Rubin's rules. Under MAR the barrier slope came back at −0.368 (95% CI −0.447 to −0.289); under MNAR even that fails.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The previous note, [Part 31]({{ROOT}}posts/stat-31-survival-analysis/), followed people until an event and kept censored time in the calculation. Simple linear regression is in [Part 12]({{ROOT}}posts/stat-12-simple-linear-regression/) and the family of regression models in [Part 13]({{ROOT}}posts/stat-13-regression-types/). The next note, [Part 33]({{ROOT}}posts/stat-33-power-sample-size/), works out how many participants to plan for before collecting data.

## Sources

- Allison, P. D. (2002). *Missing data*. Sage. https://doi.org/<wbr>10.4135/<wbr>9781412985079
- Barnard, J., & Rubin, D. B. (1999). Small-sample degrees of freedom with multiple imputation. *Biometrika, 86*(4), 948–955. https://doi.org/<wbr>10.1093/<wbr>biomet/86.4.948
- Collins, L. M., Schafer, J. L., & Kam, C.-M. (2001). A comparison of inclusive and restrictive strategies in modern missing data procedures. *Psychological Methods, 6*(4), 330–351. https://doi.org/<wbr>10.1037/<wbr>1082-989X.6.4.330
- Dong, Y., & Peng, C.-Y. J. (2013). Principled missing data methods for researchers. *SpringerPlus, 2*, 222. https://doi.org/<wbr>10.1186/<wbr>2193-1801-2-222
- Enders, C. K. (2010). *Applied missing data analysis*. Guilford Press.
- Graham, J. W. (2009). Missing data analysis: Making it work in the real world. *Annual Review of Psychology, 60*, 549–576. https://doi.org/<wbr>10.1146/<wbr>annurev.psych.58.110405.085530
- Little, R. J. A., & Rubin, D. B. (2019). *Statistical analysis with missing data* (3rd ed.). Wiley. https://doi.org/<wbr>10.1002/<wbr>9781119482260
- Newman, D. A. (2014). Missing data: Five practical guidelines. *Organizational Research Methods, 17*(4), 372–411. https://doi.org/<wbr>10.1177/<wbr>1094428114548590
- Rubin, D. B. (1976). Inference and missing data. *Biometrika, 63*(3), 581–592. https://doi.org/<wbr>10.1093/<wbr>biomet/63.3.581
- Rubin, D. B. (1987). *Multiple imputation for nonresponse in surveys*. Wiley. https://doi.org/<wbr>10.1002/<wbr>9780470316696
- Schafer, J. L. (1999). Multiple imputation: A primer. *Statistical Methods in Medical Research, 8*(1), 3–15. https://doi.org/<wbr>10.1177/<wbr>096228029900800102
- Schafer, J. L., & Graham, J. W. (2002). Missing data: Our view of the state of the art. *Psychological Methods, 7*(2), 147–177. https://doi.org/<wbr>10.1037/<wbr>1082-989X.7.2.147
- van Buuren, S. (2018). *Flexible imputation of missing data* (2nd ed.). CRC Press. https://doi.org/<wbr>10.1201/<wbr>9780429492259
- van Buuren, S., & Groothuis-Oudshoorn, K. (2011). mice: Multivariate imputation by chained equations in R. *Journal of Statistical Software, 45*(3), 1–67. https://doi.org/<wbr>10.18637/<wbr>jss.v045.i03
- von Hippel, P. T. (2020). How many imputations do you need? A two-stage calculation using a quadratic rule. *Sociological Methods & Research, 49*(3), 699–722. https://doi.org/<wbr>10.1177/<wbr>0049124117701475
- White, I. R., Royston, P., & Wood, A. M. (2011). Multiple imputation using chained equations: Issues and guidance for practice. *Statistics in Medicine, 30*(4), 377–399. https://doi.org/<wbr>10.1002/<wbr>sim.4067

## Software note

The simulation and every estimate are implemented directly in numpy and scipy. The dataset has 600 hypothetical students with a fixed seed (3217). Career barriers and self-efficacy are drawn from a bivariate normal with correlation −0.40, rescaled to means 3.05 and 3.45 and SDs 0.70 and 0.65 and clipped to 1–5. Year is drawn from {1, 2, 3, 4} with probabilities .22, .25, .26, .27; female is Bernoulli .55; preparation behaviour is 2.60 − 0.38 × barriers + 0.45 × self-efficacy + 0.05 × (year − 2.5) + 0.07 × female + e with e ~ N(0, 0.42), clipped to 1–5. In the MCAR scenario each of barriers and preparation is blanked at 28 percent independently. In the MAR scenario preparation is blanked with logistic probability −1.70 + 2.5 × z(self-efficacy); barriers is blanked with probability logistic(−1.25 + 3.0 × z(preparation)) when preparation is observed and logistic(−2.2) when it is not. In the MNAR scenario barriers is blanked with logistic(−1.9 + 3.5 × z(barriers)) and preparation with logistic(−1.9 − 3.5 × z(preparation)). Listwise deletion and mean imputation are ordinary least squares on the complete rows and on the mean-filled data. MICE alternates Bayesian linear regressions for barriers (on preparation, self-efficacy, year, sex) and preparation (on barriers, self-efficacy, year, sex): each pass draws σ² from an inverse chi-square posterior and β from a normal with that draw as its variance, adds normal noise to each filled value, and runs 20 passes per imputed dataset; m = 20. Rubin's rules use Qbar = mean(Q_i), Ubar = mean(SE_i²), B = Σ(Q_i − Qbar)²/(m − 1), T = Ubar + (1 + 1/m)B, and the Barnard–Rubin degrees of freedom. FIML maximises the bivariate normal regression likelihood for (barriers, preparation) on self-efficacy, year and sex by EM, and obtains standard errors for the derived conditional slopes from a numerical observed-information matrix. In R, the mice package (van Buuren & Groothuis-Oudshoorn, 2011) covers the imputation with `mice()` and `pool()`; `sem` or `lavaan` with full-information maximum likelihood covers FIML; the `finalfit` and `mice` packages report missingness tables. In SPSS, `MULTIPLE IMPUTATION`, in Stata `mi impute` and `mi estimate`, and in Python `statsmodels` or the `miceforest` package. Enders (2010) is the standard applied introduction, and Little and Rubin (2019) the reference for the theory.
