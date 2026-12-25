---
title: "Network Analysis: What the Edges Between Variables Really Are"
slug: stat-24-network-analysis
deck: "Parts 1–23 summarised relationships as coefficients. This note draws them as a map: 500 simulated students, eight career and study concerns, partial correlations from a graphical lasso, three centrality measures and a bootstrap check that separates the stable strength ranking from the shaky betweenness one."
category: statistics
date: 2026-12-24
image: assets/img/og-stat-24.png
hero: assets/img/fig-stat-24-network.png
cover: assets/img/cover-stat-24.jpg
image_alt: "A circular network of eight concerns. Thick teal edges are partial correlations whose bootstrap 95% CIs exclude zero, thin grey edges are the rest. Self-blame is the most connected node; career worry and study load sit between two clusters."
cover_alt: "Partial correlation network of career worry, self-blame, perfectionism, low support, study load, sleep trouble, concentration and avoidance, drawn as a ring with edge width by weight"
tags: network analysis, psychological network, partial correlation, centrality, bootstrap, graphical lasso, APA reporting
---

Parts 1 to 23 turned relationships into numbers: a coefficient, a p value, an R². This note turns them into a picture. In counselling and clinical psychology a symptom is no longer treated only as an indicator of a hidden disorder; it is a node, and the short path that links two symptoms directly is an edge. The same vocabulary works for people: nodes are students, edges are friendship nominations, and the questions about who sits in the middle or between two groups are identical.

The method is called network analysis. A node is a variable, an edge is a connection between two variables, and the weight of the edge is the strength of that connection. The statistical machinery was built in psychometrics and is now common in social network research. Either way, you estimate a graph rather than a matrix of coefficients.

For earlier steps: [Part 6]({{ROOT}}posts/stat-06-correlation-and-spurious/) introduced correlation and spurious correlation, [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/) is the map for choosing an analysis, [Part 22]({{ROOT}}posts/stat-22-lda/) turned text into topics and [Part 23]({{ROOT}}posts/stat-23-ml-prediction/) changed the target to prediction. This note asks a different question: which variables are directly connected once everything else is held constant?

## The edge is a partial correlation

An edge in a psychological network is usually not a raw correlation. Two variables share a correlation partly because they both move with a third one. Career worry and sleep trouble may correlate at r = .4 because both are tied to self-blame; the correlation does not say whether worry talks to sleep directly.

A partial correlation removes the third variable from both. It comes from the inverse of the correlation matrix, the precision matrix: if its entries are p, the partial correlation between i and j is r = −p / √(p × p). Drawing partial correlations as edges gives a Gaussian graphical model (GGM). Under a multivariate normal model, a zero partial correlation means the two variables are independent given all the others.

Then comes the practical problem. With eight variables there are 28 possible edges; with twenty there are 190. In a finite sample some of them will be non-zero by chance. A graphicallasso puts an L1 penalty on the precision matrix and sets small weights to zero, which is sparse inverse covariance estimation (Friedman et al., 2008). The size of that penalty is chosen by the extended Bayesian information criterion, EBIC, which trades fit against the number of edges kept. In psychometric practice EBIC with a small gamma (0.5) is the usual default.

## What 500 students left behind

The data are 500 simulated university students answering eight items on a 1–5 scale. The items are career worry, self-blame, perfectionism, low support, study load, sleep trouble, concentration and avoidance. Higher scores mean more of that concern. Means run from 2.97 to 3.04 and standard deviations from 0.98 to 1.04.

The data were generated from a true network with twelve edges: five inside each of two clusters and two linking them. On the correlation matrix alone every pair looks entangled: r ranges from .33 to .71, mean 0.53. That is exactly the veil the partial correlation and the lasso remove.

At λ = 0.0158 chosen by EBIC, 21 of 28 edges remained. All twelve planted edges were recovered, together with nine spurious ones. The strongest edges were sleep trouble and concentration at .41, study load and sleep trouble at .32, and career worry and perfectionism at .30. Every edge came out positive; negative (inhibitory) edges exist in real symptom networks and are simply absent here.

Figure 1 draws the network as a ring. Thick lines are the 13 edges whose bootstrap 95% confidence interval excludes zero; thin lines are the 8 whose interval includes it. The split is clean: every edge at or above .10 is thick, and all eight below .10 are thin.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-24-network.png" alt="Circular partial correlation network of eight concerns. Thick edges connect sleep trouble and concentration at 0.41, study load and sleep trouble at 0.32, career worry and perfectionism at 0.30, career worry and self-blame at 0.29, self-blame and perfectionism at 0.28, self-blame and low support at 0.27, concentration and avoidance at 0.26, study load and avoidance at 0.24, career worry and study load at 0.23, sleep trouble and avoidance at 0.20. Thin grey lines are edges whose confidence interval includes zero." width="1940" height="1176" loading="lazy">
</figure>

## A hub and a bridge answer different questions

Centrality turns a node's location into one number. Strength is the sum of the weights of its edges. Betweenness counts how often a shortest path between two other nodes passes through it. Closeness uses the inverse of its distance to all other nodes. High strength marks a hub, high betweenness a bridge, high closeness a node that can reach the rest quickly.

| Measure | What it counts | Reads as |
| --- | --- | --- |
| Strength | Sum of edge weights | How connected |
| Betweenness | Shortest paths crossed | Bridge role |
| Closeness | Inverse of distance | Speed of spread |

The three measures do not agree here, and that is the point. Self-blame has the highest strength, 1.09, but its betweenness is 0.190, third. Career worry and study load share the top betweenness, 0.333, while their strengths are 1.01 and 0.97. One node is a hub; those two are bridges.

The table below is the z-scored version, mean 0 and SD 1 across nodes for each measure. Self-blame sits at the centre on strength (1.29) and low support at the edge (-1.70). Career worry is high on both: strength 0.78 and betweenness 1.50. In the list of concerns, career worry is where two clusters meet.

| Node | Strength | Betweenness |
| --- | --- | --- |
| Self-blame | 1.29 | 0.41 |
| Career worry | 0.78 | 1.50 |
| Avoidance | 0.68 | -0.32 |
| Study load | 0.54 | 1.50 |
| Sleep trouble | 0.37 | 0.05 |
| Perfectionism | -0.97 | -1.04 |
| Concentration | -1.01 | -1.04 |
| Low support | -1.70 | -1.04 |

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-24-centrality.png" alt="Three horizontal bar panels for eight nodes ordered by strength: self-blame, career worry, avoidance, study load, sleep trouble, perfectionism, concentration, low support. Strength z scores are 1.29, 0.78, 0.68, 0.54, 0.37, -0.97, -1.01, -1.70. Betweenness z scores are 0.41, 1.50, -0.32, 1.50, 0.05, -1.04, -1.04, -1.04. Closeness z scores are 0.6, 1.3, 0.2, 1.3, -0.2, -0.6, -1.0, -1.6." width="2464" height="1154" loading="lazy">
</figure>

## Louvain finds two clusters

Community detection groups nodes so that edges inside a group are denser than edges between groups. The Louvain algorithm (Blondel et al., 2008) moves nodes between groups until modularity stops improving. It found two clusters here, with modularity 0.299.

One cluster is career worry, self-blame, perfectionism and low support; the other is study load, sleep trouble, concentration and avoidance. The first reads as self-appraisal and emotion, the second as study and daily routine. The edge of .23 between career worry and study load, and .14 between self-blame and avoidance, stitch the halves together.

## What a bootstrap does to the picture

Networks change when the sample changes: edges appear and vanish. So the fitted graph is not taken at face value. A nonparametric bootstrap redraws 500 cases with replacement from the original 500 and refits the model, 1,000 times.

An edge counts as stable when its 95% percentile interval excludes zero. That held for 13 of 21 edges: exactly the 13 with weights of .10 or more. The eight below .10 all had intervals covering zero. The ordering of the large edges is stable in that sense. (One false alarm survived: self-blame to study load at .107, CI .030 to .181, an edge not in the planted network and a reminder that a CI is not a truth certificate.)

Centrality is checked differently, by dropping cases. Remove a share of the sample at random, recompute centrality, and correlate the new ranking with the original. The CS coefficient is the largest share of cases that can be dropped while 95% of resampled networks still correlate at r ≥ .70 with the original. Strength reached CS 0.70; betweenness only 0.45. The strength ranking survives losing a good part of the sample, while the betweenness ranking wobbles once half is gone.

| Quantity | Value | Verdict |
| --- | --- | --- |
| Edges with CI excluding zero | 13 / 21 | All at .10 or more |
| CS Strength | 0.70 | Stable |
| CS Betweenness | 0.45 | Unstable |

Figure 3 has the edge intervals on the left and the case-dropping curves on the right; where each curve crosses the 0.95 line is its CS coefficient.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-24-stability.png" alt="Left: dot-and-whisker plot of 13 edge partial correlations with 95% bootstrap intervals, from sleep trouble to concentration at 0.41 down to self-blame to study load at 0.11. Right: case-dropping curves. Strength stays above 95% of resamples correlating at r ≥ .70 until 70% of cases are dropped; betweenness falls below at 45%." width="2252" height="1172" loading="lazy">
</figure>

## The same language for people

Social network analysis uses the same objects. In a study of peer support or classroom friendship, nodes are students and edges are nominations. A student with high strength is a centre of support; a student with high betweenness connects separate groups. Community detection and bootstrapping carry over unchanged.

What differs is what an edge means. In a psychological network the edge is a statistical association that survives controlling for the other variables. In a social network it is an observed relationship. The picture can look alike while the evidence behind it does not.

## Reporting a network, and four traps

A paper reports five things: how the nodes were chosen (eight items), how edges were estimated (partial correlations, graphical lasso, EBIC λ), the sample and missing-data handling, centrality with a stability check (bootstrap, CS coefficient), and the interpretation. In R the tools are qgraph and bootnet; in Python, networkx and scikit-learn. This note used scikit-learn 1.10 and networkx 3.7.

::: warning
Interpret only the edges and centralities that passed the stability check.
:::

**Reading a correlation as a cause.** An edge is a contemporaneous association after adjustment, with no direction and no time order. Self-blame linking to sleep trouble does not mean self-blame causes poor sleep. Longitudinal data or an experiment is needed for that.

**Keeping too many variables.** With more nodes the number of possible edges grows from 28 to 190 and the sample has to grow with it. Bundle items into factor scores or cut candidates on theory first. Five hundred cases for eight items is generous; note that among the nine spurious edges one, self-blame to study load at 0.107, still passed the interval check. On real data that is a finding to treat carefully.

**Trusting centrality without resampling.** Betweenness and closeness are sensitive to sampling noise. Report the CS coefficient, and drop or label as exploratory any measure with a low one. Do not interpret an edge whose interval includes zero.

**Over- or under-shrinking, and hiding signs.** A big penalty deletes real edges; a small one leaves noise. Choose λ by EBIC or cross-validation, and show negative (inhibitory) edges as a separate colour rather than folding them into strength. This dataset had no negative edges; real symptom networks often do.

## The two sentences

Parts 1 to 23 summarised relationships with coefficients and predictions. This note drew them as a graph: 21 partial-correlation edges and two communities. The most central node is self-blame (strength 1.09), and the bridges between clusters are career worry and study load (betweenness 0.333).

> **1.** An edge in a network is a partial correlation: the direct link that remains after every other variable is held constant.

> **2.** Check stability before interpreting. Here strength had CS 0.70, betweenness 0.45, and 13 of 21 edges had bootstrap intervals excluding zero.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/). The next note, [Part 25]({{ROOT}}posts/stat-25-multilevel-modeling/), turns to multilevel models for students nested in classes.

## Sources

- Blondel, V. D., Guillaume, J.-L., Lambiotte, R., & Lefebvre, E. (2008). Fast unfolding of communities in large networks. *Journal of Statistical Mechanics: Theory and Experiment, 2008*(10), P10008. https://doi.org/<wbr>10.1088/<wbr>1742-5468/<wbr>2008/<wbr>10/<wbr>P10008
- Borgatti, S. P. (2005). Centrality and network flow. *Social Networks, 27*(1), 55–71. https://doi.org/<wbr>10.1016/<wbr>j.socnet.2004.11.008
- Borsboom, D., & Cramer, A. O. J. (2013). Network analysis: An integrative approach to the structure of psychopathology. *Annual Review of Clinical Psychology, 9*, 91–121. https://doi.org/<wbr>10.1146/<wbr>annurev-clinpsy-050212-185608
- Borsboom, D., Deserno, M. K., Rhemtulla, M., Epskamp, S., Fried, E. I., McNally, R. J., Robinaugh, D. J., Perugini, M., Dalege, J., Costantini, G., Isvoranu, A.-M., Wysocki, A. C., van Borkulo, C. D., van Bork, R., & Waldorp, L. J. (2021). Network analysis of multivariate data in psychological science. *Nature Reviews Methods Primers, 1*, Article 58. https://doi.org/<wbr>10.1038/<wbr>s43586-021-00055-w
- Epskamp, S., Borsboom, D., & Fried, E. I. (2018). Estimating psychological networks and their accuracy: A tutorial paper. *Behavior Research Methods, 50*(1), 195–212. https://doi.org/<wbr>10.3758/<wbr>s13428-017-0862-1
- Epskamp, S., & Fried, E. I. (2018). A tutorial on regularized partial correlation networks. *Psychological Methods, 23*(4), 617–634. https://doi.org/<wbr>10.1037/<wbr>met0000167
- Foygel, R., & Drton, M. (2010). Extended Bayesian information criteria for Gaussian graphical models. In *Advances in Neural Information Processing Systems 23* (pp. 604–612). Curran Associates.
- Fried, E. I., van Borkulo, C. D., Cramer, A. O. J., Boschloo, L., Schoevers, R. A., & Borsboom, D. (2017). Mental disorders as networks of problems: A review of recent insights. *Social Psychiatry and Psychiatric Epidemiology, 52*(1), 1–10. https://doi.org/<wbr>10.1007/<wbr>s00127-016-1319-z
- Friedman, J., Hastie, T., & Tibshirani, R. (2008). Sparse inverse covariance estimation with the graphical lasso. *Biostatistics, 9*(3), 432–441. https://doi.org/<wbr>10.1093/<wbr>biostatistics/<wbr>kxm045
- Fruchterman, T. M. J., & Reingold, E. M. (1991). Graph drawing by force-directed placement. *Software: Practice and Experience, 21*(11), 1129–1164. https://doi.org/<wbr>10.1002/<wbr>spe.4380211102
- Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008). Exploring network structure, dynamics, and function using NetworkX. In *Proceedings of the 7th Python in Science Conference* (pp. 11–15).
- Newman, M. E. J. (2006). Modularity and community structure in networks. *Proceedings of the National Academy of Sciences, 103*(23), 8577–8582. https://doi.org/<wbr>10.1073/<wbr>pnas.0601602103
- Opsahl, T., Agneessens, F., & Skvoretz, J. (2010). Node centrality in weighted networks: Generalizing degree and shortest paths. *Social Networks, 32*(3), 245–251. https://doi.org/<wbr>10.1016/<wbr>j.socnet.2010.03.006
- Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://www.jmlr.org/<wbr>papers/<wbr>v12/<wbr>pedregosa11a.html
- Robinaugh, D. J., Millner, A. J., & McNally, R. J. (2016). Identifying highly influential nodes in the complicated grief network. *Journal of Abnormal Psychology, 125*(6), 747–757. https://doi.org/<wbr>10.1037/<wbr>abn0000181
- Tibshirani, R. (1996). Regression shrinkage and selection via the lasso. *Journal of the Royal Statistical Society: Series B (Methodological), 58*(1), 267–288. https://doi.org/<wbr>10.1111/<wbr>j.2517-6161.1996.tb02080.x

## Software note

The network was estimated in scikit-learn 1.10 (`GraphicalLasso`) and analysed with networkx 3.7 (Hagberg et al., 2008): weighted strength with absolute edge weights, betweenness and closeness on distances 1/|w|, Louvain communities with a fixed seed, and modularity 0.299. EBIC used gamma 0.5 over a 25-point log grid of penalties. The nonparametric bootstrap refitted the same λ 1,000 times. Case-dropping removed 20% to 90% of cases in 10-point steps with 200 resamples per step; the CS coefficient interpolates where the share of samples correlating at r ≥ .70 falls below 95%. The simulation seed is 20261224 and the full script accompanies the post.
