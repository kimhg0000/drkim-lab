---
title: "Latent Transition Analysis: Where Profiles Go Over Time"
slug: stat-20-lta
deck: "Part 19 sorted 500 students into four career-identity profiles at one point in time. Latent transition analysis puts the same students on a time axis: how likely is each profile to become another six months later, and does the answer depend on whether the student attended career counselling?"
category: statistics
date: 2026-12-20
image: assets/img/og-stat-20.png
hero: assets/img/fig-stat-20-transition.png
cover: assets/img/cover-stat-20.jpg
image_alt: "Heatmap of six-month transition probabilities between four career-identity profiles: Prepared stays at .87, Early committed .65, Exploring undecided .57, Avoidant .69; Exploring moving to Prepared is .25"
cover_alt: "Heatmap of T1 to T2 transition probabilities for Prepared, Early committed, Exploring undecided and Avoidant profiles, n = 500"
tags: latent transition analysis, longitudinal mixture models, transition probabilities, measurement invariance, Mplus, APA reporting
---

Part 19 left 500 students sorted into four career-identity profiles: Prepared, Early committed, Exploring undecided, and Avoidant. That was a photograph. Students do not stay in the same profile six months out: a student who is still exploring may have decided by then, and the other way round. This note takes the second photograph and asks how people move between the profiles.

The method is latent transition analysis (LTA). It takes the person-centered mixture model of [Part 19]({{ROOT}}posts/stat-19-lpa/) and gives it a time axis; the variable-centered ladder behind it is [Part 17]({{ROOT}}posts/stat-17-efa-cfa/) and [Part 18]({{ROOT}}posts/stat-18-sem/). The map for choosing among these analyses is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

The sample is the same simulated 500 university students as Part 19. T1 is the data used there; T2 is the same four indicators (career exploration, decidedness, confidence, preparation behaviour) measured again six months later. The data are simulated for teaching, and every number below comes from the scripts written for this note.

## From profiles to states

An LPA assigns each person one profile at one occasion. LTA asks two questions of the same person: which state are they in at T1, and which state are they in at T2? The word state is used for a profile at a particular occasion, because membership can change.

The summary table is the transition probability matrix. Rows are T1 states, columns T2 states, and every row sums to 1.00. The diagonal holds the chance that someone in a state stayed there; off the diagonal are moves such as Exploring at T1 becoming Prepared at T2. Read a row as the destination distribution of everyone who started in that state.

LTA rests on an assumption that is easy to skip: the states have to mean the same thing at both occasions. For the transition probabilities to be interpretable, "Prepared" at T1 and "Prepared" at T2 must describe the same indicator profile. The test for that is measurement invariance across time, and it comes back below.

## The result first

The model below is a four-state LTA with measurement invariance imposed across time. Figure 1 is the estimated transition matrix: rows are T1, columns T2, and each cell is a probability.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-20-transition.png" alt="4 by 4 heatmap of T1 to T2 transition probabilities for four latent profiles. Prepared: .87 Prepared, .02 Early committed, .03 Exploring, .07 Avoidant. Early committed: .22, .65, .07, .06. Exploring: .25, .04, .57, .14. Avoidant: .07, .05, .19, .69. Row and column labels carry the T1 and T2 shares: Prepared T1 29.6% T2 37.6%; Early committed 20.0% and 15.8%; Exploring 21.5% and 20.2%; Avoidant 29.0% and 26.5%" width="1709" height="1370" loading="lazy">
</figure>

The diagonal is the stability rate. Prepared stays at 87%, Avoidant at 69%, Early committed at 65% and Exploring at 57%. Weighted by the T1 shares, 70.9% of the sample were in the same profile six months later and 29.1% had moved.

The most visible move is from Exploring undecided to Prepared: one student in four (25.1%). Early committed to Prepared drew 22.4%, and Avoidant to Exploring 19.0%. In the other direction, 13.0% of the Prepared group left their profile (3.4% to Exploring, 2.1% to Early committed, 7.4% to Avoidant).

| T1 → T2 | Prepared | Early | Exploring | Avoidant |
| --- | --- | --- | --- | --- |
| Prepared | .870 | .021 | .034 | .074 |
| Early | .224 | .646 | .068 | .063 |
| Exploring | .251 | .040 | .572 | .138 |
| Avoidant | .069 | .049 | .190 | .691 |

The rows sum to 1.00; cells are rounded to three decimals, so a row can add to 0.999 or 1.001.

## How the shares moved

The T1 shares estimated by the model are Prepared 29.6%, Early committed 20.0%, Exploring undecided 21.5% and Avoidant 29.0%. Multiplying that row of shares by the transition matrix gives the T2 shares.

| Profile | T1 (%) | T2 (%) | Change (%p) |
| --- | --- | --- | --- |
| Prepared | 29.6 | 37.6 | +8.0 |
| Early committed | 20.0 | 15.8 | −4.2 |
| Exploring, undecided | 21.5 | 20.2 | −1.3 |
| Avoidant | 29.0 | 26.5 | −2.5 |

Prepared gained 8.0 percentage points and the other three lost a little. Those shares are a summary of flows: Prepared gained 5.4 points from Exploring, 4.5 from Early committed and 2.0 from Avoidant, and lost 3.8 points to the other three.

The T1 shares differ in the second decimal from the LPA in Part 19 (148, 99, 107 and 146 students). An LTA estimates the initial state probabilities jointly with T2, so the initial distribution is nudged slightly (Early committed 19.8% to 20.0%). It is the same 500 rows of data.

## Measurement invariance across time

Before reading the transitions, check that the profiles at T1 and T2 are the same profiles. With continuous indicators the measurement model consists of the profile means and covariance matrices. Three specifications can be tried: a free model (means and covariances estimated separately at T1 and T2), a model with the means held equal, and the full measurement invariance model with both means and covariances held equal across time.

| Model | AIC | BIC | Entropy |
| --- | --- | --- | --- |
| Free | 6,776.3 | 7,311.6 | .988 |
| Means equal | 6,751.0 | 7,218.8 | .988 |
| Means + cov. | 6,685.6 | 6,984.9 | .988 |

The free model has 127 parameters, the equal-means model 111, and the equal-means-and-covariances model 71. AIC and BIC both fall as constraints are added, with the lowest values at the full measurement invariance model (AIC 6,685.6, BIC 6,984.9); entropy is .988 in all three.

The likelihood ratio tests point the same way. Free against invariant gives χ²(56) = 21.28, p > .999; equal means against invariant χ²(40) = 14.61; and free against equal means χ²(16) = 6.68, p = .979. The constraints do not worsen fit. That is the expected result here, because T1 and T2 were generated from the same measurement model.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-20-share-invariance.png" alt="Top panel: horizontal bars comparing profile shares at T1 and T2. Prepared 29.6 to 37.6 per cent, Early committed 20.0 to 15.8, Exploring undecided 21.5 to 20.2, Avoidant 29.0 to 26.5. Bottom panel: AIC and BIC by measurement model, Free, Means equal, Means plus covariances; BIC falls from 7,311.6 to 7,218.8 to 6,984.9 and AIC from 6,776.3 to 6,751.0 to 6,685.6" width="1793" height="1530" loading="lazy">
</figure>

In real data one of these constraints is often rejected. Then look at which part broke (usually the means) and continue with a partial invariance model. Reading transition probabilities from states that are not equivalent across time is not reading anything.

## How the model is estimated

An LTA is a Gaussian mixture model with a transition matrix attached. With K = 4 states there are K × K = 16 origin-and-destination combinations. EM treats a person's joint state as missing. The E step multiplies the T1 state probability, the T1 profile density, the transition probability and the T2 profile density to give posterior probabilities for the 16 combinations. The M step recomputes the profile means and covariances and the transition matrix from those posteriors. The log-likelihood summed over the 16-way posterior is what is maximised.

Classification quality is summarised by entropy. Here it is .988 with a mean maximum posterior of .99, so nearly every person sits almost entirely in one combination.

In software, Mplus handles LTA directly: declare `CLASSES = c(4);` and write the measurement part for the two occasions in `MODEL t1:` and `MODEL t2:` blocks, naming the classes `%t1#1%` to `%t2#4%`. The transition matrix is printed as `LATENT TRANSITION PROBABILITIES BASED ON THE ESTIMATED MODEL`. R has LMest for latent Markov models with categorical indicators (Bartolucci, Pandolfi, & Pennoni, 2017) and, for continuous indicators, flexmix (Leisch, 2004) or depmixS4 (Visser & Speekenbrink, 2010). tidyLPA (Rosenberg et al., 2018) fits the cross-sectional LPA only and does not cover transitions.

## Do transitions depend on a covariate?

Transition probabilities need not be the same for everyone. In this example 180 of the 500 students (36%) took part in a career-counselling programme between T1 and T2. Adding that indicator to the transition model turns each origin's transitions into a multinomial logistic regression: for origin k, the log-odds of moving to destination l rather than staying in k are αkl + βkl x.

The covariate model fits better than the model without it: likelihood ratio χ²(12) = 26.89, p = .008.

| Transition | Non-participants | Participants | OR |
| --- | --- | --- | --- |
| Early committed → Prepared | .15 | .35 | 3.00 |
| Exploring → Prepared | .19 | .38 | 2.85 |
| Avoidant → Exploring | .14 | .26 | 2.57 |
| Avoidant → Prepared | .05 | .10 | 2.92 |

Among participants, the chance of moving from Exploring undecided to Prepared was 38% against 19% for non-participants (OR 2.85, 95% CI 1.10–7.40). Early committed to Prepared was 35% against 15% (OR 3.00, 1.12–8.05) and Avoidant to Exploring was 26% against 14% (OR 2.57, 1.09–6.06). All three confidence intervals exclude 1. Avoidant to Prepared pointed the same way (10% against 5%, OR 2.92), but its interval included 1 (0.77–11.02).

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-20-covariate.png" alt="Forest plot of transition odds ratios with 95 per cent confidence intervals for career-counselling participants versus non-participants. Early committed to Prepared 3.00 [1.12, 8.05], Exploring to Prepared 2.85 [1.10, 7.40] and Avoidant to Exploring 2.57 [1.09, 6.06] exclude 1; Exploring to Early 2.86 [0.39, 20.95], Avoidant to Prepared 2.92 [0.77, 11.02], Avoidant to Early 2.55 [0.54, 11.96] and Prepared to Avoidant 0.46 [0.10, 2.23] include 1" width="2376" height="1285" loading="lazy">
</figure>

An odds ratio is not a treatment effect. In this simulated example participation was assigned at random, which is not true of real counselling programmes: students who seek counselling may differ in exactly the way that moves them. The intervals come from the information matrix of the multinomial logistic with posterior probabilities as weights.

Averaged with the participation rate of 36%, the covariate model's transition matrix reproduces the baseline matrix to within 0.012. The covariate does not rewrite the transition matrix; it splits it by group.

## Four traps

**Skipping measurement invariance.** If the profile means or covariances differ between occasions, the same name is not the same ruler. Test the constrained model and report it before interpreting transitions.

**Reading the matrix by columns.** Rows are origins and columns are destinations; rows sum to 1, columns do not. "Of those who were Prepared at T2, 87% were Prepared at T1" is a different statement, and a misleading one.

**Comparing shares instead of flows.** The 8.0-point rise in Prepared is not a statement about one transition. It is an accounting result: 5.4 points in from Exploring, 4.5 from Early committed and 2.0 from Avoidant, minus 3.8 points out.

**Treating the classified states as a variable.** A hard assignment treats a posterior of .52 as certainty and shrinks standard errors. Put the covariate directly in the transition model, or use the three-step approach (R3STEP, BCH) to carry classification error into comparisons. When classification is poor (entropy below roughly .70), the gap between a naive test and a three-step result can be substantial.

::: warning
Two waves cannot test stationarity. With only T1 and T2 the model assumes that the estimated transition matrix applies to that interval; whether the transition probabilities are stable over time needs a third occasion.
:::

## The two sentences

Part 19 sorted people. This note put those groups on a time axis. The next part, [Part 21]({{ROOT}}posts/stat-21-gmm/) on growth mixture models, turns from moves between profiles to continuous trajectories and asks whether the shape of change differs from person to person.

> **1.** Latent transition analysis summarises movement between states measured at successive occasions in a transition probability matrix: rows are T1 states, columns T2 states, and each row sums to 1.
>
> **2.** Check measurement invariance across time before reading the transitions; and model predictors of transition (or compare distal outcomes with R3STEP and BCH) rather than running an ANOVA on hard-classified groups.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- Asparouhov, T., & Muthén, B. (2014). Auxiliary variables in mixture modeling: Three-step approaches using Mplus. *Structural Equation Modeling, 21*(3), 329–341. https://doi.org/<wbr>10.1080/<wbr>10705511.2014.915181
- Bakk, Z., & Vermunt, J. K. (2016). Robustness of stepwise latent class modeling with continuous distal outcomes. *Structural Equation Modeling, 23*(1), 20–31. https://doi.org/<wbr>10.1080/<wbr>10705511.2014.955104
- Bartolucci, F., Pandolfi, S., & Pennoni, F. (2017). LMest: An R package for latent Markov models for longitudinal categorical data. *Journal of Statistical Software, 81*(4), 1–38. https://doi.org/<wbr>10.18637/<wbr>jss.v081.i04
- Bolck, A., Croon, M., & Hagenaars, J. (2004). Estimating latent structure models with categorical variables: One-step versus three-step estimators. *Political Analysis, 12*(1), 3–27. https://doi.org/<wbr>10.1093/<wbr>pan/mph001
- Collins, L. M., & Lanza, S. T. (2010). *Latent class and latent transition analysis: With applications in the social, behavioral, and health sciences*. Wiley. https://doi.org/<wbr>10.1002/<wbr>9780470567333
- Lanza, S. T., & Collins, L. M. (2008). A new SAS procedure for latent transition analysis: Transitions in dating and sexual risk behavior. *Developmental Psychology, 44*(2), 446–456. https://doi.org/<wbr>10.1037/<wbr>0012-1649.44.2.446
- Lanza, S. T., Patrick, M. E., & Maggs, J. L. (2010). Latent transition analysis: Benefits of a latent variable approach to modeling transitions in substance use. *Journal of Drug Issues, 40*(1), 93–120. https://doi.org/<wbr>10.1177/<wbr>002204261004000106
- Leisch, F. (2004). FlexMix: A general framework for finite mixture models and latent class regression in R. *Journal of Statistical Software, 11*(8), 1–18. https://doi.org/<wbr>10.18637/<wbr>jss.v011.i08
- Muthén, L. K., & Muthén, B. O. (1998–2017). *Mplus user's guide* (8th ed.). Muthén & Muthén.
- Nylund, K. L., Asparouhov, T., & Muthén, B. O. (2007). Deciding on the number of classes in latent class analysis and growth mixture modeling: A Monte Carlo simulation study. *Structural Equation Modeling, 14*(4), 535–569. https://doi.org/<wbr>10.1080/<wbr>10705510701575396
- Nylund-Gibson, K., & Choi, A. Y. (2018). Ten frequently asked questions about latent class analysis. *Translational Issues in Psychological Science, 4*(4), 440–461. https://doi.org/<wbr>10.1037/<wbr>tps0000176
- Rosenberg, J. M., Beymer, P. N., Anderson, D. J., Van Lissa, C. J., & Schmidt, J. A. (2018). tidyLPA: An R package to easily carry out latent profile analysis (LPA) using open-source or commercial software. *Journal of Open Source Software, 3*(30), 978. https://doi.org/<wbr>10.21105/<wbr>joss.00978
- Sclove, S. L. (1987). Application of model-selection criteria to some problems in multivariate analysis. *Psychometrika, 52*(3), 333–343. https://doi.org/<wbr>10.1007/<wbr>BF02294360
- Spurk, D., Hirschi, A., Wang, M., Valero, D., & Kauffeld, S. (2020). Latent profile analysis: A review and "how to" guide of its application within vocational behavior research. *Journal of Vocational Behavior, 120*, 103445. https://doi.org/<wbr>10.1016/<wbr>j.jvb.2020.103445
- Vermunt, J. K. (2010). Latent class modeling with covariates: Two improved three-step approaches. *Political Analysis, 18*(4), 450–469. https://doi.org/<wbr>10.1093/<wbr>pan/mpq025
- Visser, I., & Speekenbrink, M. (2010). depmixS4: An R package for hidden Markov models. *Journal of Statistical Software, 36*(7), 1–21. https://doi.org/<wbr>10.18637/<wbr>jss.v036.i07
