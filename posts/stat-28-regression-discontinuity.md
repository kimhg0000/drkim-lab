---
title: "Regression Discontinuity: The Students Just Above and Below a Cutoff"
slug: stat-28-regression-discontinuity
deck: "Parts 26 and 27 built comparison groups by matching and by differencing over time. This note uses a rule: a scholarship cut-off. In 1,000 simulated students, a local linear jump of 4.79 points (95% CI 2.69 to 6.90) sits close to a planted effect of 5.00, while a raw comparison gives 15.42. A density test (log ratio −0.12, p = .156) shows no sign of sorting at the threshold."
category: statistics
date: 2026-12-28
image: assets/img/og-stat-28.png
hero: assets/img/fig-stat-28-rdd.png
cover: assets/img/cover-stat-28.jpg
image_alt: "Scatterplot of achievement score minus a scholarship cutoff (x) against career preparation behaviour (y) for 1,000 simulated students. Inside a shaded ±10-point window, separate straight lines are fitted on each side of the dashed cutoff at 0, and a double arrow marks a jump of +4.79 points (95% CI 2.69 to 6.90, n = 719)."
cover_alt: "Scatterplot with a cutoff line at zero, local linear fits on each side, and a jump of +4.79 points"
tags: regression discontinuity, RDD, causal inference, cutoff, local linear regression, McCrary test, quasi-experiment, treatment effect, APA reporting
---

Parts 1 to 27 compared people who looked alike, at one moment or over time. This note starts from a rule instead. A scholarship, a place on an honours track, a tutoring programme: the offer goes to everyone who scores at or above a line. The student a tenth of a point above the line and the student a tenth of a point below are practically the same person, but one receives the programme and the other does not. That small break at the threshold is the idea behind regression discontinuity design (RDD).

Compare the two sides as they stand and the difference tells you how strongly scores track outcomes, not what the scholarship did. Look only at students near the line and adjust for the slope, and the gap at the threshold can be read as a treatment effect. Thistlethwaite and Campbell (1960) introduced the design to evaluate merit awards; since then it has become one of the more credible quasi-experimental tools in education, public policy and economics (Imbens & Lemieux, 2008; Lee & Lemieux, 2010).

Earlier steps: [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) is the map for choosing an analysis, [Part 26]({{ROOT}}posts/stat-26-propensity-score-matching/) matched similar students on a propensity score, and [Part 27]({{ROOT}}posts/stat-27-difference-in-differences/) differenced across time. This note asks what a cut-off rule can do on its own.

## A cutoff works like a small experiment

The dataset is simulated: 1,000 university students. The running variable X is an achievement test score minus the scholarship cutoff, so the cutoff sits at 0. X follows a normal distribution with a standard deviation of 9, truncated at ±25. T is the scholarship mentoring programme, T = 1 when X ≥ 0. Y is career preparation behaviour on a 0 to 100 scale.

A true effect of 5.00 points is planted at the cutoff. Beneath it lies a smooth relationship, 52 + 0.6X + 0.02X² + 0.0008X³, and the programme adds five points from the cutoff onward. Residuals have a standard deviation of 8.

The identifying assumption is continuity: apart from the programme, the expected outcome would run smoothly through the cutoff. Put differently, students just above and just below the line are alike on everything that affects Y except T. That is plausible here because the line is a rule, not a choice. It is not automatic in real data: if students can retake the test, appeal a grade, or choose whether to sit the exam, they may arrange to land on the right side of the line.

Inside a window of ±10 points there are 719 students, 373 below and 346 above. Their mean X is −4.53 and 4.62, a gap of 9.15 points. Their mean Y is 50.06 and 60.68, a gap of 10.62 points. Prior academic motivation (1 to 5) averages 2.90 and 3.12, and the share of women is 56.0 and 52.0 percent, which is what balance should look like.

| Group | Below 0 | At or above 0 |
| --- | --- | --- |
| Students | 373 | 346 |
| Mean X | −4.53 | 4.62 |
| Mean Y | 50.06 | 60.68 |
| Prior motivation | 2.90 | 3.12 |
| Share of women | 56.0% | 52.0% |

Table 1 summarises the two groups in the ±10-point window. The outcome gap of 10.62 points cannot be called the effect, because the two groups also differ by 9.15 points on X. Adjusting for that difference is the job of the next section.

## Local linear: two lines at the cutoff

The simplest adjustment fits a straight line to each side inside the window. Below the cutoff, Y = a + bX; above it, Y = a′ + b′X, with a separate slope allowed on each side. The two lines need not meet at the threshold; the gap between their heights at X = 0 is the estimate. Fitting a straight line inside a narrow window is called local linear regression.

With a window of ±10 points, the lower line meets the cutoff at 51.32 and the upper line at 56.11. The jump is 4.79 points (SE 1.07, t(715) = 4.47, p < .001, 95% CI 2.69 to 6.90), using HC1 robust standard errors. It lands close to the planted 5.00.

| Method | Estimate | 95% CI |
| --- | --- | --- |
| Raw comparison | +15.42 | 14.3 to 16.6 |
| Global linear | +2.81 | 1.1 to 4.5 |
| Global quadratic | +2.46 | 0.8 to 4.1 |
| Local linear | +4.79 | 2.7 to 6.9 |
| True effect | +5.00 | - |

Table 2 lines up the estimates; the confidence intervals are rounded to one decimal place in the table. Comparing all 1,000 students above the line with all 1,000 below gives 15.42 points (95% CI 14.25 to 16.59). That comparison measures how strongly scores track Y, not the gap at the threshold.

A single straight line fitted to the full sample returns 2.81 points; adding a quadratic term gives 2.46. Both sit far from 5.00. The smooth relationship in this dataset carries a cubic term, so the students far from the cutoff bend the regression line and drag the estimated jump away from its true value. Raising the polynomial to a cubic recovers 5.31 points here, but a global polynomial of high order lets a few distant observations decide the estimate at the threshold, which is why the practice is discouraged (Gelman & Imbens, 2019).

Local linear regression therefore looks only near the cutoff, ±10 points in this note. The gap between the two lines among those 719 students, 4.79 points, is the answer.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-28-rdd.png" alt="Scatterplot of achievement score minus the cutoff against career preparation behaviour for 1,000 simulated students. A shaded band marks the ±10-point window, dashed vertical line at 0 is the cutoff, and separate gold and teal straight lines are fitted below and above the cutoff. A double arrow at the cutoff is labelled Jump +4.79, 95% CI 2.69 to 6.90, n = 719." width="1741" height="1207" loading="lazy">
</figure>

Figure 1 draws the idea. Each dot is a student's (X, Y). The two straight lines are the local linear fits inside the window, and the arrow marks the gap at the cutoff of 4.79 points.

## Narrow windows wobble, wide windows bend

Local linear regression needs a window half-width, h. A small h keeps only students close to the cutoff, which protects the continuity assumption but leaves few observations and a noisy estimate. A large h uses more students but lets distant points pull the straight line, introducing bias. That is the bias-variance trade-off in its plainest form.

Figure 2 repeats the estimate for h from 2 to 25 points. At h = 2 only 175 students remain, the estimate is 2.36 points, and the 95% interval −2.52 to 7.24 includes zero. At h = 3 the estimate is 2.86 with an interval that also includes zero. At the other end, h = 25 uses all 1,000 students but returns 2.44, well below the planted effect. Between h = 5 and h = 12 the estimates stay between 4.55 and 5.58 points.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-28-bandwidth.png" alt="Error-bar plot of the local linear jump at the cutoff across window half-widths h from 2 to 25 points. Narrow windows (h = 2, 3) have wide confidence intervals that include zero; the estimate peaks near 5 points around h = 5 to 8, then declines to 2.44 at h = 25. The chosen h = 10 point is highlighted in gold at +4.79 (2.69 to 6.90), against a dashed true effect line of 5.00." width="1734" height="1155" loading="lazy">
</figure>

In Figure 2 each point is the jump estimate at one h, with its 95% confidence interval. The gold point is the default window, h = 10. At the left end the intervals are long; at the right end the estimates drift below the true-effect line.

The window should be chosen by a rule, not by the result. This note fixes h = 10 in advance and shows in Figure 2 that other choices tell a similar story. In a paper, a data-driven choice such as the mean-squared-error-optimal bandwidth (Imbens & Kalyanaraman, 2012), or bias-corrected inference with robust confidence intervals (Calonico, Cattaneo, & Titiunik, 2014), is now standard. The `rdrobust` package in R, Stata and Python implements both.

## First check whether the cutoff is being gamed

For RDD to hold, students just above and just below the cutoff must be comparable once the jump is removed. That fails if people can game the threshold. Teachers may round a score up, students may request a re-mark, or applicants may aim for the programme that starts at a given line. When that happens, students pile up just on one side of the cutoff.

McCrary's (2008) density test checks whether the running variable's distribution breaks or spikes at the cutoff. Figure 3 histograms X in 2-point bins and fits a straight line to the bin counts on each side within ±16 points. At the cutoff the fitted counts are 100.1 students on the left and 89.0 on the right: a log ratio of −0.117 with a standard error of 0.083, z = −1.42, p = .156. There is no evidence that students bunched at the threshold.

Covariates provide a second check. At the cutoff, prior motivation jumps by +0.04 points (p = .662) and the share of women by −0.024 (p = .730); neither differs from zero. Placebo cutoffs test the same idea away from the real threshold: at −9 points the estimated jump is −2.04 (p = .203), and at +9 points it is +1.12 (p = .524). Table 3 collects the diagnostics.

| Diagnostic | Estimate | p |
| --- | --- | --- |
| Log density ratio | −0.12 | .156 |
| Prior motivation | +0.04 | .662 |
| Share of women | −0.024 | .730 |
| Placebo cutoff −9 | −2.04 | .203 |
| Placebo cutoff +9 | +1.12 | .524 |

In Table 3 the density row is a log ratio, not a point difference, while the other rows are jumps in their original units. All five p values are above .15.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-28-density.png" alt="Histogram of students per 2-point bin of achievement score minus the cutoff, with separate linear fits on each side within ±16 points. Bins rise smoothly toward the cutoff on the left and fall away on the right, with no visible spike or break at zero; the annotation reads log ratio −0.12 (z = −1.42, p = .156)." width="1734" height="1155" loading="lazy">
</figure>

Figure 3 shows the 2-point histogram and the two fitted lines, with the cutoff as a dashed vertical line. There is no break or spike at the threshold.

Passing these checks does not prove that RDD is valid. A density test has little power when the sample is small or the running variable is discrete, and institutional reasons to manipulate a cutoff deserve scrutiny on their own.

## What the estimate is, and what it is not

The RDD estimate is an effect at the cutoff. It says how many points the scholarship added for a student who just crossed the line. It does not say that a student 20 points above the cutoff, or 20 points below it, would gain the same amount; the effect may vary with the score. The result is therefore reported as a local effect at the threshold.

The example here is a sharp RDD: crossing the cutoff means participating. In practice, crossing a threshold often only creates eligibility, and take-up is incomplete. That case calls for a fuzzy RDD, which divides the jump in the outcome by the jump in participation at the cutoff. The ratio is the effect for the students whose participation was moved by the threshold, the compliers (Hahn, Todd, & van der Klaauw, 2001).

When the running variable is recorded only in integers, as test scores often are, there is no one who sits a tenth of a point from the line. Continuity is then hard to defend, and a donut hole around the cutoff or randomisation inference may be needed (Kolesár & Rothe, 2018).

## Four traps

::: warning
Regression discontinuity is a small experiment at one threshold. It does not establish a causal relationship for the whole sample.
:::

**Choosing the window after looking at the result.** Trying many values of h and keeping the one that gives the desired answer destroys the design's credibility. Set the window in advance and show how the estimate behaves across windows, as in Figure 2.

**Fitting one high-order polynomial to the whole sample.** Higher-order terms fit poorly near the cutoff and let distant observations swing the estimate at the threshold. Fitting separate local linear regressions on each side is the standard practice (Gelman & Imbens, 2019).

**Skipping the checks for sorting and balance.** If density spikes at the cutoff and RDD is run anyway, the estimate may be a portrait of manipulation. Show a density test, covariate balance and placebo cutoffs before the headline number.

**Stretching a cut-off effect to everyone, or treating fuzzy RDD as sharp.** A student 20 points from the line is not covered by the estimate. If participation is not one hundred percent above the line, divide the outcome jump by the participation jump instead of reading the outcome jump as the effect.

## The two sentences

Part 28 used a single cutoff as an experiment. Among 1,000 simulated students, fitting local linear lines on each side of a ±10-point window (719 students) gives a jump of 4.79 points (SE 1.07, 95% CI 2.69 to 6.90, t(715) = 4.47). The planted effect is 5.00. A raw comparison gives 15.42, a global linear fit 2.81, and widening the window pushes the estimate down to 2.44.

> **1.** Regression discontinuity compares students just above and just below a cutoff and reads the jump at the threshold as the treatment effect.

> **2.** Against a planted effect of 5.00, the local linear estimate at h = 10 gives 4.79 (2.69 to 6.90), and a density test (log ratio −0.12, p = .156) plus covariate balance show no sign of manipulation.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The previous note, [Part 27]({{ROOT}}posts/stat-27-difference-in-differences/), moved the comparison across time. The next note, [Part 29]({{ROOT}}posts/stat-29-instrumental-variables/), replaces the cutoff rule with a random invitation and introduces instrumental variables.

## Sources

- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly harmless econometrics: An empiricist's companion*. Princeton University Press.
- Calonico, S., Cattaneo, M. D., & Titiunik, R. (2014). Robust nonparametric confidence intervals for regression-discontinuity designs. *Econometrica, 82*(6), 2295–2326. https://doi.org/<wbr>10.3982/<wbr>ECTA11757
- Cattaneo, M. D., Idrobo, N., & Titiunik, R. (2020). *A practical introduction to regression discontinuity designs: Foundations*. Cambridge University Press.
- Cattaneo, M. D., Jansson, M., & Ma, X. (2020). Simple local polynomial density estimators. *Journal of the American Statistical Association, 115*(531), 1449–1455. https://doi.org/<wbr>10.1080/<wbr>01621459.2019.1635480
- Gelman, A., & Imbens, G. (2019). Why high-order polynomials should not be used in regression discontinuity designs. *Journal of Business & Economic Statistics, 37*(3), 447–456. https://doi.org/<wbr>10.1080/<wbr>07350015.2017.1366909
- Hahn, J., Todd, P., & van der Klaauw, W. (2001). Identification and estimation of treatment effects with a regression-discontinuity design. *Econometrica, 69*(1), 201–209. https://doi.org/<wbr>10.1111/<wbr>1468-0262.00184
- Imbens, G. W., & Kalyanaraman, K. (2012). Optimal bandwidth choice for the regression discontinuity estimator. *The Review of Economic Studies, 79*(3), 933–959. https://doi.org/<wbr>10.1093/<wbr>restud/<wbr>rdr043
- Imbens, G. W., & Lemieux, T. (2008). Regression discontinuity designs: A guide to practice. *Journal of Econometrics, 142*(2), 615–635. https://doi.org/<wbr>10.1016/<wbr>j.jeconom.2007.05.001
- Kolesár, M., & Rothe, C. (2018). Inference in regression discontinuity designs with a discrete running variable. *American Economic Review, 108*(8), 2277–2304. https://doi.org/<wbr>10.1257/<wbr>aer.20160998
- Lee, D. S. (2008). Randomized experiments from non-random selection in U.S. House elections. *Journal of Econometrics, 142*(2), 675–697. https://doi.org/<wbr>10.1016/<wbr>j.jeconom.2007.05.004
- Lee, D. S., & Lemieux, T. (2010). Regression discontinuity designs in economics. *Journal of Economic Literature, 48*(2), 281–355. https://doi.org/<wbr>10.1257/<wbr>jel.48.2.281
- McCrary, J. (2008). Manipulation of the running variable in the regression discontinuity design: A density test. *Journal of Econometrics, 142*(2), 698–714. https://doi.org/<wbr>10.1016/<wbr>j.jeconom.2007.05.002
- Thistlethwaite, D. L., & Campbell, D. T. (1960). Regression-discontinuity analysis: An alternative to the ex post facto experiment. *Journal of Educational Psychology, 51*(6), 309–317. https://doi.org/<wbr>10.1037/<wbr>h0044314

## Software note

The simulation and every estimate are implemented directly in numpy and scipy. The local linear estimate fits, inside |X| ≤ 10, an OLS regression of Y on an indicator for X ≥ 0, X and their interaction; the coefficient on the indicator is the jump at the cutoff, with HC1 robust standard errors and a t distribution on 715 degrees of freedom. The same estimator on a grid of h from 2 to 25 produces Figure 2. The density check follows the McCrary (2008) idea in its simple form: histograms X in 2-point bins and fits a straight line to the bin counts on each side within ±16 points, taking the log ratio of the fitted counts at the cutoff with a delta-method standard error. Covariate balance and placebo cutoffs use the same local linear estimator. The seed is 2818 and the full script accompanies the post. In R, `rdrobust`, `rdd` and `rddensity` cover the estimation, bandwidth selection and density test; in Stata, `rdrobust` and `rddensity`; in Python, the `rdrobust` package. For a practical walk-through see Cattaneo, Idrobo, and Titiunik (2020).
