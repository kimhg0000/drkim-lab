---
title: "Latent Profile Analysis: Sorting People Rather Than Variables"
slug: stat-19-lpa
deck: "Part 18 drew arrows between latent variables. Latent profile analysis turns the question around: which people share the same shape of scores, how many shapes are there, and how sure is the model about each person?"
category: statistics
date: 2026-12-19
image: assets/img/og-stat-19.png
hero: assets/img/fig-stat-19-profiles.png
cover: assets/img/cover-stat-19.jpg
image_alt: "Line chart of four latent profiles across four standardized career indicators: Prepared is above average on all, Early committed is high on decidedness and confidence but low on exploration and preparation, Exploring undecided is high on exploration only, and Avoidant is low on all four"
cover_alt: "Standardized indicator means for four latent profiles across career exploration, decidedness, confidence and preparation behaviour"
tags: latent profile analysis, person-centered approach, mixture models, class enumeration, entropy, APA reporting
---

Parts 13 to 18 stayed on the variable side. Regression, ANOVA, SEM: the question was always how one variable moves with another. This note asks a different question of the same kind of data. Not how much exploration predicts preparation behaviour, but which students share the same pattern across four scores, and how many distinct patterns there are.

That is latent profile analysis (LPA), the continuous-indicator member of the finite mixture family. It sits on the person-centered branch of the map in [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). For the variable-centered ladder that leads here, [Part 17]({{ROOT}}posts/stat-17-efa-cfa/) builds the factors and [Part 18]({{ROOT}}posts/stat-18-sem/) draws the paths between them. LPA does not build factors. It sorts rows.

The worked example is 500 university students and four career-identity indicators measured as five-point subscale scores: career exploration, career decidedness, career confidence, and preparation behaviour. The data are simulated for the example, as in earlier parts, and every number below comes from the EM fits computed for this note.

## People or variables

A variable-centered model describes the average relation. Career exploration correlates with preparation behaviour, and the correlation is one number for the whole sample. A person-centered model asks whether the sample is made of subgroups whose patterns differ. "Exploration is high but decidedness is not" is a statement about people, not about a correlation.

LPA is the version for continuous indicators such as scale means or factor scores. When the indicators are categorical, the same idea is called latent class analysis (LCA). The names are close enough to mix up; the input scale is what separates them.

The word latent means the groups are not observed. No one hands you a column called profile membership. The model infers subgroups behind the joint distribution of the indicators, and the researcher's job is to choose how many, check whether they replicate, and read them carefully. That last part is a judgement, which is why the labels in this note should be read as descriptions of a shape rather than as diagnoses.

## What the four profiles look like

I will give the answer before the machinery, because the plot is easier to read than the procedure. A four-profile solution comes out as follows.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-19-profiles.png" alt="Line chart of four latent profiles across four standardized indicators: Prepared 29.6% is above average on all four, Early committed 19.8% is high on decidedness and confidence but low on exploration and preparation, Exploring undecided 21.4% is high on exploration only, and Avoidant 29.2% is low on all four" width="1816" height="1035" loading="lazy">
</figure>

The z-scores are relative to the full sample, with mean 0 and standard deviation 1. What matters is that the four lines differ in shape, not only in height. One is above average everywhere, one is above average on exploration alone, one is high on decidedness and confidence but low on exploration and preparation, and one is below average everywhere. In the table the scores are in indicator order: exploration, decidedness, confidence, preparation.

| Profile | n (%) | z (expl, dec, conf, prep) |
| --- | --- | --- |
| Prepared | 148 (29.6) | +.66, +1.01, +1.11, +1.35 |
| Early committed | 99 (19.8) | −.88, +.72, +.52, −.50 |
| Exploring, undecided | 107 (21.4) | +1.11, −.86, −.71, −.47 |
| Avoidant | 146 (29.2) | −.91, −.89, −.96, −.69 |

The **Prepared** group (148 students, 29.6%) is above the sample mean on all four indicators: exploration .66, decidedness 1.01, confidence 1.11, preparation 1.35. This is the shape you would expect from students who have explored, decided, and started acting on the decision. Exploration is the lowest of the four scores, which suggests that some of these students settled on a direction a while ago and their exploration has slowed down.

The **Early committed** group (99, 19.8%) shows the opposite pattern to the explorers: exploration −.88, decidedness .72, confidence .52, preparation −.50. They have decided and feel confident, but they hardly explored and have not done much to prepare. It is close to what Marcia called foreclosure: a commitment made early, often from external expectation, without the self-exploration that usually comes first.

The **Exploring, undecided** group (107, 21.4%) is the mirror image on exploration: 1.11, the highest of the four groups, with decidedness −.86, confidence −.71, preparation −.47. These students are looking around but cannot settle, and their confidence about the decision is low. This is the student who turns up in career counselling with a long list of options and no choice.

The **Avoidant** group (146, 29.2%) is below average on everything, from −.69 to −.96. The scores alone cannot tell whether these students are actively avoiding the question or simply have not needed to ask it yet. Both situations can produce the same pattern.

## How the model gets there

LPA treats the data as a mixture of K normal distributions. Each profile has its own mean vector on the indicators and, in the specification used here, its own covariance matrix, so profiles can differ in spread as well as in location. A person's membership is not observed, so the model computes the posterior probability that each person belongs to each profile.

Estimation is by EM. Start with arbitrary membership probabilities, use them to compute each profile's means and covariances (the M step), use the new parameters to recompute the membership probabilities (the E step), and repeat until the log-likelihood stops improving. Different random starts are tried because mixture models have local maxima, and the best log-likelihood is kept.

Nothing about a person is cut in half by this procedure. A borderline case can be assigned .91 to Prepared and .09 to Exploring, and the recommended classification is simply the larger probability. The probabilities are kept because they carry the model's uncertainty about the classification, and that uncertainty later decides how auxiliary variables should be tested.

In software, this is Mplus (TECH11 for posterior probabilities, TECH14 for the bootstrap likelihood ratio test) or R packages such as tidyLPA and mclust. All of them report the same core table: fit indices, and profile means with class sizes.

## How many profiles?

The number of classes is the first thing the researcher has to decide, and it is not chosen in advance. Fit k = 1, then k = 2, and so on, and compare the solutions on the criteria below.

| k | AIC | BIC | aBIC |
| --- | --- | --- | --- |
| 1 | 4,423.5 | 4,482.5 | 4,438.1 |
| 2 | 3,881.6 | 4,003.9 | 3,911.8 |
| 3 | 3,755.9 | 3,941.3 | 3,801.6 |
| 4 | 3,637.5 | 3,886.2 | 3,698.9 |
| 5 | 3,630.5 | 3,942.3 | 3,707.5 |

The information criteria are all "lower is better" and all add a complexity penalty, but the penalty differs. BIC is the heaviest; aBIC is the sample-size adjusted version (Sclove, 1987); AIC penalises least and therefore keeps rewarding extra classes.

| k | Entropy | Smallest class | BLRT p |
| --- | --- | --- | --- |
| 1 | - | 500 (100%) | - |
| 2 | .981 | 247 (49.4%) | .020 |
| 3 | .979 | 99 (19.8%) | .020 |
| 4 | .976 | 99 (19.8%) | .020 |
| 5 | .971 | 14 (2.8%) | .529 |

Entropy runs from 0 to 1 and rises as the classification gets sharper; in the Mplus convention, .80 and above is comfortable. The smallest class column gives the size and share of the smallest profile. The last column is the bootstrap likelihood ratio test (BLRT) comparing k with k − 1 over 50 resamples: a small p-value means the k-class model fits better than the (k − 1)-class model.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-19-fit-elbow.png" alt="Left: AIC, BIC and aBIC against number of profiles for k = 1 to 5, with BIC and aBIC reaching their minimum at k = 4 and rising at k = 5. Right: entropy bars for k = 2 to 5 between .971 and .981, with smallest class shares 49.4, 19.8, 19.8 and 2.8 per cent" width="1757" height="980" loading="lazy">
</figure>

Read the numbers together. AIC reaches its minimum at k = 5 (3,630.5) but barely improves on k = 4 (3,637.5); with its small penalty, AIC is known to keep drifting toward larger models. BIC and aBIC both bottom out at k = 4 (3,886.2 and 3,698.9) and rise at k = 5 (3,942.3 and 3,707.5). The k = 5 solution contains a class of 14 students, 2.8% of the sample, below the conventional 5% floor. The BLRT is significant up to k = 4 (p = .020) and not at k = 5 (p = .529). Entropy stays above .97 for k = 2 to 4.

So the choice here is k = 4: the heaviest criteria are lowest there, the smallest class is 19.8%, the BLRT supports it, and all four profiles are interpretable. In real data the criteria disagree often enough to be annoying: BIC may point to three, aBIC to five, BLRT to four. When that happens, do not let one index decide. Read the smallest class size, the interpretability of the profiles, and the theory together, and report the fit table for every k you fitted rather than only the winner. Nylund, Asparouhov and Muthén (2007) found in their simulation that BIC and BLRT together recovered the true number of classes best, with BLRT and aBIC reliable but BIC tending to under-select in some conditions.

An APA sentence for the enumeration can read: "Latent profile analysis supported a four-profile solution. BIC (3,886.2) and aBIC (3,698.9) were lowest at k = 4; entropy was .976; the bootstrap likelihood ratio test was significant through k = 4 (p = .020) and non-significant at k = 5 (p = .529). The smallest profile contained 19.8% of the sample."

## What k-means does differently

The most common question about LPA is how it differs from k-means clustering. On well-separated data the partition itself can be almost identical. Fitting k-means with k = 4 to these same indicators gives cluster sizes of 107, 100, 147 and 146, which against the LPA sizes of 148, 146, 99 and 107 is the same split of the same people with the labels shuffled.

Three things still differ. First, k-means cuts: each person goes to exactly one cluster. LPA assigns a probability, so a borderline case can sit at .52 against .48. Second, k-means has no likelihood, only heuristics such as the elbow plot; LPA can compare k with AIC, BIC, aBIC, entropy and the BLRT. Third, k-means measures distance in the raw metric and assumes clusters of similar shape, so an indicator with a large variance dominates the distance; LPA lets each profile have its own covariance matrix and standardising the indicators removes the unit problem.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-19-posterior.png" alt="Top left: k-means scatter on the first two principal components with four hard cluster colours and cluster centres. Top right: the same scatter coloured by LPA profile, with fading colour for less certain assignment and circles around the 11 cases whose maximum posterior is below .80. Bottom: stacked bar charts of membership probabilities for the ten least certain cases, the first split .52 against .48" width="1722" height="1653" loading="lazy">
</figure>

The left panel is the k-means partition; the right panel is the LPA classification of the same rows. Lighter points are less certain assignments, and circles mark the 11 students (2.2%) whose largest posterior probability is below .80. The bars below show the ten least certain cases: the first person is assigned .52 to one profile and .48 to another. K-means would have placed that person in one group with certainty.

The practical rule follows from this. On separated data the two methods can agree on who belongs with whom, and it is still wrong to report k-means and call it LPA: the probabilistic membership and the model-based choice of k are the method, not decoration.

## After the profiles: the three-step approach

Once profiles exist, the next questions are usually about other variables. Do the profiles differ on grades or dropout intention? Does gender or year of study predict membership?

The intuitive move is to save the classified group as a variable and run an ANOVA or a t-test. It is simple and it carries the classification error straight into the test: a student with a posterior of .52 counts as 100% certain in their assigned group, which shrinks the standard errors and makes p-values look better than they are.

The standard fix is the three-step approach. In step one, estimate the latent profile model with no auxiliary variables. In steps two and three, analyse auxiliary variables while correcting for classification error. In Mplus this is the `AUXILIARY` option with R3STEP and BCH.

R3STEP estimates a multinomial logistic regression of profile membership on covariates such as gender, year and major satisfaction (Vermunt, 2010; Asparouhov & Muthén, 2014). BCH compares the mean of an outcome such as grade point average or depression across profiles, weighting by the posterior probabilities (Bolck, Croon, & Hagenaars, 2004; Bakk & Vermunt, 2016, showed it holds up for small classes). Both are called in a single line in Mplus. In R, tidyLPA covers profile estimation but not the three-step procedures, so Mplus or a specialised package is the usual route.

When classification is poor (entropy below roughly .70), the gap between a naive ANOVA and a three-step result can be substantial, so say which method was used when you report an auxiliary analysis.

## Four traps

**Choosing k from the BIC minimum alone.** BIC tends to under-select when the classes overlap or the sample is small, and AIC tends to over-select. Look at several indices, the smallest class, the BLRT, and whether the profiles make sense. Report every k that was fitted.

**Keeping a class below about 5%.** A 2.8% class in one sample is often a handful of unusual rows or a local maximum that will not replicate. The k = 5 solution here has exactly that shape: 14 students in a class of their own. A profile that small cannot carry a name into the discussion section.

**Running ANOVA on classified groups.** Hard classification ignores posterior uncertainty. Use BCH or R3STEP, or model the outcome given the posterior probabilities. If the sample is large and entropy is above .90 the difference is usually small, but the reviewer will ask.

**Ignoring units and outliers.** If indicators have different spreads, the largest-variance indicator dominates distance-based methods and can also distort the mixture if scales differ wildly. Standardise the indicators for interpretation, check the raw descriptives, and whenever a small profile appears, look at the rows inside it before giving it a label. With only three or four indicators, spurious small classes are easier to produce.

::: warning
A clean profile plot is not evidence that the types are real. Mixture models with class-specific covariances can create a small class out of a handful of unusual cases, and the same data can support a different k under a different covariance specification. Report the model structure you chose, how k was chosen, and the classification diagnostics that go with it.
:::

## The two sentences

Part 17 grouped items into factors. Part 18 connected factors with paths. This note grouped people, and the next one, [Part 20]({{ROOT}}posts/stat-20-lta/) on latent transition analysis, gives those groups a time axis.

> **1.** Latent profile analysis estimates latent profiles whose indicator means and variances differ, using a probabilistic mixture model. Choose k from AIC, BIC, aBIC, entropy, the smallest-class share and the BLRT together with interpretability, and report the fit table for every k.
>
> **2.** Keep the posterior probabilities. When relating profiles to predictors or outcomes, use the three-step approach (R3STEP, BCH) rather than hard classes in an ANOVA.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map of which note to reopen is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- Asparouhov, T., & Muthén, B. (2014). Auxiliary variables in mixture modeling: Three-step approaches using Mplus. *Structural Equation Modeling, 21*(3), 329–341. https://doi.org/<wbr>10.1080/<wbr>10705511.2014.915181
- Bakk, Z., & Vermunt, J. K. (2016). Robustness of stepwise latent class modeling with continuous distal outcomes. *Structural Equation Modeling, 23*(1), 20–31. https://doi.org/<wbr>10.1080/<wbr>10705511.2014.955104
- Bauer, D. J., & Curran, P. J. (2003). Distributional assumptions of growth mixture models: Implications for overextraction of latent trajectory classes. *Psychological Methods, 8*(3), 338–363. https://doi.org/<wbr>10.1037/<wbr>1082-989X.8.3.338
- Bolck, A., Croon, M., & Hagenaars, J. (2004). Estimating latent structure models with categorical variables: One-step versus three-step estimators. *Political Analysis, 12*(1), 3–27. https://doi.org/<wbr>10.1093/<wbr>pan/mph001
- Collins, L. M., & Lanza, S. T. (2010). *Latent class and latent transition analysis: With applications in the social, behavioral, and health sciences*. Wiley. https://doi.org/<wbr>10.1002/<wbr>9780470567333
- Lo, Y., Mendell, N. R., & Rubin, D. B. (2001). Testing the number of components in a normal mixture. *Biometrika, 88*(3), 767–778. https://doi.org/<wbr>10.1093/<wbr>biomet/88.3.767
- Lubke, G., & Muthén, B. O. (2005). Investigating population heterogeneity with factor mixture models. *Psychological Methods, 10*(1), 21–39. https://doi.org/<wbr>10.1037/<wbr>1082-989X.10.1.21
- McLachlan, G. J., & Peel, D. (2000). *Finite mixture models*. Wiley. https://doi.org/<wbr>10.1002/<wbr>0471721182
- Muthén, L. K., & Muthén, B. O. (1998–2017). *Mplus user's guide* (8th ed.). Muthén & Muthén.
- Nylund, K. L., Asparouhov, T., & Muthén, B. O. (2007). Deciding on the number of classes in latent class analysis and growth mixture modeling: A Monte Carlo simulation study. *Structural Equation Modeling, 14*(4), 535–569. https://doi.org/<wbr>10.1080/<wbr>10705510701575396
- Nylund-Gibson, K., & Choi, A. Y. (2018). Ten frequently asked questions about latent class analysis. *Translational Issues in Psychological Science, 4*(4), 440–461. https://doi.org/<wbr>10.1037/<wbr>tps0000176
- Rosenberg, J. M., Beymer, P. N., Anderson, D. J., Van Lissa, C. J., & Schmidt, J. A. (2018). tidyLPA: An R package to easily carry out latent profile analysis (LPA) using open-source or commercial software. *Journal of Open Source Software, 3*(30), 978. https://doi.org/<wbr>10.21105/<wbr>joss.00978
- Sclove, S. L. (1987). Application of model-selection criteria to some problems in multivariate analysis. *Psychometrika, 52*(3), 333–343. https://doi.org/<wbr>10.1007/<wbr>BF02294360
- Scrucca, L., Fop, M., Murphy, T. B., & Raftery, A. E. (2016). mclust 5: Clustering, classification and density estimation using Gaussian finite mixture models. *The R Journal, 8*(1), 289–317. https://doi.org/<wbr>10.32614/<wbr>RJ-2016-021
- Spurk, D., Hirschi, A., Wang, M., Valero, D., & Kauffeld, S. (2020). Latent profile analysis: A review and "how to" guide of its application within vocational behavior research. *Journal of Vocational Behavior, 120*, 103445. https://doi.org/<wbr>10.1016/<wbr>j.jvb.2020.103445
- Vermunt, J. K. (2010). Latent class modeling with covariates: Two improved three-step approaches. *Political Analysis, 18*(4), 450–469. https://doi.org/<wbr>10.1093/<wbr>pan/mpq025
