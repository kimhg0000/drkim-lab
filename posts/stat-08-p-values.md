---
title: "p Values: What .05 Actually Means"
slug: stat-08-p-values
deck: "The p value answers one narrow question under one assumption. Almost every misreading of it comes from asking a different question."
category: statistics
date: 2026-12-08
image: assets/img/og-stat-08.png
hero: assets/img/fig-stat-08-coin-tail.png
cover: assets/img/cover-stat-08.jpg
image_alt: "A single coin caught in mid-air above a dark table, a bell-shaped curve drawn behind it"
cover_alt: "A single coin caught in mid-air above a dark table, a bell-shaped curve drawn behind it"
tags: p value, significance level, statistical significance, effect size, p-hacking, graduate statistics
---

Part 7 ended on a p value without opening it. This post opens it.

The sentence <i>p</i> < .05 is the most common sentence in a results section and the most misunderstood one in the literature. The usual gloss, "there is a 5 percent chance the result was luck", is not what the number says. It is not even close to what the number says, and the gap between the two explains a large share of the reproducibility problem.

## The definition, in one sentence

A p value is the probability of getting a result at least as extreme as the one you observed, assuming that the null hypothesis is true.

Two conditions are packed into that sentence, and both matter.

**The null is assumed true.** The calculation starts from the world where nothing is happening, the same baseline from part 7. Nothing in the arithmetic asks whether that world is real. It is taken as given and then held fixed.

**The result counts as "at least as extreme".** Not only the exact value you observed. If the tutored group came out 4 points ahead, the p value adds up the probability of 5 points, 6 points, 8 points, and every larger gap in either direction for a two-tailed test. It is the area of a tail, not the height of a point.

With the tutoring example, <i>p</i> = .03 reads: if the two groups really had the same average, a gap of four points or more would appear about three times in a hundred samples of this size. Smaller p means the data sit further from the baseline.

Nothing in that sentence says how large the effect is, how likely the null is, or whether the study was well designed.

## The coin that came up heads nine times

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-08-coin-tail.png" alt="Bar chart of the probability of each number of heads in ten flips of a fair coin, with nine and ten heads highlighted in the tail" width="1040" height="510" loading="lazy">
  <figcaption>Every run of ten flips is one of 1,024 equally likely sequences. Nine heads or ten accounts for 11 of them.</figcaption>
</figure>

Take a coin and flip it ten times. Nine come up heads. Is the coin fair?

A fair coin has 1,024 possible sequences of ten flips, if you count order. Nine heads occurs in 10 of them, and ten heads in 1. So the probability of nine or more heads is 11 in 1,024, or about 1.1 percent. That number is the p value for the null hypothesis "this coin is fair".

Since 1.1 percent is below 5 percent, the fair coin gets rejected. The result would be called statistically significant, and in a paper you would write something like "the coin deviated significantly from fairness".

Now the part that gets lost. The 1.1 percent is not the probability that the coin is bent. It is the probability of the data under the assumption that the coin is fair. To get the probability that the coin is bent, you would need a prior: how common bent coins are in the population of coins you drew from, and what their bias typically looks like. One experiment with ten flips cannot supply that.

It is also not the probability that the result was luck. The calculation does not model luck, or bias, or the person doing the flipping. It models a fair coin, and reports how strange the outcome looks from inside that model.

And the 1.1 percent includes the world where a fair coin really did produce nine heads. In that world you just convicted an innocent coin. That is the Type I error from part 7, and no test can rule it out. It can only make it rare.

> A p value is the probability of the data given the null. It is not the probability of the null given the data, and the two are not interchangeable.

## Where .05 came from

The line is a convention. Ronald Fisher proposed 5 percent in the 1920s as a convenient limit for judging whether a deviation deserved attention, in a handbook meant for working scientists rather than for mathematicians. It was a practical threshold, not a derived one, and it spread because it was easy to compute by hand and neither very strict nor very loose.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-08-threshold.png" alt="A normal curve with the two 2.5 percent tails shaded outside plus and minus 1.96, and the area for an observed p of .03 hatched inside the right tail" width="1040" height="484" loading="lazy">
  <figcaption>The 5 percent is a position on the curve, not a property of the data. The hatched sliver is one result at p = .03, and a slightly weaker result would have fallen on the other side of the line.</figcaption>
</figure>

The convention has a cost that is easy to see and hard to avoid. A result at <i>p</i> = .049 and a result at <i>p</i> = .051 carry almost the same evidence. One is publishable and the other is a file-drawer study. The discontinuity is a property of the line, not of the data, and it has been criticised for as long as the line has existed.

Fields with expensive false positives set the line lower. Medical trials often use .01, and large genetic studies go far below that. Particle physics famously asks for five sigma, which is a p value of about 3 in 10 million. None of these numbers is more correct than another. What matters is that the choice is stated and justified.

If you settled on .05 before collecting data, say so. If you changed it after looking, say that too, and say why. A reader can work with a stated rule. A reader cannot work with a rule that moved.

## Three sentences a p value cannot say

**"p = .03 means there is a 3 percent chance the null is true."** The null was assumed true to compute the p value. A quantity that begins by assuming something cannot price it. To get the probability that the null is true, you need a prior over hypotheses, and a single test does not carry one.

**"p = .03 means there is a 3 percent chance the result was luck."** The p value measures the distance between the data and the null. It does not name the cause of the result. Whether a gap came from the program, from selection, from measurement, or from chance is a question about design, and no single number answers it.

**"A small p means a large, important effect."** p shrinks as the sample grows. With 100,000 students, a difference of 0.1 points on a 100-point test can return <i>p</i> < .001. The gap is real and the test is correct, and the finding is still trivial for a teacher deciding what to do on Monday.

> A p value is a ruler for the distance between your data and the null. It is not a scale for the size of the effect, and it is not a verdict on the hypothesis.

## Reading the p column

Most published tables use a small set of conventions. Report p to two or three decimals, and switch to <i>p</i> < .001 when the value is smaller than that. Never write <i>p</i> = .000: a p value is a probability and probabilities do not reach exactly zero.

| p value | How it is written | What it supports |
| --- | --- | --- |
| Below .001 | <i>p</i> < .001, *** | Strong evidence against the null. The effect size still needs its own sentence. |
| .001 to .01 | <i>p</i> = .004, ** | Past the 1 percent line. Large samples put small gaps here. |
| .01 to .05 | <i>p</i> = .03, * | Past the conventional 5 percent line. |
| .05 or above | <i>p</i> = .08, ns | Not significant, which is not the same as no difference. |
| Around the line | <i>p</i> = .049 and <i>p</i> = .051 | Nearly identical evidence, opposite conclusions. Report the interval. |

Asterisks are journal-specific. Some use three levels, some use none, and the thresholds differ. Read the note under the table before you compare your asterisks to someone else's.

The rest of the line matters as much as the p. <i>t</i>(48) = 2.31, <i>p</i> = .026, <i>d</i> = 0.62 tells a reader which test ran, on how many degrees of freedom, with what result, and how large the gap was on a standardised scale. The conventional reading of d is 0.2 small, 0.5 medium, 0.8 large, though those labels were proposed as rough anchors and should not be treated as thresholds.

## Why a p value is not the end

In 2016 the American Statistical Association published a statement on p values, written because the number had become a gate rather than a measurement. Its first principle is that p values can indicate how incompatible the data are with a specified model. Its second is that p values do not measure the size of an effect or the importance of a result. Both are worth keeping in front of you while writing.

The practical problem is selective reporting. Run twenty independent tests at the 5 percent line and you expect one false positive among them; the chance of at least one is about 64 percent. If you decide which analyses to publish after seeing them, you are selecting for that one. The behaviour has a name, p-hacking, and it is one of the main reasons published effects are larger than replicated ones.

The current defence is unglamorous and effective. Report the effect size with a confidence interval. Say how many tests you ran. Register the analysis plan before you touch the data when the design allows it. None of this removes the arbitrariness of .05, and it does not need to. It stops the line from doing work it cannot do.

::: note A sentence that survives review
> The tutoring group scored 4.0 points higher than the comparison group, <i>t</i>(48) = 2.31, <i>p</i> = .026, <i>d</i> = 0.62, 95% CI [0.5, 7.5].

The p value says the gap is hard to explain by chance alone. The interval says how large the gap might be. Together they answer the question a reader actually has.
:::

## The short version

> **1.** A p value is the probability of a result at least this extreme when the null is true. It is not the probability that the null is true, and it is not the probability that the result was luck.
>
> **2.** The .05 line is a 1920s convention, significance is not importance, and a result needs an effect size and an interval before it means anything.

The next note takes the same number into a comparison of two means and shows where it comes from:
[two means and one ratio]({{ROOT}}posts/stat-09-t-tests/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1994). The earth is round (p < .05). *American Psychologist, 49*(12), 997-1003. https://doi.org/10.1037/0003-066X.49.12.997
- Fisher, R. A. (1925). *Statistical methods for research workers*. Oliver and Boyd.
- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129-133. https://doi.org/10.1080/00031305.2016.1154108
