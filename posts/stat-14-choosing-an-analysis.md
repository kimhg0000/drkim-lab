---
title: "Which Analysis Do I Run? Three Questions That Choose It For You"
slug: stat-14-choosing-an-analysis
deck: "Thirteen notes on statistics reduce to three questions about your question's shape, your outcome's scale and your design. Answer them in this order and most theses pick their own test."
category: statistics
date: 2026-12-14
image: assets/img/og-stat-14.png
hero: assets/img/fig-stat-14-groups.png
cover: assets/img/cover-stat-14.jpg
image_alt: "Two groups of students on a preparation-behaviour score compared with a t-test, and four year groups compared with an ANOVA"
cover_alt: "An illustrated traveller at a fork in a country path holding a compass and a map"
tags: choosing a statistical test, t-test, ANOVA, regression, logistic regression, research design
---

Part 13 ended with a promise: that the next note would stop describing tests one at a time and show the order in which you choose one. This is that note, and it is the map for the twelve before it.

By now the toolbox is full. Descriptive statistics, correlation, hypothesis tests, the t-test, ANOVA, simple and multiple regression, logistic regression. A full toolbox is exactly when the hand stops. A results chapter sits open on the desk, the data file is loaded, and the question is no longer "how does a t-test work" but "which of these does my study actually need".

<figure>
  <img src="{{ROOT}}assets/img/cover-stat-14.jpg" alt="An illustrated traveller in a long coat stands at a fork where three paths divide, holding a brass compass in one hand and a folded map in the other" width="1200" height="750" loading="lazy">
  <figcaption>A compass does not choose the road. It keeps you honest about which one you are on, which is what the three questions below are for.</figcaption>
</figure>

The question shows up in review, too, in the form of one sentence: why did you choose this analysis? The answer is never "because it is the one I know". Choosing an analysis is not choosing a menu item in the software; it is compressing a research question into a single sentence, and then letting the sentence pick.

## Three questions, in this order

The first question is what kind of question you are asking. Are you asking whether groups differ, or whether variables move together and one predicts another? The first kind is a group comparison; the second is a relation and a prediction. The t-test in [Part 9]({{ROOT}}posts/stat-09-t-tests/) and ANOVA in [Part 10]({{ROOT}}posts/stat-10-anova/) stand on the first side, simple regression in [Part 12]({{ROOT}}posts/stat-12-simple-linear-regression/) on the second.

The second question is the scale of the outcome. Is the dependent variable a score, or a category with two values? A continuous outcome sends you into linear regression; a binary outcome sends you into logistic regression. This is the fork from [Part 13]({{ROOT}}posts/stat-13-regression-types/), and missing it changes the table you will be writing, not just the numbers in it.

The third question is the design: how many groups, independent or paired, measured once or repeatedly. Two groups go to a t-test, three or more to ANOVA, the same people measured twice to a paired test or a repeated-measures model. If something has to be held constant, you move to multiple regression or ANCOVA. [Part 11]({{ROOT}}posts/stat-11-t-test-vs-anova/) shows that the t-test and ANOVA are the same test wearing different degrees of freedom.

| Question | The fork it opens | Note to reopen |
| --- | --- | --- |
| What is the question's shape? | Do groups differ, or does one variable predict another | 9 t-test, 10 ANOVA, 12 regression |
| What is the outcome's scale? | Continuous, or binary | 12 linear, 13 logistic |
| What is the design? | Two groups or more, independent or paired | 9, 10, 11 compared |
| How do the predictors enter? | All at once, or in theory-driven blocks | 13 multiple and hierarchical |

The order matters. Most people start at the bottom row, with the predictors they happen to have, and work upwards. The outcome is the one element that decides half the analysis, and it is usually settled in the research question before any data are collected.

::: note The sentence test
Write the finding as one sentence of plain language before you run anything: "Students in year 4 prepare more than students in year 1", "self-efficacy predicts preparation behaviour", "students who score higher on self-efficacy are more likely to attend". The verb in that sentence tells you the family of analysis. "More than" is a comparison, "predicts" is a regression, "more likely to" is a binary outcome.
:::

## One dataset, four questions

The 180-student dataset from Part 13 is still on the desk, so the same rows can answer four different questions without changing a single value. The variables are career preparation behaviour (0 to 60), career decision self-efficacy (1 to 5), sex, year of study and whether the student attended a career programme.

**Does preparation differ by sex?** Two groups, so an independent-samples t-test. The 74 men average 33.5 (<i>SD</i> = 8.7) and the 106 women 32.6 (<i>SD</i> = 7.9), <i>t</i>(178) = -0.70, <i>p</i> = .487, <i>d</i> = -0.11. The difference is 0.87 points, smaller than its own standard error. Following the rule from [Part 8]({{ROOT}}posts/stat-08-p-values/), the sentence is not "there was no difference" but "no difference was detected".

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-14-groups.png" alt="Left: 74 men and 106 women on a preparation score with group means and 95% confidence intervals, t(178) = -0.70. Right: four year groups with means from 30.0 to 35.8, F(3, 176) = 4.07" width="1600" height="780" loading="lazy">
  <figcaption>Left: two groups, so a t-test, and the two means sit inside each other's intervals. Right: four year groups, so an ANOVA, and the fourth-year mean finally separates. Both panels are the same 180 students.</figcaption>
</figure>

**Does preparation differ by year of study?** Four groups, so a one-way ANOVA. Year 1 averages 30.0, year 2 33.4, year 3 32.0 and year 4 35.8, <i>F</i>(3, 176) = 4.07, <i>p</i> = .008, η² = .06. Significant, and silent about which year differs from which: that is what the post hoc comparison in [Part 10]({{ROOT}}posts/stat-10-anova/) is for.

**Does self-efficacy predict preparation?** Two continuous variables with a direction, so a simple regression. <i>B</i> = 7.05, <i>SE</i> = 0.80, <i>t</i>(178) = 8.87, <i>p</i> < .001, <i>R</i>² = .31. One point of self-efficacy goes with 7.05 points more preparation, and the line accounts for 31 percent of the variance. The verb stays "predicts", for the reason given in [Part 12]({{ROOT}}posts/stat-12-simple-linear-regression/).

**Can attendance be predicted?** The outcome is 0 or 1, so logistic regression. One point of self-efficacy multiplies the odds of attending by 7.52, <i>OR</i> = 7.52, 95% CI [3.83, 14.76], with 72.2 percent of students classified correctly. Part 13 reported 6.22 for the same data, because that model also carried perceived barriers. Change the model and the coefficient moves; the data did not change at all.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-14-models.png" alt="Left: scatterplot of self-efficacy against preparation with a fitted line of slope 7.05. Right: the same students coded 0 or 1 for attendance with a logistic curve, odds ratio 7.52" width="1600" height="790" loading="lazy">
  <figcaption>Left: a score predicted from a score, so a line, <i>B</i> = 7.05. Right: a yes-or-no outcome, so an S-curve and an odds ratio of 7.52. Same 180 students in both panels.</figcaption>
</figure>

Four questions, one dataset, four names. What changed was never the data. If the method seems to choose itself here, that is the point: the question is doing the choosing, and the analysis is only following it.

## The order to answer them

In a thesis, the sequence is fixed and short.

**Settle the outcome first.** What are you explaining? Once that is written, half the analysis is decided. Start from the predictors you happen to have and the table will end up answering a question nobody asked.

**Write the purpose as a sentence.** Differ, predict, or explain through a pathway. The verb decides the family.

**Check the design.** How many groups, independent or paired, measured once or repeatedly. The design existed before the data did, and the analysis has to follow it. A paired design analysed as independent doubles the apparent sample and halves the standard error.

**Decide what is held constant.** Covariates go into multiple or hierarchical regression; a moderator becomes an interaction term; a mediator becomes a path model. Parts 15 and 16 take the last two properly, and [Part 13]({{ROOT}}posts/stat-13-regression-types/) has the names for now.

## Where each note fits

The thirteen notes fall into two blocks. Parts 1 to 5 are the reading skills: mean and standard deviation, dispersion, the normal curve and z-scores. Without them the output of a test is a column of numbers nobody can interpret. [Part 6]({{ROOT}}posts/stat-06-correlation-and-spurious/) builds the habit of looking at the relationship before testing anything, and [Part 7]({{ROOT}}posts/stat-07-hypothesis-testing/) and Part 8 give every later test its grammar of hypotheses and p-values.

Parts 9 to 13 are the analyses themselves: two groups, three or more, the comparison between the two, then prediction with one predictor and with several.

| Part | Note | Open it when |
| --- | --- | --- |
| 1 | [What statistics is for]({{ROOT}}posts/stat-01-what-is-statistics/) | You have to justify statistics in the first chapter |
| 2 | [Descriptive and inferential]({{ROOT}}posts/stat-02-descriptive-vs-inferential/) | You need to separate sample from population |
| 3 | [Mean, median, mode]({{ROOT}}posts/stat-03-central-tendency/) | You are summarising a sample in one line |
| 4 | [Range, variance, SD]({{ROOT}}posts/stat-04-dispersion/) | You have to show spread numerically |
| 5 | [Normal curve and z-scores]({{ROOT}}posts/stat-05-normal-and-z-scores/) | You are turning a score into a position |
| 6 | [Correlation and spuriousness]({{ROOT}}posts/stat-06-correlation-and-spurious/) | Two variables should be looked at before any test |
| 7 | [Hypotheses and the null]({{ROOT}}posts/stat-07-hypothesis-testing/) | You are writing the testing procedure |
| 8 | [p-values and alpha]({{ROOT}}posts/stat-08-p-values/) | You are writing or reading a p-value sentence |
| 9 | [t-tests]({{ROOT}}posts/stat-09-t-tests/) | Two group means need comparing |
| 10 | [ANOVA]({{ROOT}}posts/stat-10-anova/) | Three or more groups, or a post hoc is due |
| 11 | [t-test or ANOVA]({{ROOT}}posts/stat-11-t-test-vs-anova/) | The two are confused in your head |
| 12 | [Simple regression]({{ROOT}}posts/stat-12-simple-linear-regression/) | A prediction and an R² are due |
| 13 | [Types of regression]({{ROOT}}posts/stat-13-regression-types/) | Multiple, hierarchical or logistic needs telling apart |

## Four habits that return a chapter

**Three t-tests for three groups.** Each test carries its own 5 percent, so three of them inflate the type I error rate to about 14 percent, as Part 10 shows. Three or more groups get one ANOVA and a post hoc.

**A causal verb for a correlation.** Two variables moving together and one changing the other are different sentences. Without a longitudinal design or an experiment, the sentence keeps "associated with" or "predicted".

**A straight line for a yes-or-no outcome.** Code attendance as 0 and 1 and the line leaves the interval where a probability lives. That is the picture in Part 13, and the fix is logistic regression, not a footnote.

**Choosing the blocks after seeing the results.** In hierarchical regression the entry order is an argument from theory, written before the output is read. It is also why reviewers ask for the reversed order as a robustness check.

## The two sentences

The work of this note is not another test. It is getting the thirteen you already know back off the shelf: three questions settle the name of the analysis, and once the name is settled the only work left is reading the table.

Part 15 turns to [mediation]({{ROOT}}posts/stat-15-mediation/), the first of the family left standing at the end of Part 13: why a result came out the way it did, told as a pathway. Part 16 follows with [moderation]({{ROOT}}posts/stat-16-moderation/): for whom and when that effect is stronger.

> **1.** Three answers pick almost every analysis: is the question a comparison or a prediction, is the outcome continuous or categorical, and how many groups with what design.
>
> **2.** Once the name is settled the remaining work is reading the table. B and β, R² and ΔR², the odds ratio and the p-value each have a note in this map; open that one and leave the rest closed.

All thirteen notes are collected under [statistics]({{ROOT}}category/statistics/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5th ed.). SAGE.
- Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied logistic regression* (3rd ed.). Wiley.
