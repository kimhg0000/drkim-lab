---
title: "Machine Learning for Prediction: When Does It Beat Regression?"
slug: stat-23-ml-prediction
deck: "Parts 1 to 22 estimated relationships and tested them. This note changes the question to prediction: 1,200 simulated students, 12 predictors, an 840/360 split and 5-fold cross-validation. Boosting lowers CV RMSE from 5.89 for OLS to 5.57, and most of that gain traces to three nonlinearities built into the data."
category: statistics
date: 2026-12-23
image: assets/img/og-stat-23.png
hero: assets/img/fig-stat-23-model-compare.png
cover: assets/img/cover-stat-23.jpg
image_alt: "Two panels by model: 5-fold CV RMSE dots from 5.57 to 6.35 and test R² bars from 0.271 to 0.456. Boosting is highlighted at 5.57 on the left and 0.456 on the right"
cover_alt: "Model comparison chart showing 5-fold cross-validation RMSE and test R² for OLS, ridge, lasso, a decision tree, random forest and gradient boosting"
tags: machine learning, prediction, cross-validation, overfitting, random forest, gradient boosting, APA reporting
---

Parts 1 to 22 asked about relationships: does X move with Y, how large is the coefficient, is the p value small. This note asks a different question. How well can we predict the score of a student we have never seen?

That question belongs to prediction models, and machine learning is the toolkit built for it. Social scientists use it to flag students at risk of dropping out, to find teenagers who would benefit from a programme, and to screen applicants for a service. Statistics has long kept two cultures apart: Breiman (2001) contrasted data modelling with algorithmic modelling, and Shmueli (2010) asked when the goal is explanation and when it is prediction.

Regression was [Part 12]({{ROOT}}posts/stat-12-simple-linear-regression/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/); the previous note, [Part 22]({{ROOT}}posts/stat-22-lda/), turned text into topic shares. This one returns to numbers with a different target.

The data are 1,200 simulated university students. Twelve predictors: career decision self-efficacy, career exploration, career barriers, major fit, social support, financial worry, GPA, counselling attendance, year of study, sleep hours, weekly work hours and gender. The outcome is a career preparation behaviour score with mean 20.9 and SD 7.7. The sample is split into 840 for training and 360 for testing, and every number below comes from the script written for this note.

## When the question changes, so does the benchmark

A regression table answers how well the model describes the people in front of it. R² is the share of variance explained; a p value asks whether a coefficient could be zero. A prediction model is judged on people it has not seen.

The two approaches line up as Table 1 does.

| | Regression | Machine learning |
| --- | --- | --- |
| Goal | Estimate a relationship | Predict new cases |
| Checked on | The fitting sample | Held-out sample |
| Reported | Coefficients, p values | RMSE, R² |
| Overfitting guard | Assumptions | Cross-validation |
| Reading | Direction and size | Importance |

In practice the two overlap: a regression can screen predictors, and importance from a prediction model can suggest a hypothesis. What differs is the benchmark for success and the language of interpretation.

The metrics change with the question. RMSE (root mean squared error) is the square root of the mean squared error. It is in the units of the outcome, so 6.15 means being about six points off, with large misses penalised more. R² on the test set is one minus squared error over total squared deviation: the share of a new student's variance the model reproduces.

A benchmark is needed. Predicting the training mean (21.0) for everyone gives a test RMSE of 8.34. That is the number to beat.

## Split first, cross-validate inside

Set the 360 test cases aside and do not look at them. Inside the remaining 840, run 5-fold cross-validation: cut the cases into five blocks, train on four (672) and score on the fifth (168), five times over, then average the five RMSEs and keep the spread.

The roles differ. Model choice and hyperparameter tuning see cross-validation scores only. The test set is opened once, at the end. If decisions follow the test score, the test set has become a validation set and no longer tells you anything new.

Preprocessing follows the same rule. Standardisation, imputation and variable selection happen inside each training fold only. Standardising the whole table before splitting leaks information from the validation block into training. In Python a Pipeline enforces the order.

## Baseline: OLS and its penalised cousins

Start with ordinary least squares on all twelve predictors. 5-fold CV RMSE is 5.89 (SD 0.33), test RMSE 6.25 and test R² 0.438. Training RMSE is 5.76, so the test cases are a little harder; the benchmark of 8.34 is beaten by 2.09 points.

Ridge and lasso shrink the coefficients with a penalty, squared for ridge and absolute for lasso, and both chose the penalty inside the cross-validation (α 38.9 and 0.013). Their CV RMSEs are 5.88 and 5.89, indistinguishable from OLS, and lasso dropped none of the twelve predictors.

Shrinkage earns its keep when predictors outnumber the sample or when variables are highly collinear. With 12 predictors and 840 cases neither applies. Reporting that there is no difference is a result too. OLS is a strong baseline: a fancier model has to beat it.

## From a tree to forests and boosting

A decision tree splits the sample on one predictor at a time, choosing the cut that reduces squared error the most, and repeats inside each branch. Depth 1 is a single split; depth 15 can grow thousands of leaves.

Two devices reduce the variance of one tree. A random forest grows many trees on bootstrap resamples, shows each split only a random subset of predictors, and averages their predictions. Gradient boosting adds shallow trees one at a time, each fitted to the residuals the earlier trees left behind.

The random forest used a minimum of 2 observations per leaf and 0.5 of the predictors per split, with 500 trees: CV RMSE 5.76, test RMSE 6.32, test R² 0.425. Its training RMSE is 2.58, so it has memorised the training data, yet out of sample it is no better than OLS.

The boosted model used depth 2, learning rate 0.03, 400 trees and 0.8 subsampling: CV RMSE 5.57, the lowest of the six. That is 0.31 points (5.3%) below OLS, and boosting was lower in all five folds, by 0.16 to 0.39. Test RMSE 6.15 and test R² 0.456. The single tree, at depth 3, reached test RMSE 7.12 and R² 0.271.

| Model | CV RMSE | Test R² |
| --- | --- | --- |
| OLS | 5.89 | 0.438 |
| Ridge | 5.88 | 0.433 |
| Lasso | 5.89 | 0.437 |
| Tree | 6.35 | 0.271 |
| Forest | 5.76 | 0.425 |
| Boosting | 5.57 | 0.456 |

Figure 1 puts the same numbers side by side: cross-validation RMSE on the left and test R² on the right.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-23-model-compare.png" alt="Left panel: 5-fold CV RMSE by model, OLS 5.89, ridge 5.88, lasso 5.89, tree 6.35, forest 5.76, boosting 5.57, with a dashed line for the 8.34 mean-prediction benchmark. Right panel: test R², OLS 0.438, ridge 0.433, lasso 0.437, tree 0.271, forest 0.425, boosting 0.456" width="1719" height="1047" loading="lazy">
</figure>

The gain is modest: R² moves from 0.438 to 0.456, 0.018. Three nonlinearities were deliberately built into this simulated outcome: exploration saturates beyond a point, barriers above 3.9 drop the score sharply, and counselling helps more when financial worry is high. Trees pick up exactly those thresholds and interactions. When the data hold little of that structure, linear regression wins; in real social-science data the boost from boosting is often a few per cent.

## One tree, depth by depth

Earlier the depth of the tree was chosen by cross-validation. Table 2 and Figure 2 show what that choice guards against: depth from 1 to 15, scored on training data and on 5-fold CV.

| Depth | Training RMSE | CV RMSE |
| --- | --- | --- |
| 1 | 6.69 | 6.88 |
| 2 | 6.28 | 6.54 |
| 3 | 5.91 | 6.35 |
| 5 | 5.39 | 6.40 |
| 8 | 4.65 | 6.73 |
| 15 | 4.45 | 6.78 |

Training RMSE keeps falling: 6.69 at depth 1, 5.91 at 3, 5.39 at 5, 4.45 at 15. Cross-validation bottoms out at depth 3 (6.35) and then rises: 6.40 at depth 5, 6.73 at 8, 6.78 at 15.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-23-tree-depth.png" alt="Line chart of decision tree depth from 1 to 15. Training RMSE falls from 6.69 at depth 1 to 4.45 at depth 15. 5-fold CV RMSE falls from 6.88 to a minimum of 6.35 at depth 3, then rises to 6.78 at depth 15" width="1719" height="1028" loading="lazy">
</figure>

The gap between 4.45 and 6.78 is overfitting: the tree memorised the wiggles of the training sample. One tree is unstable and, even tuned, worse than OLS (5.89).

## Importance tells you nothing about direction

A prediction model has no β to read. The usual summary is permutation importance: shuffle one predictor in the test set and see how much worse RMSE gets.

For the boosted model, the numbers are career barriers 1.90 points, exploration 0.91, efficacy 0.65, counselling 0.32, then support 0.14, major fit 0.14, financial worry 0.08, year 0.05, work hours 0.04, sleep 0.03, GPA 0.02 and gender 0.00. Shuffling barriers costs 1.90 points of RMSE; shuffling gender costs nothing measurable.

The ranks are close to the standardised OLS coefficients but not identical. Absolute β puts barriers (0.38), efficacy (0.32), exploration (0.27) and counselling (0.17) at the top; importance ranks barriers, exploration, efficacy and counselling. Spearman's rank correlation is 0.85. Some places diverge: financial worry is 11th by β and 7th by importance, support climbs from 8th to 5th, and sleep falls from 7th to 10th.

The divergence comes from interactions and thresholds. Counselling works better when financial worry is high; a linear model averages that into one slope, while a boosting tree splits on worry and reads counselling's contribution separately. The barrier threshold at 3.9 works the same way.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-23-importance.png" alt="Two horizontal bar panels for twelve predictors ordered by permutation importance. Left: standardised OLS coefficients, barriers −0.38, efficacy 0.32, exploration 0.27, counselling 0.17, with positive coefficients in teal and negative in red. Right: permutation importance, RMSE increase when shuffled: barriers 1.90, exploration 0.91, efficacy 0.65, counselling 0.32, support 0.14, major fit 0.14, financial worry 0.08, year 0.05, work hours 0.04, sleep 0.03, GPA 0.02, gender 0.00" width="2004" height="1222" loading="lazy">
</figure>

Importance has no sign. Saying barriers rank first does not say whether they raise or lower the score; the left panel does, at −0.38. Direction comes from coefficients, partial dependence or similar plots. Importance is not a likeability score either: when one predictor can stand in for another, shuffling it costs little even if it matters.

## Reporting a prediction model, and four traps

A paper reports five things: how the data were split (840/360), how cross-validation was done (5-fold, preprocessing inside), how the model and its hyperparameters were selected (grid, criterion), a table like the one above (RMSE, MAE, R²), and the interpretation offered (importance). Add the seed, the package version (scikit-learn 1.10) and the code.

::: warning
The benchmark is error out of sample. Fitting the training data well is not performance.
:::

**Leakage.** Standardising or imputing across the whole sample before the split, or choosing predictors because they were significant in the full sample, mixes test information into training and inflates the score. Refit every preprocessing step inside the fold.

**Tuning on the test set.** Once the test score guides a decision, the test set is training data. Finish model choice and tuning on cross-validation and touch the test set once.

**One metric.** RMSE is in outcome units and easy to read; R² depends on the benchmark, so report both. For a binary outcome, accuracy is the trap: with a 90/10 split, predicting the majority class every time is 90% accurate. Report sensitivity and specificity, precision and recall, AUC and calibration instead. This note only covered regression.

**Causal overreach.** High importance does not mean that intervening on the predictor would move the outcome. A prediction model can choose whom to target; asking what would happen if you did calls for an experiment or a quasi-experiment. That is why explanation and prediction are often split across two models.

The toolkit is scikit-learn: `LinearRegression`, `RidgeCV` and `LassoCV`, `DecisionTreeRegressor`, `RandomForestRegressor`, `GradientBoostingRegressor`. In R the equivalents are `glmnet`, `rpart`, `randomForest`, `xgboost` and `tidymodels`.

## The two sentences

Parts 1 to 22 estimated relationships between variables. This note judged models on unseen students: 5-fold CV RMSE 5.89 for OLS, 5.76 for a random forest, 5.57 for gradient boosting, with test R² rising from 0.438 to 0.456. [Part 24]({{ROOT}}posts/stat-24-network-analysis/) turns to network analysis.

> **1.** Score a prediction model out of sample; choose and tune on cross-validation, and open the test set once.

> **2.** Machine learning does not always beat regression. Here boosting saved 0.31 points (5.3%) of CV RMSE, the share that came from nonlinearities and interactions.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- Arlot, S., & Celisse, A. (2010). A survey of cross-validation procedures for model selection. *Statistics Surveys, 4*, 40–79. https://doi.org/<wbr>10.1214/<wbr>09-SS054
- Breiman, L. (1996). Bagging predictors. *Machine Learning, 24*(2), 123–140. https://doi.org/<wbr>10.1007/<wbr>BF00058655
- Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5–32. https://doi.org/<wbr>10.1023/<wbr>A:1010933404324
- Breiman, L. (2001). Statistical modeling: The two cultures (with comments and a rejoinder by the author). *Statistical Science, 16*(3), 199–231. https://doi.org/<wbr>10.1214/<wbr>ss/1009213726
- Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. *The Annals of Statistics, 29*(5), 1189–1232. https://doi.org/<wbr>10.1214/<wbr>aos/1013203451
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The elements of statistical learning: Data mining, inference, and prediction* (2nd ed.). Springer. https://doi.org/<wbr>10.1007/<wbr>978-0-387-84858-7
- Hoerl, A. E., & Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. *Technometrics, 12*(1), 55–67. https://doi.org/<wbr>10.1080/<wbr>00401706.1970.10488634
- James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). *An introduction to statistical learning with applications in R* (2nd ed.). Springer. https://doi.org/<wbr>10.1007/<wbr>978-1-0716-1418-1
- Kaufman, S., Rosset, S., Perlich, C., & Stitelman, O. (2012). Leakage in data mining: Formulation, detection, and avoidance. *ACM Transactions on Knowledge Discovery from Data, 6*(4), Article 15. https://doi.org/<wbr>10.1145/<wbr>2382577.2382579
- Kuhn, M., & Johnson, K. (2013). *Applied predictive modeling*. Springer. https://doi.org/<wbr>10.1007/<wbr>978-1-4614-6849-3
- Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. In *Advances in Neural Information Processing Systems 30* (pp. 4765–4774). Curran Associates.
- Molnar, C. (2022). *Interpretable machine learning: A guide for making black box models explainable* (2nd ed.). https://christophm.github.io/interpretable-ml-book/
- Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://www.jmlr.org/<wbr>papers/v12/<wbr>pedregosa11a.html
- Shmueli, G. (2010). To explain or to predict? *Statistical Science, 25*(3), 289–310. https://doi.org/<wbr>10.1214/<wbr>09-STS330
- Strobl, C., Malley, J., & Tutz, G. (2009). An introduction to recursive partitioning: Rationale, application, and characteristics of classification and regression trees, bagging, and random forests. *Psychological Methods, 14*(4), 323–348. https://doi.org/<wbr>10.1037/<wbr>a0016973
- Tibshirani, R. (1996). Regression shrinkage and selection via the lasso. *Journal of the Royal Statistical Society: Series B (Methodological), 58*(1), 267–288. https://doi.org/<wbr>10.1111/<wbr>j.2517-6161.1996.tb02080.x
- Varma, S., & Simon, R. (2006). Bias in error estimation when using cross-validation for model selection. *BMC Bioinformatics, 7*, Article 91. https://doi.org/<wbr>10.1186/<wbr>1471-2105-7-91
- Yarkoni, T., & Westfall, J. (2017). Choosing prediction over explanation in psychology: Lessons from machine learning. *Perspectives on Psychological Science, 12*(6), 1100–1122. https://doi.org/<wbr>10.1177/<wbr>1745691617693393

## Software note

The models were fitted in scikit-learn 1.10 (Pedregosa et al., 2011): `LinearRegression`, `RidgeCV` and `LassoCV` for the linear models, `DecisionTreeRegressor` for the single tree, `RandomForestRegressor` (500 trees, `min_samples_leaf=2`, `max_features=0.5`) and `GradientBoostingRegressor` (`max_depth=2`, `learning_rate=0.03`, `n_estimators=400`, `subsample=0.8`). Hyperparameters came from a small grid scored by 5-fold cross-validation on the 840 training cases; the test set of 360 was used once, for the final numbers and for permutation importance (`n_repeats=30`). The full script, seed included, is available with the post.
