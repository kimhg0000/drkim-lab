---
title: "Measurement Before Paths in Structural Equation Modeling"
slug: stat-18-sem
deck: "A path model on item averages quietly shrinks its own coefficients. Fit the measurement model first, keep the latent variables, then estimate the paths, and test the indirect effect with a bootstrap interval."
category: statistics
date: 2026-12-18
image: assets/img/og-stat-18.png
hero: assets/img/fig-stat-18-path.png
cover: assets/img/cover-stat-18.jpg
image_alt: "Path diagram of four latent variables with standardized coefficients: career concern to control −.36, concern to confidence −.31, control to preparation behaviour .29, confidence to behaviour .31, and R² of .13, .09 and .26"
cover_alt: "Structural model path diagram with standardized coefficients between career concern, control, confidence and preparation behaviour"
tags: structural equation modeling, measurement model, latent variables, two-step approach, bootstrap mediation, APA reporting
---

Parts 13 to 16 took the scores as given. Barriers on a 1–5 scale, preparation behaviour out of 60, self-efficacy, all ready to enter a regression. Part 17 went one step back and built those scores from questionnaire items, then checked with a confirmatory factor analysis that the item structure holds.

This note takes the next step. The factors from Part 17 become the variables, and the paths go between them. That is structural equation modelling, and the reason to bother is not the diagram. It is that the diagram lets you estimate a path between constructs whose measurement error has been taken out.

Take the same five-point items again: 15 of them, 320 university students, four factors. Career concern with 4 items, career control with 3, career confidence with 4, and preparation behaviour with 4. The model is the mediation model from [Part 15]({{ROOT}}posts/stat-15-mediation/), moved up one level, with the factors that [Part 17]({{ROOT}}posts/stat-17-efa-cfa/) produced.

## Measurement error pulls coefficients toward zero

An item average is never the construct. If the scale's reliability is .80, four fifths of the variance in that average is the thing you meant to measure and one fifth is noise. Two such variables correlate at .80 of their true correlation. The formula is short: the observed correlation equals the true correlation times the square root of the product of the two reliabilities.

Path coefficients inherit the problem. Noise inflates the variance of the predictor, so the share of the outcome it can explain looks smaller than it is. The literature calls this attenuation, and it is not a small correction: with reliabilities around .80, a standardized path of .36 shows up as .30 in an item-average model. Cole and Preacher (2014) walked through how far the distortion can go in manifest variable path analysis, and their conclusion is that it can reverse or hide effects, not merely shrink them.

SEM handles both halves at once. The measurement model maps items onto factors, the structural model puts paths between the factors, and the two are estimated together. Item error stays in the measurement half, so the path is estimated between constructs rather than between contaminated sums.

## Step one: the measurement model has to survive

Anderson and Gerbing (1988) set out the order that most papers still follow: fit the measurement model, check that it reproduces the covariance structure, and only then interpret structural paths. The reason is practical. If the items do not measure the four constructs you claim, the path between them is a number about nothing in particular.

A four-factor CFA with the factors free to correlate gives χ²(84) = 133.49, χ²/df = 1.59, CFI = .976, TLI = .969, RMSEA = .043, SRMR = .046. Every index clears its usual cutoff.

Validity comes next. Average variance extracted runs .53 to .63 and composite reliability .81 to .86, above the .50 and .70 lines. For discriminant validity, the square roots of the AVE run .73 to .79, comfortably above the factor correlations of .13 to .34. The concern factor has the lowest AVE at .53, and the reason is visible in the loadings: item 4 sits at .54 while its neighbours are above .73.

| Index | 4-factor CFA | SEM (full mediation) |
| --- | --- | --- |
| χ² (df) | 133.49 (84) | 133.65 (85) |
| χ²/df | 1.59 | 1.57 |
| CFI | .976 | .976 |
| TLI | .969 | .970 |
| RMSEA | .043 | .042 |
| SRMR | .046 | .047 |

## Step two: paths between latent variables

The structural model adds arrows to the measurement model and leaves the item loadings alone. Concern points to control and to confidence; those two point to preparation behaviour; the direct path from concern to behaviour is fixed at zero in the first model.

Fit changes by almost nothing: χ²(85) = 133.65, CFI = .976, TLI = .970, RMSEA = .042, SRMR = .047. The one extra degree of freedom is the direct path set to zero. A structural model with good fit is not a discovery in itself; it means the constraints you added did not break what the measurement model had already established.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-18-path.png" alt="Path diagram: career concern points to control (−.36) and confidence (−.31); control and confidence point to preparation behaviour (.29 and .31); R² is .13, .09 and .26; total indirect effect −.20, 95% CI [−.28, −.13]" width="1660" height="1494" loading="lazy">
</figure>

All four paths are significant. Concern to control is −.36, concern to confidence −.31, control to behaviour .29, confidence to behaviour .31, each with <i>p</i> < .001. The model explains 13% of the variance in control, 9% in confidence and 26% in preparation behaviour.

Adding the direct path tests whether the mediation is complete. It returns β = .03 with a χ² difference of 0.15 on one degree of freedom, <i>p</i> = .697. On these data, concern reaches behaviour through the two beliefs rather than on its own.

| Path | β | SE | <i>p</i> or 95% CI |
| --- | --- | --- | --- |
| Concern → control | −.36 | .06 | < .001 |
| Concern → confidence | −.31 | .07 | < .001 |
| Control → behaviour | .29 | .07 | < .001 |
| Confidence → behaviour | .31 | .07 | < .001 |
| Concern → behaviour (direct) | .03 | .07 | .697 |
| Total indirect | −.20 | .04 | [−.28, −.13] |

## Indirect effects by bootstrap

The indirect effect is a product of two paths, so its sampling distribution is not normal and a Sobel test gives a confidence interval that is too narrow near zero. Booting the rows is the standard answer, and it is the same procedure as in Part 15: resample the data 5,000 times, refit the model each time, keep the distribution of the product.

Through control the indirect effect is −.36 × .29 = −.11, with a 95% interval of [−.17, −.05]. Through confidence it is −.31 × .31 = −.09, interval [−.16, −.04]. The total is −.20, interval [−.28, −.13]. None of the three intervals includes zero. Cheung and Lau (2008) showed that this bootstrap works the same way inside a latent variable model, which is why the same logic carries over from the observed-score version of the test.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-18-bootstrap.png" alt="Histogram of 5,000 bootstrap estimates of the total indirect effect, centred on −.20 with a shaded 95% confidence interval from −.28 to −.13 and a dashed line at zero far to the right" width="1656" height="1020" loading="lazy">
</figure>

An APA sentence for the pair of models reads: "The measurement model showed acceptable fit, χ²(84) = 133.49, CFI = .976, TLI = .969, RMSEA = .043, SRMR = .046. The structural model also fit well, χ²(85) = 133.65, CFI = .976, RMSEA = .042. Career concern negatively predicted career control (β = −.36) and career confidence (β = −.31), which in turn positively predicted preparation behaviour (β = .29 and β = .31, <i>ps</i> < .001). The indirect effect was −.20, 95% CI [−.28, −.13]."

In R this is two lavaan calls over the same measurement block: `cfa()` first, then `sem()` with the paths added, and `parameterEstimates()` with `boot.ci.type = "perc"` after a bootstrap. Nothing exotic, but the order matters: fitting the structural model before checking the measurement model is the mistake the two-step approach exists to prevent.

## What changes if you average the items

The comparison is easy to run on the same rows. Average the items into four scores and estimate the same four paths and the same indirect effect. The coefficients come out at −.30, −.23, .28 and .28, the direct path at .02, and the total indirect effect at −.15 with an interval of [−.21, −.09].

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-18-attenuation.png" alt="Dot plot comparing standardized coefficients from item averages and from the latent variable model on five rows; every latent estimate is larger in absolute value, and the total indirect effect is .20 against .15" width="1734" height="1180" loading="lazy">
</figure>

The two paths out of concern shrink by 17% and 24%, and the total indirect effect by 26%. The two paths into behaviour shrink by 7% and 8%. That pattern is what attenuation predicts: the loss depends on the reliability of the variables at each end of the arrow, so it bites hardest where the measurement is weakest.

Read the direction carefully. SEM does not always give larger numbers. With a small sample or a misspecified model, latent estimates move in either direction and the bootstrap interval widens to say so. The claim is narrower: measurement error in item averages biases path estimates toward zero, and a latent model removes that particular bias.

## Four traps

**Interpreting paths while the measurement model fails.** If CFI is below about .90, the path table is not the next thing to read. Fix or respecify the measurement model first, because the structural estimates are computed conditional on it being right.

**Using modification indices to chase fit.** A residual correlation between two items will lower χ² and spend a degree of freedom, and enough of them will fit anything. Add only the ones you can justify from item wording or design, and report them.

**Too few cases.** Fifteen items and 320 people is comfortable. Below roughly ten cases per item the estimates get unstable, Heywood cases appear, and bootstrap intervals stop being trustworthy. More items need more people, not the same 200.

**Causal language the design cannot carry.** The arrows encode a hypothesis about ordering, not evidence of it. With cross-sectional data, "predicted" is defensible and "caused" is not; longitudinal data or an experiment is what buys the stronger verb.

::: warning
A structural model with acceptable fit and a significant path is not proof that the measurement is sound. The fit indices belong to the whole model, and a badly measured factor can still produce a tidy path table if the misspecification is absorbed elsewhere.
:::

## The two sentences

The measurement model is not a formality before the interesting part. It is the part that decides whether the paths mean anything.

> **1.** Fit the CFA first: read χ²/df, CFI, TLI, RMSEA and SRMR together, then AVE and CR for convergent validity and √AVE against the factor correlations for discriminant validity. Estimate structural paths only on a measurement model that survives.
>
> **2.** Judge indirect effects in the latent model by a bootstrap interval, not a Sobel test, and expect item-average path analysis to report smaller coefficients for the same data.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/), and the map of which note to reopen is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The next note turns the question around: [Part 19]({{ROOT}}posts/stat-19-lpa/) sorts people rather than variables, with latent profile analysis.

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Anderson, J. C., & Gerbing, D. W. (1988). Structural equation modeling in practice: A review and recommended two-step approach. *Psychological Bulletin, 103*(3), 411–423. https://doi.org/<wbr>10.1037/<wbr>0033-2909.103.3.411
- Bollen, K. A. (1989). *Structural equations with latent variables*. Wiley. https://doi.org/<wbr>10.1002/<wbr>9781118619179
- Cheung, G. W., & Lau, R. S. (2008). Testing mediation and suppression effects of latent variables: Bootstrapping with structural equation models. *Organizational Research Methods, 11*(2), 296–325. https://doi.org/<wbr>10.1177/<wbr>1094428107300343
- Cole, D. A., & Preacher, K. J. (2014). Manifest variable path analysis: Potentially serious and misleading consequences due to uncorrected measurement error. *Psychological Methods, 19*(2), 300–315. https://doi.org/<wbr>10.1037/<wbr>a0033805
- Fornell, C., & Larcker, D. F. (1981). Evaluating structural equation models with unobservable variables and measurement error. *Journal of Marketing Research, 18*(1), 39–50. https://doi.org/<wbr>10.1177/<wbr>002224378101800104
- Hu, L., & Bentler, P. M. (1999). Cutoff criteria for fit indexes in covariance structure analysis: Conventional criteria versus new alternatives. *Structural Equation Modeling, 6*(1), 1–55. https://doi.org/<wbr>10.1080/<wbr>10705519909540118
- Kline, R. B. (2023). *Principles and practice of structural equation modeling* (5th ed.). Guilford Press.
- MacKinnon, D. P., Lockwood, C. M., Hoffman, J. M., West, S. G., & Sheets, V. (2002). A comparison of methods to test mediation and other intervening variable effects. *Psychological Methods, 7*(1), 83–104. https://doi.org/<wbr>10.1037/<wbr>1082-989X.7.1.83
- Rosseel, Y. (2012). lavaan: An R package for structural equation modeling. *Journal of Statistical Software, 48*(2), 1–36. https://doi.org/<wbr>10.18637/<wbr>jss.v048.i02
- Shrout, P. E., & Bolger, N. (2002). Mediation in experimental and nonexperimental studies: New procedures and recommendations. *Psychological Methods, 7*(4), 422–445. https://doi.org/<wbr>10.1037/<wbr>1082-989X.7.4.422
