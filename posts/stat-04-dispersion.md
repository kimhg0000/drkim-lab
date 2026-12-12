---
title: "Range, Variance, and Standard Deviation: Two Classes With the Same Mean"
slug: stat-04-dispersion
deck: "Both classes average 70. One sits between 65 and 75, the other between 30 and 100. What spread measures, why variance is squared, and how to read M ± SD."
category: statistics
date: 2026-12-04
image: assets/img/og-stat-04.png
hero: assets/img/fig-stat-04-same-mean.png
cover: assets/img/cover-stat-04.jpg
image_alt: "Title card: range, variance and standard deviation"
cover_alt: "Cover illustration: two mountain peaks of equal height, one narrow and one broad"
tags: standard deviation, variance, range, dispersion, statistics basics
---

Two classes take the same test. Class A averages 70.0 and Class B averages 70.0. If that is all the
summary says, the two classes are the same.

They are not. Class A's scores run from 65 to 75, packed together. Class B's run from 30 to 100,
scattered across the whole scale. One class is a single level of ability with small differences; the
other contains two populations in the same room.

The measure that captures this is dispersion: how far the values sit from the centre. Central tendency
tells you where the data is; dispersion tells you how much of it there is around that point. A thesis
that reports one without the other has reported half a dataset.

## The family of spread measures

Range, interquartile range, variance, standard deviation, mean absolute deviation, coefficient of
variation. Different names, one question: are these values bunched or spread?

One warning about vocabulary, because it costs marks in exams and confusion in reading. A **scatter
plot** (scattergram) is a graph with dots for cases. **Dispersion** is the amount of spread. The two
terms are unrelated in meaning, and in translated textbooks they are easy to swap.

## Range: fastest to compute, easiest to fool

The range is the maximum minus the minimum. Class A: 75 − 65 = 10 points. Class B: 100 − 30 = 70
points. Same mean, seven times the range.

It takes one subtraction and it means exactly what it says: the gap between the strongest and the
weakest case. For a quick look at a dataset, it is still useful.

Its weakness is structural. The range looks at two values and ignores everything between them, so it
cannot tell you whether the class is evenly spread or split into two clumps. Worse, it is hostage to
outliers: if one student transfers into Class A with a score of 100, the range jumps from 10 to 35
while the other nine students are unchanged.

The interquartile range (IQR) fixes that by looking only at the middle half: the 25th to the 75th
percentile. It resists outliers because it never sees them. This is why the median is reported with an
IQR rather than a range.

## Why deviations add up to zero

To measure spread properly you have to look at every value. Start with the deviation: how far each
score sits from the mean.

Take four scores, 2, 4, 6, and 8. The mean is 5. The deviations are −3, −1, +1, and +3. Add them and
you get zero.

That is not a coincidence and not a quirk of these numbers. The mean is the balance point of the data,
so whatever sticks out above it is exactly matched by what sits below. The sum of deviations from the
mean is zero for every dataset that has ever existed.

Which means you cannot measure spread by adding deviations. A class where everyone scored 50 and a
class split between 0 and 100 both sum to zero, and they are not remotely alike.

## Variance: square the deviations

Two ways out: take absolute values, or square them. Statistics chose squaring.

Absolute values are awkward to work with algebraically, and they treat a 5-point deviation exactly
like a 20-point deviation. Squaring penalises distance: a value 20 points from the mean contributes
400, while a value 5 points away contributes 25. That matches the intuition that a student 20 points
off the average is a bigger problem than one 5 points off.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-04-deviation.png" alt="The scores 2, 4, 6 and 8 drawn as deviations from the mean of 5: minus 3, minus 1, plus 1 and plus 3" width="1040" height="380" loading="lazy">
  <figcaption>Deviations from the mean, drawn to scale. They are the right sizes and they add up to nothing: the mean is the balance point.</figcaption>
</figure>

Square the four deviations: 9, 1, 1, 9. The sum is 20. Divide by 4 and you get 5. That is the
variance.

::: note The unit problem, in one paragraph
The scores were in points, so the variance is in points squared. A variance of 5 means "5 points
squared of spread", which is a real quantity and an unusable sentence. This is the single most common
place where a social science student stops understanding the calculation: the arithmetic is fine, the
unit is nonsense.
:::

There is one more wrinkle. In real samples the divisor is n − 1 rather than n. With our four scores,
dividing by 3 gives 6.67.

The reason is that a sample mean sits a little closer to the sample than the population mean would, so
dividing by n makes the variance a bit too small. Dividing by n − 1, the degrees of freedom, corrects
for that. SPSS and R report the n − 1 version by default, which is why the number in your output is
rarely the one you get by hand.

## Standard deviation: back to the original unit

Take the square root of the variance and you have the standard deviation.

The square root of 5 is about 2.24. The unit is points again, and now the sentence works: "this class
sits roughly two points either side of its mean."

Class A's SD is 2.9. Class B's is 22.4. The means are identical at 70.0, and the standard deviations
differ by a factor of nearly eight.

Class B's 22.4 says a typical student is about 22 points from the average, and that most of the class
sits between 48 and 92. A score of 30 or 100 is unusual, which is exactly what a teacher would say
about that room. Class A's 2.9 says almost everyone is between 67 and 73, and that one line is a
different school.

The same mean became two different sentences because the standard deviation was allowed to speak.

## Reading M ± SD

Papers usually report the two together as M ± SD: mean plus or minus standard deviation.

"70.0 ± 2.9" and "70.0 ± 22.4" both have a mean of 70. The first is a tight group, the second is a
wide one, and no additional explanation is required from the author because the notation says it.

If the distribution is close to bell-shaped, the empirical rule applies: about 68% of values fall
within one SD of the mean, about 95% within two, and about 99.7% within three. So M ± SD is a compact
statement of where most of the group is, and also a quiet claim that the group is not badly skewed.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-04-same-mean.png" alt="Dot plots with identical means of 70, class A tightly clustered between 65 and 75 and class B running from 30 to 100, with a standard deviation bar under each" width="1040" height="390" loading="lazy">
  <figcaption>Identical centres, different lives. The bar under each strip is one standard deviation either side of the mean: 2.9 points for class A, 22.4 for class B.</figcaption>
</figure>

<table>
<thead><tr><th>Measure</th><th>Calculation and unit</th><th>Strength and caution</th></tr></thead>
<tbody>
<tr><td>Range</td><td>Maximum minus minimum, original unit</td><td>Shows the full width instantly; one outlier controls it</td></tr>
<tr><td>Variance</td><td>Mean of squared deviations, unit squared</td><td>Uses every value and underlies most tests; the unit is not interpretable</td></tr>
<tr><td>Standard deviation</td><td>Square root of variance, original unit</td><td>Readable as M ± SD; sensitive to outliers and silent about shape</td></tr>
</tbody>
</table>

## Three misreadings

**"A large SD means a bad group."** A large SD means a varied group. If satisfaction has SD = 1.4 on a
5-point scale, the finding is that opinions were divided, and that division is a result worth
reporting, not a defect.

**"SD and SEM are the same."** They answer different questions. The standard deviation describes how
far individuals sit from the mean. The standard error of the mean (SEM = SD ÷ √n) describes how
precisely the mean itself is estimated. With 20 cases the SEM is roughly a fifth of the SD, so
reporting SEM where SD belongs makes a group look far more homogeneous than it is. This substitution
is one of the most common quiet errors in published tables.

**"SDs are comparable across variables."** A variable measured in large numbers will have a larger SD
for purely arithmetic reasons. To compare spread across units, use the coefficient of variation
(CV = SD ÷ mean × 100), which strips the unit out. Height in centimetres and weight in kilograms
cannot be compared by SD; their CVs can.

## What a mean is missing

A mean tells you where a group sits. A standard deviation tells you how much room the group takes up.
Read together, they describe a distribution well enough to argue about. Read alone, either is
half a finding.

Next time you are handed a results table, look for the number after the ± or in the SD column. If it
is missing, the mean has not yet told you anything you can use. The next note puts that spread to work:
once you know the standard deviation, you can say where a single score sits within its group, which is
what [z-scores]({{ROOT}}posts/stat-05-normal-and-z-scores/) are for.

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Tabachnick, B. G., & Fidell, L. S. (2019). *Using multivariate statistics* (7th ed.). Pearson.
