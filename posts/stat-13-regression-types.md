---
title: "Regression, Three Ways: A Slope, a Stack, an S-Curve"
slug: stat-13-regression-types
deck: "Multiple, hierarchical and logistic regression are one family with two forks: what kind of outcome you have, and the order you let the predictors in."
category: statistics
date: 2026-12-13
image: assets/img/og-stat-13.png
hero: assets/img/fig-stat-13-slopes.png
cover: assets/img/cover-stat-13.jpg
image_alt: "Scatterplot of self-efficacy against career preparation behaviour with a fitted slope of 7.05, beside the same pairs after the controls are removed, slope 6.32"
cover_alt: "A typographic card reading Regression, three ways with a panel of three regression families and three facts"
tags: multiple regression, hierarchical regression, logistic regression, odds ratio, VIF, APA tables
---

Part 12 ended with one line through a scatterplot and a slope of 2.40 points per hour. That is the last time a regression section in a social-science thesis is that simple.

Open a results chapter and you meet a table with three columns labelled Model 1, Model 2 and Model 3, then a second table where every coefficient has been replaced by something called an odds ratio. Nothing went wrong. Those are the same procedure wearing three names, and the names are decided by two questions that are usually answered in the design, not in the software.

## Two forks, three names

The first fork is the outcome. If it is continuous, a score or a count or minutes, the family you want is linear regression, and the model is the one from Part 12 with more terms on the right-hand side. If the outcome has two categories, attended or did not, passed or failed, linear regression cannot be used at all: the line is free to leave the interval where a probability exists.

The second fork is how the predictors go in. Enter every predictor at once and you have multiple regression. Group them by theory and enter the groups in sequence and you have hierarchical regression. The arithmetic is identical; what changes is that the hierarchical table reports what each block added, which is often the actual research question.

| | Linear (simple, multiple, hierarchical) | Logistic |
| --- | --- | --- |
| Outcome | Continuous: scores, hours, counts | Binary: attended or not, passed or not |
| Equation | Y = a + bX + e | ln(p / (1 - p)) = a + bX |
| The coefficient | Change in Y per one unit of X | Change in log-odds per one unit of X |
| What the table reports | B, β, R², F | B, odds ratio, Nagelkerke R² |
| The sentence it supports | One point higher was 6.32 points higher | One point higher multiplied the odds by 6.22 |
| The usual mistake | A causal verb without a causal design | Reading an odds ratio as a probability |

Two rows are worth more than the rest. The outcome row decides which table you will be writing. The coefficient row decides which sentence you are allowed to write, and it is the row that gets ignored most often.

## Multiple regression: what holding constant means

Multiple regression is linear regression with more than one predictor. The equation keeps its shape and grows a term:

> Y = a + b₁X₁ + b₂X₂ + e

The coefficient b₁ is not "the effect of X₁". It is the change in Y for a one-unit increase in X₁ among people who have the same value of X₂. Every other predictor is held constant, which in practice means the coefficient is computed from the part of X₁ that the other predictors cannot explain.

Take a sample of 180 university students. The outcome is career preparation behaviour on a 0 to 60 scale. The main predictor is career decision self-efficacy on a 1 to 5 scale. On its own, self-efficacy has a slope of 7.05 points per point, <i>B</i> = 7.05, <i>SE</i> = 0.80, <i>t</i>(178) = 8.87, <i>p</i> < .001, <i>R</i>² = .31.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-13-slopes.png" alt="Left: 180 students' self-efficacy against preparation behaviour with a fitted line of slope 7.05. Right: the same pairs after barriers, sex and year are partialled out, with a fitted slope of 6.32" width="1040" height="630" loading="lazy">
  <figcaption>Left: one predictor, slope 7.05. Right: the same 180 pairs after the three controls are removed from both variables, slope 6.32. The cloud is thinner because the control variables took their share.</figcaption>
</figure>

Add perceived career barriers, sex and year of study, and the self-efficacy coefficient falls to 6.32, <i>B</i> = 6.32, <i>SE</i> = 0.79, <i>t</i>(175) = 8.00, <i>p</i> < .001, 95% CI [4.76, 7.88]. The model explains 42 percent of the variance, <i>R</i>² = .417, <i>F</i>(4, 175) = 31.34, <i>p</i> < .001.

That drop is not an error, and it is worth understanding rather than reporting. Students who perceive high barriers tend to score lower on self-efficacy and lower on preparation behaviour. Leave the barrier out of the model and its contribution is attributed to self-efficacy, because the two move together. The unadjusted slope was never purely about self-efficacy.

The right-hand panel of the figure is what the multiple regression actually sees. Both variables have had the control variables regressed out of them, and the slope through the residuals is the coefficient in the table. This is why the phrase is "holding constant" and not "controlling for" in the loose sense people use at lunch.

Which predictor matters most is a different question from which coefficient is largest, because the predictors are measured in different units. The standardised coefficient, β, rescales both variables to standard deviation units. Here self-efficacy is β = .50, year of study β = .25, barriers β = -.22 and sex β = -.12. A year of study is worth half of what a standard deviation of self-efficacy is worth, and no more can be said without knowing what a year of study costs.

## When the predictors are too alike

Multiple regression breaks down quietly when two predictors carry the same information. The coefficients are still printed, but their standard errors inflate, the estimates jump between samples, and a sign can flip. The model explains the outcome perfectly well while telling you nothing about which variable did it.

The diagnostic is the variance inflation factor. A VIF of 1 means a predictor is uncorrelated with the others; 10 is the conventional alarm, and 5 is the level at which people start looking. In the model above the largest VIF is 1.16, so nothing is being shared.

Now put a scale's total score and one of its subscales into the same model. The two correlate at .92, and the VIF rises to 6.55. The total model fit barely moves. You have not added information, you have added a synonym.

The fixes are unglamorous: keep one of the two, put subscales in separate models, or use the total only. The question to ask first is not "is the VIF above 10" but "are these two variables measuring the same thing", and a correlation matrix answers it before any regression runs.

## Hierarchical regression: the same arithmetic in blocks

A table of Model 1, Model 2 and Model 3 is hierarchical regression. The predictors are grouped by theory and entered in a planned order: demographics first, then the main predictor, then whatever the study is actually arguing about. Each block is a multiple regression, and the table reports what the block added.

The numbers to read are ΔR², the increase in explained variance, and ΔF, the test of whether that increase is larger than chance. With the same 180 students: sex and year entered first reach <i>R</i>² = .048, <i>F</i>(2, 177) = 4.48, <i>p</i> = .013. Self-efficacy entered second takes the model to <i>R</i>² = .375, Δ<i>R</i>² = .327, Δ<i>F</i>(1, 176) = 92.06, <i>p</i> < .001. Barriers entered third add <i>R</i>² = .417, Δ<i>R</i>² = .042, Δ<i>F</i>(1, 175) = 12.69, <i>p</i> < .001.

The order is the argument. A variable entered last gets credit only for what the earlier blocks left unexplained, and the same variable entered first would take a much larger ΔR². That is not a flaw to hide. It is the reason to state the order and its justification in the method section, and the reason a reviewer may ask for the reversed order as a robustness check.

::: note What ΔR² is not
ΔR² is not a measure of a variable's importance in the world. It is the share of variance that variable adds after the specific set of variables that came before it.

Two studies with different entry orders can report different ΔR² for the same variable and both be correct. Report the order, then the number.
:::

## Logistic regression: when the outcome is yes or no

Take the same students and ask whether they attended a career programme. The outcome is now 0 or 1, and the line from Part 12 fails in a way you can see. Fitting a straight line to the 0/1 outcome gives predicted values of -0.22 at a self-efficacy of 1.5 and 1.12 at 5.0. A probability of -0.22 cannot be explained to a reader.

Logistic regression changes the scale instead of the line. It models the odds, which is the probability of the event divided by the probability of no event: a probability of .60 is odds of .60 / .40 = 1.5. Take the natural log and the result, the log-odds, runs from minus to plus infinity, so a straight line finally fits.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-13-logistic.png" alt="Scatterplot of 180 students coded 0 or 1 for attendance, with a dashed straight fitted line leaving the 0 to 1 range and a red logistic curve staying inside it, crossing 0.5 at a self-efficacy of 3.39" width="1040" height="640" loading="lazy">
  <figcaption>Each dot is one student at 0 or 1. The dashed line is the linear fit to the same 0/1 outcome: it predicts less than no probability at the low end and more than certainty at the high end. The curve is logistic regression on the same data.</figcaption>
</figure>

The coefficient is a change in log-odds, which nobody can read at a glance, so software also prints the exponentiated coefficient, the odds ratio. In this sample, one point of self-efficacy multiplies the odds of attending by 6.22, <i>OR</i> = 6.22, 95% CI [3.09, 12.51], and one point of perceived barriers multiplies them by 0.40, <i>OR</i> = 0.40, 95% CI [0.23, 0.71]. Nagelkerke <i>R</i>² = .39 and 72.8 percent of students were classified correctly.

One unit on a five-point scale is larger than it sounds: the standard deviation here is 0.65, so an odds ratio of 6.22 per point is roughly 3.3 per standard deviation. Reporting the scale's spread next to the odds ratio saves the reader that arithmetic, and in Korean survey scales summed to 100 points it is often easier to report the OR per 10 points instead.

The mistake that survives peer review most often is reading an odds ratio as a probability ratio. An OR of 6.22 does not mean the probability is 6.22 times higher. When the baseline probability is low the probability rises by much less than the odds ratio suggests, and when the baseline is high it rises by more. If the sentence needs a probability, report predicted probabilities or average marginal effects, and keep "odds" in the sentence that reports the odds ratio.

The other logistic-specific check is the number of events. Coefficients become unstable when the events are few relative to the predictors, and the usual rule of thumb is ten events per predictor. Five predictors and thirty attendees is not a model to trust, whatever the software prints.

## The names that come after

Three more names appear in the same family and are worth recognising even before their own note.

A dummy variable turns a category into 0 and 1. Two groups need one dummy, four year levels need three, and one category is left as the reference. A polynomial regression adds X² and fits a curve when the relationship is not straight. A moderation test multiplies two predictors together and asks who the relationship is stronger for; a mediation model asks whether X reaches Y through M. Moderation and mediation each get their own part in this series, and neither is a different kind of regression: both are linear models with a specific term.

## Three habits that get a regression section returned

**Adding models until R² looks good.** R² rises whenever a predictor is added, including a random one. Adjusted R², ΔR² and a theoretical reason for each block are what a reader can actually evaluate.

**Writing the verb the design cannot carry.** "Predicted" and "was associated with" survive a cross-sectional survey. "Increased" and "led to" need the predictor to have been manipulated or measured before the outcome, and Part 12's rule has not changed.

**Reporting the table and never looking at the data.** A curve, a cluster or one extreme case bends the line without leaving a trace in R². Plot the raw relationship first and the residuals after, and for logistic models check the event count and the classification table.

## The short version

> **1.** The outcome decides the family. Continuous outcomes go to linear regression, binary outcomes to logistic regression. Inside the linear family, entering predictors at once gives multiple regression, and entering them in theoretical blocks gives hierarchical regression.
>
> **2.** Read B and β for the slopes, ΔR² and ΔF for the blocks, and the odds ratio for the logistic model. Keep the causal verb out of the sentence, and do not read an odds ratio as a probability.

Part 14 turns this list into a decision: given a research question, which of these analyses is the one to run, and in what order do you decide. The question's shape, the outcome's type and the number of groups settle most of it before the data are opened.

All thirteen notes are collected under [statistics]({{ROOT}}category/statistics/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J., Cohen, P., West, S. G., & Aiken, L. S. (2003). *Applied multiple regression/correlation analysis for the behavioral sciences* (3rd ed.). Lawrence Erlbaum Associates.
- Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5th ed.). SAGE.
- Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied logistic regression* (3rd ed.). Wiley.
