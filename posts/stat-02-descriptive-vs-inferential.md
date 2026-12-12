---
title: "Descriptive and Inferential Statistics: A Class Report and a School-Wide Guess"
slug: stat-02-descriptive-vs-inferential
deck: "One describes what you measured; the other is what you are willing to claim. Where the two sit in a thesis, and the three misreadings that blur them."
category: statistics
date: 2026-12-02
image: assets/img/og-stat-02.png
hero: assets/img/fig-stat-02-class.png
cover: assets/img/cover-stat-02.jpg
image_alt: "Title card: descriptive and inferential statistics"
cover_alt: "Cover illustration: a small dish of thirty pebbles in front of a pebble beach that stands for the population"
tags: descriptive statistics, inferential statistics, statistics basics, p-value, thesis writing
---

The first note in this series ended with two questions: what does the data in front of me look like,
and would this hold beyond the people I measured?

Those two questions have names, and the names are the ones that confuse people on the first day of a
methods course. Descriptive statistics answer the first. Inferential statistics answer the second.
The same dataset supports both, and the difference is not the technique. It is the promise you are
making.

## Descriptive statistics: a class of thirty

Thirty students sit a test. You have thirty scores: 88, 72, 65, 91, 79, and twenty-five more. Laid
out in a column they tell you almost nothing, because your eye cannot average.

Descriptive statistics turn the column into sentences. The mean is 72. The lowest score is 51 and
the highest is 94. Half the class is between 66 and 80. Nine students scored in the eighties. Each of
those is a statement about the thirty people who took the test, and about nobody else.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-02-class.png" alt="Dot plot of thirty test scores running from 51 to 94, with the mean marked at 72" width="1040" height="235" loading="lazy">
  <figcaption>Thirty scores, one mean, one range. Every sentence this figure supports is about these thirty people and nobody else.</figcaption>
</figure>

Everything in that paragraph is description: means, standard deviations, ranges, percentages,
frequencies, and the histogram you drew before deciding to trust any of it. The first table of nearly
every empirical paper, the one listing participant characteristics, is built entirely from these.

::: note Description is not the warm-up act
Table 1 is the table reviewers read most closely. It tells them whether the sample is who the authors
claim, whether the groups were comparable before treatment, and whether something odd is hiding in
the missing data. A vague Table 1 undermines the results that follow it.
:::

## Inferential statistics: a school-wide guess

You cannot test every student in the country. So you test thirty, or three hundred, and then decide
what those numbers let you say about everyone else.

That step, from sample to population, is inference. It comes in two forms.

**Estimation** puts a number or a range on an unknown population value. Your class mean of 72 is a
point estimate of the school mean. Because thirty students are not the school, the honest version is
an interval: something like 68 to 76, with a stated confidence level. The interval is wider when the
sample is small or the scores are spread out, which is exactly the information a point estimate
throws away.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-02-sample-pop.png" alt="The class of thirty shown beneath the school-wide distribution, with the class mean and its 95 percent confidence interval" width="1040" height="440" loading="lazy">
  <figcaption>The thirty scores against the school they stand for. The interval is the width of the stand-in's honesty: 69 to 75, rather than 72 exactly.</figcaption>
</figure>

**Hypothesis testing** answers a yes or no question with a probability attached. Is the difference
between two classes real, or the kind of gap that appears by chance when you sample thirty people
twice? The t-test, ANOVA, chi-square, correlation, and regression all live here.

Inference always carries error, because a sample is never the population. That is why inferential
results come with a confidence interval or a p-value, and why they are worded with more caution than
descriptive ones.

A detail worth getting right early: a 95% confidence interval does not mean "there is a 95% chance
the true value is inside this interval". The true value is fixed and unknown. What is true is that
intervals built this way contain the true value 95% of the time. The distinction sounds pedantic
until a committee member asks you to defend the sentence in your abstract.

## Side by side

<table>
<thead><tr><th></th><th>Descriptive</th><th>Inferential</th></tr></thead>
<tbody>
<tr><td>Purpose</td><td>Summarise the data you have</td><td>Judge a population from a sample</td></tr>
<tr><td>Typical question</td><td>What does this sample look like?</td><td>Would this hold for everyone?</td></tr>
<tr><td>Main tools</td><td>Mean, SD, median, percentage, graph</td><td>Estimation, confidence intervals, t, F, r, regression</td></tr>
<tr><td>In a paper</td><td>Table 1: participant characteristics</td><td>Tables 2 and 3: differences and associations</td></tr>
<tr><td>Scope of the claim</td><td>These respondents only</td><td>The wider population, allowing for error</td></tr>
</tbody>
</table>

The two are not stages of increasing sophistication. They are answers to different questions about the
same numbers, and a paper needs both. A results section with only descriptive statistics has not
tested anything. A results section with only inferential statistics has hidden who was studied.

## Where the two sit in a thesis

Read a quantitative article in this order and the structure becomes obvious.

The methods section reports the sample: 214 students, 61% women, mean age 22.4 (SD = 3.1). That is
description, and it is doing the work of telling you who the result belongs to.

The first results table repeats that in more detail, variable by variable, often split by group. Still
description.

The second and third tables test. Group differences with t or F, associations with r, predictions with
B and R². Every one of them comes with a test statistic, degrees of freedom, and a probability. This
is inference, and it is where the paper earns its claims.

The discussion then does the part that neither table can do alone: it moves from "in this sample" to
"for students like these", and names the limits of that move. When you write your own discussion,
that is the sentence to draft carefully.

## Three misreadings that blur the line

**"Descriptive statistics are not real analysis."** They are the analysis that decides whether the rest
is worth reading. Means without spreads, percentages without denominators, and samples described in
prose instead of a table are the three fastest ways to lose a reviewer's confidence.

**"If p is small, the finding matters."** The p-value says how surprising the data would be if there
were no effect. It says nothing about how large the effect is. A study of 8,000 people can produce a
significant difference of half a point. Report the effect size and the interval beside the p-value, or
the reader cannot tell a real finding from a large sample.

**"A bigger sample is always better."** Size steadies an estimate. It does not fix a biased one. A
convenience sample of 2,000 volunteers from one campus is still one campus, and a probability value
computed from it describes the sampling, not the campus. How the sample was drawn matters more than
how large it got.

## What to take from this

Descriptive statistics summarise the people you measured. Inferential statistics use those people as
evidence about the ones you did not. One describes, the other argues, and the argument is only as good
as the description under it.

A practical habit that follows: when you open any results section, ask of each table whether it is
describing or arguing. Most confusion about statistics is confusion about which of the two a number is
doing.

The next note takes the first descriptive tool seriously. Mean, median, and mode all claim to be "the
average", and in the wrong dataset two of them are lying. The dinner bill example in
[note three]({{ROOT}}posts/stat-03-central-tendency/) makes the case in about a minute.

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Cumming, G. (2014). The new statistics: Why and how. *Psychological Science, 25*(1), 7–29. https://doi.org/10.1177/0956797613504966
