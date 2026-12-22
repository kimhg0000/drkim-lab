---
title: "Growth Mixture Models: When Change Follows Different Paths"
slug: stat-21-gmm
deck: "Part 19 sorted 500 students by their scores at one occasion, and Part 20 followed those profiles across a six-month move. Part 21 gives the same students a four-wave time axis and asks whether the shape of change itself differs from person to person. The answer depends on a choice few papers report clearly: is the within-class variance zero or not?"
category: statistics
date: 2026-12-21
image: assets/img/og-stat-21.png
hero: assets/img/fig-stat-21-lgm-vs-gmm.png
cover: assets/img/cover-stat-21.jpg
image_alt: "Left: one linear mean trajectory rising from 2.54 to 3.31 with a grey band of individual spread. Right: three GMM class trajectories; Steady rises from 3.14 to 4.04 (32%), Stagnant falls from 2.64 to 2.39 (38%), Late starter rises from 1.76 to 3.69 (30%)"
cover_alt: "Comparison of a single latent growth model trajectory with three growth mixture model class trajectories for 500 students measured at four waves"
tags: growth mixture modeling, latent class growth analysis, latent growth models, longitudinal data, Mplus, APA reporting
---

Part 19 sorted 500 students into four career-identity profiles from a single occasion. Part 20 followed those profiles across six months as transition probabilities. Both notes cut people into pieces.

This note lengthens the time axis to four occasions. The same 500 students rated their career preparation behaviour (1 to 5) every six months, at T1 to T4. Growth mixture modelling (GMM) asks whether the shape of the change, not just the level, differs from person to person.

The map for choosing among these analyses is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The person-centred model with one occasion is [Part 19]({{ROOT}}posts/stat-19-lpa/), and the two-occasion version is [Part 20]({{ROOT}}posts/stat-20-lta/); the variable-centred growth model underneath is the same logic as the factor and path models in [Part 17]({{ROOT}}posts/stat-17-efa-cfa/) and [Part 18]({{ROOT}}posts/stat-18-sem/).

The sample is simulated for teaching. Every number below comes from the script written for this note.

## Three names, one family

Three similarly named models appear here. The difference between them comes down to two choices: whether classes are formed, and whether within-class variance is allowed.

A **latent growth model (LGM)** does not form classes. Everyone follows one mean trajectory, and people differ in their starting point (intercept) and rate of change (slope). Those individual differences are carried by the variances of the random effects.

A **latent class growth analysis (LCGA)** splits people into K classes, each with its own intercept and slope, and fixes the within-class random effects to zero. Everyone in a class sits exactly on the same line.

A **growth mixture model (GMM)** combines the two. Classes are formed and within-class random effects are allowed. For person i at wave t in class k:

y_it = α_k + β_k t + b_0i + b_1i t + e_it

α_k and β_k are the class-specific intercept and slope; b_0i and b_1i are person i's random intercept and slope. In a GMM, (b_0, b_1) has a class-specific covariance matrix Ψ_k. LCGA fixes Ψ_k = 0. LGM is the case of one class. The three names are constraints in one family, not three separate methods.

## The result first: one LGM line, three GMM lines

The sample mean rises from 2.55 at T1 to 3.31 at T4, 0.77 points over 18 months. An LGM summarises that as a single line with intercept 2.54 and slope 0.26. The variance of the intercept is 0.41 (SD 0.64), the variance of the slope is 0.11 (SD 0.33), and their correlation is −.52: students who started higher tended to gain less.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-21-lgm-vs-gmm.png" alt="Left panel: observed means at four waves with standard errors and a single LGM fitted trajectory from 2.54 to 3.31, surrounded by a plus or minus one SD band. Right panel: three GMM class trajectories with class shares: Steady 3.14 to 4.04 at 32%, Stagnant 2.64 to 2.39 at 38%, Late starter 1.76 to 3.69 at 30%" width="2030" height="1158" loading="lazy">
</figure>

On the left, the dots are the observed wave means, the black line is the LGM fitted trajectory, and the grey band is ±1 SD of individual spread. On the right, the same data are fitted with a three-class GMM: three lines appear.

| Class | Intercept | Slope |
| --- | --- | --- |
| Steady | 3.136 | 0.302 |
| Stagnant | 2.640 | −0.084 |
| Late starter | 1.755 | 0.645 |

Steady (32.0%) starts at 3.14 and gains 0.30 per wave to reach 4.04 at T4. Stagnant (38.1%) starts at 2.64 and loses 0.08 per wave to reach 2.39. Late starter (29.9%) starts at 1.76 and gains 0.65 per wave to reach 3.69. The gap between Steady and Stagnant grows from 0.50 points at T1 to 1.65 at T4; Late starter closes the gap with Steady from 1.38 to 0.35.

Individual differences remain inside each class. The estimated SD of the random intercept is 0.34 for Steady, 0.37 for Stagnant and 0.23 for Late starter, and the SD of the random slope is 0.12 to 0.16. The residual SD is 0.30. LCGA would set all of these random effects to zero.

## LCGA and GMM: what happens inside a class

Fitted with the same three classes, LCGA and GMM fit very differently.

| Model | BIC | Entropy |
| --- | --- | --- |
| LCGA | 3,411.7 | .879 |
| GMM | 3,049.6 | .836 |

LCGA's BIC is 3,411.7, which is 362.1 higher than the GMM's 3,049.6. Raising LCGA to four classes only brings BIC to 3,292.8, still worse than the three-class GMM.

Why the gap? In this simulated sample, people inside the same class were generated with different intercepts and slopes. LCGA pushes all of that into the residual: its residual SD at k = 3 is 0.44 against 0.30 for the GMM. The class lines themselves almost coincide (Steady 3.17 + 0.27t against 3.14 + 0.30t); what LCGA cannot do is account for the spread of people around the line.

The two models are nested. LCGA is a GMM with the within-class growth-factor variances fixed at zero, so a likelihood ratio comparison is available: 2ΔLL = 418.0 on 9 degrees of freedom, p < .001. Because those variances are on the boundary of the parameter space, the χ² reference distribution makes the p value conservative; even so, the gap is large. This is why a paper should always say whether it used a GMM or an LCGA.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-21-spaghetti.png" alt="Left: 500 faint individual trajectories coloured by GMM modal class, with three thick class mean lines. Right: the Steady class only, showing individual trajectories, the GMM class mean with a 95% range of individuals, and the dashed LCGA prediction which lies on a single line" width="1869" height="1176" loading="lazy">
</figure>

The left panel shows all 500 individual trajectories; the right panel zooms into the Steady class. The dashed line is the LCGA prediction, and the thick green line with its band is the GMM class mean with its 95% range of individuals. LCGA places every person in the class on one dashed line. The GMM keeps the spread around that line.

## Choosing the number of classes

The number of classes is a decision the researcher makes. Fit k = 1 (LGM), 2, 3 and 4 and compare the indices with classification quality.

| k | BIC | aBIC |
| --- | --- | --- |
| 1 (LGM) | 3,213.3 | 3,194.3 |
| 2 | 3,093.8 | 3,055.7 |
| 3 | 3,049.6 | 2,992.5 |
| 4 | 3,077.9 | 3,001.7 |

BIC falls from 3,213.3 at k = 1 to 3,049.6 at k = 3 and then rises to 3,077.9 at k = 4; aBIC has the same minimum (2,992.5), and AIC also bottoms out at k = 3 (2,973.8). Entropy drops to .775 at k = 4 from .836 at k = 3.

The smallest class at k = 4 holds 13.1%, so it passes the 5% rule. Even so, the indices all worsen and the fourth class splits part of the Steady group off, which is hard to interpret. The three-class solution is retained. Simulation work finds BIC and aBIC the most dependable criteria for choosing the number of classes (Nylund, Asparouhov, & Muthén, 2007).

Entropy summarises how concentrated the posterior probabilities are, between 0 and 1, with values closer to 1 meaning clearer classification. At k = 3 the mean maximum posterior is .933. Still, 67 students (13.4%) have a maximum posterior below .80, so for that many the class is ambiguous.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-21-fit.png" alt="Four panels: BIC and aBIC by number of classes with minimum at k = 3; entropy bars .832, .836, .775 for k = 2, 3, 4; smallest class share 34.2%, 29.9%, 13.1% against a 5% line; LCGA and GMM BIC by k showing LCGA far above GMM" width="1827" height="1429" loading="lazy">
</figure>

Figure 3 shows, clockwise from top left: BIC and aBIC; entropy; the smallest class share against the 5% line; and the BIC of LCGA against GMM at each k.

## Does career counselling predict class membership?

Model existence is one question; what predicts membership is another. In this sample 174 of the 500 students (34.8%) attended career counselling at T1. Regress the latent class on that indicator with a multinomial logistic, using Stagnant as the reference class.

The common recipe has three steps. Step 1 fits the latent class model; step 2 assigns each person to their most likely class; step 3 regresses that assigned class on the covariate. Step 3 then ignores classification error: a person with a posterior of .55 is treated the same as one with .99.

The three-step (R3STEP) approach keeps the step-1 posteriors. Writing w_ik for person i's posterior probability of class k and P(k | x_i) for the multinomial model, it maximises Σ_i log Σ_k w_ik P(k | x_i) (Vermunt, 2010). Ambiguous people enter with their own probabilities as weights.

| Class | OR | 95% CI |
| --- | --- | --- |
| Steady | 1.60 | 0.95–2.67 |
| Late starter | 3.39 | 2.07–5.56 |

With Stagnant as the reference, the odds ratio for being a Late starter among counselling participants is 3.39 (95% CI 2.07 to 5.56); for Steady it is 1.60 (0.95 to 2.67). The counselling participation rate is 50.0% in the Late starter class (74 of 148), 24.3% in Stagnant (46 of 189) and 33.1% in Steady (54 of 163). Put the same model on modal classification without correction and the odds ratios are 3.11 (SE .24) and 1.54 (SE .24); after correction they are 3.39 (SE .25) and 1.60 (SE .26). The standard errors grow, and the estimates move closer to the values planted in the simulation (3.41 and 1.71).

An odds ratio is not an effect of counselling. In this simulated sample participation was assigned at random, which is not true of real counselling: students who seek it differ in exactly the ways that move them between classes.

::: warning
Four waves can support a straight line, not a turning point. Before reading a trajectory as the shape of a person's development, check a quadratic term or another functional form, and check that the class solution survives a different number of classes.
:::

## Four traps

**Running LCGA without thinking about within-class variance.** If within-class differences are real, LCGA pushes them into the residual, fits worse, and can change the number of classes. Fit both and report which one was chosen.

**Choosing k on BIC alone.** BIC, aBIC and AIC frequently point at different k. Read them with the smallest class share (5% rule), entropy, interpretability of each class, and consistency with theory. Under non-normality, classes can appear that do not exist (Bauer & Curran, 2003).

**Treating class membership as an observed variable.** Hard assignment turns a probability into a fixed value and shrinks standard errors, so an ANOVA or logistic on modal classes looks better than it should. Put the covariate inside the class model or use the three-step correction (Asparouhov & Muthén, 2014).

**Reifying the trajectories.** A latent class is a probabilistic partition and people sit between classes. With four waves, a linear trajectory can also be a coincidence.

## The two sentences

Part 19 sorted people and Part 20 watched them move. This note replaced the profile names with intercepts and slopes, and asked whether the shape of change differs. The next part, [Text Mining with LDA]({{ROOT}}posts/stat-22-lda/), turns to topic models: instead of survey scores, words people wrote.

> **1.** An LGM gives everyone one mean trajectory; LCGA adds latent classes but fixes within-class variance to zero; a GMM adds classes and keeps the within-class random effects.

> **2.** Choose the number of classes from BIC and aBIC together with entropy, the smallest class (5% rule) and interpretability, and model class membership with a three-step correction rather than a regression on modal classes.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- Asparouhov, T., & Muthén, B. (2014). Auxiliary variables in mixture modeling: Three-step approaches using Mplus. *Structural Equation Modeling, 21*(3), 329–341. https://doi.org/<wbr>10.1080/<wbr>10705511.2014.915181
- Bauer, D. J., & Curran, P. J. (2003). Distributional assumptions of growth mixture models: Implications for overextraction of latent trajectory classes. *Psychological Methods, 8*(3), 338–363. https://doi.org/<wbr>10.1037/<wbr>1082-989X.8.3.338
- Bollen, K. A., & Curran, P. J. (2006). *Latent curve models: A structural equation perspective*. Wiley. https://doi.org/<wbr>10.1002/<wbr>0471746096
- Grimm, K. J., Ram, N., & Estabrook, R. (2017). *Growth modeling: Structural equation and multilevel modeling approaches*. Guilford Press.
- Jung, T., & Wickrama, K. A. S. (2008). An introduction to latent class growth analysis and growth mixture modeling. *Social and Personality Psychology Compass, 2*(1), 302–317. https://doi.org/<wbr>10.1111/<wbr>j.1751-9004.2007.00054.x
- Leisch, F. (2004). FlexMix: A general framework for finite mixture models and latent class regression in R. *Journal of Statistical Software, 11*(8), 1–18. https://doi.org/<wbr>10.18637/<wbr>jss.v011.i08
- Muthén, B. (2003). Statistical and substantive checking in growth mixture modeling: Comment on Bauer and Curran (2003). *Psychological Methods, 8*(3), 369–377. https://doi.org/<wbr>10.1037/<wbr>1082-989X.8.3.369
- Muthén, B., & Muthén, L. K. (2000). Integrating person-centered and variable-centered analyses: Growth mixture modeling with latent trajectory classes. *Alcoholism: Clinical and Experimental Research, 24*(6), 882–891. https://doi.org/<wbr>10.1111/<wbr>j.1530-0277.2000.tb02070.x
- Muthén, L. K., & Muthén, B. O. (1998–2017). *Mplus user's guide* (8th ed.). Muthén & Muthén.
- Nagin, D. S. (1999). Analyzing developmental trajectories: A semiparametric, group-based approach. *Psychological Methods, 4*(2), 139–157. https://doi.org/<wbr>10.1037/<wbr>1082-989X.4.2.139
- Nagin, D. S., & Odgers, C. L. (2010). Group-based trajectory modeling in clinical research. *Annual Review of Clinical Psychology, 6*, 109–138. https://doi.org/<wbr>10.1146/<wbr>annurev.clinpsy.121208.131413
- Nylund, K. L., Asparouhov, T., & Muthén, B. O. (2007). Deciding on the number of classes in latent class analysis and growth mixture modeling: A Monte Carlo simulation study. *Structural Equation Modeling, 14*(4), 535–569. https://doi.org/<wbr>10.1080/<wbr>10705510701575396
- Nylund-Gibson, K., & Choi, A. Y. (2018). Ten frequently asked questions about latent class analysis. *Translational Issues in Psychological Science, 4*(4), 440–461. https://doi.org/<wbr>10.1037/<wbr>tps0000176
- Proust-Lima, C., Philipps, V., & Liquet, B. (2017). Estimation of extended mixed models using latent classes and latent processes: The R package lcmm. *Journal of Statistical Software, 78*(2), 1–56. https://doi.org/<wbr>10.18637/<wbr>jss.v078.i02
- Rosseel, Y. (2012). lavaan: An R package for structural equation modeling. *Journal of Statistical Software, 48*(2), 1–36. https://doi.org/<wbr>10.18637/<wbr>jss.v048.i02
- Sclove, S. L. (1987). Application of model-selection criteria to some problems in multivariate analysis. *Psychometrika, 52*(3), 333–343. https://doi.org/<wbr>10.1007/<wbr>BF02294360
- Vermunt, J. K. (2010). Latent class modeling with covariates: Two improved three-step approaches. *Political Analysis, 18*(4), 450–469. https://doi.org/<wbr>10.1093/<wbr>pan/mpq025

## Software note

In Mplus a GMM declares `CLASSES = c(3);` with `ANALYSIS: TYPE = MIXTURE;` and the growth part `i s | y1@0 y2@1 y3@2 y4@3;`, with the variances of i and s estimated inside each class; an LCGA fixes them to zero. The `lcmm` package in R fits latent-class mixed models through `hlme()` (Proust-Lima et al., 2017), flexmix fits mixtures of regressions, and lavaan fits the single-class LGM (Rosseel, 2012).
