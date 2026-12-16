---
title: "A best-before date for your career: what the Career Shelf Life Test measures"
slug: career-shelf-life-test
deck: "Eighteen either-or questions, two minutes, and a date stamped on the result. What the three axes measure, how a score turns into a year, and why the date is a mirror rather than a forecast."
category: ai-workflows
date: 2026-12-16
image: assets/img/og-career-quiz.png
hero: assets/img/fig-career-quiz-question.png
cover: assets/img/cover-career-quiz.jpg
image_alt: "The Career Shelf Life Test start screen: 'In the age of AI, what's my shelf life?' next to a cartoon robot asking 'Hi, human. Mind if I take your job?'"
cover_alt: "The Career Shelf Life Test start screen, with the headline, the 18 questions and 2 minutes badges, and the robot asking to take your job"
tags: AI workflows, career psychology, AI and work, self-assessment, Career Shelf Life Test
---

The career question I hear most often has not changed in three years, only its cause. It used to arrive
after a reorganisation. Now it arrives after a model release. Will AI take my job.

It is the wrong unit of worry, and it is also hard to answer honestly in the abstract. So I built a
small test that answers it in a narrower, more useful way. It is eighteen either-or questions, it takes
about two minutes, it needs no account, and it ends with a survival score and a best-before date for
your career. I built it with Claude over a couple of evenings, and the English version is at
quiz.deskinkorea.com/en.

This post is a maker's note rather than a review: what the questions ask, how the score becomes a date,
and what the report does with the answers you give it.

## Eighteen questions, no right answers

Every question is a pair of sentences, and you pick the one that sounds more like you. A repetitive task
takes you thirty minutes by hand: do you just do it, or spend two hours automating it? Your manager's
brief looks wrong to you: do you ask why before you start, or deliver it carefully as asked?

The first screen carries a line I would keep even if I changed everything else about the design:

> Answer to look good and you'll get a good score. It will mean nothing. Answer as you actually are.

That is not modesty, it is calibration. The questions are written so that the flattering answer and the
safe answer are often different sentences, and a test where you can score well by presenting yourself
well measures nothing at all.

<figure>
  <img src="{{ROOT}}assets/img/fig-career-quiz-question.png" alt="A question screen from the Career Shelf Life Test: 'A repetitive task takes you 30 minutes by hand', with the two answer options and ROUND 01/18 at the top right" width="1200" height="945" loading="lazy">
  <figcaption>A question screen. The order shuffles on every visit, so the first question is not always the same one. Screen capture from quiz.deskinkorea.com/en, 16 December 2026.</figcaption>
</figure>

## Three axes, not one number

The eighteen questions divide into three axes, and the axes carry different weights.

| Axis | Points | The question behind it |
| --- | --- | --- |
| Tools | 40 | Do you pick up the new way before it is proven? |
| Ownership | 30 | Is there anything of yours beyond the paycheque? |
| Judgment | 30 | Do you work from judgment rather than instruction? |

Tools gets the largest share on purpose. In most jobs right now that is where the gap opens fastest,
and it is the axis you can move this month rather than this year. Ownership asks whether anything you
made would still exist if the job ended: a product, a client list, a body of work with your name on it.
Judgment asks whether you decide what should be done, or only how well it gets done.

The weighting matters more than it looks. Because the three axes are scored separately, zeroing one of
them costs thirty to forty points, which is four or five years on the date. A single total would hide
that. The split is the part of the test I would defend.

## How a score becomes a date

At the end you get a survival score out of a hundred, the three axis scores, one line of advice, and a
stamp. Above eighty, the stamp reads no expiry. Below eighty, the year is 2027 plus 0.12 times your
score: 5% lands on 2028, 32% on 2031, 79% on 2036.

I want to be plain about what that number is, because it is the part most likely to be misread. It is
not a forecast. It is your score converted into a year, and the page says so in its own footer. I chose
a date over a percentage for a dull reason: a percentage gets skimmed and a date gets read. When the
stamp says 2031, you look at it, and then you look at the axis that pulled it down.

## What I got, and what the report did with it

My own run came out at 32%, stamped 2031, with the robot offering the verdict "the clearance sticker is
about to go on". Tools 7 out of 40, Ownership 10 out of 30, Judgment 15 out of 30. The card beside the
score said the first thing to do was to stop waiting for proof and spend thirty minutes a month with one
new tool, because by the time a tool is proven everyone else is already using it.

<figure>
  <img src="{{ROOT}}assets/img/fig-career-quiz-result.png" alt="The result screen: a 32% survival score, a CAREER BEST BEFORE 2031 stamp, the three axis scores, and a 'Do this first' card" width="1100" height="881" loading="lazy">
  <figcaption>The result screen. The stamp is a score converted into a year, not a prediction. Screen capture from quiz.deskinkorea.com/en, 16 December 2026.</figcaption>
</figure>

The full report sits behind one button and costs nothing, with no email gate. It opens with the sentence
that makes the whole thing worth building: twelve of your eighteen choices shorten your shelf life, and
your weakest area is Tools.

<figure>
  <img src="{{ROOT}}assets/img/fig-career-quiz-report.png" alt="The opening of the survival strategy report: 'Best before 2031. Here's how to extend it', with the count of risky choices and the first two strategies" width="1100" height="736" loading="lazy">
  <figcaption>The report opens by naming what it is working from: the number of answers that shortened the date, and the weakest axis. Screen capture from quiz.deskinkorea.com/en, 16 December 2026.</figcaption>
</figure>

Three blocks follow. Every risky choice is shown next to the sentence you actually picked, with a
replacement move for that specific choice. Then a four-week plan for the weakest axis, written as
something you can do this month rather than a reading list. Then what you already do well and should
protect. Because each line is tied to an answer you gave, the advice cannot drift into the generic
encouragement that makes most self-assessment reports useless. It can still be wrong. It cannot be
about someone else.

## Why a split beats a score

In counselling, a single number invites an argument. A client who scores low on one scale will tell you
the scale is unfair, and they are sometimes right. A profile is harder to argue with, because the
question changes from whether the number is true to why one axis sits lower than the others.

That is the only reason I think this is worth two minutes of your day. Not the percentage, not the
stamp. The moment you see Tools at 7 out of 40 and Ownership at 10 out of 30, you already know which
sentence in the report you are going to read twice.

## What it is not

It is not a validated psychometric instrument, and it is not a diagnostic tool. Nobody has run it
through factor analysis, and I would not want anyone making a career decision on the number alone. The
page says this at the bottom, in smaller type, which is where such statements belong.

Some design choices are worth mentioning because they are the ones I would look for in someone else's
test. Your answers are computed in the browser and never leave it: no account, no server, no storage.
The question order shuffles on every visit, so a second run is not a rehearsal of the first. You can
answer with the keyboard, A or B. And the whole thing exists in four languages, Korean, English, Spanish
and Chinese, each on its own address.

If the framing interests you more than the test, there is a short companion read inside it on why jobs
disappear in pieces rather than whole. It cites its sources at the bottom, including two Fortune
interviews with Jensen Huang, an Axios report on Dario Amodei's warning about entry-level white-collar
work, and eWeek's coverage of Elon Musk's forecast about desk work and physical work.

## Two minutes

The English version is at [quiz.deskinkorea.com/en](https://quiz.deskinkorea.com/en/). The Korean one
sits at the root of the same domain, and the Spanish and Chinese versions are one click from the
language menu.

If you take it, the answer I would find useful is not your percentage. It is which axis came out lowest,
and whether you think it is fair. That is the part I can still change.

## Sources

- The companion read inside the test, "AI doesn't take jobs, it takes pieces of them", and its four sources: [Fortune on Jensen Huang, 1 April 2026](https://fortune.com/2026/04/01/nvidia-ceo-jensen-huang-advice-workers-scared-ai-confusing-job-with-tools-to-do-it/), [Fortune, 29 May 2025](https://fortune.com/2025/05/29/billionaire-nvidia-ceo-jensen-huang-ai-replace-jobs-if-technology-not-embraced/), [Axios on Dario Amodei, 28 May 2025](https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic), [eWeek on Elon Musk](https://www.eweek.com/de/news/elon-musk-predicts-ai-tsunami/)
- The test itself: [quiz.deskinkorea.com](https://quiz.deskinkorea.com/) (Korean), /en/, /es/, /zh/. Score to year conversion and the eighty-point threshold are the page's own, checked on 16 December 2026.
- Every screenshot above was taken on 16 December 2026 from the live English version.
