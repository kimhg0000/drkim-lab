---
title: "I built a Career Shelf Life Test with 18 questions"
slug: career-shelf-life-test
deck: "18 either-or questions on tools, ownership and judgment. Two minutes, no account, and a free report that says which of your answers cost you years."
category: ai-workflows
date: 2026-12-16
image: assets/img/og-career-quiz.png
hero: assets/img/fig-career-quiz-question.png
cover: assets/img/cover-career-quiz.jpg
image_alt: "The Career Shelf Life Test start screen: 'In the age of AI, what's my shelf life?' next to a cartoon robot asking 'Hi, human. Mind if I take your job?'"
cover_alt: "The Career Shelf Life Test start screen, with the headline, the 18 questions and 2 minutes badges, and the robot asking to take your job"
tags: AI workflows, career psychology, AI and work, self-assessment, Career Shelf Life Test
---

The question that comes up most often about AI and work is still whether it will take my job. It used
to come up after a reorganisation; now it comes up after each model release. That is hard to answer
honestly in the abstract, so I built a narrower test: eighteen either-or questions, about two minutes,
no account. At the end you get a score, a career shelf life year, and a free report.

I built it with Claude. The English version is at quiz.deskinkorea.com/en. This post is a maker's
note: what the questions ask, how the score becomes a year, and what the report does with your
answers.

## Eighteen questions, no right answers

Every question is a pair of sentences, and you pick the one that sounds more like you. A repetitive
task takes you thirty minutes by hand: do you just do it, or spend two hours automating it? Your
manager's brief looks wrong to you: do you ask why before you start, or deliver it carefully as
asked?

The first screen carries a line I would keep even if I changed everything else about the design:

> Answer to look good and you'll get a good score. It will mean nothing. Answer as you actually are.

The questions are written so that the flattering answer and the safe answer are often different
sentences. A test you can score well on by presenting yourself well measures nothing.

<figure>
  <img src="{{ROOT}}assets/img/fig-career-quiz-question.png" alt="A question screen from the Career Shelf Life Test: 'A repetitive task takes you 30 minutes by hand', with the two answer options and ROUND 01/18 at the top right" width="1200" height="945" loading="lazy">
</figure>

## Three axes, not one number

The eighteen questions divide into three axes, six questions each, with different weights.

| Axis | Points | The question behind it |
| --- | --- | --- |
| Tools | 40 | Do you pick up the new way before it is proven? |
| Ownership | 30 | Is there anything of yours beyond the paycheque? |
| Judgment | 30 | Do you work from judgment rather than instruction? |

Tools gets the largest share because that is where the gap opens fastest right now, and it is the
axis you can move this month rather than this year. Ownership asks whether anything you made would
still exist if the job ended: a product, a client list, a body of work with your name on it. Judgment
asks whether you decide what should be done, or only how well it gets done.

Because the three axes are scored separately, zeroing one of them costs thirty to forty points, which
is four or five years on the date. A single total would hide that.

## How a score becomes a year

At the end you get a survival score out of a hundred, the three axis scores, one line of advice, and
a shelf life year on a stamp. At 80 or above the stamp reads no expiry. Below 80, the year is 2027
plus 0.12 times your score: 5% lands on 2028, 32% on 2031, 79% on 2036.

That number is not a forecast. It is your score converted into a year, and the page says so in its
own footer. I chose a year over a percentage for a dull reason: a percentage gets skimmed and a year
gets read. When the stamp says 2031, you look at it, and then you look at the axis that pulled it
down.

## My own run

My run came out at 32%, 2031. Tools 7 out of 40, Ownership 10 out of 30, Judgment 15 out of 30. The
card beside the score said to stop waiting for proof and spend thirty minutes a month with one new
tool.

<figure>
  <img src="{{ROOT}}assets/img/fig-career-quiz-result.png" alt="The result screen: a 32% survival score, a CAREER BEST BEFORE 2031 stamp, the three axis scores, and a 'Do this first' card" width="1100" height="881" loading="lazy">
</figure>

The report sits behind one button and costs nothing, with no email gate. It opens by naming what the
verdict is based on: twelve of my eighteen choices shorten my shelf life, and my weakest area is
Tools.

<figure>
  <img src="{{ROOT}}assets/img/fig-career-quiz-report.png" alt="The opening of the survival strategy report: 'Best before 2031. Here's how to extend it', with the count of risky choices and the first two strategies" width="1100" height="736" loading="lazy">
</figure>

Then three blocks. Every risky choice is shown next to the sentence you actually picked, with a
replacement move for that specific choice. Then a four-week plan for the weakest axis, written as
something you can do this month rather than a reading list. Then what you already do well and should
protect. Because each line is tied to an answer you gave, the advice stays specific to you.

## What it is not

It is not a validated psychometric instrument and not a diagnostic tool. Nobody has run it through
factor analysis, and I would not want anyone making a career decision on the number alone. The page
says this at the bottom, in smaller type.

Your answers are computed in the browser and never leave it: no account, no server, no storage. The
question order shuffles on every visit, so a second run is not a rehearsal of the first. You can
answer with the keyboard, A or B. It runs in four languages: Korean, English, Spanish and Chinese.

A short companion read sits inside the test on why jobs disappear in pieces rather than whole. It
cites its sources at the bottom, including two Fortune interviews with Jensen Huang, an Axios report
on Dario Amodei's warning about entry-level white-collar work, and eWeek's coverage of Elon Musk's
forecast about desk work and physical work.

## Two minutes

The English version is at [quiz.deskinkorea.com/en](https://quiz.deskinkorea.com/en/). The Korean one
sits at the root of the same domain, and the Spanish and Chinese versions are one click from the
language menu.

If you take it, the answer I would find useful is not your percentage. It is which axis came out
lowest, and whether you think it is fair.

## Sources

- The companion read inside the test, "AI doesn't take jobs, it takes pieces of them", and its four sources: [Fortune on Jensen Huang, 1 April 2026](https://fortune.com/2026/04/01/nvidia-ceo-jensen-huang-advice-workers-scared-ai-confusing-job-with-tools-to-do-it/), [Fortune, 29 May 2025](https://fortune.com/2025/05/29/billionaire-nvidia-ceo-jensen-huang-ai-replace-jobs-if-technology-not-embraced/), [Axios on Dario Amodei, 28 May 2025](https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic), [eWeek on Elon Musk](https://www.eweek.com/de/news/elon-musk-predicts-ai-tsunami/)
- The test itself: [quiz.deskinkorea.com](https://quiz.deskinkorea.com/) (Korean), /en/, /es/, /zh/. Score to year conversion and the eighty-point threshold are the page's own, checked on 16 December 2026.
- Every screenshot above was taken on 16 December 2026 from the live English version.
