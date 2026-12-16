---
title: "Mediation: Why Did That Result Come Out That Way?"
slug: stat-15-mediation
deck: "A total effect tells you that something happened. A mediation model tells you how much of it travelled through the bridge in the middle, and the bootstrap tells you whether that share is real."
category: statistics
date: 2026-12-15
image: assets/img/og-stat-15.png
hero: assets/img/fig-stat-15-paths.png
cover: assets/img/cover-stat-15.jpg
image_alt: "Four panels: barriers against self-efficacy, self-efficacy against preparation behaviour, total and direct effects of barriers, and the three effects with 95% confidence intervals"
cover_alt: "An illustrated rope bridge spanning a misty gorge, a lone traveller halfway across"
tags: mediation analysis, indirect effect, bootstrap, PROCESS macro, Baron and Kenny, APA reporting
---

Part 14 ended with a promise, and this is it: the note after the map. The map told you which analysis answers which question. The question left over was the one reviewers ask in a single line, after the table is already written. Why did that happen?

The questions so far have been about shape. Do these groups differ, or does this variable predict that one. Both are satisfied by a number in a table. A mediation question is not satisfied so easily, because it asks about the machinery inside the effect. If career barriers go with less career preparation behaviour, is that because barriers remove something the student needed, or because barriers act on preparation directly?

That difference is not decoration. It decides what you can recommend, what you can put in a discussion section, and whether the next study manipulates the barrier or the thing behind it.

## The bridge between X and Y

Picture two cliffs with a gorge between them. A person on the near cliff can only reach the far one by walking the rope bridge. Now there are two places for a result to go wrong: the crossing, and the far cliff once the crossing is done.

<figure>
  <img src="{{ROOT}}assets/img/cover-stat-15.jpg" alt="A narrow rope footbridge between two rock cliffs above a misty gorge, with one traveller in a dark coat halfway across" width="1200" height="750" loading="lazy">
  <figcaption>The mediator is the bridge, and the indirect effect is the part of the change that happens while crossing it.</figcaption>
</figure>

In a mediation model that bridge is the mediator, M. If X affects Y, some of that effect can travel through M. Put perceived career barriers as X, career decision self-efficacy as M and career preparation behaviour as Y, and the claim becomes a sentence: higher barriers go with lower self-efficacy, and lower self-efficacy goes with less preparation.

The statistics then answer one question about that sentence. How much of the total effect actually crossed the bridge?

Mediation and moderation get mixed up constantly, and the distinction fits in one line.

::: note Mediation or moderation
Mediation explains *why* something happened, as a pathway. Moderation explains *for whom* or *when* it happens more strongly, as a condition. Part 16 takes moderation; today there is one bridge.
:::

## Four numbers, one of them multiplied

A simple mediation model produces four numbers, and one of them is a product of two others.

**The total effect, c.** Y regressed on X alone. Everything X does to Y, direct and indirect together.

**The a path.** M regressed on X. How far the cause moves the mediator.

**The b path.** Y regressed on X and M together, read at the coefficient for M. This is the part people miss: b is the effect of M *holding X constant*, not the simple slope of Y on M. The simple slope also carries whatever X is doing.

**The direct effect, c′.** The coefficient for X in that same two-predictor model. What is left of X's effect once M is in the equation.

| Path | Symbol | What it is |
| --- | --- | --- |
| X to Y, overall | c | total effect |
| X to M | a | how far the cause moves the mediator |
| M to Y, X held | b | Y change per point of M |
| X to Y, M held | c′ | direct effect, what remains |
| through M | a × b | indirect effect |

Multiply a by b and you have the indirect effect: X moves M by a, and each point of M moves Y by b, so the route through M carries a times b. The units multiply, which is why the number feels strange the first time and ordinary the second.

Then comes the identity that makes the model checkable by hand.

> c = c′ + a × b. In an ordinary least squares model with an intercept this holds exactly, in the sample. If it does not hold, the arithmetic is wrong somewhere.

That identity is a free quality check. Add the direct and indirect effects, compare with the total from the single-predictor model, and allow a little room for rounding.

## Partial, full, and the case that hides

If c′ stays significant, the model is usually called partial mediation: X still reaches Y on its own, and part of the effect goes through M.

If c′ is not significant, older papers say full mediation, as if the whole effect travelled through M. That label deserves suspicion. A non-significant coefficient is not evidence of no effect; it is a failure to detect one in this sample, which is the distinction from [Part 8]({{ROOT}}posts/stat-08-p-values/) applied to a second coefficient. With a small sample, c′ goes non-significant easily, and the label changes while the data do not.

Modern practice reports the size of the indirect effect and its interval, and lets the words follow the numbers. Full and partial are descriptions of one sample, not properties of the world.

There is also a case where the total effect hides the model completely. If the indirect and direct effects carry opposite signs, they cancel. The total effect sits near zero, the table looks like a null result, and yet both routes are real and significant. This is suppression, or inconsistent mediation. Anyone who stops at the total effect will report nothing and miss the structure.

## The same 180 students

Parts 13 and 14 used a dataset of 180 university students. The same rows are used here, with the model turned on its side: perceived career barriers (1 to 5) as X, career decision self-efficacy (1 to 5) as M, and career preparation behaviour (0 to 60) as Y. Means are 2.93, 3.39 and 32.95.

**Step one, the total effect.** Preparation regressed on barriers alone gives a slope of −4.32, <i>SE</i> = 0.79, <i>t</i>(178) = −5.47, <i>p</i> < .001, <i>R</i>² = .144. One point more of barriers goes with 4.32 points less preparation.

**Step two, the a path.** Self-efficacy regressed on barriers gives −0.32, <i>SE</i> = 0.06, <i>t</i>(178) = −5.16, <i>p</i> < .001. One point more of barriers goes with 0.32 points less self-efficacy.

**Step three, b and c′.** Preparation regressed on both gives 6.10 for self-efficacy (<i>SE</i> = 0.83, <i>t</i>(177) = 7.33, <i>p</i> < .001) and −2.35 for barriers (<i>SE</i> = 0.74, <i>t</i>(177) = −3.16, <i>p</i> = .002). The barrier coefficient shrank from −4.32 to −2.35. What left the equation is the part that went through self-efficacy.

| Path | B (SE), 95% CI |
| --- | --- |
| c, total | −4.32 (0.79), −6.10 to −2.53 |
| a, barriers to self-efficacy | −0.32 (0.06), −0.46 to −0.18 |
| b, self-efficacy to preparation | 6.10 (0.83), 4.22 to 7.98 |
| c′, direct | −2.35 (0.74), −4.03 to −0.67 |
| a × b, indirect | −1.97 (0.48), −2.95 to −1.08 |

The arithmetic checks out: −0.32 times 6.10 is −1.97, and −2.35 plus −1.97 is −4.32. The indirect route carries about 46 percent of the total effect.

Part 14 reported 7.05 for the simple slope of preparation on self-efficacy in this dataset. Today's b is 6.10 because barriers are in the model. Students with more barriers also score lower on self-efficacy, so leaving barriers out inflates the self-efficacy coefficient a little. Same data, different equation, different number.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-15-paths.png" alt="Four panels: self-efficacy against barriers with slope -0.32; preparation against self-efficacy with slopes 6.10 and 7.05; preparation against barriers with total -4.32 and direct -2.35; and a coefficient plot of the three effects with 95% intervals" width="1600" height="1500" loading="lazy">
  <figcaption>Four panels of one model: the a path, the b path before and after holding barriers constant, the total and direct effects of barriers, and all three effects with 95% intervals, none of which contains 0.</figcaption>
</figure>

## Why the bootstrap, and not a formula

One question is left: is −1.97 distinguishable from zero? The indirect effect is a product of two estimates, and a product does not follow a normal distribution. Its sampling distribution is skewed, and its shape near zero is nothing like a bell. The Sobel test assumes a normal sampling distribution anyway, which is why it has lost ground.

The current standard is resampling. Draw 180 students from the 180 with replacement, recompute a and b, multiply them. Do it 5,000 times and you have 5,000 plausible values of the indirect effect. Sort them and cut the bottom 2.5 and top 2.5 percent: that is a percentile 95 percent confidence interval.

Here the 5,000 draws average −1.96 with a standard deviation of 0.48, and the interval runs from −2.95 to −1.08. Zero is outside it. The claim "the indirect effect is zero" is rejected by this sample.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-15-bootstrap.png" alt="Histogram of 5,000 bootstrap indirect effects centred on -1.97, with the 95% interval shaded from -2.95 to -1.08 and a dashed line at zero well outside the interval" width="1600" height="820" loading="lazy">
  <figcaption>Five thousand resampled indirect effects. The interval ends at −1.08, still left of zero, which is what "significant" means here.</figcaption>
</figure>

Two habits around the bootstrap are worth naming. First, 5,000 is the number of resamples, not the sample size. Raising it smooths the interval; it does not add information. Second, reporting the interval beats reporting a verdict. "Indirect effect −1.97, 95% CI [−2.95, −1.08]" tells a reader more than "the indirect effect was significant", and reviewers increasingly ask for the former.

## Beyond Baron and Kenny

The old procedure is Baron and Kenny's three steps: X must predict Y, X must predict M, and with M in the model M must predict Y while X's coefficient drops. That is exactly the order computed above, and for a clean, partial, same-sign model it still works.

Its problems are structural. Requiring a significant total effect in step one throws away suppression models. Calling a non-significant c′ "full mediation" makes a sample-size artefact into a conclusion. And no step tests a × b itself, the number the theory is about.

What replaced it is a model run with the indirect effect tested directly, usually through Hayes's PROCESS macro (Model 4 for one mediator) with a bootstrap interval. The sentence in an APA-style results section then reads like this.

> The direct effect of career barriers on preparation behaviour was significant (<i>B</i> = −2.35, <i>SE</i> = 0.74, <i>p</i> = .002, 95% CI [−4.03, −0.67]), and the indirect effect through career decision self-efficacy was also significant (<i>B</i> = −1.97, 95% CI [−2.95, −1.08]). The indirect effect accounted for about 46% of the total effect.

If your journal prefers standardised coefficients, the same model gives a = −.36, b = .48, c′ = −.21 and an indirect effect of −.17. When variables live on different scales, the standardised version is easier to compare across studies.

## Four traps

**A causal verb on cross-sectional data.** These 180 students were measured once. Whether barriers lowered self-efficacy or low self-efficacy made barriers feel larger cannot be settled from the data, because mediation is a claim about order in time. Three waves, or an experiment that moves M, makes the claim testable.

**Reading a failed step one as no mediation.** A small total effect with opposing direct and indirect effects is a suppression model, not a null. Stop at the total and the structure stays invisible.

**Mediation mistaken for moderation.** Two mediators raise a choice between parallel and serial structure; a moderator means an interaction term and a different model. Similar names, different tables, different sentences.

**Over-trusting power.** An indirect effect is a product, so it has less power than either of its parts. A non-significant interval in a sample of 100 is weak evidence of absence. Report the interval and the size, and consider what sample the claim actually needs.

## The two sentences

Mediation is not one more test to learn. It is the step that turns a result into an explanation: three paths, four numbers, one multiplication.

Part 16 turns to [moderation]({{ROOT}}posts/stat-16-moderation/), which asks a different question about the same bridge. Not whether people cross it, but for whom it is wide and for whom it is narrow.

> **1.** The indirect effect is the share of X's effect that travels through M, computed as a × b, and the total effect splits exactly into the direct effect and that product.
>
> **2.** Because a product is not normally distributed, the indirect effect is tested with a bootstrap interval. Zero outside the interval means a real route; the size and the interval say more than the words "full" and "partial".

The whole series sits under [statistics]({{ROOT}}category/statistics/), and the map of which note to reopen is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Baron, R. M., & Kenny, D. A. (1986). The moderator–mediator variable distinction in social psychological research: Conceptual, strategic, and statistical considerations. *Journal of Personality and Social Psychology, 51*(6), 1173–1182. https://doi.org/10.1037/0022-3514.51.6.1173
- Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5th ed.). SAGE.
- Hayes, A. F. (2022). *Introduction to mediation, moderation, and conditional process analysis: A regression-based approach* (3rd ed.). Guilford Press.
- MacKinnon, D. P., Lockwood, C. M., Hoffman, J. M., West, S. G., & Sheets, V. (2002). A comparison of methods to test mediation and other intervening variable effects. *Psychological Methods, 7*(1), 83–104. https://doi.org/10.1037/1082-989X.7.1.83
- Preacher, K. J., & Hayes, A. F. (2008). Asymptotic and resampling strategies for assessing and comparing indirect effects in multiple mediator models. *Behavior Research Methods, 40*(3), 879–891. https://doi.org/10.3758/BRM.40.3.879
- Shrout, P. E., & Bolger, N. (2002). Mediation in experimental and nonexperimental studies in the social sciences. *Psychological Methods, 7*(4), 422–445. https://doi.org/10.1037/1082-989X.7.4.422
