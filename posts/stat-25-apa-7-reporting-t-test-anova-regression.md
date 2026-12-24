---
title: "How to Report t-test, ANOVA, and Regression in APA 7th Edition (With Copy-Ready Tables)"
slug: apa-7-report-t-test-anova-regression
deck: "A result sentence has four parts: the test statistic with its degrees of freedom, the exact p value, an effect size, and usually a confidence interval. This is the sentence, the table and the errors to avoid for t tests, ANOVA and regression in APA 7th edition."
category: statistics
date: 2026-12-24
image: assets/img/og-apa-report.png
cover: assets/img/cover-apa-report.png
cover_alt: "An APA 7 table titled Multiple Regression Predicting Career Preparation, with columns for B, SE B, beta, t, p and 95% CI"
image_alt: "An APA 7 table titled Multiple Regression Predicting Career Preparation, with columns for B, SE B, beta, t, p and 95% CI"
tags: APA 7, APA style, t test, ANOVA, regression, statistics reporting, research tables, graduate school
---

A results section is read with a pencil in hand. The reader is checking whether the number in the sentence can be found in the output, whether the test matches the design, and whether the size of the finding is visible without a calculator. APA 7 is mostly a set of conventions that make those checks fast.

This guide gives the sentence and the table for the three tests a social-science thesis uses most: the t test, analysis of variance and regression. Checked against the *Publication Manual of the American Psychological Association* (7th ed.), the APA Style sample tables and the Numbers and Statistics Guide. The independent t test, paired t test and one-way ANOVA examples match [Part 9]({{ROOT}}posts/stat-09-t-tests/) and [Part 10]({{ROOT}}posts/stat-10-anova/); the simple regression matches [Part 12]({{ROOT}}posts/stat-12-simple-linear-regression/). The multiple-regression example is illustrative.

## The four parts of a result

Almost every inferential result has the same shape: a test statistic with its degrees of freedom, an exact p value, an effect size, and an interval that shows the precision of the estimate. The order is a convention; the presence of each part is not.

<figure>
  <img src="{{ROOT}}assets/img/fig-apa-sentence.png" alt="An APA 7 t test result broken into four parts: t(48) = 2.45, p = .018, d = 0.69 and 95% CI [1.05, 10.55], each with a label explaining the format" width="1040" height="470" loading="lazy">
  <figcaption>The last clause of a result sentence, and the job of each part.</figcaption>
</figure>

| Test | What the sentence looks like |
| --- | --- |
| Independent t | *t*(48) = 2.45, *p* = .018, *d* = 0.69, 95% CI [1.05, 10.55] |
| Paired t | *t*(23) = 3.14, *p* = .005, *d*<sub>z</sub> = 0.64, 95% CI [2.02, 9.78] |
| One-way ANOVA | *F*(2, 87) = 5.38, *p* = .006, η² = .11 |
| Regression, model | *R*² = .38, *F*(3, 176) = 35.95, *p* < .001 |
| Regression, coefficient | *B* = 6.45, *SE* = 0.66, β = .59, *t*(176) = 9.80, *p* < .001, 95% CI [5.15, 7.75] |

A p value on its own is not a result. It says how surprising the data would be if there were no effect; it says nothing about whether the effect is large enough to matter. A t test reports *d*, ANOVA reports η² or partial η², and regression reports the coefficients with their interval.

## The formatting rules that get marked

**Italicise Latin statistical letters; leave Greek letters upright.** *M*, *SD*, *t*, *F*, *p*, *d*, *r*, *R*², *N*, *n*, *B*, *SE* and *df* are italic. α, β, η² and χ² are Greek and stay upright. So: *t*(48) = 2.45, *p* = .018, η² = .11, β = .59.

**Keep the leading zero only when the statistic can exceed 1.** Keep it for *M*, *SD*, *t*, *F*, *B*, *SE*, *d* and confidence limits: *d* = 0.69, *M* = 78.40. Drop it for values that cannot exceed 1: *p* = .018, *r* = .42, *R*² = .38, η² = .11. β is a grey case: it is standardised, can exceed 1 in theory, and is often printed without a zero like *r*. Check the journal's style and be consistent within the paper.

**Two decimals for most statistics; three for p.** Report *t*, *F*, *M*, *SD*, *B*, *SE* and *d* to two decimals. Report *p* to three decimals, or two if the journal prefers; never write *p* = .000. Below .001, write *p* < .001. Means from an integer scale (a 1 to 5 questionnaire) may be reported to one decimal.

**Spaces and minus signs.** Put a space around = and <, and after each comma in an interval: *t*(48) = 2.45, 95% CI [1.05, 10.55]. Use the minus sign (−), with a space before it and none after: *t*(176) = −3.87, *B* = −2.23.

**Do not define statistical symbols.** *M*, *SD*, *t*, *F*, *p*, *df*, *N*, *n* and *OR* are not abbreviations to be spelled out. Do define CI, ANOVA and other abbreviations in a table note or at first use in the text.

**Do not repeat the same numbers in text and table.** A table carries the numbers; the text says what they mean. If you report the statistics in the text, point to the table for the rest.

**"Significant" means one thing.** It describes a test against a threshold, not a large or important result. Do not write "highly significant" or "marginally significant"; report the exact p. A non-significant result is "did not differ significantly", not "no difference was found" and never "proved no difference".

<figure>
  <img src="{{ROOT}}assets/img/fig-apa-fixes.png" alt="Six common corrections: p = 0.018 to p = .018, p = .000 to p less than .001, missing degrees of freedom and effect sizes added to t, F and regression results" width="1040" height="500" loading="lazy">
  <figcaption>What software prints, and what the sentence needs.</figcaption>
</figure>

## t tests

Report the mean, standard deviation and n for each group, then the test, the exact p, and Cohen's d. Add the mean difference with its 95% confidence interval.

**Independent samples.** Twenty-five students in a learning-strategies programme and 25 in a comparison group took a 100-point test.

> Students in the programme (*M* = 78.40, *SD* = 8.60, *n* = 25) scored higher than the comparison group (*M* = 72.60, *SD* = 8.10, *n* = 25), *t*(48) = 2.45, *p* = .018, *d* = 0.69, 95% CI [1.05, 10.55].

The 48 is 25 + 25 − 2. The mean difference is 5.80 points; the interval is for that difference. *d* = 0.69 is a medium-to-large effect by Cohen's anchors (0.20 small, 0.50 medium, 0.80 large).

**Paired samples.** Twenty-four people were measured before and after counselling. Report the two means and SDs, not the difference alone, and use *d*<sub>z</sub>, the mean change divided by the SD of the change.

> Depression scores fell from pre-test (*M* = 70.10, *SD* = 11.40) to post-test (*M* = 64.20, *SD* = 10.80), *t*(23) = 3.14, *p* = .005, *d*<sub>z</sub> = 0.64, 95% CI [2.02, 9.78].

**Welch's t.** When the group variances are unequal, use Welch's test; the degrees of freedom are usually not a whole number. Name the test and report the decimal df: *t*(41.32) = 2.41, *p* = .021, *d* = 0.68.

**One sample.** The sample is compared with a fixed value, not another group.

> The class average (*M* = 52.40, *SD* = 9.10, *n* = 30) did not differ significantly from the national mean of 50, *t*(29) = 1.44, *p* = .159, *d* = 0.26, 95% CI [49.00, 55.80].

**Table 1.** *Independent-Samples t Test: Achievement by Group*

| Group | *M* (*SD*) | *t*(48) | *p* | *d* |
| --- | --- | --- | --- | --- |
| Program | 78.40 (8.60) | 2.45 | .018 | 0.69 |
| Control | 72.60 (8.10) | | | |

*Note.* *N* = 50 (*n* = 25 per group). Program = learning-strategies programme; Control = comparison group. Mean difference = 5.80, 95% CI [1.05, 10.55]. *d* = Cohen's *d*.

In Word: type the table number in bold on one line, the title in italic title case on the next, and keep only horizontal borders at the top, under the headings and at the bottom. Select the table above and paste it into Word to start from a Word table; the numbers are text, not an image.

## ANOVA

Report the mean, SD and n for every group, then *F* with both degrees of freedom, the exact p, and η² (or partial η²). A significant *F* says only that the means differ somewhere; report the post hoc comparisons next, including the ones that did not reach significance.

**One-way ANOVA.** Ninety students were assigned to three learning conditions, 30 per group.

> The three conditions differed significantly in achievement, *F*(2, 87) = 5.38, *p* = .006, η² = .11. A Bonferroni post hoc test showed that self-regulated study scored higher than lecture, mean difference = 6.20, adjusted *p* = .005, 95% CI [2.42, 9.98]. The other two pairs did not differ significantly (adjusted *p*s = .165 and .58).

η² = .11 is the share of the total variance explained by group membership; the usual anchors are .01 small, .06 medium and .14 large. If Levene's test shows unequal variances, run Welch's ANOVA and Games-Howell, and say that you did.

**Two-way ANOVA.** Report both main effects and the interaction, each with df, p and partial η². An interaction that is not significant is still reported.

> A two-way ANOVA showed a main effect of condition, *F*(1, 116) = 6.42, *p* = .013, partial η² = .05, and a main effect of year, *F*(2, 116) = 3.71, *p* = .027, partial η² = .06. The Condition × Year interaction was not significant, *F*(2, 116) = 1.84, *p* = .163, partial η² = .03.

**Repeated measures.** Name the correction if sphericity was violated and report the corrected df: *F*(1.87, 109.84) = 8.41, *p* < .001, partial η² = .13, Greenhouse-Geisser corrected.

**Table 2.** *One-Way ANOVA: Achievement by Learning Condition*

| Condition | *M* (*SD*) | *F*(2, 87) | *p* | η² |
| --- | --- | --- | --- | --- |
| Lecture | 70.90 (7.37) | 5.38 | .006 | .11 |
| Co-op | 74.60 (7.37) | | | |
| Self-study | 77.10 (7.37) | | | |

*Note.* *N* = 90 (*n* = 30 per group). Co-op = cooperative learning. η² = eta squared.

**Table 3.** *Bonferroni Post Hoc Comparisons for Achievement*

| Comparison | Mean difference | Adjusted *p* |
| --- | --- | --- |
| Self-study − Lecture | 6.20 | .005 |
| Co-op − Lecture | 3.70 | .165 |
| Self-study − Co-op | 2.50 | .580 |

*Note.* Co-op = cooperative learning. Mean differences in achievement points. For the significant comparison, 95% CI [2.42, 9.98]. *p* values adjusted for three comparisons.

## Regression

A regression is reported in two sentences: one for the model and one for each coefficient. The model sentence gives *R*², *F* with its two df, and p. The coefficient sentence gives *B*, *SE*, β, *t*, p and the 95% confidence interval for *B*. In a multiple regression, report adjusted *R*² alongside *R*².

**Simple regression.** Forty students reported weekly self-study hours and took a 100-point test.

> Simple linear regression showed that self-study hours significantly predicted achievement, *F*(1, 38) = 25.69, *p* < .001, *R*² = .40. Each additional hour of self-study was associated with a 2.40-point increase in achievement, *B* = 2.40, *SE* = 0.47, β = .64, *t*(38) = 5.07, *p* < .001, 95% CI [1.44, 3.36].

**Multiple regression.** The illustrative example has 180 university students and three predictors.

> The model explained 38% of the variance in career preparation, *R*² = .38, adjusted *R*² = .37, *F*(3, 176) = 35.95, *p* < .001. Career decision self-efficacy positively predicted career preparation, *B* = 6.45, *SE* = 0.66, β = .59, *t*(176) = 9.80, *p* < .001, 95% CI [5.15, 7.75]. Perceived barriers negatively predicted it, *B* = −2.23, *SE* = 0.58, β = −.23, *t*(176) = −3.87, *p* < .001, 95% CI [−3.37, −1.09]. Study year was also associated with career preparation, *B* = 1.30, *SE* = 0.40, β = .20, *t*(176) = 3.27, *p* = .001, 95% CI [0.52, 2.09].

The verb is "predicted" or "was associated with". "Increased", "caused" and "led to" need a design that can carry them; a cross-sectional survey cannot.

**Table 4.** *Multiple Regression Predicting Career Preparation*

| Statistic | Self-efficacy | Barriers | Study year |
| --- | --- | --- | --- |
| *B* | 6.45 | −2.23 | 1.30 |
| *SE B* | 0.66 | 0.58 | 0.40 |
| β | .59 | −.23 | .20 |
| *t* | 9.80 | −3.87 | 3.27 |
| *p* | <.001 | <.001 | .001 |
| 95% CI | [5.15, 7.75] | [−3.37, −1.09] | [0.52, 2.09] |

*Note.* *N* = 180. *R*² = .38, adjusted *R*² = .37, *F*(3, 176) = 35.95, *p* < .001. Constant: *B* = 8.80, *SE* = 3.00, *t*(176) = 2.94, *p* = .004, 95% CI [2.89, 14.71]. CI = confidence interval.

The table is laid out with statistics in rows so it fits a phone screen. In a manuscript, the more common layout is one row per predictor with columns *B*, *SE B*, β, *t*, *p* and 95% CI; the numbers are the same.

For hierarchical regression, add a row group for each block and report what the block added: Δ*R*² = .09, Δ*F*(3, 175) = 8.12, *p* < .001. For logistic regression, report *B*, *SE*, Wald χ², p, the odds ratio and the 95% CI for the odds ratio.

## How to format the table in APA 7

1. **Number** every table in the order it is mentioned, in bold: **Table 1**. Refer to it in the text as "Table 1", not "the table below".
2. **Title** on the next line in italic title case: *Independent-Samples t Test: Achievement by Group*.
3. **Borders**: a line at the top, a line under the column headings, and a line at the bottom. No vertical lines, no boxes around cells, no shading.
4. **Headings** centred and in sentence case; the leftmost (stub) column left-aligned. Italicise statistical symbols in the heading (*M*, *SD*, *t*, *p*).
5. **Notes** below the table in order: a general note beginning with italic *Note.* (defines abbreviations, gives N), then specific notes marked with superscript lowercase letters <sup>a</sup>, <sup>b</sup>, then a probability note such as * p < .05. ** p < .01. *** p < .001.
6. **One decimal on integer scales**; two decimals elsewhere; p to three. Keep the same number of decimals down a column.

APA also allows the exact p values in a table rather than asterisks. Pick one method for the whole paper; exact p values carry more information.

## Ten checks before you submit

1. Does every *t* and *F* carry its degrees of freedom in parentheses?
2. Is every p value exact, with no leading zero, and written *p* < .001 when smaller?
3. Is there an effect size for every test?
4. Is there a 95% CI for the main estimate or mean difference?
5. Does every group have its *M*, *SD* and *n*?
6. Are Latin statistical letters italic and Greek letters upright?
7. Are the same statistics absent from either the text or the table?
8. Is the table number bold, the title italic title case, and the table free of vertical lines?
9. Did a non-significant result get "did not differ significantly" rather than "no difference"?
10. Is every causal verb earned by the design?

## FAQ

**Do I need to report effect sizes and confidence intervals?** APA 7 asks for effect sizes, and the Journal Article Reporting Standards ask for confidence intervals around primary estimates. Many journals enforce both. Report *d* for t tests, η² or partial η² for ANOVA, and *B* with a 95% CI for regression.

**Should I report exact p values or p < .05?** Report the exact value to two or three decimals: *p* = .018. Below .001, write *p* < .001. Reserve a threshold such as *p* < .05 for a probability note in a table or for a pre-registered decision rule.

**How many decimal places?** Two for *t*, *F*, *M*, *SD*, *B*, *SE*, *d* and correlations; three for *p*; one decimal for means on integer scales if the journal prefers. Round once, at the end, and keep the same decimals down a column.

**How do I report a non-significant result?** "The groups did not differ significantly, *t*(48) = 1.12, *p* = .268, *d* = 0.32." Do not write "there was no difference" or "the null was proved". A non-significant test is not evidence of no effect.

**Welch's t test: what changes?** The df may be a decimal, the test is named in the sentence, and *d* and the CI follow as usual: *t*(41.32) = 2.41, *p* = .021, *d* = 0.68. Do not round the df to a whole number.

**η² or partial η² for ANOVA?** Use η² for a one-way ANOVA; use partial η² when there is more than one factor or repeated measures, and say which one you used. Report the effect size with at least two decimals.

**Should I report both the F and the t for one predictor?** No. In a simple regression with one predictor, *F* = *t*², so they are the same test. Report one: the model sentence uses *F*, the coefficient sentence uses *t*.

**Do I need a table as well as a sentence?** Not always. A result can live in the text alone. If you use a table, put the numbers there and use the text to interpret them; do not repeat the same statistics in both.

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- American Psychological Association. [Sample tables](https://apastyle.apa.org/style-grammar-guidelines/tables-figures/sample-tables), [Table setup](https://apastyle.apa.org/style-grammar-guidelines/tables-figures/tables) and [Numbers and Statistics Guide](https://apastyle.apa.org/instructional-aids/numbers-statistics-guide.pdf). APA Style.
- Appelbaum, M., Cooper, H., Kline, R. B., Mayo-Wilson, E., Nezu, A. M., & Rao, S. M. (2018). Journal article reporting standards for quantitative research in psychology: The APA Publications and Communications Board task force report. *American Psychologist, 73*(1), 3-25. https://doi.org/10.1037/amp0000191
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Lakens, D. (2013). Calculating and reporting effect sizes to facilitate cumulative science: A practical primer for t-tests and ANOVAs. *Frontiers in Psychology, 4*, 863. https://doi.org/10.3389/fpsyg.2013.00863
- The statistics series on this site: [Part 9: t tests]({{ROOT}}posts/stat-09-t-tests/), [Part 10: ANOVA]({{ROOT}}posts/stat-10-anova/), [Part 12: simple regression]({{ROOT}}posts/stat-12-simple-linear-regression/), [Part 13: regression types]({{ROOT}}posts/stat-13-regression-types/), [Part 14: choosing an analysis]({{ROOT}}posts/stat-14-choosing-an-analysis/).

::: source Figures
The tables, the sentence diagram and the two figures were drawn for this note. The data are illustrative and follow the examples in Parts 9, 10 and 12.
:::
