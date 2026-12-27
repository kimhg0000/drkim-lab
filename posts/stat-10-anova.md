---
title: "ANOVA: Three Groups, One Test"
slug: stat-10-anova
deck: "Run three t tests and the 5 percent you promised quietly becomes 14 percent. One F keeps the promise for the whole set."
category: statistics
date: 2026-12-10
image: assets/img/og-stat-10.png
hero: assets/img/fig-stat-10-family-wise-error.png
cover: assets/img/cover-stat-10.jpg
image_alt: "One path splitting into three routes, each ending in a snowball of a different size"
cover_alt: "One path splitting into three routes, each ending in a snowball of a different size"
tags: ANOVA, one-way ANOVA, post hoc, F test, eta squared, graduate statistics
---

Two groups is the easy case, and a lot of research does not stop there. A study comparing three versions of a learning strategy, or four year levels, or five feedback conditions, has more than one comparison to make, and the obvious move is to make them all with the tool from part 9.

The obvious move is also the one that gets flagged in review. Three groups means three pairwise t tests, four groups means six, and each of those tests carries its own 5 percent chance of a false positive. The tests do not know about each other, so the risk does not get shared. It accumulates.

## The arithmetic of running it three times

A single t test at α = .05 is a promise: in a world with no difference, you will claim one about 5 percent of the time. Run a second test on the same data and that second test makes the same promise independently. With three comparisons, the chance that at least one of them falsely rejects is 1 - .95<sup>3</sup> = 14.3 percent. With six comparisons, which is what four groups produce, it is 26.5 percent.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-10-family-wise-error.png" alt="Curve of the family-wise error rate rising from 5 percent for one test to 14.3 percent for three groups, 26.5 for four and 40.1 for five" width="1040" height="490" loading="lazy">
  <figcaption>The per-test error rate stays at 5 percent. The error rate for the set is what a reader is actually exposed to.</figcaption>
</figure>

This inflation is the reason a reviewer asks why you ran three t tests. It is not a stylistic preference. A paper that picks the one significant pair out of three unadjusted tests has roughly a 14 percent chance that the pair it reports is a false positive, and nothing in the results section lets a reader see that.

Analysis of variance solves it by changing the question. Instead of three separate null hypotheses, it tests one: all the group means are equal. One test, one 5 percent, no matter how many groups are in the design. Only if that single test rejects do you go looking for which pair differs, using a procedure that keeps the error rate under control while it searches.

> Three t tests open three doors at 5 percent each. One F opens a single door and then tells you which rooms are behind it, at a price the whole set can afford.

## F is a ratio of two spreads

The test statistic for ANOVA is F, and its structure mirrors the t test from part 9. A difference goes in the numerator, noise goes in the denominator. The difference is that both terms are now variances.

**Between-group variance** measures how far each group mean sits from the grand mean. If the three means are 70.9, 74.6, and 77.1, they are spread around 74.2, and that spread is the signal.

**Within-group variance** measures how far individual students sit from their own group's mean. It is the noise, the same noise the t test used, pooled across groups.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-10-f-ratio.png" alt="Left: three group means with within-group spread bars around a grand mean. Right: an F distribution whose tail beyond 3.10 is shaded, with the observed 5.38 marked and p = .006" width="1040" height="484" loading="lazy">
  <figcaption>Between is the spread of the three means around 74.2. Within is the spread of students inside each group, and F compares the two.</figcaption>
</figure>

If the null is true, both terms estimate the same thing, because any difference between the group means is just another sample of noise. F lands near 1. If the means really are far apart, the numerator grows and so does F.

The F distribution is one-sided. Small values sit near zero, where most of the probability lives, and large values stretch out into a long right tail. A value of 5.38 with 2 and 87 degrees of freedom has about 0.6 percent of the distribution to its right, which is the p value. The critical value at the 5 percent line is about 3.10, so anything above that rejects the null.

## Four designs, four names

The word ANOVA covers a family. The name changes with the number of independent variables and with whether the same people were measured more than once, and the degrees of freedom change with it.

| Design | When it is used | Degrees of freedom |
| --- | --- | --- |
| One-way | One independent variable with three or more levels, such as three versions of a strategy | (k - 1, N - k) |
| Two-way | Two independent variables, giving two main effects and one interaction | (a - 1) for each main effect, (a - 1)(b - 1) for the interaction, ab(n - 1) for error |
| Repeated measures | The same people measured at three or more time points | (time - 1, (n - 1)(time - 1)) |
| Mixed | One between-subjects factor and one within-subjects factor | A combination of the two rows above |

A paper that just says "ANOVA" is almost always reporting a one-way design. If there are two factors, say so, and report both main effects and the interaction, because a significant interaction means the effect of one factor depends on the level of the other, and that is usually the interesting finding.

Repeated measures is the design with the most moving parts. Measuring the same person four times removes individual differences from the error term, which raises power, but it also creates correlations between the time points. The assumption that those correlations are roughly equal is called sphericity, and most software prints a correction for it. If the correction is applied, report which one.

## Choosing a post hoc

A significant F says the means are not all equal. It does not say which pair differs, and with four groups there are six pairs to consider. The post hoc procedures differ in how conservative they are and in which assumptions they need.

| Procedure | Equal variances | When it fits |
| --- | --- | --- |
| Tukey HSD | Required | All pairwise comparisons. The default when there is no special reason to choose otherwise. |
| Scheffé | Required | Complex contrasts that pool groups. Very conservative, so power is low for simple pairs. |
| Bonferroni | Required | A small number of planned pairs, and a calculation a reader can check by hand. |
| Games-Howell | Not required | Unequal variances and unequal group sizes. The post hoc partner of Welch. |
| Dunnett | Required | Many groups compared against a single control, which is a common trial design. |

The choice comes down to two questions. Do the variances look equal? How many pairs are you comparing? Tukey for equal variances and all pairs, Bonferroni when the pairs are few, Games-Howell when the variances are not equal, Dunnett when there is one control.

Report every pair you tested, not only the significant ones. A table of adjusted p values and confidence intervals for all pairs is short, and it lets a reader see that the non-significant comparisons were run rather than dropped.

## A worked example

Ninety students are randomly assigned to one of three learning conditions, 30 per group. The outcome is a 100-point achievement test.

The three means are 70.9 for lecture, 74.6 for cooperative learning, and 77.1 for self-regulated study. The grand mean is 74.2. The between-group sum of squares is 583.80, the within-group sum of squares is 4,724.97, and dividing each by its degrees of freedom gives mean squares of 291.90 and 54.31.

F is 291.90 / 54.31 = 5.38, with 2 and 87 degrees of freedom, and p = .006. The sentence in the results section reads:

> The three conditions differed significantly in achievement, <i>F</i>(2, 87) = 5.38, <i>p</i> = .006, η² = .11.

The η² is the proportion of total variation accounted for by the group differences, 583.80 divided by 5,308.77. The usual anchors are .01 for a small effect, .06 for a medium one, and .14 or more for a large one, so .11 sits in the middle range.

The test does not say which pair differs. A Bonferroni adjustment over the three pairs shows that self-regulated study beat lecture by 6.20 points, adjusted <i>p</i> = .005, 95% CI [2.42, 9.98]. The 3.70-point gap between lecture and cooperative learning was not significant after adjustment, adjusted <i>p</i> = .165. The third pair, cooperative against self-regulated, differed by 2.50 points, adjusted <i>p</i> = .58, and did not reach significance either.

::: note The four things a reviewer checks
**Levene's test.** If the variances differ, switch to Welch's ANOVA and Games-Howell, and say that you did.

**Unequal group sizes.** With very different n, the sums of squares depend on whether the model is built sequentially (Type I) or with every other effect held constant (Type II and Type III), and the three can give different answers. SPSS reports Type III by default; R's `aov()` computes Type I unless you reach for a different package. Whichever ran, the output should say so.

**An effect size.** F and p both improve with sample size. η² or partial η² tells a reader how large the group differences are, and .11 is a different story from .01.

**The full set of comparisons.** Report every pair, including the ones that did not reach significance. A post hoc table with two rows out of three looks like a selection.
:::

## The short version

> **1.** Three t tests raise the chance of at least one false positive to 14.3 percent. ANOVA tests one null for the whole set, so the error rate stays at 5 percent however many groups are involved.
>
> **2.** A significant F only says the means are not all equal. A post hoc finds the pair, and the choice of post hoc follows the variances and the number of comparisons.

The next note puts the two procedures side by side, and shows that one is the square of the other:
[the same test in two costumes]({{ROOT}}posts/stat-11-t-test-vs-anova/).

How to write the result in APA 7: [the sentence, the table and the errors to avoid]({{ROOT}}posts/apa-7-report-t-test-anova-regression/).

## Sources

- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test instead of Student's t-test. *International Review of Social Psychology, 30*(1), 92-101. https://doi.org/10.5334/irsp.82
- Lakens, D. (2013). Calculating and reporting effect sizes to facilitate cumulative science: A practical primer for t-tests and ANOVAs. *Frontiers in Psychology, 4*, 863. https://doi.org/10.3389/fpsyg.2013.00863
