---
title: "Text Mining with LDA: Turning 2,000 Counselling Notes Into Topics"
slug: stat-22-lda
deck: "Parts 1 to 21 worked on numbers. This note turns to words: 2,000 simulated career-counselling notes, a 94-term document-term matrix and a collapsed Gibbs topic model fitted for two to six topics. Perplexity and coherence both favour four, and most documents turn out to be a mixture rather than a single label."
category: statistics
date: 2026-12-22
image: assets/img/og-stat-22.png
hero: assets/img/fig-stat-22-k-choice.png
cover: assets/img/cover-stat-22.jpg
image_alt: "Two line charts by number of topics K from 2 to 6. Left: held-out perplexity falls from 57.85 at K = 2 to 46.29 at K = 4, then stays at 46.35 and 46.33. Right: NPMI coherence rises from 0.112 to a peak of 0.213 at K = 4, then falls to 0.200 and 0.186"
cover_alt: "Perplexity and NPMI coherence by number of topics for a latent Dirichlet allocation model, both optimal at K = 4"
tags: text mining, topic modeling, latent Dirichlet allocation, document-term matrix, Python, APA reporting
---

Parts 1 to 21 worked on numbers: survey scores, latent profiles, trajectories over time. This note turns to words. Open-ended survey responses, counselling memos, interview transcripts and social media posts are all text, and the question is how to read two thousand of them without reading all two thousand by hand.

The first step is counting: how often each word appears in each document, and which words keep appearing together. That is text mining, and the workhorse for finding themes inside those counts is a topic model, most often latent Dirichlet allocation (LDA).

The series spent Parts 15 to 21 on latent variables: mediation, moderation, factor analysis, structural equation modelling, latent profiles, latent transitions and growth mixtures. [Part 19]({{ROOT}}posts/stat-19-lpa/) sorted people into profiles from survey scores; LDA does something similar to documents, with words instead of scores. [Part 21]({{ROOT}}posts/stat-21-gmm/) is the closest neighbour on the numeric side, and the map for choosing among analyses is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

The corpus is simulated: 2,000 career-counselling memos from university students. The vocabulary holds 94 terms, the documents contain 61,211 tokens in total (30.6 per document), and every number below comes from the script written for this note.

## From text to a document-term matrix

Text mining is the search for recurring patterns and themes in unstructured text. Its first step turns sentences into a numeric table. Rows are the 2,000 documents, columns are the 94 words, and a cell holds the number of times that word appears in that document. The result is a document-term matrix (DTM).

A document that contains "certificate" twice, "internship" once and "giving up" once becomes 2, 1 and 1 in three columns; the other 91 columns are mostly zero. A 2,000 by 94 table of this kind is sparse: only a small share of its cells is non-zero.

Three cleaning steps come before the table. Split sentences into tokens, drop words that carry little meaning (stopwords), and reduce inflected forms to one stem. In Korean, a morphological analyser is what turns the different forms of "worry" into the same term.

In this example the stopword list left 94 terms and 61,211 tokens. Remove too much and the topics vanish; remove too little and particles and interjections take over a topic. Preprocessing is half the analysis.

## What LDA assumes: word probabilities and topic shares

LDA makes two assumptions. First, there are K topics and each topic assigns a probability to every one of the 94 words. Call this β. β_k is the word distribution of topic k, and its 94 probabilities sum to 1.

Second, each document has a mixture over topics. Call it θ. θ_d is a vector of K probabilities that says how much of document d falls in each topic, and it sums to 1 as well.

Read the writing process backwards. Pick a document and draw its θ_d. For each word, draw a topic z from θ_d and then a word w from that topic's β. In notation: θ_d ~ Dirichlet(α), z_dn ~ Categorical(θ_d), w_dn ~ Categorical(β_z).

The important part is that a document is not assigned to a single topic. One memo can be 60% job preparation, 30% deciding a direction and 10% time and money. Part 19 gave each person a probability of belonging to a profile; here the mixture itself is the quantity of interest.

A topic, in turn, is not a word list but a probability distribution. The "job preparation" topic puts high probability on certificate, portfolio and internship, and its label is something the researcher writes after seeing the words.

## Fitting: collapsed Gibbs and choosing K

θ and β have no closed-form solution, so they are approximated by iteration. Variational EM and Gibbs sampling are the two common routes. This note uses collapsed Gibbs sampling: each token's topic is removed, and a new topic is drawn given every other token's topic.

The probability of giving topic k to a word w in document d is proportional to (number of words in d already in k + α) times (number of times w appears in k + β) divided by (total words in k + 94β). With α = 0.35 and β = 0.01, the sampler ran for 170 sweeps and averaged ten samples taken every five sweeps from sweep 120.

K is a decision the researcher makes. The model was fitted for K = 2 to 6 and compared on two indices. Perplexity measures how well the model predicts the words of documents it has not seen; lower is better. Coherence is NPMI over the top ten words of each topic, the degree to which those words co-occur in real documents; higher is better.

Of the 2,000 documents, 1,800 were used for fitting and 200 held out. The table and Figure 1 give the result.

| K | Perplexity | NPMI |
| --- | --- | --- |
| 2 | 57.85 | 0.112 |
| 3 | 51.56 | 0.175 |
| 4 | 46.29 | 0.213 |
| 5 | 46.35 | 0.200 |
| 6 | 46.33 | 0.186 |

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-22-k-choice.png" alt="Left: held-out perplexity by number of topics, falling from 57.85 at K = 2 to 46.29 at K = 4 and staying at 46.35 and 46.33. Right: NPMI coherence rising from 0.112 to a peak of 0.213 at K = 4 and falling to 0.200 and 0.186" width="1783" height="1083" loading="lazy">
</figure>

Perplexity falls from 57.85 at K = 2 to 51.56 and 46.29 at K = 4, then levels off at 46.35 and 46.33 for K = 5 and 6. It does not go below the four-topic value. Coherence peaks at K = 4 (0.213) and drops to 0.200 and 0.186. Both indices point at four topics.

Stability was checked too. With different random starts, K = 4 was fitted five more times; the top ten words of each topic matched the reference run with a mean Jaccard overlap of 0.945 and a worst case of 0.818. The same four topics came back each time.

So K = 4. Five and six topics do not lower perplexity in any useful way and weaken coherence, so there is no reason to add more.

## The four topics

Table 1 lists the four topics fitted at K = 4. The share is the mean θ across the 2,000 documents.

| Topic | Representative words | Share |
| --- | --- | --- |
| Job preparation | certificate, internship | 25.3% |
| Deciding a direction | giving up, deciding | 29.5% |
| Comparison and relationships | meeting, friends | 21.0% |
| Time and money | burden, leave | 24.1% |

Job preparation (25.3%) puts its highest probabilities on certificate (12.6%), portfolio (10.3%) and internship (9.8%). Deciding a direction (29.5%) leans on giving up (13.3%), deciding (10.9%), path (10.1%) and worry (6.6%). Comparison and relationships (21.0%) is led by meeting (20.2%), friends (9.9%) and stares (8.4%), while Time and money (24.1%) centres on burden (17.9%), leave of absence (9.1%) and part-time work (8.2%).

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-22-topic-words.png" alt="Four panels of horizontal bars, one per topic, showing the probability of its six top words: certificate 12.6, portfolio 10.3, internship 9.8; giving up 13.3, deciding 10.9, path 10.1; meeting 20.2, friends 9.9, stares 8.4; burden 17.9, leave of absence 9.1, part-time 8.2" width="1728" height="1397" loading="lazy">
</figure>

Figure 2 plots the six top words of each topic. The top words of different topics barely overlap; each of the four topics has its own cluster of words.

Because the corpus is simulated, the true topics are known. Comparing the top 15 words of the fitted topics with the four planted topics gives overlaps of 15, 14, 15 and 15 words, and the correlation between fitted and true θ is .944. With 2,000 documents the model recovers both the word profile of each topic and each document's mixture.

Deciding a direction is the largest at 29.5% and comparison and relationships the smallest at 21.0%. In these memos, career-direction worry takes about three tenths and the other three themes sit near two tenths each.

## A document is a mixture, not a label

θ gives each document four numbers. Figure 3 draws θ as stacked bars for six representative documents.

<figure>
  <img src="{{ROOT}}assets/img/fig-stat-22-doc-mix.png" alt="Stacked horizontal bars of topic shares for six documents. Doc 1 is 58.6% job preparation, 24.5% deciding a direction, 13.4% time and money. Doc 20 is 63.4% deciding a direction. Doc 2 is 62.1% comparison and relationships. Doc 29 is 70.2% time and money. Doc 4 mixes all four, from 19.9% to 30.6%; Doc 6 is 42.4, 30.1 and 21.9% across three topics" width="1765" height="1021" loading="lazy">
</figure>

Table 2 lists the top topic and share for the same six documents.

| Doc | Top topic | Share |
| --- | --- | --- |
| 1 | Job preparation | 58.6% |
| 20 | Deciding a direction | 63.4% |
| 2 | Comparison and relationships | 62.1% |
| 29 | Time and money | 70.2% |
| 4 | Deciding a direction | 30.6% |
| 6 | Comparison and relationships | 42.4% |

Doc 1 is 58.6% job preparation, 24.5% deciding a direction and 13.4% time and money. Job preparation leads, but almost four tenths of the memo is something else. Doc 29 is 70.2% time and money, and Doc 2 is 62.1% comparison and relationships.

Doc 4 is 30.6% deciding a direction, 29.0% time and money, 20.4% comparison and relationships and 19.9% job preparation: all four topics are present at a fifth or more. Doc 6 is 42.4% comparison and relationships, 30.1% time and money and 21.9% deciding a direction. A document does not fall cleanly into one topic, which is what separates LDA from a classifier.

Across all 2,000 documents, 63.2% have a top topic of 50% or more, and 74.9% have at least two topics of 20% or more. Seventy-five documents (3.8%) contain all four topics at 15% or more. Even when one topic dominates, three documents in four carry at least two themes.

## Reporting LDA, and four traps

A paper reports four things: how K was chosen and why (perplexity, coherence, stability, interpretability); the top ten words and β for each topic; the share of documents in each topic; and the θ of a few representative documents. The topic label comes after the word list, not before it.

::: warning
A topic label is the researcher's interpretation. LDA does not hand out names like "career anxiety".
:::

**Over-filtering in preprocessing.** A broad stopword list can remove words such as "worry" and "giving up" and blur the topics; leaving particles in lets them own a topic. Report the preprocessing list.

**Choosing K on perplexity alone.** Perplexity tends to fall and then flatten as K grows; here K = 5 and 6 were within 0.1 of K = 4. Read it with coherence, interpretability, and stability across random starts.

**Treating a topic as an attitude or a cause.** "Burden" loading high on the time-and-money topic does not show that a student is in financial trouble. A topic is a cluster of words, and θ is an exploratory variable. When θ is entered into a regression, remember that the four shares sum to 1.

**Treating LDA as a validated measurement model.** LDA is exploratory: random starts and sampling move the topics around. When the question involves document attributes, the structural topic model adds covariates to topics and prevalence, and BERTopic replaces the bag of words with sentence embeddings. Both are out of scope here beyond the name.

In Python the common entry points are scikit-learn's `LatentDirichletAllocation` (variational EM), gensim and tomotopy (Gibbs); in R, `topicmodels` and `stm`. Whatever the tool, α, β, K and the preprocessing are what make the analysis reproducible.

## The two sentences

Parts 1 to 21 worked on numbers. This note turned people's writing into word distributions and document mixtures. Part 23, [Machine Learning for Prediction]({{ROOT}}posts/stat-23-ml-prediction/), moves on to prediction models from machine learning.

> **1.** LDA treats a topic as a word distribution β and a document as a topic mixture θ, and estimates both by repeatedly re-sampling the topic of each word.

> **2.** Choose K from perplexity, coherence (NPMI), stability and interpretability together, and state that topic labels are the researcher's reading.

The rest of the series sits under [statistics]({{ROOT}}category/statistics/); the map for choosing an analysis is [Part 14]({{ROOT}}posts/stat-14-choosing-an-analysis/).

## Sources

- Blei, D. M., & Lafferty, J. D. (2007). A correlated topic model of Science. *The Annals of Applied Statistics, 1*(1), 17–35. https://doi.org/<wbr>10.1214/<wbr>07-AOAS114
- Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet allocation. *Journal of Machine Learning Research, 3*, 993–1022. https://www.jmlr.org/<wbr>papers/v3/<wbr>blei03a.html
- Bouma, G. (2009). Normalized (pointwise) mutual information in collocation extraction. In *Proceedings of the Biennial GSCL Conference 2009* (pp. 31–40).
- Chang, J., Gerrish, S., Wang, C., Boyd-Graber, J. L., & Blei, D. M. (2009). Reading tea leaves: How humans interpret topic models. In *Advances in Neural Information Processing Systems 22* (pp. 288–296). Curran Associates.
- DiMaggio, P., Nag, M., & Blei, D. (2013). Exploiting affinities between topic modeling and the sociological perspective on culture: Application to newspaper coverage of U.S. government arts funding. *Poetics, 41*(6), 570–606. https://doi.org/<wbr>10.1016/<wbr>j.poetic.2013.08.004
- Griffiths, T. L., & Steyvers, M. (2004). Finding scientific topics. *Proceedings of the National Academy of Sciences, 101*(Suppl. 1), 5228–5235. https://doi.org/<wbr>10.1073/<wbr>pnas.0307752101
- Grimmer, J., Roberts, M. E., & Stewart, B. M. (2022). *Text as data: A new framework for machine learning and the social sciences*. Princeton University Press.
- Grimmer, J., & Stewart, B. M. (2013). Text as data: The promise and pitfalls of automatic content analysis methods for political texts. *Political Analysis, 21*(3), 267–297. https://doi.org/<wbr>10.1093/<wbr>pan/mps028
- Grootendorst, M. (2022). *BERTopic: Neural topic modeling with a class-based TF-IDF procedure* (arXiv:2203.05794). https://doi.org/<wbr>10.48550/<wbr>arXiv.2203.05794
- Grün, B., & Hornik, K. (2011). topicmodels: An R package for fitting topic models. *Journal of Statistical Software, 40*(13), 1–30. https://doi.org/<wbr>10.18637/<wbr>jss.v040.i13
- Lau, J. H., Newman, D., & Baldwin, T. (2014). Machine reading tea leaves: Automatically evaluating topic coherence and topic model quality. In *Proceedings of the 14th Conference of the European Chapter of the Association for Computational Linguistics* (pp. 530–539). Association for Computational Linguistics. https://doi.org/<wbr>10.3115/<wbr>v1/E14-1056
- Maier, D., Waldherr, A., Miltner, P., Wiedemann, G., Niekler, A., Keinert, A., Pfetsch, B., Heyer, G., Reber, U., Häussler, T., Schmid-Petri, H., & Adam, S. (2018). Applying LDA topic modeling in communication research: Toward a valid and reliable methodology. *Communication Methods and Measures, 12*(2–3), 93–118. https://doi.org/<wbr>10.1080/<wbr>19312458.2018.1430754
- Mimno, D., Wallach, H., Talley, E., Leenders, M., & McCallum, A. (2011). Optimizing semantic coherence in topic models. In *Proceedings of the 2011 Conference on Empirical Methods in Natural Language Processing* (pp. 262–272). Association for Computational Linguistics. https://aclanthology.org/D11-1024/
- Newman, D., Lau, J. H., Grieser, K., & Baldwin, T. (2010). Automatic evaluation of topic coherence. In *Human Language Technologies: The 2010 Annual Conference of the North American Chapter of the Association for Computational Linguistics* (pp. 100–108). Association for Computational Linguistics. https://aclanthology.org/N10-1012/
- Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://www.jmlr.org/<wbr>papers/v12/<wbr>pedregosa11a.html
- Roberts, M. E., Stewart, B. M., & Tingley, D. (2019). stm: An R package for structural topic models. *Journal of Statistical Software, 91*(2), 1–40. https://doi.org/<wbr>10.18637/<wbr>jss.v091.i02
- Steyvers, M., & Griffiths, T. (2007). Probabilistic topic models. In T. K. Landauer, D. S. McNamara, S. Dennis, & W. Kintsch (Eds.), *Handbook of latent semantic analysis* (pp. 427–448). Lawrence Erlbaum Associates.
- Wallach, H. M., Murray, I., Salakhutdinov, R., & Mimno, D. (2009). Evaluation methods for topic models. In *Proceedings of the 26th Annual International Conference on Machine Learning* (pp. 1105–1112). ACM. https://doi.org/<wbr>10.1145/<wbr>1553374.1553515

## Software note

In Python, scikit-learn's `LatentDirichletAllocation` fits LDA by variational EM and exposes `perplexity()` for held-out documents (Pedregosa et al., 2011); gensim's `LdaModel` uses online variational Bayes, and tomotopy implements collapsed Gibbs. In R, `topicmodels` provides variational and Gibbs interfaces to LDA and related models (Grün & Hornik, 2011), while `stm` adds document-level covariates (Roberts et al., 2019). The Gibbs sampler in this note is written directly in NumPy: two count matrices (topic by word, document by topic) and one loop over tokens.
