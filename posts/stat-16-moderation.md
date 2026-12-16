---
title: "Moderation: For Whom Does the Effect Hold?"
slug: stat-16-moderation
deck: "An interaction term tests whether the slope of X on Y changes with W. Centre the variables, add the product, read ΔR², and probe the slope across groups or at −1SD, the mean and +1SD."
category: statistics
date: 2026-12-16
image: assets/img/og-stat-16.png
hero: assets/img/fig-stat-16-interaction.png
cover: assets/img/cover-stat-16.jpg
image_alt: "Scatter plot of perceived career barriers against career preparation behaviour with two regression lines by sex; the slope for men is visibly steeper than the slope for women"
cover_alt: "Scatter plot of career barriers against preparation behaviour with separate regression lines for male and female students, the male slope steeper"
tags: moderation analysis, interaction effect, simple slopes, Johnson-Neyman, mean centering, APA reporting
---

Part 15 treated mediation, the question of *why* an effect happens. Moderation asks a different question about the same slope: *for whom*, and *when*, is it stronger? A career barrier may matter a great deal to one student and hardly at all to another. One average slope cannot show that difference.

The test is a single product term in a regression. The same 180 university students from Parts 13 to 15 are still here, with barriers, sex and preparation behaviour in the same rows, so they carry this note too. It is the place next to mediation on the map in [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) and the bridge in [Part 15]({{ROOT}}posts/stat-15-mediation/).

## A moderation effect is one interaction term

Moderation means that the size of X's effect on Y depends on W. Let Xc and Wc be X and W with their means subtracted. The regression is then

> Y = b0 + b1Xc + b2Wc + b3(Xc × Wc) + e

b3 is the moderation effect. It says how much the slope of X changes when W moves one unit. At any value of W the slope of X is b1 + b3Wc, so with an interaction the effect of X is not one number but a function of W.

Centring is not about curvature. Multiplying Xc and Wc still gives straight lines; the lines fan out only because their slopes differ. Centring is about interpretation. Without it, b1 is the slope of X when W = 0, and on a 1–5 scale nobody sits at zero. With centring, b1 becomes the slope at the average of W, which is a sentence you can actually say. And b3 and its test are identical either way; only the meaning of b1 and b2 changes.

## Testing it with a hierarchical regression

The product term goes in the last step of a hierarchical regression. Step 1 enters Xc and Wc and gives R²₁. Step 2 adds Xc × Wc and gives R²₂ and b3. The test asks how much variance the product adds: ΔR² = R²₂ − R²₁, and F(1, n − 4) = ΔR² / ((1 − R²₂)/176).

The degrees of freedom are (1, n − 4) because the second model has four predictors including the constant. With one product term, this F is exactly the square of b3's t. Checking that F = t², and that the two R² values reproduce ΔR², catches a wrong model in seconds.

## The same 180 students: does sex change the barrier slope?

X is perceived career barriers (1–5, mean 2.94), W is sex (74 men, 106 women), and Y is career preparation behaviour (0–60). Sex is coded 0 and 1 with women as 1; its centred mean is 0.589.

In step 1, preparation regressed on centred barriers and centred sex gives R² = .152. Barriers: −4.41, <i>SE</i> = 0.79, <i>t</i>(177) = −5.58, <i>p</i> < .001. Sex: −1.48, <i>SE</i> = 1.16, <i>t</i>(177) = −1.27, <i>p</i> = .206.

Step 2 adds barriers × sex: b3 = 3.59, <i>SE</i> = 1.58, <i>t</i>(176) = 2.28, <i>p</i> = .024, and R² rises to .176. ΔR² = .024, <i>F</i>(1, 176) = 5.18, <i>p</i> = .024; check the square, 2.28² = 5.18.

| Predictor | B (SE) | t (p) |
| --- | --- | --- |
| Barriers (centred) | −4.34 (0.78) | −5.54 (< .001) |
| Sex (centred) | −1.55 (1.15) | −1.35 (.178) |
| Barriers × sex | 3.59 (1.58) | 2.28 (.024) |
| Constant | 33.07 (0.57) | 58.49 (< .001) |

Because b3 is positive, the barrier slope is 3.59 less negative for women than for men. Filling in the simple slope b1 + b3Wc makes that concrete: for men Wc = −0.589 and for women Wc = 0.411, which gives slopes of −6.46 and −2.86.

| Group | Simple slope (SE) | 95% CI |
| --- | --- | --- |
| Men (n = 74) | −6.46 (1.19) | [−9.15, −3.76] |
| Women (n = 106) | −2.86 (1.04) | [−5.21, −0.52] |

One point more of perceived barriers goes with 6.46 points less preparation among men and 2.86 points less among women. The difference between the two slopes, 3.59, is the interaction coefficient. The effect of X at a chosen value of W is called a conditional effect.

The sex coefficient of −1.55 (<i>p</i> = .178) is not "the sex difference". It is the sex difference at the mean of barriers. In a model with an interaction, every lower-order term is a conditional effect and has to be read with its condition attached.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-16-interaction.png" alt="Scatter plot of perceived career barriers against career preparation behaviour, with a regression line for men and one for women; the men's line falls more steeply, and the interaction is b = 3.59, p = .024" width="1600" height="1000" loading="lazy">
</figure>

In this sample the men's slope is more than twice as steep as the women's. It is one sample of 180 students, so the direction and size of a sex difference like this belong next to theory, prior evidence and the nature of the sample, not on their own.

## A continuous moderator: −1SD, the mean, +1SD

If the moderator is a group such as sex, compare the slopes by group. What if it is continuous, like self-efficacy? The usual shortcut is a median split into low and high groups, and it is a poor one: it throws away the variation that made the variable continuous, and with it the power.

Instead, compute the slope at the mean of the moderator and at one standard deviation above and below it. The slope is b1 + b3Wc everywhere, where Wc is the moderator minus its mean.

Take the same 180 students and make W career decision self-efficacy (1–5, mean 3.39, <i>SD</i> = 0.65). The question is whether barriers bite harder when self-efficacy is low. Step 1 is the direct-effect model from Part 15: barriers −2.35, <i>SE</i> = 0.74, <i>t</i>(177) = −3.16, <i>p</i> = .002; self-efficacy 6.10, <i>SE</i> = 0.83, <i>t</i>(177) = 7.33, <i>p</i> < .001; R² = .343.

Adding barriers × self-efficacy gives b3 = −1.10, <i>SE</i> = 0.95, <i>t</i>(176) = −1.16, <i>p</i> = .248. ΔR² = .005, <i>F</i>(1, 176) = 1.35. The interaction is not significant.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-16-slopes.png" alt="Three regression lines of preparation behaviour on career barriers at self-efficacy −1SD (2.74), the mean (3.39) and +1SD (4.04), all falling gently and fanning slightly; the interaction is b = −1.10, p = .248" width="1600" height="1000" loading="lazy">
</figure>

The simple slopes are −1.62 (<i>SE</i> = 0.98, <i>t</i>(176) = −1.66, <i>p</i> = .099, 95% CI [−3.82, 0.59]) at −1SD (2.74); −2.33 (<i>SE</i> = 0.74, <i>p</i> = .002, CI [−4.01, −0.65]) at the mean (3.39); and −3.04 (<i>SE</i> = 0.95, <i>p</i> = .002, CI [−5.19, −0.89]) at +1SD (4.04).

The three point estimates get steeper as self-efficacy rises, and at −1SD the interval includes zero. Read that as "when self-efficacy is low, barriers do not matter" and you would be wrong: the interaction itself was <i>p</i> = .248. When the interaction is not significant, the simple slopes are not to be read as a difference between groups. The <i>p</i> = .099 at −1SD is one estimate with its uncertainty attached, nothing more.

One more tool exists for continuous moderators. The Johnson-Neyman technique solves for the value of W at which the confidence interval of the slope crosses zero. Here that boundary is 2.99 on self-efficacy: above it, the 95% interval of the barrier slope excludes zero (134 of the 180 students). The boundary is still only as good as the interaction test, which was not significant. For now it is a picture of how a conditional effect moves across the moderator, not a finding.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-16-jn.png" alt="Line of the barrier slope on preparation across self-efficacy with a widening 95% confidence band, a horizontal zero line, and a dashed Johnson-Neyman boundary at self-efficacy 2.99; the interaction is p = .248" width="1600" height="900" loading="lazy">
</figure>

## Four traps

**Reading simple slopes after a non-significant interaction.** A significant slope in one group is not an interaction test. Test the product first.

**Treating a binary moderator like a continuous one, or the reverse.** −1SD and +1SD mean nothing for sex; a median split throws away information for self-efficacy.

**Reading a lower-order term as the unconditional effect of a variable.** With an interaction in the model, b1 is the effect at the mean of W and b2 is the effect at the mean of X.

**Stopping at p < .05.** The sex interaction explains ΔR² = .024, <i>f</i>² = .029, a small increment. Report the effect size with the p-value, and do not put a causal verb on cross-sectional data collected at one point in time.

## The two sentences

Moderation is not a separate kind of analysis. It is a product term added to the regression you already know how to run, and the term asks whether the slope of X changes with W.

> **1.** Moderation is an interaction: centre X and W, add their product, and test b3 with ΔR² (F(1, n − 4) = t²). At any value of W the slope of X is b1 + b3Wc.
>
> **2.** If the interaction is significant, compare simple slopes across groups or at −1SD, the mean and +1SD. If it is not, do not split the slopes at all.

The whole series sits under [statistics]({{ROOT}}category/statistics/), and the map of which note to reopen is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- Aiken, L. S., & West, S. G. (1991). *Multiple regression: Testing and interpreting interactions*. Sage.
- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- Bauer, D. J., & Curran, P. J. (2005). Probing interactions in fixed and multilevel regression: Inferential and graphical techniques. *Multivariate Behavioral Research, 40*(3), 373–400. https://doi.org/<wbr>10.1207/<wbr>s15327906<wbr>mbr4003_5
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Cohen, J., Cohen, P., West, S. G., & Aiken, L. S. (2003). *Applied multiple regression/correlation analysis for the behavioral sciences* (3rd ed.). Lawrence Erlbaum Associates.
- Hayes, A. F. (2022). *Introduction to mediation, moderation, and conditional process analysis: A regression-based approach* (3rd ed.). Guilford Press.
- Johnson, P. O., & Neyman, J. (1936). Tests of certain linear hypotheses and their application to some educational problems. *Statistical Research Memoirs, 1*, 57–93.
- Preacher, K. J., Curran, P. J., & Bauer, D. J. (2006). Computational tools for probing interactions in multiple linear regression, multilevel modeling, and latent curve analysis. *Journal of Educational and Behavioral Statistics, 31*(4), 437–448. https://doi.org/<wbr>10.3102/<wbr>10769986031004437
