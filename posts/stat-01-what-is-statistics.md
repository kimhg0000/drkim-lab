---
title: "What Statistics Is Actually For in Social Science"
slug: stat-01-what-is-statistics
deck: "The Greek letters on the whiteboard are the smallest part of the job. What a thousand surveys turn into on the way to a finding, and the two questions every method answers."
category: statistics
date: 2026-12-01
image: assets/img/og-stat-01.png
hero: assets/img/fig-stat-01-flow.png
cover: assets/img/cover-stat-01.png
image_alt: "Title card: what statistics is actually for in social science"
cover_alt: "Cover: a thousand answers compressed into one pattern"
tags: statistics basics, research methods, descriptive statistics, inferential statistics, graduate school
---

Somewhere in the first year of a social science doctorate, a whiteboard fills with Greek letters and
the room goes quiet. The thought in the third row is usually the same one: I came here to study
people. Why am I doing maths?

The complaint is fair. The answer is not "because science". In social science, statistics is a
reading instrument rather than a branch of mathematics, and the hard parts of a thesis are rarely the
arithmetic. They are deciding what to measure, choosing a summary that does not mislead, and knowing
how far a finding is allowed to travel.

This is the first of six notes on the basics. It covers what statistics does to a pile of data, what
it asks you to do yourself, and the two questions that every technique in the rest of the series
answers.

## A thousand surveys and the fifty-sheet problem

Suppose you study career anxiety among university students, and 1,000 of them return your
questionnaire. You now have 1,000 rows and perhaps 40 columns. Read them one sheet at a time and
something predictable happens: by sheet fifty you cannot remember what the previous respondent said,
and by sheet two hundred the pile has stopped being information and become paper.

That is not carelessness. A person is a poor instrument for 40,000 numbers, and raw data has no
shape you can see.

Statistics is the instrument that gives it a shape. A mean turns a column into one number. A
percentage turns a category into a proportion. A correlation turns two columns into one coefficient.
None of these is the data. Each is a claim about the data, small enough to hold in your head and
compare with someone else's claim.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-01-flow.png" alt="Diagram: messy individual answers pass through a statistical summary and come out as a visible pattern" width="1040" height="514" loading="lazy">
  <figcaption>One direction only. The summary is what makes the pattern visible, and the pattern is what makes a claim possible.</figcaption>
</figure>

::: note The compression is lossy on purpose
When you report a mean you have already discarded every individual score and the shape of the
distribution. A careful paper says what the summary left out: the spread, the outliers, the subgroup
where the pattern reverses.
:::

This is why the first table of a paper is not decoration. It is the author telling you which
compression they chose, so you can judge whether it was the right one for the question.

## What the software does, and what it cannot

Here is the part that surprises students who feared the maths: you will almost never compute a
standard deviation by hand. SPSS, R, and Mplus do the arithmetic, and they do it correctly.

What they cannot do is choose for you. Software will run anything you ask. A t-test on three groups,
a regression on twelve cases, a factor analysis on items that measure four unrelated things: all of
these produce output. The output is not the same as an answer.

So the work divides in three, and only one third is calculation.

<table>
<thead><tr><th>Task</th><th>Who does it</th></tr></thead>
<tbody>
<tr><td>The arithmetic</td><td>The software. You need to know what it computes and on what assumptions, not how to compute it by hand.</td></tr>
<tr><td>Choosing the analysis</td><td>You. The research question decides: group difference, association, prediction, or latent structure.</td></tr>
<tr><td>Reading the number</td><td>You. What a coefficient of .42 means for the question you actually asked, in a sentence a reader will accept.</td></tr>
<tr><td>Deciding what to report</td><td>You. Which table, which effect size, which limitation goes in the paragraph underneath.</td></tr>
</tbody>
</table>

What trips people in a viva is rarely the computation. It is being asked why a t-test rather than an
ANOVA, or what a p-value does not tell you, or why the sample is 87 when the abstract said 120.

## Two questions every method answers

Every technique in social science statistics, from a mean to a multilevel model, answers one of two
questions.

1. What does the data in front of me look like?
2. Would this hold beyond the people I measured?

The first is description. It summarises what was collected: the average age, the split by gender, the
spread of scores, the shape of a distribution. It makes no claim about anyone who did not answer.

The second is inference. It treats the sample as evidence about a population that was never fully
measured, and it therefore has to carry an estimate of its own error. That is why inferential results
arrive with a confidence interval or a p-value, and why the honest version of the sentence always
contains a hedge.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-01-two-questions.png" alt="Two panels: descriptive statistics summarise the sample, inferential statistics generalise from the sample to a population" width="1040" height="485" loading="lazy">
  <figcaption>The same dataset, two different promises. One describes the room you measured; the other makes a claim about the building.</figcaption>
</figure>

Almost everything you meet later belongs to the second question. The t-test compares two group means.
ANOVA compares three or more. Correlation and regression describe how variables move together and how
well one predicts another. Factor analysis asks whether a set of items measures a smaller number of
underlying constructs. The method names multiply; the questions do not.

::: warning A test you cannot place is a test you cannot defend
If you cannot say which of the two questions a method answers, you can still run it, and the software
will not complain. That is a different thing from being able to use it.
:::

## Where this shows up in a paper

The structure of an empirical article follows the same division.

The methods section says who was measured and how. The first results table, almost always labelled
Table 1, describes the sample: how many, how old, how many of each gender, the mean and standard
deviation of every main variable. All descriptive.

Tables 2 and 3 test things. A difference between groups, an association between variables, a model
that predicts an outcome. Here you meet t, F, r, B, and p. All inferential.

The discussion then moves back up a level. It reads the tested result against the literature and
states, in a hedged sentence, what the finding suggests about people who were never in the study.

Once you see that division, results sections stop looking like a wall of numbers. Every table is
answering one of two questions, and you can check whether it answered the question it was supposed
to.

## What the six notes cover

The series follows the order in which the concepts build on each other, not the order of a textbook.

1. **What statistics is for.** This note: compression, the software's share, and the two questions.
2. [Descriptive and inferential statistics]({{ROOT}}posts/stat-02-descriptive-vs-inferential/): one class's marks and one school's guess.
3. [Mean, median, and mode]({{ROOT}}posts/stat-03-central-tendency/): what to report when the average lies.
4. [Range, variance, and standard deviation]({{ROOT}}posts/stat-04-dispersion/): two classes with the same mean and nothing else in common.
5. [The normal distribution and z-scores]({{ROOT}}posts/stat-05-normal-and-z-scores/): where one score sits in its group.
6. [Correlation and spurious correlation]({{ROOT}}posts/stat-06-correlation-and-spurious/): why moving together is not causation.

Read them in order once. After that they work as a reference, which is how most people actually use
them.

## Three habits worth starting now

**Plot before you summarise.** A histogram costs thirty seconds and tells you whether the mean is
even a fair description. Two datasets can share a mean of 70 and look nothing alike, which is the
subject of note four.

**Put a spread beside every mean.** "Satisfaction was 3.8" is half a sentence. "3.8 (SD = 0.9)" tells
a reader whether opinions clustered or split.

**Say what the sample can support.** Your 200 undergraduates are not "university students in
general". The limitation paragraph is where you say so, in your own words, before a reviewer says it
for you.

The arithmetic will take care of itself. The judgment is the part worth practising.

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108
