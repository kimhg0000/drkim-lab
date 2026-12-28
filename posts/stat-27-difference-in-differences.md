---
title: "Difference-in-Differences: Separating a Programme Effect From Time and Starting Points"
slug: stat-27-difference-in-differences
deck: "Parts 1 to 26 asked who to compare with. This note asks when. In 600 simulated students followed over eight waves, a before-after comparison gives +6.88 points and a post-programme comparison gives +1.81; subtracting the control group's change leaves a difference-in-differences estimate of 4.90 (95% CI 3.35 to 6.45) against a planted effect of 5.00, with a pre-trend test of F(3, 599) = 0.76, p = .517."
category: statistics
date: 2026-12-27
image: assets/img/og-stat-27.png
hero: assets/img/fig-stat-27-did2x2.png
cover: assets/img/cover-stat-27.jpg
image_alt: "Line chart of career preparation scores before (t = −1) and after (t = +1) a programme. The treated group rises from 46.09 to 52.97, the control group from 49.18 to 51.16, and a dashed counterfactual line rises from 46.09 to 48.07. A double arrow between 48.07 and 52.97 is labelled DiD +4.90."
cover_alt: "Before and after scores for a treated and a control group with a counterfactual trend line and a DiD arrow of +4.90"
tags: difference-in-differences, causal inference, parallel trends, event study, panel data, policy evaluation, treatment effects, APA reporting
---

Parts 1 to 26 compared people at one moment: a correlation, a matched pair, a class. This note adds a clock. A career counselling programme ends, the students who joined score higher than they did before, and someone asks whether the programme did it.

Two comparisons come to mind, and each fails in its own direction. Compare the same students before and after, and the calendar has moved as well: semesters turn over, graduation approaches, everyone starts preparing. That common drift is a time trend, and the before-after difference is the programme plus the trend. Compare participants with non-participants after the programme, and the two groups did not start in the same place: students who feel stuck are the ones who apply. That comparison is the programme plus the starting gap.

Difference-in-differences (DiD) removes both with one subtraction: take the treated group's change over time and subtract the control group's change over the same period.

Earlier steps: [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) is the map for choosing an analysis, [Part 25]({{ROOT}}posts/stat-25-multilevel-modeling/) puts students inside classes, and [Part 26]({{ROOT}}posts/stat-26-propensity-score-matching/) matched similar students on a propensity score. This note asks what happens when the comparison is across time.

## The before-after comparison carries the trend

The dataset is simulated: 600 university students followed over eight waves, six months apart (t = −4 to +3), 4,800 observations. T is participation in a one-semester career counselling programme that starts at t = 0; 300 students take part and 300 do not. Y is career preparation behaviour on a 0 to 100 scale.

The planted values are a true effect of 5.00 points from t = 0 onward, a common time trend of 1.0 point per wave, and a treated group that starts 3.0 points lower. Individual intercepts have a standard deviation of 8 and residuals of 7.

Start with the most familiar move. The treated group averages 46.09 at t = −1 and 52.97 at t = +1, a rise of 6.88 points over the year (95% CI 5.78 to 7.98, p < .001). It is tempting to write that the programme is worth 6.88 points.

The control group, though, rises from 49.18 to 51.16 over the same period, +1.98 points. Students who did not take part also moved. The treated group's 6.88 includes that trend, so the before-after comparison overstates the effect by 1.98 points.

## The after-only comparison carries the starting gap

Now compare the treated and control groups at the post period. The difference between 52.97 and 51.16 is 1.81 points (95% CI 0.08 to 3.54, p = .041). Read alone, it says the programme is worth about two points.

The reason sits in the baseline: 46.09 against 49.18, a gap of 3.09 points (95% CI −4.78 to −1.41). The students who applied were the ones who needed the programme. Comparing only the post scores lets that starting gap eat 3.09 points of the effect.

On the same data, the before-after comparison says 6.88, the after-only comparison says 1.81, and the planted truth is 5.00. The two naive numbers err in opposite directions: one inflated by the trend, one deflated by the starting gap.

## The double difference

DiD sets the two changes against each other: the treated group's change minus the control group's change.

DiD = (treated post − treated pre) − (control post − control pre)

Here that is 6.88 − 1.98 = 4.90. The standard error is 0.79, t(598) = 6.21, p < .001, and the 95% CI runs from 3.35 to 6.45, almost on top of the planted 5.00.

| | Treated | Control |
| --- | --- | --- |
| Pre | 46.09 | 49.18 |
| Post | 52.97 | 51.16 |
| Change | +6.88 | +1.98 |
| Difference-in-differences | +4.90 | - |

Table 1 writes the subtraction as a two-by-two table. The treated group's change of 6.88 minus the control group's change of 1.98 leaves 4.90. The point is not one number but the difference between two changes.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-27-did2x2.png" alt="Line chart of career preparation scores before (t = −1) and after (t = +1). The treated group rises from 46.09 to 52.97, the control group from 49.18 to 51.16. A dashed counterfactual line rises from 46.09 to 48.07, parallel to the control group, and a double arrow from 48.07 to 52.97 is labelled DiD +4.90." width="1734" height="1161" loading="lazy">
</figure>

Figure 1 draws Table 1. The two solid lines are the observed means; the dashed line is where the treated group would have gone without the programme, moving with the control group. The post-period counterfactual is 48.07, and the distance between 52.97 and 48.07 is the 4.90.

That assumption is called parallel trends: without the programme, the two groups would have moved in parallel. The counterfactual cannot be observed, so the assumption cannot be tested directly. What can be checked is whether the pre-programme periods followed that trend.

## Parallel trends: the control group stands in for the counterfactual

The standard tool for checking pre-treatment trends is an event study. With individual and period fixed effects in place, the treated-by-period interaction is estimated for each period, with t = −4 as the baseline; seven coefficients come out, from −3 to +3.

A coefficient near zero means the treated-control difference in that period equals the baseline difference. If the pre-period coefficients sit near zero, the two groups were moving side by side before the programme. The post-period coefficients are the treatment effect at each period.

| Period | Coefficient | 95% CI |
| --- | --- | --- |
| −3 | +0.75 | −0.81 to 2.31 |
| −2 | −0.17 | −1.71 to 1.37 |
| −1 | −0.34 | −1.91 to 1.24 |
| 0 | +4.47 | 2.87 to 6.07 |
| +1 | +4.56 | 3.01 to 6.12 |
| +2 | +4.90 | 3.25 to 6.56 |
| +3 | +4.90 | 3.35 to 6.45 |

Table 2 lists the seven coefficients. The three pre-period values are 0.75, −0.17 and −0.34, all near zero, and all three confidence intervals include zero. The joint test that the three coefficients are zero gives F(3, 599) = 0.76, p = .517: no evidence that the pre-trends differed. The standard errors are clustered by student (600 clusters).

From the programme onward the coefficients are 4.47, 4.56, 4.90 and 4.90; none of the four confidence intervals includes zero. The effect rises to about five points straight away and stays there through period +3.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-27-event.png" alt="Event-study plot of treated-minus-control differences by period relative to treatment, with 95% confidence intervals. The three pre-treatment points (0.75, −0.17, −0.34) sit around zero; the four post-treatment points (4.47, 4.56, 4.90, 4.90) sit near the dashed true-effect line at 5.00." width="1793" height="1157" loading="lazy">
</figure>

Figure 2 plots the event-study coefficients by period: the three points on the left are pre-treatment and the four on the right are post-treatment. The pre-period points scatter around the zero line; the post-period points gather near five.

A passing pre-trend test does not prove parallel trends. A low-powered test can miss a small difference in trend, and if trends differed before the programme and kept diverging after it, the DiD estimate is biased (Rambachan & Roth, 2023). Put the event-study figure in the paper, and treat an obvious pre-period departure as a warning rather than something to explain away.

## The estimates side by side

All the numbers now fit in one table: before-after 6.88, after-only 1.81, difference-in-differences 4.90, true effect 5.00.

| Method | Estimate | 95% CI |
| --- | --- | --- |
| Before-after | +6.88 | 5.78 to 7.98 |
| After-only | +1.81 | 0.08 to 3.54 |
| Difference-in-differences | +4.90 | 3.35 to 6.45 |
| True effect | +5.00 | - |

In Table 3 all three estimates have confidence intervals that exclude zero. The before-after and after-only comparisons are "significant" too. Significance is not correctness: both wrong methods reached the right verdict that a programme effect existed, while their sizes missed by 1.98 in one direction and 3.09 in the other.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-27-naive.png" alt="Forest plot of three estimates with 95% confidence intervals against a true effect of 5.00: difference-in-differences 4.90 (3.35 to 6.45), before-after 6.88 (5.78 to 7.98), after-only 1.81 (0.08 to 3.54)." width="1809" height="1094" loading="lazy">
</figure>

Figure 3 lines up the three estimates and their intervals. The one that lands on the true-effect line at 5.00 is the difference-in-differences estimate of 4.90; the before-after interval sits to the right and the after-only interval to the left.

## When treatment starts at different times

So far every treated unit started at the same moment, t = 0. Real policies rarely do: schools, districts or cohorts roll out at different times.

Entering such data into one regression with two-way fixed effects (TWFE) causes a problem. Some of the comparisons the estimator uses put already-treated units in the control group. If the effect grows or shrinks with time since treatment, those comparisons contaminate the estimate (Goodman-Bacon, 2021; de Chaisemartin & D'Haultfœuille, 2020; Sun & Abraham, 2021).

The alternative is to group units by treatment timing and estimate the effect for each group and period first. Callaway and Sant'Anna's (2021) ATT(g, t) is the standard example, and Borusyak et al. (2024) develop the imputation approach. In R the `did` package and in Stata `csdid` implement these estimators. For this note, the names and their purpose are enough.

## Four traps

::: warning
Difference-in-differences subtracts two changes. It does not prove that the two groups were alike before the programme.
:::

**Running DiD without checking parallel trends.** Show the pre-treatment trajectories first, as an event-study figure and coefficients. If the pre-period coefficients sit far from zero, the DiD estimate is hard to trust.

**Defining treatment timing loosely.** When the programme began and ended, and which period counts as pre and post, all change the estimate. Fix t = 0 as the start, and separate students who had already finished from those still in the programme at the post period.

**Missing another change that hit only the treated group at the same time.** A rule change, a second programme starting alongside, or a seasonal effect that applies to one group and not the other leaks straight into the DiD estimate. Check whether the same event hit the control group too.

**Treating repeated observations as independent.** The same student appears at eight waves, so the standard errors should be clustered at the student or class level (Bertrand et al., 2004; Cameron & Miller, 2015). Controlling for post-treatment variables such as programme satisfaction or sessions attended also eats the effect from the wrong end.

## The two sentences

Part 27 took on the before-and-after question. The treated group rose from 46.09 to 52.97, 6.88 points, but the control group rose 1.98 points over the same year. Subtracting the control group's change leaves 4.90, 95% CI 3.35 to 6.45. The pre-trend coefficients sat near zero (F(3, 599) = 0.76, p = .517) and the post-period coefficients ran from 4.47 to 4.56 and up to 4.90.

> **1.** Difference-in-differences subtracts the control group's change from the treated group's change, removing the time trend and the starting gap at once.

> **2.** On the same data the before-after comparison gave 6.88 and the after-only comparison 1.81, while DiD gave 4.90 (3.35 to 6.45), close to the planted true effect of 5.00.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The next note, [Part 28]({{ROOT}}posts/stat-28-regression-discontinuity/), drops the comparison over time and uses a single cutoff instead.

## Sources

- Abadie, A. (2005). Semiparametric difference-in-differences estimators. *The Review of Economic Studies, 72*(1), 1–19. https://doi.org/<wbr>10.1111/<wbr>0034-6527.00321
- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly harmless econometrics: An empiricist's companion*. Princeton University Press.
- Ashenfelter, O. (1978). Estimating the effect of training programs on earnings. *The Review of Economics and Statistics, 60*(1), 47–57. https://doi.org/<wbr>10.2307/<wbr>1924332
- Bertrand, M., Duflo, E., & Mullainathan, S. (2004). How much should we trust differences-in-differences estimates? *The Quarterly Journal of Economics, 119*(1), 249–275. https://doi.org/<wbr>10.1162/<wbr>003355304772839588
- Borusyak, K., Jaravel, X., & Spiess, J. (2024). Revisiting event-study designs: Robust and efficient estimation. *The Review of Economic Studies, 91*(6), 3253–3285. https://doi.org/<wbr>10.1093/<wbr>restud/<wbr>rdae007
- Callaway, B., & Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics, 225*(2), 200–230. https://doi.org/<wbr>10.1016/<wbr>j.jeconom.2020.12.001
- Cameron, A. C., & Miller, D. L. (2015). A practitioner's guide to cluster-robust inference. *Journal of Human Resources, 50*(2), 317–372. https://doi.org/<wbr>10.3368/<wbr>jhr.50.2.317
- Card, D., & Krueger, A. B. (1994). Minimum wages and employment: A case study of the fast-food industry in New Jersey and Pennsylvania. *American Economic Review, 84*(4), 772–793.
- de Chaisemartin, C., & D'Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. *American Economic Review, 110*(9), 2964–2996. https://doi.org/<wbr>10.1257/<wbr>aer.20181169
- Freyaldenhoven, S., Hansen, C., & Shapiro, J. M. (2019). Pre-event trends in the panel event-study design. *American Economic Review, 109*(9), 3307–3338. https://doi.org/<wbr>10.1257/<wbr>aer.20180609
- Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of Econometrics, 225*(2), 254–277. https://doi.org/<wbr>10.1016/<wbr>j.jeconom.2021.03.014
- Imbens, G. W., & Wooldridge, J. M. (2009). Recent developments in the econometrics of program evaluation. *Journal of Economic Literature, 47*(1), 5–86. https://doi.org/<wbr>10.1257/<wbr>jel.47.1.5
- Meyer, B. D. (1995). Natural and quasi-experiments in economics. *Journal of Business & Economic Statistics, 13*(2), 151–161. https://doi.org/<wbr>10.1080/<wbr>07350015.1995.10524589
- Rambachan, A., & Roth, J. (2023). A more credible approach to parallel trends. *The Review of Economic Studies, 90*(5), 2555–2591. https://doi.org/<wbr>10.1093/<wbr>restud/<wbr>rdad018
- Roth, J., Sant'Anna, P. H. C., Bilinski, A., & Poe, J. (2023). What's trending in difference-in-differences? A synthesis of the recent econometrics literature. *Journal of Econometrics, 235*(2), 2218–2244. https://doi.org/<wbr>10.1016/<wbr>j.jeconom.2023.03.008
- Sun, L., & Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. *Journal of Econometrics, 225*(2), 175–199. https://doi.org/<wbr>10.1016/<wbr>j.jeconom.2020.09.006

## Software note

The simulation and every estimate are implemented directly in numpy and scipy. The 2 × 2 DiD is a two-sample comparison of the individual change scores (t test with 598 df; the same coefficient and standard error as regressing the outcome on treated, post and their interaction). The event study absorbs individual and period fixed effects by within transformation and reports cluster-robust standard errors by student with a small-sample correction, t-based intervals on 599 df, and a joint Wald test of the three pre-period coefficients. The seed is 2271 and the full script accompanies the post. In R, `fixest::feols(y ~ sunab(cohort, period) | id + period, cluster = ~id)` or the `did` package (Callaway & Sant'Anna, 2021) runs the same design; in Stata, `csdid` and `eventstudyinteract` (Sun & Abraham, 2021); in Python, `pyfixest` or `differences` cover the staggered estimators. The simulation has one common treatment date, so the simple TWFE event study is unbiased here; the staggered warnings above apply when timing varies.
