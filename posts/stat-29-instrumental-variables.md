---
title: "Instrumental Variables: How a Random Invitation Recovers a Causal Effect"
slug: stat-29-instrumental-variables
deck: "Part 28 used a cutoff rule. This note uses an invitation. Among 1,000 simulated students, 500 were randomly invited to a career counselling programme; attendance rises from 35.4 to 73.6 percent, and dividing the invitation's total effect of 1.89 points by that 0.382 gives 4.96 (95% CI 2.55 to 7.36), close to a planted effect of 5.00. A raw comparison gives 8.76."
category: statistics
date: 2026-12-29
image: assets/img/og-stat-29.png
hero: assets/img/fig-stat-29-iv.png
cover: assets/img/cover-stat-29.jpg
image_alt: "Forest plot of five estimates on the career preparation score for 1,000 simulated students. OLS gives +8.76 (95% CI 7.86 to 9.66), OLS with a covariate +7.10, the invitation's ITT +1.89, 2SLS +4.96 (2.55 to 7.36), and 2SLS with a covariate +4.43. A dashed line marks the planted effect of 5.00."
cover_alt: "Forest plot comparing OLS, invitation ITT and 2SLS estimates against a planted effect of 5.00"
tags: instrumental variables, IV, 2SLS, endogeneity, causal inference, encouragement design, weak instruments, LATE, APA reporting
---

Part 28 turned a scholarship cutoff into a small experiment. This note has no cutoff; it uses an invitation. The question: did a career counselling programme raise students' career preparation behaviour, or were the students who attended already the ones who were going to do well?

A plain comparison of participants and non-participants cannot answer that. Students who sign up for counselling tend to be more interested and more motivated to begin with. Attendance is something students choose, so the difference between the two groups mixes the programme's effect with who they already were. That tangled state, in which treatment and outcome share an unobserved cause, is called endogeneity.

A randomized trial would assign counselling to half the students and not to the other half. Where that is not possible, an invitation is the next best thing: split 1,000 students at random, send a programme notice to 500 and withhold it from 500. The notice raises attendance, but the notice itself does not change career preparation. Using the invitation (Z) as an instrument for actual attendance (T) recovers the effect. The method is instrumental variables (IV).

Earlier steps: [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) is the map for choosing an analysis, [Part 26]({{ROOT}}posts/stat-26-propensity-score-matching/) matched similar students on a propensity score, [Part 27]({{ROOT}}posts/stat-27-difference-in-differences/) differenced across time, and [Part 28]({{ROOT}}posts/stat-28-regression-discontinuity/) used a cutoff rule. This note asks what an instrument can do when there is no rule to stand on.

## Students with more interest are also more likely to attend

The dataset is simulated: 1,000 university students. A random 500 received the invitation (Z = 1); the other 500 did not. T records actual attendance at the career counselling programme, and Y is a career preparation behaviour score from 0 to 100.

A hidden variable U, career motivation, is written into the data. It is not observed, but it acts in two places: a more motivated student is more likely to attend, and is also likely to prepare more, counselling or not. Two covariates are observed: prior academic motivation on a 1 to 5 scale, and gender.

Attendance is 73.6 percent among the invited and 35.4 percent among those not invited. Mean prior motivation is 2.97 against 2.92, and the share of women is 51.0 against 53.2 percent. The absolute standardized mean differences are 0.06 and 0.04, small enough to read as balance. Random assignment did its job: before anything happened, the two groups looked alike.

Compare participants with non-participants on the outcome and the gap is 56.30 against 47.54, or 8.76 points (SE 0.46, 95% CI 7.86 to 9.66). Against a planted effect of 5.00, that overstates the programme by 3.76 points. The participants' mean hidden motivation is 0.31 and the non-participants' is −0.52. Adding prior motivation as a covariate brings the estimate to 7.10 points (6.24 to 7.95), still 2.10 above the planted effect. Observed controls do not erase a hidden cause.

| Group | Not invited | Invited |
| --- | --- | --- |
| Students | 500 | 500 |
| Attendance | 35.4% | 73.6% |
| Mean outcome | 51.37 | 53.26 |
| Prior motivation | 2.92 | 2.97 |
| Share of women | 53.2% | 51.0% |

Table 1 summarises the two groups by invitation status. Attendance differs sharply and the baseline characteristics barely move. That difference is what the conditions in the next section are meant to protect.

## Three conditions an instrument has to meet

For Z to recover a causal effect it must satisfy three conditions. Relevance: Z has to move T. Exclusion: Z may affect Y only through T and through no other path. Independence: Z has to be independent of pre-treatment characteristics and of unobserved causes alike. A fourth condition, monotonicity, is added for interpretation: some students will attend when invited and not attend when not invited, but nobody is pushed out of the programme by an invitation.

An encouragement design is built for these conditions. Random assignment supplies independence, the notice moves attendance so relevance holds, and the exclusion restriction is a promise about the design: the notice itself does not change career preparation. It cannot be tested with the data. With a single instrument there is no overidentification statistic at all; Hansen's J or the Sargan test requires more instruments than endogenous regressors, and even then a second instrument's exclusion would rest on theory and design rather than on the test.

## First stage, reduced form, and a division

IV estimation is the ratio of two regressions. The first stage regresses T on Z. Invitation lifts attendance from 35.4 to 73.6 percent, a difference of 0.382 (SE 0.029, t(998) = 13.12, F = 172.1, 95% CI 0.325 to 0.439). The first-stage F is simply the square of t: 13.12² = 172.1.

The second regression is the reduced form, Y on Z. Mean career preparation is 53.26 for invited students and 51.37 for those not invited, a gap of 1.89 points (SE 0.53, t(998) = 3.59, p < .001, 95% CI 0.86 to 2.93). The total effect of the invitation on the outcome is called intention to treat (ITT).

Divide one by the other and the IV estimate appears. The invitation raised attendance by 0.382 and the outcome by 1.89 points, so the effect per unit of attendance is 1.89 ÷ 0.382 = 4.96 points. That ratio is the Wald estimator, and in a just-identified model it equals two-stage least squares (2SLS). Its standard error is 1.23, t(998) = 4.04, p < .001, 95% CI 2.55 to 7.36.

| Method | Estimate | 95% CI |
| --- | --- | --- |
| OLS | +8.76 | 7.86 to 9.66 |
| OLS + covariate | +7.10 | 6.24 to 7.95 |
| Invitation (ITT) | +1.89 | 0.86 to 2.93 |
| 2SLS (IV) | +4.96 | 2.55 to 7.36 |
| True effect | +5.00 | - |

Table 2 collects the estimates. OLS gives 8.76, OLS with the observed covariate gives 7.10, and 2SLS gives 4.96, within a hair of the planted 5.00. Adding the covariate to 2SLS gives 4.43 (SE 1.13, 95% CI 2.21 to 6.65), much the same.

The price is the standard error. The 2SLS interval runs from 2.55 to 7.36, a width of 4.81 points, 2.7 times the 1.80-point width of the OLS interval. Going through a first stage costs uncertainty. It is not free.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-29-iv.png" alt="Forest plot with five rows of point estimates and 95% confidence intervals on the career preparation score. OLS is +8.76 (7.86 to 9.66), OLS plus covariate +7.10 (6.24 to 7.95), the invitation ITT +1.89 (0.86 to 2.93), 2SLS +4.96 (2.55 to 7.36), and 2SLS plus covariate +4.43 (2.21 to 6.65). A vertical dashed line marks the true effect of 5.00; the OLS rows sit to the right of it and the 2SLS rows cross it. The footer reads ITT 1.89 divided by first stage 0.382 equals 4.96." width="1734" height="1309" loading="lazy">
</figure>

Figure 1 puts the five estimates and their 95% intervals on one line. The two OLS rows sit to the right of the planted 5.00; 2SLS sits on the dashed line. The ITT of 1.89 is smaller because it is the average effect of an invitation across the 500 invited students, not the effect per attendee.

Figure 2 draws the division itself: the first stage on the left (attendance of 35.4 and 73.6 percent) and the reduced form on the right (mean outcomes of 51.37 and 53.26). Divide the two gaps and 4.96 comes out.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-29-first-stage.png" alt="Two bar panels. Left panel, first stage: attendance rate is 35.4 percent without an invitation and 73.6 percent with one, with 95% confidence whiskers and an arrow labelled difference +38.2 pp. Right panel, reduced form: mean career preparation is 51.37 and 53.26, with an arrow labelled difference +1.89. A caption under both panels reads Wald = 1.89 divided by 0.382 = 4.96." width="1743" height="1173" loading="lazy">
</figure>

## Whose effect is 4.96? The compliers

The 2SLS estimate of 4.96 is not an average over all students. It is the average for students who attend when invited and do not attend when not invited, the compliers. Sorting students by how they respond to the invitation gives three types: always-takers, who attend regardless of the invitation; compliers, who attend only when invited; and never-takers, who stay out either way.

In this dataset, always-takers are 35.5 percent, compliers 37.2 percent and never-takers 27.3 percent. Estimated from the observed data the shares are 35.4, 38.2 and 26.4 percent, close enough. The 4.96 from 2SLS speaks only for the 37.2 percent who are compliers. What the programme did for an always-taker, this dataset cannot say. An effect identified for the people moved by the instrument is a local average treatment effect, or LATE (Imbens & Angrist, 1994; Angrist, Imbens, & Rubin, 1996).

So "counselling raises career preparation by 4.96 points" is too broad. The sentence has to carry its population: "for students who attend when invited, about 4.96 points."

## Weak instruments wreck the number

IV is most fragile when the first stage is weak. If the instrument barely moves T, the denominator of the ratio is small and the estimate can fly. The first-stage F statistic is the warning light. The familiar rule of thumb is F > 10 (Staiger & Stock, 1997); the 10 percent size distortion threshold is 16.38 for one instrument (Stock & Yogo, 2005), and recent work recommends F > 104.7 for a 5 percent test (Lee, McCrary, Moreira, & Porter, 2022). The instrument in this note sits at F = 172.1, comfortably strong.

To see what a weak instrument does, the simulation was repeated: n = 300, 500 replications at each strength level. Figure 3 shows how the 5 to 95 percent range of the 2SLS estimate fans out as the mean first-stage F falls. At F = 2.0 the range runs from −43 to 45; 68.2 percent of replications land more than 5 points from the true effect and 31.2 percent come out negative. At F = 7.8 the range is −9 to 15, and at F = 11.5 it is −5 to 12. By F = 51.0 it narrows to +1 to 8, and at F = 106.2 to +2 to 7, with no replication more than 5 points off.

| First-stage F | Median | 5 to 95% range |
| --- | --- | --- |
| 2.0 | +6.9 | −43 to +45 |
| 7.8 | +5.3 | −9 to +15 |
| 11.5 | +5.5 | −5 to +12 |
| 51.0 | +5.1 | +1 to +8 |
| 106.2 | +4.8 | +2 to +7 |

Table 3 lists the simulation numbers behind Figure 3. An IV estimate reported without a first-stage F is asking to be trusted blind.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-29-weak-iv.png" alt="Line-and-range plot of 2SLS estimates against mean first-stage F on a log scale. At F = 2.0 the 5 to 95 percent range runs from −43 to +45; it narrows steadily through F = 7.8 (−9 to +15), 11.5 (−5 to +12), 51.0 (+1 to +8) and 106.2 (+2 to +7). A dashed line marks the true effect of 5.00, a dotted vertical line marks F = 10, and a gold star far to the right marks this post's instrument at F 172, +4.96." width="1734" height="1155" loading="lazy">
</figure>

There are ways to survive a weak instrument. The Anderson–Rubin (1949) confidence interval stays valid when the first stage is weak. In this dataset the AR 95% interval runs from 2.42 to 7.29, close to the 2SLS interval of 2.55 to 7.36. Estimators such as LIML also move less when instruments are weak.

## Four traps

::: warning
Instrumental variables solve a hard problem when the three conditions hold. Without a valid instrument, they are not a solution.
:::

**Choosing the instrument after looking at the result.** Trying several candidates and keeping the one that comes out significant destroys the credibility of IV. Set the instrument before seeing the data, from theory and institutional detail, and explain its validity first.

**Claiming the data confirmed exclusion.** That the instrument reaches Y only through T cannot be tested directly. A zero correlation somewhere is not a certificate. An institutional guarantee such as random invitation, or a theoretical argument, has to carry the assumption.

**Not reporting the first-stage F.** When F is small, both the 2SLS estimate and its standard error are unstable. Show the first-stage table, the F statistic and a confidence interval that is robust to weak instruments.

**Stretching LATE to everyone.** 2SLS is the compliers' effect. Do not report it as the effect for always-takers, never-takers or students who would not respond to the invitation. Say who the estimate is for.

## The two sentences

Part 29 used a random invitation to move attendance and recover the effect of career counselling. Among 1,000 simulated students, a raw OLS comparison gives 8.76 points, while dividing the reduced-form 1.89 by the first-stage 0.382 gives a 2SLS estimate of 4.96 (SE 1.23, 95% CI 2.55 to 7.36), close to the planted effect of 5.00. The first-stage F is 172.1.

> **1.** Instrumental variables do not remove endogeneity; they find a source of variation that satisfies relevance, exclusion and independence, and use it to recover the treatment effect.

> **2.** Against a planted effect of 5.00, OLS gives 8.76 and 2SLS 4.96 (2.55 to 7.36); when the first-stage F falls below 10, the 5 to 95 percent range of 2SLS spreads to −43 to 45.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The previous note, [Part 28]({{ROOT}}posts/stat-28-regression-discontinuity/), used a cutoff instead of an invitation. The next note, [Part 30]({{ROOT}}posts/stat-30-meta-analysis/), pools fourteen studies into one effect size with meta-analysis.

## Sources

- Anderson, T. W., & Rubin, H. (1949). Estimation of the parameters of a single equation in a complete system of stochastic equations. *The Annals of Mathematical Statistics, 20*(1), 46–63. https://doi.org/<wbr>10.1214/<wbr>aoms/<wbr>1177730090
- Angrist, J. D., Imbens, G. W., & Rubin, D. B. (1996). Identification of causal effects using instrumental variables. *Journal of the American Statistical Association, 91*(434), 444–455. https://doi.org/<wbr>10.1080/<wbr>01621459.1996.10476902
- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly harmless econometrics: An empiricist's companion*. Princeton University Press.
- Bound, J., Jaeger, D. A., & Baker, R. M. (1995). Problems with instrumental variables estimation when the correlation between the instruments and the endogenous explanatory variable is weak. *Journal of the American Statistical Association, 90*(430), 443–450. https://doi.org/<wbr>10.1080/<wbr>01621459.1995.10476536
- Card, D. (1995). Using geographic variation in college proximity to estimate the return to schooling. In L. N. Christofides, E. K. Grant, & R. Swidinsky (Eds.), *Aspects of labour market behaviour* (pp. 201–222). University of Toronto Press.
- Huntington-Klein, N. (2022). *The effect: An introduction to research design and causality*. Chapman & Hall/CRC. https://theeffectbook.net/
- Imbens, G. W., & Angrist, J. D. (1994). Identification and estimation of local average treatment effects. *Econometrica, 62*(2), 467–475. https://doi.org/<wbr>10.2307/<wbr>2951620
- Lee, D. S., McCrary, J., Moreira, M. J., & Porter, J. (2022). Valid t-ratio inference for IV. *American Economic Review, 112*(10), 3260–3290. https://doi.org/<wbr>10.1257/<wbr>aer.20211063
- Staiger, D., & Stock, J. H. (1997). Instrumental variables regression with weak instruments. *Econometrica, 65*(3), 557–586. https://doi.org/<wbr>10.2307/<wbr>2171753
- Stock, J. H., & Yogo, M. (2005). Testing for weak instruments in linear IV regression. In D. W. K. Andrews & J. H. Stock (Eds.), *Identification and inference for econometric models* (pp. 80–108). Cambridge University Press. https://doi.org/<wbr>10.1017/<wbr>CBO9780511614491.006
- Wooldridge, J. M. (2010). *Econometric analysis of cross section and panel data* (2nd ed.). MIT Press.

## Software note

The simulation and every estimate are implemented directly in numpy and scipy. The dataset has 1,000 students with a fixed seed; Z is a random half split, attendance follows a latent index in Z and a hidden motivation U, and the outcome combines a planted effect of 5.00, U, the observed covariate and noise. The first stage is an OLS regression of T on Z with HC1 standard errors, and F is the squared t ratio (13.12² = 172.1). The reduced form regresses Y on Z. 2SLS uses Z as the instrument for T, with the standard sandwich variance and 998 degrees of freedom; the Wald ratio equals it to machine precision. The Anderson–Rubin interval inverts the robust t test of the Z coefficient in (Y − βT) on Z over a grid of β. The weak-instrument simulation draws 500 valid replications at each of seven first-stage strengths with n = 300. The seed is 2916 and the full script accompanies the post. In R, `ivreg` and `fixest` cover 2SLS, `ivmodel` adds weak-instrument diagnostics and the Anderson–Rubin interval; in Stata, `ivregress 2sls` and `weakiv`; in Python, `linearmodels.iv.IV2SLS`. For accessible introductions see Angrist and Pischke (2009) and Huntington-Klein (2022).
