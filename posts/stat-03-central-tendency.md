---
title: "Mean, Median, and Mode: When the Average Lies"
slug: stat-03-central-tendency
deck: "Ten people, one dinner bill, and a mean that nearly doubles while nobody's spending changes. How to pick the summary your distribution can survive."
category: statistics
date: 2026-12-03
image: assets/img/og-stat-03.png
hero: assets/img/fig-stat-03-dinner-bill.png
cover: assets/img/cover-stat-03.jpg
image_alt: "Title card: mean, median and mode, and when the average lies"
cover_alt: "Cover illustration: ten diners at one table and a single towering seafood platter"
tags: central tendency, mean, median, mode, skewness, statistics basics
---

Three hundred people answer a satisfaction survey. To say anything useful about them you eventually
have to reduce three hundred numbers to one, and the place you put that one number is called a
measure of central tendency.

The three candidates are familiar from school: the mean, the median, and the mode. What school rarely
makes clear is that they disagree with each other, and that the disagreement is information. Pick the
wrong one and your table is technically correct and practically misleading.

## The dinner bill

Ten colleagues eat together every Friday and split the bill evenly. Most nights, nine of them order
something between $26 and $40. The median spend is $30.

Then someone's promotion is announced, and one person orders a $300 seafood platter for the table.

The total for the ten of them is now $570. The mean spend is $57. The median spend is still $30. Nine
people paid exactly what they paid last week.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-03-dinner-bill.png" alt="Dot plot of ten dinner bills on a broken axis, an ordinary week and the week of the platter, with the mean moving from 30 to 57 and the median staying at 30" width="1040" height="310" loading="lazy">
  <figcaption>Same nine people, same bills. One order moves the mean from $30 to $57 and moves the median by nothing at all.</figcaption>
</figure>

Now imagine reading a report that says "the average colleague spends $57 on dinner". Every sentence
that follows is built on a number none of the ten actually paid. That is what happens when a mean is
asked to describe a distribution with a long tail.

## Mean: the most familiar, the most fragile

The mean uses every value equally: add them all, divide by how many. It is the only one of the three
that can be written as a formula a first-year student can memorise, and the only one that behaves
nicely under further arithmetic.

That is also its weakness. Because every value counts, one extreme value counts as much as the other
nine, and the centre moves toward it. The mean is not robust; it is a weighted balance point, and a
single heavy weight tips it.

Variables with long right tails are the usual victims: household income, wealth, reaction time in
milliseconds, number of counselling sessions attended, social media followers. Most people sit at the
low end and a few sit very far out, so the mean describes a person who does not exist.

The mean's strengths are real, and they are why it cannot simply be abandoned. Variance, standard
deviation, the t-test, ANOVA, and regression are all built on it. Report a median and you have
described the group; report a mean and you have also opened the door to the tests in the rest of this
series.

## Median: order, not magnitude

The median sorts the values and takes the middle one. With an even number of cases, it averages the
two middle values.

Sort the ten dinner bills and the fifth and sixth are both $30, so the median is $30. If the platter
cost $3,000 instead of $300, the median would still be $30. Order is all it sees, and order does not
care how large the largest value is.

This is why international organisations report median income rather than mean income, and why housing
costs, waiting times, and response latencies are usually summarised with medians. When a distribution
has a tail, the median describes the middle of the population rather than the middle of the arithmetic.

In a paper, the median travels with the interquartile range (IQR), the span of the middle 50%. Write
"median $30, IQR $28 to $34" and a reader knows both where the centre is and how tightly the middle
half is packed.

The cost is that the median ignores most of the data. It cannot tell you whether nine people paid $30
or five did, and it cannot be computed for categories, because categories have no order to sort by.

## Mode: the only option for categories

The mode is the value that appears most often. It is less a calculation than a count.

For nominal variables it is the only measure of central tendency that exists. Split your 65
participants into education (32), psychology (21), and sociology (12) and there is no mean major and
no median major. The mode is education, and the useful report is "49% education, 32% psychology, 18%
sociology".

On a five-point Likert item, if "strongly agree" is the most frequent response, the mode is 5. If two
responses tie for most frequent, the distribution has two modes, and that fact is itself a finding:
the sample is split, and a single "typical" answer would hide it.

What the mode gives up is the rest of the distribution. It reports one value and discards the shape
around it. On genuinely continuous data, where every value is nearly unique, it becomes unstable and
mostly unhelpful.

A practical note on Likert scales. A single Likert item is ordinal, so a median is the defensible
summary. A sum across several items is conventionally treated as continuous, and a mean is standard,
provided you also report internal consistency (Cronbach's alpha) so the reader knows the items were
measuring one thing.

## The shape decides which one to trust

The distance between the three values is determined by the shape of the distribution, not by the
data's importance.

In a symmetric distribution, all three sit close together. Height and most exam scores look like this:
values pile up on both sides of the centre and the mean lands where the median is.

When the right tail is long, the order is mode, then median, then mean. Income is the textbook case:
most people earn modestly, a few earn enormously, and the mean is dragged up past the median while the
mode sits at the most common salary band.

When the left tail is long, the order reverses: mean, then median, then mode. A very easy exam where
most students score in the nineties and a handful score in the forties produces a mean pulled below
the median.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-03-skew.png" alt="Three distributions, right skew, symmetric and left skew, with the mode, median and mean marked on each" width="1040" height="330" loading="lazy">
  <figcaption>Right skew: mode, median, mean. Symmetric: all three on top of each other. Left skew: the order reverses.</figcaption>
</figure>

This is why reviewers ask about skewness. A skewness value far from zero is a warning that a single
mean will mislead, and the fix is either a different summary or a transformation you can defend.

::: note The order is a symptom, not a rule to memorise
Mean above median means a right tail, and median above mean means a left tail. Read it that way and
the three markers stop being trivia: they are a picture of the distribution, drawn on one axis.
:::

## Which one for my data

Two decisions, in order. What scale is the variable, and what shape does its distribution have?

<table>
<thead><tr><th>Scale and situation</th><th>Report</th><th>Report alongside</th></tr></thead>
<tbody>
<tr><td>Nominal (gender, major, region)</td><td>Mode</td><td>Frequencies and percentages</td></tr>
<tr><td>Ordinal (year of study, rating band)</td><td>Median</td><td>IQR, full response distribution</td></tr>
<tr><td>Interval or ratio, roughly symmetric</td><td>Mean</td><td>SD, skewness</td></tr>
<tr><td>Interval or ratio, skewed or with outliers</td><td>Median</td><td>IQR, skewness</td></tr>
<tr><td>Sum of several Likert items</td><td>Mean</td><td>SD, Cronbach's alpha</td></tr>
</tbody>
</table>

In one line: nominal gets the mode, ordinal gets the median, a continuous variable with a long tail
gets the median, and a well-behaved continuous variable gets the mean.

The mean is not a bad number. It is a number with conditions, and most of the trouble in Table 1 comes
from using it where the conditions do not hold.

## Three misreadings

**"Same mean, same group."** Two classes can both average 70 and be nothing alike. One sits between 65
and 75; the other runs from 30 to 100. The mean cannot see the difference, which is why the next note
in this series is about spread.

**"The median is the poor relation of the mean."** In a skewed distribution, the median is the more
stable description of the typical case. It is also the reason median income and median rent are the
numbers in policy documents.

**"The mode is a school exercise."** For every categorical variable in your study, the mode and its
frequencies are the only summary available. The gender split and the major distribution in Table 1 are
modes wearing different clothes.

## Before you report a mean

Draw the histogram first. One figure tells you whether the mean is a fair description or a fiction
created by three unusual cases. If the shape is lumpy, skewed, or has a visible outlier, say so in the
text and choose the summary that survives it.

The next note takes the question the mean cannot answer: how far apart the values are. Two groups with
the same average can differ by a factor of seven in spread, and
[range, variance, and standard deviation]({{ROOT}}posts/stat-04-dispersion/) are how that difference
gets written down.

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Tabachnick, B. G., & Fidell, L. S. (2019). *Using multivariate statistics* (7th ed.). Pearson.
