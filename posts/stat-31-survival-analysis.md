---
title: "Survival Analysis: Time to a First Job, and Why Censoring Changes the Answer"
slug: stat-31-survival-analysis
deck: "Part 30 pooled fourteen studies. This one follows 500 simulated students for 24 months until a first job. The programme group reached work at a median of 12.2 months against 16.6, and the adjusted hazard ratio was 1.71 (95% CI 1.38 to 2.11). Ignoring the 139 censored students puts the 24-month employment rate at 72.2% instead of the Kaplan-Meier 76.3%."
category: statistics
date: 2026-12-31
image: assets/img/og-stat-31.png
hero: assets/img/fig-stat-31-km.png
cover: assets/img/cover-stat-31.jpg
image_alt: "Kaplan-Meier survival curves for 500 simulated students followed for 24 months to a first job. The programme group (teal) falls faster, with a median of 12.2 months against 16.6 for the comparison group (gold); 95% confidence bands surround both stepped curves, short ticks mark censorings, and a table below gives the number at risk at 0, 6, 12, 18 and 24 months."
cover_alt: "Kaplan-Meier curves for 500 simulated students: programme group in teal at a median of 12.2 months and comparison group in gold at 16.6 months, with 95% confidence bands and censor ticks"
tags: survival analysis, Kaplan-Meier, censoring, log-rank test, Cox regression, hazard ratio, time-to-event, APA reporting
---

Part 30 pooled fourteen studies into one effect size. This note changes the question from *whether* to *when*: how many months until a first job, how long before someone drops out of a programme, how many weeks until a symptom returns. In each case the outcome is a clock, and the data are incomplete by design, because observation stops before everyone has had the event.

A student who is still looking for work when the 24-month follow-up ends is not a failure. A participant who stops answering is not a non-event. Survival analysis keeps those people in the calculation for as long as they were watched, instead of dropping them or counting them as zeroes.

Earlier steps: [Part 13]({{ROOT}}posts/stat-13-regression-types/) covers regression and logistic regression, [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) is the map for choosing an analysis, [Part 27]({{ROOT}}posts/stat-27-difference-in-differences/) compares periods before and after, and [Part 30]({{ROOT}}posts/stat-30-meta-analysis/) pools effect sizes across studies.

## The outcome is a clock

In survival analysis the event is whatever you are waiting for, and survival means the event has not happened yet. If the event is a first regular job, survival is still being out of work. The same machinery covers dropping out of a programme, relapsing, or a second hospital admission.

The example here is 500 simulated university students. Half (250) joined a career counselling and employment support programme and the other 250 did not. Each was followed for up to 24 months from the start of the study, and the event is a first regular job. By the end, 361 students (72.2%) had had the event and 139 (27.8%) were censored: 104 were still out of work when the 24-month follow-up ended (administrative censoring) and 35 were lost to follow-up (random censoring).

| Group | Programme | Comparison |
| --- | --- | --- |
| Students | 250 | 250 |
| First job (events) | 197 | 164 |
| Censored | 53 | 86 |
| Age (years) | 21.6 | 21.4 |
| Female (%) | 56.0 | 54.0 |
| Self-efficacy | 3.02 | 3.04 |

Table 1 shows how similar the groups are: age, sex and self-efficacy are almost the same. The one thing that differs is programme participation.

## The Kaplan-Meier curve

The Kaplan-Meier estimator draws S(t), the probability of having no event by time t, as a staircase. At each event time it multiplies the current survival probability by (1 − d/n), where n is the number at risk just before that time and d is the number of events: S(t) = ∏(1 − d/n).

Censored people leave the risk set at the moment they are censored but never push the survival probability down. "Not employed at 24 months" is not the same information as "employed after 24 months", so a censored person contributes only the time observed. That is why the curve does not treat them as failures.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-31-km.png" alt="Kaplan-Meier curves for 500 simulated students. The teal programme curve stays below the gold comparison curve, crossing 0.5 at 12.2 months against 16.6 months. Shaded 95% confidence bands surround both step functions, vertical ticks mark censored times, and the at-risk table lists 250, 178, 117, 62 and 36 programme students and 250, 207, 160, 102 and 68 comparison students at months 0, 6, 12, 18 and 24. Log-rank chi-square(1) = 19.19, p < .001." width="1827" height="1411" loading="lazy">
</figure>

Figure 1 shows the two curves. The programme curve stays below the comparison curve. Median survival, the first time at which the survival probability falls below 0.5, is 12.2 months (95% CI 10.5 to 13.3) for the programme group and 16.6 months (14.8 to 18.3) for the comparison group.

| Group | Programme | Comparison |
| --- | --- | --- |
| Survival at 12 months | 0.51 | 0.67 |
| Survival at 24 months | 0.17 | 0.31 |
| Employed by 24 months | 83.4% | 69.3% |
| Median survival | 12.2 months | 16.6 months |
| 95% CI | 10.5 to 13.3 | 14.8 to 18.3 |

Table 2 collects the summary: 50.9 percent of the programme group and 67.4 percent of the comparison group were still without a job at 12 months, and 83.4 percent against 69.3 percent were employed by 24 months. The log-rank test compares the curves over the whole span. At each event time it computes how many programme-group events would be expected if the two groups were the same; the total is 156.0 and the observed number is 197. The squared difference over its variance gives χ²(1) = 19.19, p < .001.

## What ignoring censoring does

Count the students employed within 24 months and the naive rate is 361/500 = 72.2 percent. The Kaplan-Meier estimate of 1 − S(24) is 76.3 percent, 4.1 percentage points higher.

The gap comes from the people lost to follow-up. The naive rate keeps them in the denominator as if they had never found work. Kaplan-Meier uses the time they were watched and then lets them drop out of the risk set. By group the naive rate is 78.8 percent against the Kaplan-Meier 83.4 percent in the programme group, and 65.6 percent against 69.3 percent in the comparison group.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-31-bias.png" alt="Grouped horizontal bars of the share employed within 24 months. For all 500 students the naive share is 72.2% and the Kaplan-Meier estimate 76.3%; for the programme group 78.8% against 83.4%; for the comparison group 65.6% against 69.3%. The gaps are 4.1, 4.6 and 3.7 points." width="1779" height="1056" loading="lazy">
</figure>

Averaging time has the same problem. Take only the students who found jobs and their mean time is 10.8 months; that leaves out everyone still looking. Even averaging all observed times gives 13.6 months, below the Kaplan-Meier median of 14.3 months for the whole sample. The restricted mean survival time, the area under the Kaplan-Meier curve up to 24 months, is 14.2 months.

## Cox proportional hazards regression

Kaplan-Meier compares groups. To adjust for age, sex and self-efficacy at the same time there is Cox proportional hazards regression. It models the hazard of the event as h(t | x) = h0(t) × exp(b1x1 + b2x2 + …), where h0(t) is the baseline hazard and exp(b) is the hazard ratio (HR).

An HR above 1 means the event arrives sooner. An HR of 1.71 for the programme group means that, at any moment, a student still without a job who joined the programme has 1.71 times the hazard of the comparison student of finding one in the next month.

| Variable | HR | 95% CI |
| --- | --- | --- |
| Programme | 1.71 | 1.38 to 2.11 |
| Self-efficacy | 1.28 | 1.15 to 1.42 |
| Female | 0.78 | 0.63 to 0.96 |
| Age (1 year) | 0.99 | 0.93 to 1.05 |

Table 3 shows the multivariable model with programme, self-efficacy, sex and age. The programme HR is 1.71 (95% CI 1.38 to 2.11, p < .001). One standard deviation more self-efficacy gives HR 1.28 (1.15 to 1.42). Women have HR 0.78 (0.63 to 0.96, p = .018) and age 0.99 (0.93 to 1.05, p = .717). The crude model with only programme gives HR 1.59 (1.29 to 1.95).

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-31-hr.png" alt="Forest plot of Cox hazard ratios on a log scale with a dashed reference line at 1.0. Crude programme 1.59 (1.29 to 1.95), adjusted programme 1.71 (1.38 to 2.11), self-efficacy 1.28 (1.15 to 1.42) and female 0.78 (0.63 to 0.96) are in teal; age 0.99 (0.93 to 1.05) is in grey. Proportional-hazards test chi-square(4) = 0.95, p = .918." width="1760" height="1120" loading="lazy">
</figure>

Cox regression estimates neither the intercept nor the shape of h0(t). It uses only the order of events: among those still at risk at a given time, who had the event first. That partial likelihood is why no distribution of the times is assumed. One assumption does come with it: the hazard ratio does not change with time, the proportional hazards assumption.

## Checking proportional hazards

You can look at whether the two curves would run parallel in a log(−log S(t)) plot against log time, or test whether the Schoenfeld residuals of the Cox model are related to time. In R, cox.zph() does the test; SPSS offers a time-dependent covariate test in COXREG.

The data here were built with a constant hazard ratio, and the test agrees: χ²(4) = 0.95 (p = .918). Splitting the time axis gives crude hazard ratios of 1.66 in months 0 to 12 and 1.48 in months 12 to 24, close to each other. When the assumption fails, report hazard ratios by period, use a time-varying coefficient, or stratify the model.

## Four traps

::: warning
Survival analysis is the work of keeping the people who have not had the event in the calculation to the end.
:::

**Ignoring censoring.** The 24-month employment rate is 76.3 percent, not the naive 72.2 percent, and the mean 10.8 months among those employed is not the Kaplan-Meier median of 14.3 months.

**Collapsing time into a yes or no.** Keeping only "employed within 24 months" and running logistic regression throws away when the job came and turns people censored before 24 months into non-events. If time is the outcome, keep the time.

**Not checking the proportional hazards assumption.** One HR can hide an effect that is large early and gone later. Read the residual test and the log-log plot, and report hazard ratios by period when needed.

**Treating competing risks as censoring.** If dropping out of the programme or military service happens first, counting it as censoring overstates the employment rate. With competing risks, estimate a cumulative incidence function instead.

## The two sentences

Part 31 followed people until an event and kept censored time in the calculation. Across 500 simulated students the median time to a first job was 12.2 months in the programme group and 16.6 months in the comparison group (log-rank χ²(1) = 19.19, p < .001), and the adjusted hazard ratio was 1.71 (1.38 to 2.11).

> **1.** Survival analysis uses both the time at which the event happened and the time the event has not happened yet, turning them into a survival curve and a hazard ratio.

> **2.** With 500 students, median time to a first job was 12.2 months against 16.6 and the Cox hazard ratio was 1.71; ignoring censoring put the 24-month employment rate at 72.2% instead of the Kaplan-Meier 76.3%.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The previous note, [Part 30]({{ROOT}}posts/stat-30-meta-analysis/), pooled fourteen studies into one effect size. Logistic regression and the family of regression models are in [Part 13]({{ROOT}}posts/stat-13-regression-types/). The next note, [Part 32]({{ROOT}}posts/stat-32-missing-data-multiple-imputation/), takes up the blanks a survey leaves behind and what multiple imputation does with them.

## Sources

- Andersen, P. K., & Gill, R. D. (1982). Cox's regression model for counting processes: A large sample study. *The Annals of Statistics, 10*(4), 1100–1120. https://doi.org/<wbr>10.1214/<wbr>aos/1176345976
- Cox, D. R. (1972). Regression models and life-tables. *Journal of the Royal Statistical Society: Series B, 34*(2), 187–220. https://doi.org/<wbr>10.1111/<wbr>j.2517-6161.1972.tb00899.x
- Fine, J. P., & Gray, R. J. (1999). A proportional hazards model for the subdistribution of a competing risk. *Journal of the American Statistical Association, 94*(446), 496–509. https://doi.org/<wbr>10.1080/<wbr>01621459.1999.10474144
- Grambsch, P. M., & Therneau, T. M. (1994). Proportional hazards tests and diagnostics based on weighted residuals. *Biometrika, 81*(3), 515–526. https://doi.org/<wbr>10.1093/<wbr>biomet/81.3.515
- Hosmer, D. W., Lemeshow, S., & May, S. (2008). *Applied survival analysis: Regression modeling of time-to-event data* (2nd ed.). Wiley. https://doi.org/<wbr>10.1002/<wbr>9780470258019
- Kaplan, E. L., & Meier, P. (1958). Nonparametric estimation from incomplete observations. *Journal of the American Statistical Association, 53*(282), 457–481. https://doi.org/<wbr>10.1080/<wbr>01621459.1958.10501452
- Kleinbaum, D. G., & Klein, M. (2012). *Survival analysis: A self-learning text* (3rd ed.). Springer. https://doi.org/<wbr>10.1007/<wbr>978-1-4419-6646-9
- Peto, R., & Peto, J. (1972). Asymptotically efficient rank invariant test procedures. *Journal of the Royal Statistical Society: Series A, 135*(2), 185–207. https://doi.org/<wbr>10.2307/<wbr>2344317
- Royston, P., & Parmar, M. K. B. (2013). Restricted mean survival time: An alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. *BMC Medical Research Methodology, 13*, 152. https://doi.org/<wbr>10.1186/<wbr>1471-2288-13-152
- Schoenfeld, D. (1982). Partial residuals for the proportional hazards regression model. *Biometrika, 69*(1), 239–241. https://doi.org/<wbr>10.1093/<wbr>biomet/69.1.239
- Singer, J. D., & Willett, J. B. (2003). *Applied longitudinal data analysis: Modeling change and event occurrence*. Oxford University Press. https://doi.org/<wbr>10.1093/<wbr>acprof:oso/9780195152968.001.0001
- Stensrud, M. J., & Hernán, M. A. (2020). Why test for proportional hazards? *JAMA, 323*(14), 1401–1402. https://doi.org/<wbr>10.1001/<wbr>jama.2020.1267
- Therneau, T. M., & Grambsch, P. M. (2000). *Modeling survival data: Extending the Cox model*. Springer. https://doi.org/<wbr>10.1007/<wbr>978-1-4757-3294-8

## Software note

The simulation and every estimate are implemented directly in numpy and scipy. The dataset has 500 hypothetical students with a fixed seed (3123). Age is a normal draw around 21.4 years with a standard deviation of 1.8, clipped to 18 to 30 and rounded; female is a Bernoulli draw with probability 0.55; self-efficacy is a standard normal z rescaled to mean 3 and SD 0.55. Event times follow a Weibull proportional hazards model with shape 1.4 and scale 20: the hazard is (k/λ)(t/λ)^(k−1) exp(η), with η = ln(1.55) × programme + ln(1.25) × self-efficacy z + ln(0.88) × female + ln(1.00) × (age − 21), and the time is drawn by inverting the survival function, λ(E / exp(η))^(1/k) with E from a standard exponential. For censoring, 15 percent of students are lost at a uniform time between 2 and 22 months and the rest are censored at 24 months; the observed time is the smaller of the two and the event is an employment time at or before the censoring time. The Kaplan-Meier curve uses the product-limit estimator with Greenwood variance and log-log confidence intervals; the median confidence limits are the first times at which the confidence band crosses 0.5. The log-rank test is the Mantel-Haenszel form with hypergeometric variance. Cox regression maximises the partial likelihood with Breslow handling of ties by Newton-Raphson, and the hazard ratio interval uses the Wald standard error. The proportional hazards check is the joint score test for a linear time-varying coefficient β(t) = β + θt across the four covariates on four degrees of freedom. The restricted mean survival time is the area under the Kaplan-Meier curve from 0 to 24 months. In R, the survival package (Therneau & Grambsch, 2000) covers all of this with `survfit`, `survdiff`, `coxph` and `cox.zph`; competing risks use `cmprsk::crr` or `survival::finegray`. In Stata, `stset`, `stsum`, `stcox` and `estat phtest`; in Python, `lifelines` (KaplanMeierFitter, CoxPHFitter) or `statsmodels.duration`. Kleinbaum and Klein (2012) is a self-teaching introduction, and Therneau and Grambsch (2000) the standard reference on extensions.
