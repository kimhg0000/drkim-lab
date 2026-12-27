---
title: "t Tests: Two Means, One Ratio"
slug: stat-09-t-tests
deck: "A t test does not ask whether two means differ. It asks how far apart they are, measured in the noise of the sample that produced them."
category: statistics
date: 2026-12-09
image: assets/img/og-stat-09.png
hero: assets/img/fig-stat-09-signal-noise.png
cover: assets/img/cover-stat-09.jpg
image_alt: "Two hand-drawn distribution curves overlapping above a scatter of ink dots"
cover_alt: "Two hand-drawn distribution curves overlapping above a scatter of ink dots"
tags: t test, independent samples, paired samples, Welch test, effect size, APA results
---

A paper often reports that the experimental group scored higher than the control group. That is not a result. It is a description of two numbers. The question a reader will ask is whether a gap that size could have happened anyway, in a study this small, with students this variable.

The t test is the smallest tool that answers that question. It takes the gap between two means and divides it by the amount that gap would move around if you ran the study again. What comes out is a signal-to-noise ratio, and everything else in the output follows from it.

## The ratio is the test

The numerator is the difference between the two means. The denominator is the standard error of that difference, which grows when the data are spread out and shrinks when the sample gets larger.

Five points between two groups is not a finding. Five points against a standard error of 1.25 is a finding, because a gap that large is unlikely to appear by accident. Five points against a standard error of 4.1 is not, because the same gap is well within the range that sampling alone produces.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-09-signal-noise.png" alt="Two panels with the same five-point gap: narrow distributions giving t = 4.02, and wide distributions giving t = 1.23" width="1040" height="490" loading="lazy">
  <figcaption>Same gap, same group sizes, different spread. Only the denominator changed, and it changed the conclusion.</figcaption>
</figure>

The standard error for two independent groups is built from each group's variance divided by its sample size, added together and square-rooted. The default version pools the two variances into a single estimate, which assumes they are roughly equal. Whether that assumption holds is a separate question, and the next section comes back to it.

Once you have t, the p value follows the way it did in part 8. A large t sits far into the tail of the t distribution, where values are rare under the null, so the p value is small. Nothing new is happening at this step. It is the same distance-and-tail logic, with the distance measured in standard errors.

> The question is never how many points separate the groups. It is how many standard errors separate them, and a one-point gap from a very quiet sample can be more convincing than a ten-point gap from a noisy one.

## Independent or paired

Two groups is a description of the data, not of the design. The same phrase covers two situations that need different tests.

**Independent samples** compare different people. A treatment group against a control group, one department against another, students who chose the elective against students who did not. Each person appears in one group only, and the degrees of freedom are n<sub>1</sub> + n<sub>2</sub> - 2.

**Paired samples** compare the same people twice, or matched pairs. Depression scores before and after counselling, twins, a husband and wife. The test first computes a difference score for each pair, then asks whether the average of those differences is zero. The degrees of freedom are the number of pairs minus one.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-09-paired-slopegraph.png" alt="Slopegraph of 24 participants' depression scores before and after counselling, one line per person, with the mean falling from 70.1 to 64.2" width="1040" height="550" loading="lazy">
  <figcaption>Twenty-four people, one line each. The paired test reads the thick line, and it can do that only because each thin line joins a person to themselves.</figcaption>
</figure>

There is also a **one-sample** test, for a single mean against a fixed value: whether the average of your 30 students differs from the national average of 50.

The reason the distinction matters is that people in a pair resemble each other. Their pre-score already tells you something about their post-score, so the difference between the two carries less noise than a difference between two strangers. Analyse paired data as if the groups were independent, and the error term grows, t shrinks, and a real effect can disappear. The reverse mistake, treating independent groups as paired, is usually caught by the software, which will not accept unequal group sizes.

## Three things reviewers ask

**Did you check the variances?** The default independent-samples t test assumes equal variances. When that assumption fails, and especially when the group sizes differ, the Type I error rate drifts away from the nominal 5 percent. Most software prints Levene's test alongside the t test. If Levene is significant, read the Welch row, which does not pool the variances and uses an approximate, fractional degrees of freedom.

A growing number of methodologists argue for skipping the check and using Welch by default. Delacre, Lakens, and Leys (2017) showed that Welch performs almost as well when variances are equal and better when they are not, so the choice costs little and protects against a common problem. Either way, say which one you ran.

**Is the sample large enough, and how is it shaped?** The t test assumes each group's data come from a roughly normal distribution. With 30 or more per group the central limit theorem covers a lot of sins, but with small, skewed samples it does not. If your outcome is a count with a floor at zero, or a reaction time with a long right tail, consider a Mann-Whitney U test or a bootstrap interval and report that choice.

**What happened to the effect size?** t grows with the sample, so a large study can produce a large t from a trivial gap. Report Cohen's d for independent samples, or d<sub>z</sub> for paired data, together with the means and standard deviations. A reader who has the means, the standard deviations, and d can reconstruct the whole result.

## Reading the line

An independent-samples result usually appears as one sentence:

> Students in the learning-strategies programme (<i>M</i> = 78.4, <i>SD</i> = 8.6) scored significantly higher than students in the comparison group (<i>M</i> = 72.6, <i>SD</i> = 8.1), <i>t</i>(48) = 2.45, <i>p</i> = .018, <i>d</i> = 0.69.

The 48 is the degrees of freedom, 25 + 25 - 2. The 2.45 is the gap divided by its standard error. The p value says a gap this large would appear about 1.8 times in a hundred samples if there were no difference. The d says the two means sit about 0.69 pooled standard deviations apart.

The paired version reports the change, not the two levels:

> Depression scores fell from pre-test (<i>M</i> = 70.1, <i>SD</i> = 11.4) to post-test (<i>M</i> = 64.2, <i>SD</i> = 10.8), <i>t</i>(23) = 3.14, <i>p</i> = .005, <i>d</i><sub>z</sub> = 0.64.

Here the difference scores averaged 5.9 points with a standard deviation of 9.2, across 24 participants, so the degrees of freedom are 23. The effect size for paired data divides the mean change by the standard deviation of the change, which is why it is written d<sub>z</sub> and why it is not comparable to an independent-samples d without care.

| | Independent samples | Paired samples |
| --- | --- | --- |
| Who is compared | Two separate groups, such as treatment and control | The same people before and after, or matched pairs |
| Null hypothesis | The two means are equal | The mean change is zero |
| Degrees of freedom | n<sub>1</sub> + n<sub>2</sub> - 2, or an approximate value for Welch | Number of pairs minus one |
| APA example | <i>t</i>(48) = 2.45, <i>p</i> = .018, <i>d</i> = 0.69 | <i>t</i>(23) = 3.14, <i>p</i> = .005, <i>d</i><sub>z</sub> = 0.64 |
| Common mistake | Analysing matched data as independent | Analysing pre and post as two independent groups, and losing the power the pairing bought |

A table with <i>p</i> = .000 is a typo or an old template. Report <i>p</i> < .001 instead, because a p value cannot reach zero.

::: note Two checks before you trust a t test
First, look at the group sizes. If one group is more than twice the size of the other, the equal-variance assumption matters more, and Welch is the safer default.

Second, look at the outcome's range. A score with a hard ceiling, or a count with a floor at zero, will often have a skewed distribution and unequal variances at the same time. That is the case where a reviewer will ask about your choice of test, and the case where a bootstrap interval is easy to defend.
:::

## The short version

> **1.** t is the gap between two means divided by the standard error of that gap. A larger gap and a quieter sample both push t up, and the p value follows the same tail logic as any other test.
>
> **2.** Different people call for an independent test, the same people twice call for a paired test, and a result is not finished until the variances, the sample, and the effect size have been checked.

The next note is about three groups, and about why running this test three times is a bad idea:
[three groups and one test]({{ROOT}}posts/stat-10-anova/).

How to write the result in APA 7: [the sentence, the table and the errors to avoid]({{ROOT}}posts/apa-7-report-t-test-anova-regression/).

## Sources

- Cumming, G. (2014). The new statistics: Why and how. *Psychological Science, 25*(1), 7-29. https://doi.org/10.1177/0956797613504966
- Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test instead of Student's t-test. *International Review of Social Psychology, 30*(1), 92-101. https://doi.org/10.5334/irsp.82
- Lakens, D. (2013). Calculating and reporting effect sizes to facilitate cumulative science: A practical primer for t-tests and ANOVAs. *Frontiers in Psychology, 4*, 863. https://doi.org/10.3389/fpsyg.2013.00863
