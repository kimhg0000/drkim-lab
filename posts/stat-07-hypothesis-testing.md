---
title: "Hypothesis Testing: Why the Null Comes First"
slug: stat-07-hypothesis-testing
deck: "A test begins by assuming there is no difference, then asks whether your data can survive that assumption. The backward order is the whole method."
category: statistics
date: 2026-12-07
image: assets/img/og-stat-07.png
hero: assets/img/fig-stat-07-court-and-null.png
cover: assets/img/cover-stat-07.png
image_alt: "Title card: hypothesis testing and the null it starts from"
cover_alt: "Cover: Hypothesis testing, part 7 of 12. The five moves of a test."
tags: hypothesis testing, null hypothesis, p value, Type I error, statistical power, graduate statistics
---

At the end of a tutoring trial you have two averages: 78 points for the students who attended, 74 for the students who did not. Four points is a real gap in the data. The question a test answers is narrower than the one you want answered. Could a gap this size turn up on its own, in a world where the program changes nothing?

To answer that, statistics asks you to write that world down before you look at the result. The program does nothing. The two groups are the same. Then it asks how comfortably four points sit inside that world. Most of the confusion in this chapter comes from that order, because it feels like arguing against your own study.

## A hypothesis has to be able to lose

A hypothesis is a claim you have not confirmed yet. Not every claim qualifies. It has to be stated in a form that data can contradict.

"Students should be happier" is a wish. Nothing in it can be wrong. "Students who attend tutoring score higher, on average, than students who do not" names a group, a comparison, and a direction, so a low average in the tutored group would count against it.

Statistics then splits the claim in two. One is the thing you want to show, the alternative hypothesis, written H<sub>1</sub>. The other is its opposite, the null hypothesis, written H<sub>0</sub>. With the tutoring example:

> H<sub>0</sub>: the tutored group and the comparison group have the same average score.
>
> H<sub>1</sub>: the tutored group has a higher average score.

You will also see it written out as the null hypothesis, or called the "no effect" model. Same object, different names, and a paper will use whichever its field prefers.

The awkward part is the starting point. You want H<sub>1</sub>, but the test begins from H<sub>0</sub> and works against it. That is not a formatting choice. It is the logic of the procedure.

## The baseline is innocence

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-07-court-and-null.png" alt="Two columns comparing a criminal court with a hypothesis test: presumption of innocence, burden of proof, standard of proof, and verdict" width="1040" height="663" loading="lazy">
  <figcaption>Five rows, one structure. The court is not a decoration: it is the same argument about who carries the burden.</figcaption>
</figure>

Think of a criminal trial. The defendant starts presumed innocent. The prosecution has to bring evidence strong enough to move the court, and if the evidence is weak the defendant stays presumed innocent. Nobody has to prove innocence. That would be an impossible burden, and it would make every trial a search for certainty that the court cannot deliver.

A hypothesis test copies the structure. "No difference" is the presumption. Your data are the prosecution. If the data are strong enough, the null is rejected. If they are not, the null stays where it was, not because it was proved, but because the case did not reach the standard.

Three reasons are usually given for this arrangement, and each one is worth knowing because a reviewer may ask you to defend it.

**A conservative default keeps the literature honest.** If every new effect were accepted without evidence, a field would fill with claims that cannot be reproduced. Requiring the data to beat a "no effect" baseline makes the path to publication harder than the path to a claim.

**The two mistakes do not cost the same.** Claiming an effect that is not there damages a field more than missing a small one, because false findings get cited, taught, and built on. Starting from the null makes the first mistake the one you control directly.

**A claim you cannot refute is not a scientific claim.** The null gives your study a way to fail. If no possible result would count against your hypothesis, you are not testing it.

> The null is not a belief that nothing is happening. It is the line your data have to push past, and the test is built to push, not to confirm.

## What a test actually computes

Now the data arrive. The tutored group averages 78, the comparison group 74. Is four points enough?

A single difference cannot answer that, because samples wobble. Draw a different 25 students from the same population and the gap might be 2 points, or 9. So the test measures the gap in units of that wobble. The test statistic is a ratio: the difference between the groups, divided by the standard error, which is how much that difference would bounce around from sample to sample.

With 25 students in each group, that ratio here is <i>t</i>(48) = 2.31. Read it as a distance: the observed gap sits 2.31 standard errors away from zero. A gap of four points from a tight sample is a long way out. The same gap from a noisy sample is not.

The p value turns that distance into a probability. Under H<sub>0</sub>, how often would a gap at least this large appear? Here, <i>p</i> = .026, or about 2.6 runs in a hundred.

You compare that to a line you set in advance, the significance level, α, almost always .05. Below the line, reject H<sub>0</sub> and call the result statistically significant. Above it, you do not reject.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-07-five-moves.png" alt="Five steps of a test: hypotheses, data, test statistic, p value, decision, with the failure-to-reject note" width="1040" height="504" loading="lazy">
  <figcaption>The names change between a t test, an F test, and a chi-square. The sequence does not.</figcaption>
</figure>

The step where people go wrong is the last one. A test that does not reject H<sub>0</sub> has not shown that the two groups are equal. It has shown that this sample did not produce enough evidence to move the baseline. Those are different sentences, and only the second one is supported by the output. A not-guilty verdict does not establish innocence. It records that the case fell short.

> <i>p</i> < .05 does not prove a difference, and <i>p</i> ≥ .05 does not prove its absence. Both describe how much evidence the data placed on one side of a line.

## Two ways to be wrong

Any decision made under uncertainty can be wrong, and there are exactly two ways for this one to fail.

A **Type I error** rejects a true null. You report a difference that is not there. The significance level is the rate at which you are willing to make it: α = .05 means about five false positives in a hundred tests of a true null.

A **Type II error** fails to reject a false null. You miss a real effect. Its probability is β.

The complement of β, 1 - β, is the test's **power**: the chance of catching an effect that exists. Researchers usually want .80 or better, which means an 80 percent chance of detecting the effect the study was designed around.

| What is true | What the test decides | The name |
| --- | --- | --- |
| No difference | Fail to reject | Correct decision (1 - α) |
| No difference | Reject | Type I error (α): a difference reported that is not there |
| A difference | Fail to reject | Type II error (β): a difference missed |
| A difference | Reject | Correct decision, and power (1 - β) |

The two errors pull against each other. Lower α and you reject less often, so you also miss more real effects. The only clean way to reduce both is to increase the sample, which shrinks the standard error and moves every real effect further from zero.

This is also why a small study that finds nothing is not evidence of nothing. It may have had almost no power to find what it was looking for. Reporting the test without its power, or without a confidence interval, leaves the reader unable to tell those cases apart.

## What goes in the results section

A result is written as a test statistic, its degrees of freedom, and a p value: <i>t</i>(48) = 2.31, <i>p</i> = .026. The degrees of freedom belong next to the statistic because they describe the sample the test was computed from, and a reader checking your work will need them.

A non-significant result is reported the same way, with the p value and the interval: "There was no significant difference between the groups, <i>t</i>(48) = 1.32, <i>p</i> = .19, 95% CI [-0.7, 3.5]". The interval is doing real work in that sentence. It admits that the study could not rule out a three-and-a-half point advantage, which is a more useful statement than "the groups were equal".

Two more details belong in the sentence. First, whether the test was one-tailed or two-tailed. If you only claim a difference, use two-tailed. If you claim a direction, as the tutoring example does, a one-tailed test is defensible, but the direction has to be stated in advance and justified, not chosen after seeing which way the numbers went. Second, the effect size. A p value says whether the gap is distinguishable from noise. It says nothing about whether the gap matters.

::: note Reporting template
This is the shape an APA results line takes. Swap the numbers, keep the order.

> Students who attended tutoring (<i>M</i> = 78.0) scored significantly higher than students who did not (<i>M</i> = 74.0), <i>t</i>(48) = 2.31, <i>p</i> = .026, <i>d</i> = 0.62.

The two means show the gap in units a reader already understands. The *t* and *p* say whether it survived the test. The *d* puts it on a scale that does not depend on the sample.
:::

## The short version

> **1.** A test starts from the null, the world where nothing is happening, and rejects it only when the data are far enough from it. Failing to reject means the evidence was insufficient, never that the groups are equal.
>
> **2.** Type I and Type II errors trade against each other, power is the chance of catching a real effect, and the sample size is what improves both.

The next note is about the p value, the most quoted number in a results section and the most misread one:
[what .05 actually means]({{ROOT}}posts/stat-08-p-values/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
