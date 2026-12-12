---
title: "t Test or ANOVA: The Same Test in Two Costumes"
slug: stat-11-t-test-vs-anova
deck: "Two groups through ANOVA is a t test squared. The p value does not move, the power does not move, and the only thing that changed is the name."
category: statistics
date: 2026-12-11
image: assets/img/og-stat-11.png
hero: assets/img/fig-stat-11-choose-a-test.png
cover: assets/img/cover-stat-11.png
image_alt: "Title card: t test or ANOVA, the same test twice"
cover_alt: "Cover: t test or ANOVA, part 11 of 12. A four-card decision flow."
tags: t test, ANOVA, F test, ANCOVA, effect size, choosing a statistical test
---

Part 9 covered the t test and part 10 covered ANOVA. Learned separately, they leave a gap that shows up at the worst moment, when the data are in hand and the analysis has to be chosen. Three groups, and the half-memory that running three t tests is wrong. Two groups, and the worry that a t test is too simple for a thesis committee.

Both worries come from the same place. The two procedures are one procedure with different reach. Once you see the shared structure, the choice takes about ten seconds.

## One question, two ranges

Both tests ask whether the differences between group means are larger than the differences you would expect from sampling alone. Both build a ratio with the signal on top and the noise underneath. Both reject when that ratio lands far enough into a tail.

What changes is how many groups sit in the numerator. Two groups give t. Three or more give F.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-11-choose-a-test.png" alt="Decision flow for choosing a test: two groups and independent gives a t test, the same people twice gives a paired test, three or more groups gives ANOVA, and a covariate leads to ANCOVA" width="1040" height="627" loading="lazy">
  <figcaption>Two questions decide almost every case: how many groups, and whether the same person appears in more than one of them.</figcaption>
</figure>

The degrees of freedom follow the same split. A t test has one, usually N - 2. An F test has two, one for the numerator and one for the denominator, because F is a ratio of two variances and each variance needs its own count.

ANOVA exists because of the problem in part 10: repeated t tests let the Type I error rate climb. One F, one null, one 5 percent line. For three groups that is the entire argument, and it is sufficient.

## The same table, different symbols

| | t test, two groups | ANOVA, three or more |
| --- | --- | --- |
| Test statistic | t | F |
| Degrees of freedom | One, usually N - 2 | (groups - 1, N - groups) |
| Null hypothesis | The two means are equal | All the means are equal |
| What follows a significant result | Interpretation | A post hoc that finds the pair |
| Effect size | d | η² or partial η² |
| Repeated measures | Paired t test | Repeated-measures ANOVA |
| Unequal variances | Welch t test | Welch ANOVA plus Games-Howell |

The two rows worth memorising are the effect size and the unequal-variance workaround. The rest is vocabulary that follows from the design.

| Your data | The analysis | Why |
| --- | --- | --- |
| Two independent groups | Independent-samples t test | Simplest, and no power is lost |
| Two measurements on the same people | Paired t test | Removes individual differences from the error term |
| Three or more independent groups | One-way ANOVA | One test, error rate held at 5 percent |
| Three or more time points | Repeated-measures ANOVA | Same people, and sphericity has to be checked |
| Two groups with unequal variances | Welch t test | Does not pool the variances |
| Three or more groups with unequal variances | Welch ANOVA and Games-Howell | The matching pair for the case above |
| A pretest score to hold constant | ANCOVA | Separates the covariate's effect from the group effect |

## Same data, different name

Here is the part that usually ends the confusion. Take two groups and run both procedures. The p values are identical to three decimals, because the tests are the same test.

An online course compares immediate feedback against no feedback, 32 students in each condition, on a 20-point quiz. The immediate-feedback group averages 15.4 points (SD 3.2), the other 13.4 (SD 3.2).

The independent-samples t test gives <i>t</i>(62) = 2.50, <i>p</i> = .015, with a mean difference of 2.0 points, a 95% confidence interval of [0.40, 3.60], and <i>d</i> = 0.63.

A one-way ANOVA on the same 64 students gives <i>F</i>(1, 62) = 6.25, <i>p</i> = .015, η² = .092.

Square 2.50 and you get 6.25. The degrees of freedom changed shape, from 62 to (1, 62), and nothing else moved.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-11-f-equals-t2.png" alt="Two results tables side by side: t(62) = 2.50 with p = .015 and d = 0.63, and F(1, 62) = 6.25 with p = .015 and eta squared = .092, with 2.50 squared equals 6.25 between them" width="1040" height="509" loading="lazy">
  <figcaption>One data set, two outputs. F is the t with the sign removed, and the p value is the same in both tables.</figcaption>
</figure>

The reason is in the definitions. With two groups, the between-group variance is proportional to the squared difference between the two means, and the within-group variance is the noise. So F is t with the sign dropped: t². A negative t, which only means the second group was higher, becomes a positive F, and the direction comes back from the group means in the descriptive table.

The effect size converts the same way. For two groups, η² = t² / (t² + df). Here 6.25 / 68.25 = .092, which is the same distance as d = 0.63 measured on a different scale. Whether a paper reports d or η² is a matter of field convention, and a single paper should pick one and stay with it.

The paired case behaves identically. Twenty-five students improve from 12.8 to 14.3, with a standard deviation of change of 2.5: <i>t</i>(24) = 3.00, <i>p</i> = .006. A repeated-measures ANOVA on the same data returns <i>F</i>(1, 24) = 9.00, <i>p</i> = .006, which is 3.00 squared.

> F = t². With two groups the tests are identical, the p values are identical, and the power is identical. The only freedom the choice gives you is the freedom to label the result.

## Four traps

**A significant F with no post hoc.** "The three groups differed, <i>F</i>(2, 87) = 5.38, <i>p</i> = .006" is half a result. The reader knows the means are not all equal and nothing more. Either add the post hoc or say explicitly that pairwise comparisons were not part of the plan.

**Three t tests instead of one F.** This is the error the previous post was about. Three groups, three tests, an error rate of 14.3 percent, and no adjustment in sight.

**ANOVA on two groups with a post hoc attached.** Two groups produce one pair, so the post hoc has nothing to find. Software will happily run Tukey on a two-group design and print a table with one row. It is harmless and it looks like a misunderstanding of the analysis.

**A missing covariate.** If the two groups differed on a pretest, comparing only the post-test scores leaves the group difference and the baseline difference tangled together. An ANCOVA with the pretest as a covariate separates them. The rule of thumb is to write down what has to be held constant before choosing the test, because the answer usually names the test.

::: note The choice in four lines
How many groups? Two means a t test, three or more means ANOVA.

Is the same person measured twice? Then it is a paired t test or a repeated-measures ANOVA.

Are the variances unequal? Then it is Welch, plus Games-Howell if there are three or more groups.

Is there something to hold constant? Then it is ANCOVA, whatever the group count.
:::

## The short version

> **1.** Two groups call for a t test, three or more call for ANOVA, and with two groups F is exactly t squared, so the two procedures give the same p value and the same power.
>
> **2.** A significant F needs a post hoc to name the pair, and a pretest that has to be held constant turns either analysis into an ANCOVA.

The next note moves from groups to a slope, where the question becomes how much one variable moves when another moves by one:
[one hour, 2.40 points]({{ROOT}}posts/stat-12-simple-linear-regression/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test instead of Student's t-test. *International Review of Social Psychology, 30*(1), 92-101. https://doi.org/10.5334/irsp.82
- Rutherford, A. (2011). *ANOVA and ANCOVA: A GLM approach* (2nd ed.). Wiley.
