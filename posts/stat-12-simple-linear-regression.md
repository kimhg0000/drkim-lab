---
title: "Simple Regression: One Hour, 2.40 Points"
slug: stat-12-simple-linear-regression
deck: "Correlation says the two variables move together. A slope says how far, in the units the reader already understands, and that is the sentence a paper can use."
category: statistics
date: 2026-12-12
image: assets/img/og-stat-12.png
hero: assets/img/fig-stat-12-scatter-and-line.png
cover: assets/img/cover-stat-12.png
image_alt: "Title card: simple regression, one hour and 2.40 points"
cover_alt: "Cover: simple regression, part 12 of 12. The scatter and the four numbers."
tags: regression, OLS, slope, R squared, standardized coefficient, APA tables
---

The first eleven parts of this series built up to this point: describing data, then comparing groups. Part 12 changes the question. Instead of asking which group a student belongs to, it asks how much one continuous variable moves with another.

Career decision self-efficacy and career preparation behaviour. Hours of self-regulated study and achievement. Sense of belonging and persistence. Every one of those pairs appears in a social-science thesis as a regression, usually with several predictors, but the logic is easiest to see with one.

## What a correlation cannot say

Part 6 covered the correlation coefficient. It summarises the direction and strength of a relationship in one number between -1 and 1, and .64 is a fairly strong positive relationship.

A correlation cannot finish a results section, though. "Self-study hours and achievement were significantly correlated, <i>r</i> = .64, <i>p</i> < .001" is a true sentence and an incomplete one. It does not answer the question a reader will ask next: how many points is an hour worth?

The correlation coefficient has no units, so it cannot answer that. Regression can, because it fits an equation whose slope carries the units of the outcome divided by the units of the predictor.

| | Correlation | Simple regression |
| --- | --- | --- |
| The question | Do the two variables move together? | How much does Y change when X increases by one? |
| The output | One coefficient, r | An equation, coefficients, and R² |
| Direction | Symmetric, and swapping X and Y changes nothing | Asymmetric, and swapping X and Y changes the answer |
| Units | None | Units of Y per unit of X |
| Prediction | Not possible | Possible, within the observed range |
| Main assumptions | Linear relationship, roughly normal | Linearity, equal spread around the line, independent observations |
| Relationship to the other | r squared is R² | With one predictor, r = β |

Two rows in that table matter more than the rest. The first is symmetry: correlation does not care which variable is which, and regression does, because you are claiming that one predicts the other. The second is the square: in a simple regression, squaring the correlation gives the coefficient of determination, R². For this data set, .64 squared is .40, and that number will come back in every paragraph that follows.

## The equation is a line

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-12-scatter-and-line.png" alt="Scatterplot of 40 students' weekly self-study hours against achievement, with a fitted line of slope 2.40 and one student's residual marked" width="1040" height="634" loading="lazy">
  <figcaption>Forty students, one line, and one student 23 points above where the model placed them. The dashed segment is that student's residual.</figcaption>
</figure>

Forty education graduate students report their weekly hours of self-regulated study, between 3 and 20, and take a 100-point achievement test. Put hours on the horizontal axis and scores on the vertical axis, fit a line, and the equation comes out as:

> Y = 34.8 + 2.40X + e

Each part does a different job.

**The intercept, 34.8**, is the predicted score when X is zero. In this sample nobody studies zero hours, so the number is best read as the height at which the line crosses the vertical axis, not as a claim about students who never open a book. Interpreting an intercept outside the observed range is a small habit with large consequences, and it comes back in the traps at the end.

**The slope, 2.40**, is the finding. One additional hour of self-study is associated with 2.40 additional points. Five hours of difference is 12 points of difference. This is the number that goes in the abstract, because it is the only number in the output that a reader can apply to a student.

**The residual, e**, is the difference between a student's actual score and the score the line predicts. One student studies 12 hours and scores 86.9. The model predicts 34.8 + 2.40 × 12 = 63.6, so the residual is +23.3. That student is 23 points above the line, which is exactly the kind of case that makes a scatterplot worth drawing.

When variables are on different scales, a slope is hard to compare across predictors, which is why software also prints the standardised coefficient, β. It is the slope after both variables have been converted to standard deviation units, so it has no units at all. In a simple regression, β equals the correlation, .64 here.

## Why this line

There are infinitely many lines that could pass through 40 points. The rule that picks one is ordinary least squares: choose the line that makes the sum of the squared residuals as small as possible.

Squaring does two jobs. It removes the sign, since positive and negative residuals would otherwise cancel: a line that is 23 points too high for one student and 23 points too low for another would look perfect if you simply added the errors. And it punishes large misses more than small ones, since a 20-point error contributes four times as much as a 10-point error. The fitted line is the one that avoids big misses even at the cost of small ones.

The slope that results has a simple form: the covariance of X and Y divided by the variance of X. When X moves a lot and Y follows, the slope is steep. When X moves and Y ignores it, the slope is flat.

One property of the solution is worth remembering. The least-squares line always passes through the point where both variables are at their means. Here that is 10.3 hours and 59.5 points, and 34.8 + 2.40 × 10.3 = 59.5. That is why the line sits in the middle of the cloud rather than above or below it.

> Least squares is the rule that picks the line with the smallest squared residuals. Removing the sign and penalising large misses are the two reasons it is squared, not a mathematical decoration.

## Four numbers in the table

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-12-table-four-places.png" alt="Regression results table with B, standard error, beta, t and p for the intercept and for self-study hours, annotated with the four numbers to read" width="1040" height="533" loading="lazy">
  <figcaption>Four numbers, in the order a reader will look for them: the model's fit, the model's test, the slope, and whether the slope is zero.</figcaption>
</figure>

A regression table looks busy the first time. In a simple regression there are four things to read.

**R²** is .40, so self-study hours account for 40 percent of the variation in achievement scores. The remaining 60 percent belongs to other variables, measurement error, and everything the study did not measure. A high R² means the line predicts well. It does not mean the study is good, and a low R² does not mean the finding is worthless: human behaviour is noisy, and .40 is a substantial share of it.

**F** is 25.69 with 1 and 38 degrees of freedom, <i>p</i> < .001. It tests whether the model predicts better than a model with no predictors, which in a simple regression is the same as asking whether the slope is zero. With one predictor, F is the square of the slope's t, so the two tests always agree.

**B and β** are the slope in two units. B = 2.40 is points per hour. β = .64 is the same slope in standard deviation units, and it is the number to use when comparing predictors of different kinds, which matters once there is more than one of them.

**t and p** test the slope against zero. <i>t</i>(38) = 5.07, <i>p</i> < .001, and the 95 percent confidence interval for the slope runs from 1.44 to 3.36. The interval is the most useful of the three, because it translates directly into the units of the decision: an hour of study is worth somewhere between about 1.4 and 3.4 points, and the study cannot narrow it further.

## From numbers to sentences

APA style splits the model test and the coefficient test into two sentences, because they answer different questions.

> Simple linear regression showed that self-study hours significantly predicted achievement, <i>F</i>(1, 38) = 25.69, <i>p</i> < .001, <i>R</i>² = .40. Each additional hour of self-study was associated with a 2.40-point increase in achievement, <i>B</i> = 2.40, <i>SE</i> = 0.47, β = .64, <i>t</i>(38) = 5.07, <i>p</i> < .001, 95% CI [1.44, 3.36].

The first sentence says the model is worth reading. The second says what the model found. Under a table, a note in the same order saves the reader from hunting:

> Note. The dependent variable is achievement out of 100, n = 40. R² = .40, F(1, 38) = 25.69, p < .001. B is the unstandardised coefficient and SE its standard error.

::: note What the sentence may not say
Write "predicted" or "was associated with". Do not write "caused", "increased", or "led to" unless the design supports it.

The verb is where most regression sections overreach, and it is the first thing a careful reviewer circles. A cross-sectional survey cannot carry a causal verb, no matter how small the p value.
:::

## Three traps

**Reading a regression as a causal claim.** A slope describes how two variables move together in one sample. Whether hours cause achievement, whether achievement causes students to study more, or whether a third variable drives both, is a question about design. The sentence "self-study hours predicted achievement" is defensible. "Self-study hours raised achievement" is not, unless the hours were manipulated.

**Predicting outside the data.** The observed range is 3 to 20 hours. Put 40 hours into the equation and the model returns 130.8 points on a test marked out of 100. The arithmetic is correct and the answer is nonsense, because the line was estimated from students who studied between 3 and 20 hours. Regression lines are local instruments.

**Reading the table before the scatterplot.** Regression assumes the relationship is a straight line, that the spread around the line is roughly constant, and that observations are independent. A curve, a cluster, or one extreme case can bend the line without leaving any trace in R². Plot the data first, and plot the residuals after. A residual plot that fans out, or that bends, is telling you the model is misspecified even when the p value is small.

## The short version

> **1.** A simple regression is one line, Y = a + bX + e. The slope answers how much Y changes when X moves by one, in the units of Y, and in a simple regression the squared correlation is R².
>
> **2.** Read R² and F for the model, B and β for the slope, and t with its interval for significance. Keep the causal verb out of the sentence unless the design earned it.

That closes this run through inference, from the null hypothesis to a regression line. The next step is multiple regression, where the question stops being whether one variable matters and becomes what it is worth once the others are held constant.

All twelve notes are collected under [statistics]({{ROOT}}category/statistics/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J., Cohen, P., West, S. G., & Aiken, L. S. (2003). *Applied multiple regression/correlation analysis for the behavioral sciences* (3rd ed.). Lawrence Erlbaum Associates.
- Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5th ed.). SAGE.
