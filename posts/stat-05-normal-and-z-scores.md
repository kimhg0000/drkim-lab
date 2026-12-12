---
title: "The Normal Distribution and Z-Scores: Where One Score Sits"
slug: stat-05-normal-and-z-scores
deck: "An 80 and a 70, both ten points above average, are not the same achievement. What the bell curve actually buys you, and how to read a z-score without a table."
category: statistics
date: 2026-12-05
image: assets/img/og-stat-05.png
hero: assets/img/fig-stat-05-normal-bands.png
cover: assets/img/cover-stat-05.jpg
image_alt: "Title card: the normal distribution and z-scores"
cover_alt: "Cover illustration: a bell-shaped hill on a plinth with a brass plumb line dropped from its peak"
tags: normal distribution, z-score, standardization, percentile, statistics basics
---

A student scores 80 in history and 70 in chemistry and wants to know which result is better. The raw
numbers say history. The context says something else.

History was marked out of 100 with a class mean of 70 and a standard deviation of 10. Chemistry had a
mean of 60 and a standard deviation of 5. Both scores sit ten points above their class average, and
those ten points are not the same size.

In history, ten points is one standard deviation above the mean. In chemistry, it is two. The chemistry
score is the stronger result by a wide margin, and the raw marks could not have told you that.

## The shape that makes comparison possible

The normal distribution is the symmetric bell: values pile up around the mean and thin out toward both
ends, with long tails that never quite touch the axis. Heights, weights, measurement errors, and most
exam scores in a large population come close to this shape.

Two numbers define the whole curve. The mean sets where it sits, and the standard deviation sets how
wide it is. Change the mean and the bell slides along the axis; change the standard deviation and it
flattens or narrows. Nothing else is needed, which is why the distribution is written as N(mean, SD).

The version with a mean of 0 and a standard deviation of 1 is the standard normal distribution. Every
z-score is a value on that curve, and every normal curve can be turned into it by subtracting the mean
and dividing by the standard deviation.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-05-normal-bands.png" alt="A normal curve with shaded bands at one, two and three standard deviations, labelled 68.3, 95.4 and 99.7 percent" width="1040" height="420" loading="lazy">
  <figcaption>One curve, three bands. The percentages hold for any normal distribution, whatever its mean and standard deviation.</figcaption>
</figure>

## 68, 95, 99.7

The empirical rule is the useful part of the bell, and it is worth knowing by eye rather than as a
memorised sentence.

About 68% of values fall within one standard deviation of the mean, about 95% within two, and about
99.7% within three. In a distribution with a mean of 100 and a standard deviation of 15, which is how
most IQ tests are built, that means roughly 68% of people score between 85 and 115, and about 95%
between 70 and 130.

The rule comes with a condition, and it is the condition people skip. It holds when the distribution
is close to normal. A five-point satisfaction scale where nearly everyone answers 4 or 5 is not
normal, and income is famously not normal. On those variables the 68 and the 95 are simply wrong, and
quoting them is a mistake a reviewer will catch.

This is why papers check normality before using tests that assume it. Skewness and kurtosis are
reported, and with smaller samples a formal test such as Shapiro-Wilk is added.

## Z = (X − M) / SD

A z-score converts a raw value into the number of standard deviations it sits from its own mean.

Subtract the mean, divide by the standard deviation. For the history score: (80 − 70) / 10 = +1.00. For
chemistry: (70 − 60) / 5 = +2.00.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-05-z-compare.png" alt="Two normal curves, history and chemistry, with the 80 and 70 scores marked and the top 15.9 and 2.3 percent shaded" width="1040" height="410" loading="lazy">
  <figcaption>Both students are ten points above the class mean. Only one of them is far above the class.</figcaption>
</figure>

The conversion removes the unit. Points, centimetres, and Likert responses all become "standard
deviations from the mean", which means values that could not be compared can now be placed on one
scale. A personality score and a satisfaction score, measured on instruments with nothing in common,
become comparable once standardised.

::: tip The unit disappears, the shape does not
Standardising is a linear transformation: it shifts and rescales, and linear transformations preserve
the shape of a distribution. Skewness, ceiling effects, and clumps of identical answers survive the
conversion untouched. A z-score makes a variable comparable, not normal.
:::

## Reading the sign and the size

The sign gives direction. Zero is the mean, positive is above it, negative is below it. The magnitude
gives distance: +1.00 is one standard deviation above, +2.00 is two.

If the distribution is roughly normal, z can be turned into a percentile.

<table>
<thead><tr><th>z</th><th>Percentile</th><th>Plain reading</th></tr></thead>
<tbody>
<tr><td>0.00</td><td>50.0%</td><td>Exactly average</td></tr>
<tr><td>+1.00</td><td>84.1%</td><td>Top 16%</td></tr>
<tr><td>+1.96</td><td>97.5%</td><td>Top 2.5%</td></tr>
<tr><td>+2.00</td><td>97.7%</td><td>Top 2.3%</td></tr>
<tr><td>+3.00</td><td>99.87%</td><td>Top 0.1%</td></tr>
<tr><td>−1.00</td><td>15.9%</td><td>Bottom 16%</td></tr>
</tbody>
</table>

The odd value in that table is 1.96. It is the cut that leaves 2.5% in each tail, which is why it shows
up whenever a 95% interval or a two-tailed test at .05 is computed. It is not a magic number; it is the
place where the tail area happens to equal 2.5%.

A negative z is not a bad score. It means below the mean of that group, and nothing more. On a scale
where higher is worse, such as anxiety or response time, a low z is the good result.

Negative numbers and decimals bother people enough that alternative scales exist. The T-score is
T = 50 + 10z, giving a mean of 50 and a standard deviation of 10, which is why psychological test
manuals report T-scores rather than z-scores. Most national standardised tests do the same thing with
different constants: convert to z, then rescale to a friendlier mean and spread.

## Three places z-scores appear in a paper

**Outlier screening.** A case with |z| above 3 on a variable is flagged as a candidate outlier. Under
normality that is about 0.3% of cases, so a value further out than that is worth a look.

Flagging is not deleting. The first question is whether the value is a data entry error or a genuine
rare case, and either way the decision belongs in the methods section. In large samples, values beyond
three standard deviations exist routinely, and a rule applied mechanically will remove real people.

**Combining scales.** When items measured on 5-point and 7-point scales are combined, standardising
first stops the wider scale from dominating the total. Centring each item at a mean of zero means no
single item's raw range decides the sum.

**Standardised regression coefficients.** Run a regression on standardised variables and the
coefficients become β. Because the units are gone, β values can be compared with each other: a
predictor with β = .41 moves the outcome more, in standard deviation terms, than one with β = .18.

The unstandardised coefficient B answers a different question: how many points the outcome changes
when the predictor rises by one of its own units. B is for prediction within the study's measures; β is
for comparing influence across them. Reporting one and interpreting it as the other is a common slip.

In SPSS, the z-scores are one checkbox away: Descriptives, with "Save standardized values as
variables" ticked. The β column appears in the regression output without any extra step.

## Three misreadings

**"A high z means a high performer."** A z-score is a position inside one group. Two groups with
different means and spreads produce z-scores that are not comparable with each other, so a z of +2 in
one school and a z of +2 in another do not describe equivalent people.

**"z-scores only exist for normal data."** The calculation works on any distribution. What requires
normality is the interpretation: percentile conversion and the 68 and 95 rule.

**"Standardising fixes a badly shaped variable."** It removes the unit and leaves the shape. Skew and
ceiling effects are still there, and a transformed variable still needs to be described honestly
before it is used in a model.

## What this buys you

The normal distribution gives you a shape with two parameters, and the z-score turns any value into a
statement about its distance from the centre in units of spread. Together they let you compare scores
from different instruments, screen outliers with a rule rather than a hunch, and read a standardised
coefficient as a comparison instead of a mystery.

The next note in this series is about two variables at once. When two things move together,
the number that describes it is the correlation, and the mistake that follows it almost everywhere is
treating it as a cause:
[correlation and spurious correlation]({{ROOT}}posts/stat-06-correlation-and-spurious/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Tabachnick, B. G., & Fidell, L. S. (2019). *Using multivariate statistics* (7th ed.). Pearson.
