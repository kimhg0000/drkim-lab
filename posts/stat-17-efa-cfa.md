---
title: "EFA vs. CFA: Grouping Survey Items Into Latent Factors"
slug: stat-17-efa-cfa
deck: "Twelve items, three factors, and two different jobs. Run EFA on one half of the sample to find the structure, confirm it with CFA on the other half, then read the fit indices and the AVE and CR numbers together."
category: statistics
date: 2026-12-17
image: assets/img/og-stat-17.png
hero: assets/img/fig-stat-17-scree.png
cover: assets/img/cover-stat-17.jpg
image_alt: "Scree plot of twelve observed eigenvalues against the 95th percentile of random data, with the third eigenvalue just above its threshold and the fourth well below, marking a three-factor solution"
cover_alt: "Scree plot of observed eigenvalues and a parallel-analysis threshold line; three factors sit above the random-data curve"
tags: exploratory factor analysis, confirmatory factor analysis, factor loadings, parallel analysis, AVE and CR, APA reporting
---

Parts 13 to 16 took the scores as given. Perceived barriers on a 1–5 scale, preparation behaviour out of 60, self-efficacy: the variables arrived ready-made and the analysis started from there. In a real study those numbers are built from a handful of questionnaire items first.

This note is about that build. Twelve items, three factors, and the two analyses that decide which item belongs where. It is the first stop when you move into latent variables on the map in [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/), and the measurement model that the next part on structural equation models will build on.

## Two analyses, two moments

Both analyses describe the relation between items and factors with loadings. What differs is who fixes the structure, and when.

Exploratory factor analysis (EFA) starts without a structure. The data decide how many factors there are and which items load on which, and you read the answer off the loading matrix. It is the tool for a new scale, or for an existing scale translated into another language or another population.

Confirmatory factor analysis (CFA) starts with the structure already written down. Items 1 to 4 load on factor 1, items 5 to 8 on factor 2, cross-loadings fixed at zero, factor correlations estimated; the question is only whether that model reproduces the data, and fit indices answer it. It is the tool for a validated scale used in your own sample.

The natural order is EFA to find the structure and CFA to check it. Running both on the same rows proves nothing, because the structure EFA produced already contains that sample's accidents. Split the sample in half, explore on one half and confirm on the other; that is the smallest honest version of cross-validation.

## EFA: three checks before the loadings

Take a worked example: twelve items on a five-point scale, 320 university students, split into 160 for EFA and 160 for CFA. The items are meant to measure career concern (1–4), career control (5–8) and career confidence (9–12).

The first check is whether the correlation matrix is worth factoring at all. The Kaiser-Meyer-Olkin measure puts the amount of shared variance on a 0 to 1 scale; here it is .83. Bartlett's test of sphericity rejects the hypothesis that the matrix is an identity matrix, χ²(66) = 884.3, <i>p</i> < .001. Below about .60 on KMO, factor analysis of these items is not the right move.

The second check is the number of factors. The familiar rule keeps factors with eigenvalues above 1, and here that gives three: 4.63, 2.19 and 1.34. The rule has a known bias, though: with many items it keeps too many factors, and a 30-item scale with no structure at all will still show three or four eigenvalues above 1.

So read the scree plot and run a parallel analysis alongside it. The scree plot looks for the elbow where the curve flattens. Parallel analysis compares each observed eigenvalue with the eigenvalues of random data of the same size, and keeps only what rises above the random curve. Here the third eigenvalue, 1.34, clears its random threshold of 1.31 by a hair, while the fourth, 0.72, sits far below 1.22. Three factors, both ways.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-17-scree.png" alt="Scree plot: observed eigenvalues 4.63, 2.19 and 1.34 fall steeply then flatten, while the parallel-analysis 95th percentile falls slowly from 1.59 to 1.06; the third eigenvalue barely clears its threshold and the fourth does not" width="1546" height="946" loading="lazy">
</figure>

The third check is rotation. Rotation does not change the fit; it redistributes the variance so that each item loads clearly on one factor. Varimax is an orthogonal rotation, which forces the factors to be uncorrelated. Promax and oblimin are oblique, which lets them correlate.

In social science the factors usually do correlate: concern about a career and a sense of control over it travel together. In this sample the estimated factor correlations are .31 to .49. Varimax would set that correlation to zero by construction and then let you report factors that are independent only because you made them so. Oblique rotation is the default; varimax is for the case where you have a real reason to believe the factors are unrelated.

## Loadings, cross-loadings and communality

After rotation, read the loadings. A loading of .40 or above is conventionally read as "this item belongs to this factor", and below .30 is ignored. The .40 line is a convention rather than a law, and in large samples loadings in the .30s are significant, so a value between .35 and .40 is a reason to reread the item, not to decide.

A cross-loading is an item that sits above .40 on two factors at once. It blurs the structure, because the item's score belongs partly to each factor. Communality, h², is the share of an item's variance explained by the factors together; below .30 the item is barely part of the structure at all.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-17-loadings.png" alt="Heat map of promax loadings for twelve items on three factors; eleven items load between .61 and .87 on their own factor and at most .28 elsewhere, while item 7 loads .60 on concern and .47 on control" width="1546" height="1226" loading="lazy">
</figure>

In this sample item 7 loads .60 on concern and .47 on control, so it belongs to both. The other eleven items load .61 to .87 on their own factor and no higher than .28 anywhere else. The three factors explain 57.7% of the item variance in total.

Item 7's communality is .64, higher than most, so it is not a bad item in the sense of measuring nothing. It measures two things at once. Read the wording and the reason appears: the item asked about worry over a career (concern) and about being able to handle it (control) in one sentence. When a loadings table and a sentence point the same way, dropping the item becomes a defensible decision. On the loading alone, it is not.

## CFA: fit, then validity

Now hand the structure to the other 160 students. Specify which items load on which factor, fix the cross-loadings at zero, let the factors correlate, and let the fit indices judge the model.

No single index decides. χ² is sensitive to sample size and rejects small discrepancies in large samples, so it is usually reported with its degrees of freedom; χ²/df below about 3 is the rough marker. CFI and TLI should be .95 or above, RMSEA .06 or below, SRMR .08 or below.

The twelve-item model fails every one of those: χ²(51) = 164.38, <i>p</i> < .001, χ²/df = 3.22, CFI = .872, TLI = .834, RMSEA = .118, SRMR = .099. Drop item 7 and fit the eleven-item model, and it lands in acceptable territory: χ²(41) = 63.78, <i>p</i> = .013, χ²/df = 1.56, CFI = .969, TLI = .959, RMSEA = .059, SRMR = .071.

| Index | 12 items | 11 items (item 7 removed) |
| --- | --- | --- |
| χ² (df) | 164.38 (51) | 63.78 (41) |
| χ²/df | 3.22 | 1.56 |
| CFI | .872 | .969 |
| TLI | .834 | .959 |
| RMSEA | .118 | .059 |
| SRMR | .099 | .071 |

Fit is not the whole verdict. Convergent validity asks whether the items of one factor really measure the same thing: average variance extracted (AVE) of .50 or more, composite reliability (CR) of .70 or more. In the eleven-item model AVE runs from .51 to .63 and CR from .75 to .87. In the twelve-item model the control factor's AVE was .45, below the line, which is worth noticing: one ambiguous item pulled a factor-level statistic down with it.

| Factor | AVE | CR |
| --- | --- | --- |
| Concern | .63 | .87 |
| Control | .51 | .75 |
| Confidence | .55 | .82 |

Discriminant validity asks whether the factors are distinguishable from each other. The usual test compares the square root of each factor's AVE with its correlations with the other factors; the square root should be larger. Here the square roots run .71 to .80 and the factor correlations .31 to .49, so the condition holds.

An APA sentence for the final model reads: "The three-factor, eleven-item model showed acceptable fit, χ²(41) = 63.78, <i>p</i> = .013, CFI = .969, TLI = .959, RMSEA = .059, SRMR = .071. AVE ranged from .51 to .63 and CR from .75 to .87."

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-17-cfa.png" alt="Small multiples of CFI, TLI, RMSEA and SRMR for the 12-item and 11-item models against their cutoffs, plus bars of AVE and CR for concern, control and confidence, all above .50 and .70" width="2206" height="1081" loading="lazy">
</figure>

## Four traps

**Running EFA and CFA on the same rows.** The structure was fitted to those rows, so confirming it there is circular. Split the sample, or collect a second one.

**Reaching for varimax out of habit.** With correlated factors, an orthogonal rotation hides the correlation and then invites you to report independence you imposed. Start with an oblique rotation in social science.

**Dropping items on the loading alone.** A cross-loading or a low loading is a question, not a verdict: read the item, check the theory, and see whether the decision replicates. A better fit after deletion is not by itself a justification.

**Judging the model on one number.** χ² alone bends with sample size; CFI alone can pass a misspecified model. Report χ²/df, CFI, TLI, RMSEA and SRMR together, then the AVE and CR.

## The two sentences

EFA builds the structure; CFA asks whether that structure survives a different sample. Running both on one sample is not confirmation.

> **1.** In EFA, check KMO and Bartlett first, then choose the number of factors with the scree plot and parallel analysis rather than the eigenvalue-above-1 rule alone, and rotate obliquely when the factors are expected to correlate.
> **2.** In CFA, read χ²/df, CFI, TLI, RMSEA and SRMR together, then AVE ≥ .50 with CR ≥ .70 for convergent validity and √AVE above the factor correlations for discriminant validity. Explore and confirm on different samples.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/), and the map of which note to reopen is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Bartlett, M. S. (1951). The effect of standardization on a chi-square approximation in factor analysis. *Biometrika, 38*(3–4), 337–344. https://doi.org/<wbr>10.1093/<wbr>biomet/<wbr>38.3-4.337
- Browne, M. W., & Cudeck, R. (1993). Alternative ways of assessing model fit. In K. A. Bollen & J. S. Long (Eds.), *Testing structural equation models* (pp. 136–162). Sage.
- Costello, A. B., & Osborne, J. W. (2005). Best practices in exploratory factor analysis: Four recommendations for getting the most from your analysis. *Practical Assessment, Research, and Evaluation, 10*(7), 1–9. https://doi.org/<wbr>10.7275/<wbr>jyj1-4868
- Fabrigar, L. R., Wegener, D. T., MacCallum, R. C., & Strahan, E. J. (1999). Evaluating the use of exploratory factor analysis in psychological research. *Psychological Methods, 4*(3), 272–299. https://doi.org/<wbr>10.1037/<wbr>1082-989X.4.3.272
- Fornell, C., & Larcker, D. F. (1981). Evaluating structural equation models with unobservable variables and measurement error. *Journal of Marketing Research, 18*(1), 39–50. https://doi.org/<wbr>10.1177/<wbr>002224378101800104
- Hair, J. F., Black, W. C., Babin, B. J., & Anderson, R. E. (2019). *Multivariate data analysis* (8th ed.). Cengage.
- Horn, J. L. (1965). A rationale and test for the number of factors in factor analysis. *Psychometrika, 30*(2), 179–185. https://doi.org/<wbr>10.1007/<wbr>BF02289447
- Hu, L., & Bentler, P. M. (1999). Cutoff criteria for fit indexes in covariance structure analysis: Conventional criteria versus new alternatives. *Structural Equation Modeling, 6*(1), 1–55. https://doi.org/<wbr>10.1080/<wbr>10705519909540118
- Kaiser, H. F. (1974). An index of factorial simplicity. *Psychometrika, 39*(1), 31–36. https://doi.org/<wbr>10.1007/<wbr>BF02291575
