---
title: "Propensity Score Matching: Getting Closer to Causal Effects in Observational Data"
slug: stat-26-propensity-score-matching
deck: "Parts 1 to 25 built tools for description, prediction and multilevel structure. This note asks whether a programme worked. In 1,000 simulated students a naive comparison gives −0.14 points; a logistic propensity score, 1:1 matching with a 0.05 caliper and a balance check turn it into an ATT of 4.11."
category: statistics
date: 2026-12-26
image: assets/img/og-stat-26.png
hero: assets/img/fig-stat-26-overlap.png
cover: assets/img/cover-stat-26.jpg
image_alt: "Two density panels of propensity scores. Before matching the treated curve sits to the right of the control curve, and 11 treated students score above the highest control at .815. After matching the two curves nearly coincide, with means of .393 and .381."
cover_alt: "Propensity score densities for 303 treated and 697 control students before matching and 273 matched pairs after matching"
tags: propensity score matching, causal inference, selection bias, observational study, standardized mean difference, ATT, matching, APA reporting
---

Parts 1 to 25 dealt with relationships, layers and change: a slope, a class effect, a latent profile. This note takes up a different question: did the students who joined a career counselling programme do better because of the programme?

In an observational study nobody is randomised. Students who feel stuck apply; students who are already prepared usually do not. A plain comparison of the two group means then measures the difference between the groups as much as the programme. That gap is selection bias.

Earlier steps: [Part 6]({{ROOT}}posts/stat-06-correlation-and-spurious/) on correlation and spurious correlation, [Part 13]({{ROOT}}posts/stat-13-regression-types/) on logistic regression for a 0/1 outcome, [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) for choosing an analysis, and [Part 25]({{ROOT}}posts/stat-25-multilevel-modeling/) on multilevel models. The question here is the one an observational sample usually has to answer: without random assignment, how close can the estimate get to a causal effect?

## Why the naive comparison fails

The dataset is simulated: 1,000 university students. T is participation in a first-semester career counselling programme; Y is career preparation behaviour at the end of the semester (0 to 100). Of the 1,000 students, 303 took part (30.3%) and 697 did not. Eight covariates were measured before the programme: career barriers, career decision self-efficacy, career exploration, academic achievement, major satisfaction and advisor contact (all on a 1 to 5 scale), female (1 = yes) and year of study (1 to 4).

The treated group averages 51.78 points and the control group 51.92. The difference is −0.14 points, 95% CI from −1.63 to 1.35, p = .852. Read alone, that says the programme did nothing. The dataset is simulated, though, and its planted true effect is 4.00 points. Where did the number go?

A causal effect is the difference between one student's outcome with the programme and the same student's outcome without it. Both cannot be observed for the same person, so in an observational sample a similar student has to stand in. The comparison group fills the counterfactual. How that stand-in is chosen is the whole game.

## A propensity score folds eight covariates into one number

The propensity score is the probability of receiving the treatment given the covariates: e(X) = P(T = 1 | X). Rosenbaum and Rubin (1983) showed that students with the same propensity score have the same distribution of pre-treatment characteristics. If two students both score .4, one who joined and one who did not are still comparable.

Matching on eight covariates needs a distance in eight dimensions. The propensity score compresses them into one number. A family of methods is built on this idea, under the name propensity score matching (PSM).

Three assumptions come with it. All variables that affect both participation and the outcome are measured (unconfoundedness); every student has some chance of being treated and some chance of not being treated (overlap); and one student's outcome does not depend on another student's participation. The first cannot be fixed by any adjustment and stays a design problem.

The score is usually estimated by logistic regression. Here participation was regressed on the eight covariates. A one-point higher career barrier raised the odds of participating by a factor of 2.38 (1.94 to 2.91), a one-point higher self-efficacy lowered the odds to 0.44 (0.36 to 0.55), and a one-point higher exploration score raised them to 2.07 (1.68 to 2.54). The odds ratios were 1.37 (1.09 to 1.73) for achievement, 1.20 (1.01 to 1.43) for advisor contact and 0.82 (0.71 to 0.94) for year. Major satisfaction and gender were not significant.

Participation was not random. Students with higher barriers, lower self-efficacy and more exploration were more likely to join. That is why the naive difference sat at zero.

## Overlap comes before matching

Before matching, check how much the two score distributions overlap. Before matching the treated average .427 and the controls .249. The highest control score is .815, and 11 treated students score above it. They have no control with a comparable score.

A student at .945 is almost certain to be treated, and "what if they had not been" cannot be read from the data. Including such students stretches the estimate into a region the sample never saw. The honest move is to drop the region where the scores do not overlap.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-26-overlap.png" alt="Two density panels. Before matching the treated curve sits to the right of the control curve; above a dashed line at .815 the control density is zero. After 1:1 matching the two curves almost coincide, with means of .393 and .381." width="1882" height="1455" loading="lazy">
</figure>

The top panel of Figure 1 is before matching: the treated distribution leans right and the control left. The bottom panel is after matching, and the two curves sit on top of each other. The mean scores are now .393 and .381.

## Matching pairs similar students

Matching pairs each treated student with a control who has a similar propensity score. The most common version is 1:1 nearest-neighbour matching: each treated student is paired with the control whose score is closest.

The caliper says how close is close enough. Here a pair is accepted only if the scores differ by 0.05 or less. Without it, a treated student at .2 could be paired with a control at .8. A control outside the caliper is not used, however close it is.

| | Treated | Control |
| --- | --- | --- |
| Before matching | 303 | 697 |
| After matching | 273 | 273 |
| Dropped | 30 | - |

With this rule 273 pairs were formed. Thirty of the 303 treated students found no partner inside the caliper and left the analysis. Within the pairs, the mean score gap was 0.012 and the largest 0.05.

Other ways to do it exist: matching with replacement, 1:k matching, or optimal matching of the whole sample at once. Inverse probability weighting (IPTW) uses the same score as a weight instead of a pairing. Here the simple 1:1 matching without replacement is enough.

## Balance is checked with a number

The standardised mean difference (SMD) tells whether matching worked: the difference in group means divided by the pooled standard deviation. With a large sample a tiny difference can be significant, so after matching the SMD replaces the p value. The usual threshold is |SMD| < 0.1 (Austin, 2009).

Before matching, five of the eight covariates exceeded 0.1: career barriers 0.64, self-efficacy −0.54, exploration 0.20, major satisfaction −0.16 and year −0.15. After matching the largest is 0.04 and all eight sit below 0.1. Variance ratios are 0.89 to 1.16, close to 1.

| Covariate | Before | After |
| --- | --- | --- |
| Career barriers | 0.64 | 0.04 |
| Self-efficacy | −0.54 | −0.04 |
| Exploration | 0.20 | 0.01 |
| Achievement | 0.07 | −0.04 |
| Major satisfaction | −0.16 | −0.03 |
| Advisor contact | 0.05 | 0.01 |
| Female | 0.02 | 0.02 |
| Year | −0.15 | 0.02 |

Read the After column of Table 2: every covariate is now below 0.05.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-26-love.png" alt="Love plot of absolute standardized mean differences for eight covariates before and after matching. Before matching the largest values are 0.64, 0.54, 0.20, 0.16 and 0.15; after matching all values lie left of the 0.1 dashed line, the largest 0.04." width="1862" height="1201" loading="lazy">
</figure>

Figure 2 is a Love plot: each covariate's |SMD| before and after matching, joined by a line. Once a point sits left of the 0.1 line, the covariate is balanced. The points that started on the right all moved into the shaded band.

## The estimate: an ATT of 4.11

In the 273 balanced pairs, take the difference Y(treated) − Y(control) inside each pair and average.

ATT = (1/273) × Σ(Y_treated − Y_control)

The 273 pair differences have a standard deviation of 14.85. The standard error is 14.85 ÷ √273 = 0.90; t(272) = 4.57, p < .001, 95% CI 2.34 to 5.88. The ATT is 4.11 points.

A multiple regression on the same data, with the eight covariates held constant, gives a treatment coefficient of 4.12 (SE 0.59), 95% CI 2.96 to 5.29 (model R² = .494). Weighting each control by p/(1 − p) gives 3.94. Three different routes land near 4, close to the planted 4.00.

| Method | Estimate | 95% CI |
| --- | --- | --- |
| Naive difference | −0.14 | −1.63 to 1.35 |
| Regression adjusted | 4.12 | 2.96 to 5.29 |
| PSM (ATT) | 4.11 | 2.34 to 5.88 |

The "Regression adjusted" row of Table 3 is the treatment coefficient from a regression of the outcome on participation plus the eight covariates. The "PSM (ATT)" row is the mean of the 273 pair differences. The naive −0.14 turns into something near 4.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-26-effect.png" alt="Forest plot of three estimates with 95% confidence intervals. The naive difference is −0.14 (−1.63 to 1.35); regression adjusted 4.12 (2.96 to 5.29); PSM ATT 4.11 (2.34 to 5.88). A dotted line marks the true effect of 4.00." width="1734" height="1060" loading="lazy">
</figure>

Figure 3 puts the three estimates and their 95% intervals side by side. The naive interval covers zero; the regression and matching intervals both cover 4.

The 4.11 is the effect among students who took part, the average treatment effect on the treated (ATT). It is not the average over everyone, including those who did not participate (the ATE). Policy questions usually ask for the ATE; a programme manager cares about the ATT.

Regression and matching rest on different models. Multiple regression assumes the outcome model Y = a + bT + cX is right. Matching assumes the propensity model T = a + cX and then shows the balance in numbers. Neither is always better. When covariate distributions differ greatly, matching helps; with a large sample and a simple model, regression may be easier. Doubly robust estimators combine both models.

## Four traps

::: warning
Matching pairs similar people. It does not erase a variable that was never measured.
:::

**Putting post-treatment variables into the score.** Programme satisfaction, number of sessions attended, self-efficacy measured after the programme: these are outcomes of the treatment. Include them and the programme's effect leaks into the score, which makes the bias worse. The score takes pre-treatment variables only.

**Declaring "we matched" without checking balance.** Report the SMD table, the sample counts before and after matching, and how many treated students were dropped. Standard errors after matching must respect the pairing: do not rerun an independent-samples t-test on the 546 matched students; use the standard deviation of the pair differences.

**Choosing the model after seeing the result.** Which covariates go in, what caliper to use, replacement or not: switching these after looking at the outcome is how a p value is manufactured. Fix them in advance and check that the conclusion survives the alternatives.

**Unmeasured confounding remains.** If participation motivation, family support or access to job information moves both participation and the outcome, the bias stays. That is why PSM is not a substitute for a randomised trial. Rosenbaum's sensitivity analysis asks how strong an unmeasured confounder would have to be to overturn the conclusion (Rosenbaum, 2002; VanderWeele & Ding, 2017).

## The two sentences

Parts 1 to 25 dealt with relationships, layers and change. This note asked whether an observational sample can answer a causal question. A naive comparison of 303 participants and 697 controls gave −0.14 points. In 273 matched pairs the ATT was 4.11, 95% CI 2.34 to 5.88.

> **1.** The propensity score folds several covariates into one probability of participating, so that similar students can be paired.

> **2.** Bring the largest SMD from 0.64 to 0.04 by matching and the naive −0.14 becomes an ATT of 4.11.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The next note, [Part 27]({{ROOT}}posts/stat-27-difference-in-differences/), moves the comparison to time before and after.

## Sources

- Abadie, A., & Imbens, G. W. (2011). Bias-corrected matching estimators for average treatment effects. *Journal of Business & Economic Statistics, 29*(1), 1–11. https://doi.org/<wbr>10.1198/<wbr>jbes.2009.07333
- Austin, P. C. (2009). Balance diagnostics for comparing the distribution of baseline covariates between treatment groups in propensity-score matched samples. *Statistics in Medicine, 28*(25), 3083–3107. https://doi.org/<wbr>10.1002/<wbr>sim.3697
- Austin, P. C. (2011). An introduction to propensity score methods for reducing the effects of confounding in observational studies. *Multivariate Behavioral Research, 46*(3), 399–424. https://doi.org/<wbr>10.1080/<wbr>00273171.2011.568786
- Caliendo, M., & Kopeinig, S. (2008). Some practical guidance for the implementation of propensity score matching. *Journal of Economic Surveys, 22*(1), 31–72. https://doi.org/<wbr>10.1111/<wbr>j.1467-6419.2007.00527.x
- Greifer, N., & Stuart, E. A. (2021). Matching methods for confounder adjustment: An addition to the epidemiologist's toolbox. *Epidemiologic Reviews, 43*(1), 118–129. https://doi.org/<wbr>10.1093/<wbr>epirev/<wbr>mxab003
- Hernán, M. A., & Robins, J. M. (2020). *Causal inference: What if*. Chapman & Hall/CRC.
- Ho, D. E., Imai, K., King, G., & Stuart, E. A. (2007). Matching as nonparametric preprocessing for reducing model dependence in parametric causal inference. *Political Analysis, 15*(3), 199–236. https://doi.org/<wbr>10.1093/<wbr>pan/<wbr>mpl013
- Ho, D. E., Imai, K., King, G., & Stuart, E. A. (2011). MatchIt: Nonparametric preprocessing for parametric causal inference. *Journal of Statistical Software, 42*(8), 1–28. https://doi.org/<wbr>10.18637/<wbr>jss.v042.i08
- Imbens, G. W. (2004). Nonparametric estimation of average treatment effects under exogeneity: A review. *Review of Economics and Statistics, 86*(1), 4–29. https://doi.org/<wbr>10.1162/<wbr>003465304323023651
- Rosenbaum, P. R. (2002). *Observational studies* (2nd ed.). Springer. https://doi.org/<wbr>10.1007/<wbr>978-1-4757-3692-2
- Rosenbaum, P. R., & Rubin, D. B. (1983). The central role of the propensity score in observational studies for causal effects. *Biometrika, 70*(1), 41–55. https://doi.org/<wbr>10.1093/<wbr>biomet/<wbr>70.1.41
- Rosenbaum, P. R., & Rubin, D. B. (1985). Constructing a control group using multivariate matched sampling methods that incorporate the propensity score. *The American Statistician, 39*(1), 33–38. https://doi.org/<wbr>10.1080/<wbr>00031305.1985.10479383
- Stuart, E. A. (2010). Matching methods for causal inference: A review and a look forward. *Statistical Science, 25*(1), 1–21. https://doi.org/<wbr>10.1214/<wbr>09-STS313
- VanderWeele, T. J., & Ding, P. (2017). Sensitivity analysis in observational research: Introducing the E-value. *Annals of Internal Medicine, 167*(4), 268–274. https://doi.org/<wbr>10.7326/<wbr>M16-2607

## Software note

The simulation, logistic regression (Newton–Raphson with standard errors from the observed information), 1:1 nearest-neighbour matching without replacement (caliper 0.05 on the propensity score, treated students taken from the highest score down), SMDs, variance ratios and the paired confidence interval are implemented directly in numpy and scipy. In R, `MatchIt` (Ho et al., 2011) runs the same design with `method = "nearest"`, `distance = "glm"`, `caliper = 0.05`; `summary(..., standardize = TRUE)` draws the Love plot. In Stata the same estimator is `teffects psmatch`; Python users can reach the same steps through `causalml` or `DoWhy`. The simulation seed is 291 and the full script accompanies the post. The propensity model is logistic with the eight pre-treatment covariates entered linearly; the regression estimate is OLS with the treatment indicator and the same covariates.
