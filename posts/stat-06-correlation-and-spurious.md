---
title: "Correlation and Spurious Correlation: Moving Together Is Not Cause"
slug: stat-06-correlation-and-spurious
deck: "Ice cream sales and drowning deaths rise together every summer. The number is real; the story people tell about it is usually wrong. r, r squared, and the three gates to causation."
category: statistics
date: 2026-12-06
image: assets/img/og-stat-06.png
hero: assets/img/fig-stat-06-scatter.png
cover: assets/img/cover-stat-06.jpg
image_alt: "Title card: correlation and spurious correlation"
cover_alt: "Cover illustration: an ice cream cone and a lifebuoy sharing one beach at sunset"
tags: correlation, spurious correlation, causation, confounding, statistics basics
---

The last note measured where one score sits among its own group. This one adds a second variable and
asks a different question: when two things move together, what does that number mean?

Start with the example that will not go away. In most countries, ice cream sales and drowning deaths
rise and fall together across the year. Compute the correlation and it is strong and positive. The
correlation is not a mistake. The interpretation is.

Ice cream does not drown anyone. Summer does both: hot weather sells ice cream and sends people into
water. The number describing the relationship is accurate, and the causal story people attach to it is
wrong. Half of this note is about why that happens, and how to notice it before a reviewer does.

## Turning a moving-together pattern into one number

Plot the two variables against each other, one on each axis, and each case becomes a dot. That is a
scatter plot, and it is the first thing to look at, before any coefficient.

If the cloud of dots slopes up to the right, the variables rise together. If it slopes down, one rises
as the other falls. Statistics compresses that shape into a single number, the correlation coefficient
r.

r always lies between −1.00 and +1.00. The sign gives the direction and the absolute value gives the
strength.

::: note What r is, precisely
The correlation coefficient measures how closely two variables follow a straight line: how much of the
movement in one is matched by linear movement in the other. It says nothing about why, nothing about
which comes first, and nothing about how much one variable would change if you intervened on the other.
:::

Positive r means that when one variable is above its mean, the other tends to be above its mean too.
Negative r means the opposite. An r near zero means no linear relationship, which is not the same as no
relationship at all.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-06-scatter.png" alt="Three scatter plots: a positive correlation, a negative correlation, and a curved relationship whose r sits near zero" width="1040" height="370" loading="lazy">
  <figcaption>Three clouds, three coefficients. The third one has r at zero and a clear relationship: it simply is not a straight line.</figcaption>
</figure>

The conventional reading of magnitude comes from Cohen (1988) and is used across social science almost
as a reflex. It is a useful default, not a law: in some fields .30 is a substantial finding, and in
others .50 is disappointing.

<table>
<thead><tr><th>Absolute r</th><th>Conventional reading</th><th>Typical example</th></tr></thead>
<tbody>
<tr><td>below .10</td><td>Almost no relationship</td><td>Exam score and shoe size</td></tr>
<tr><td>.10 to .29</td><td>Weak</td><td>Conscientiousness and course grade</td></tr>
<tr><td>.30 to .49</td><td>Moderate</td><td>Job satisfaction and intention to leave</td></tr>
<tr><td>.50 to 1.00</td><td>Strong</td><td>Height and weight, or the same test taken twice</td></tr>
</tbody>
</table>

Square r and you get r², the proportion of variance the two variables share. This is the number that
keeps correlation honest. An r of .40 sounds respectable, and r² of .16 means 84% of the variance in
one variable is unrelated to the other. Correlations look larger than the overlap they describe, which
is one reason they are over-interpreted.

## Three things to check before believing r

**It only measures straight lines.** If the relationship is U-shaped, r comes out near zero even though
the variables are tightly related. Study hours and exam performance can look like this when a small
group of very anxious students over-prepares and under-performs. The remedy is the same as always: look
at the scatter plot before reading the coefficient. A single dot can hide an entire curve.

**It is sensitive to single points.** One case far from the cloud can move r from .70 to .20, or from
.10 to .60. Before removing an outlier, find out why it is there. An extreme case that is a genuine
respondent is a finding; an extreme case caused by a data entry slip is a correction, and the
difference belongs in your methods section.

**It can reverse when groups are combined.** In the 1973 Berkeley graduate admissions data, men were
admitted at a higher overall rate than women. Within most individual departments, women were admitted
at a higher rate than men. The overall pattern came from where women applied: to departments with many
applicants and few places. This is Simpson's paradox, and it means an aggregated correlation can point
the opposite way from every subgroup inside it.

## Spurious correlation: the third variable

Back to the ice cream. The correlation between sales and drownings is real. What is misplaced is the
location of the cause: the force moving both variables sits outside the pair.

Temperature does that. Hotter days increase ice cream sales and increase the number of people swimming.
Hold temperature constant, and the correlation between the other two largely disappears.

A variable outside the pair that moves both of them is called a third variable or a confounder, and the
correlation it manufactures is a spurious correlation. The arithmetic is sound; the explanation is not.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-06-confounder.png" alt="Left, ice cream sales against drowning deaths across a simulated year, coloured by temperature, r near .89; right, the same days with temperature removed, r at zero" width="1040" height="420" loading="lazy">
  <figcaption>A simulated year of days. On the left is the correlation you would report, with temperature colouring every point. On the right is what remains once temperature is held constant. The number moved; the cause was never in the pair.</figcaption>
</figure>

Real research supplies the same structure with less amusement.

Coffee drinking correlates with lung cancer across many studies. Smoking explains most of it: people who
drink a lot of coffee were also more likely to smoke, and once smoking is controlled the association
shrinks sharply.

Across countries, the number of televisions per household correlates strongly with life expectancy.
Televisions do not extend life. National income and health infrastructure raise both, and the two
variables travel together as a country gets richer.

And the joke version, which is a genuine demonstration of the problem: the number of films Nicolas Cage
appears in correlates with the number of people who drown in swimming pools in the United States. No
theory connects them. With enough pairs of time series, some will line up by chance, and a correlation
computed after the fact says nothing about mechanism.

## Three gates between correlation and cause

To claim that one thing causes another, three conditions have to hold. They are older than modern
statistics and they are still the checklist.

1. **Covariation.** When the cause changes, the effect changes. A correlation already gives you this
   one.
2. **Temporal precedence.** The cause has to come before the effect. A correlation cannot tell you
   which came first.
3. **No plausible alternative explanation.** Other variables and plain coincidence have to be ruled
   out.

The first is easy and the other two are the work. This framing is set out in Shadish, Cook, and
Campbell (2002), and it is why designs differ so much in how much causal weight they carry.

A randomised experiment is strongest, because random assignment breaks the link between the treatment
and every confounder, known or unknown. A longitudinal study that measures the same people repeatedly
can establish order in time, which a cross-sectional survey cannot. An observational study with
control variables in a regression can remove some alternatives, but only the ones you measured,
and only as well as they were measured.

## How papers report it

A correlation is reported with its coefficient, degrees of freedom, and probability: r(98) = .42,
p < .001. The number in brackets is the sample size minus two, so this result comes from 100 cases.

The p-value answers one narrow question: if there were no relationship in the population, how often
would a sample produce a correlation this large? With a large enough sample, a trivial correlation
becomes statistically significant. Significant is not the same as substantial, and r² next to r keeps
the reader oriented.

Wording matters more than students expect. A study that only computed correlations reports that two
variables "were related" or "showed a positive association". It does not report that one "affected",
"increased", or "led to" the other. If you want the causal verb, you need a design that earns it, and
the design goes in the methods section, not in the discussion.

## What these six notes add up to

Six notes, one idea: statistics is a set of instruments for making claims of a specific size. A mean
describes a sample. A standard deviation bounds it. A z-score locates one case inside a group. A
correlation relates two variables, and only a design can move that relation into causation.

Read in that order, the machinery stops looking like a sequence of tests and starts looking like a
chain of promises, each one no larger than the evidence behind it. That is the standard a thesis is
held to, and it is the same standard a reader applies when they decide whether to believe your
sentence.

From here the series changes direction. The first six notes describe data; the next ones test claims
about it. Part 7 starts the test itself, with a procedure that assumes there is no difference and then
asks whether the data can survive that assumption:
[hypothesis testing]({{ROOT}}posts/stat-07-hypothesis-testing/).

## Sources

- Bickel, P. J., Hammel, E. A., & O'Connell, J. W. (1975). Sex bias in graduate admissions: Data from Berkeley. *Science, 187*(4175), 398–404. https://doi.org/10.1126/science.187.4175.398
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference*. Houghton Mifflin.
- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
