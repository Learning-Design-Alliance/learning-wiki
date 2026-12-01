---
type: strategy
id: theoretically-justified-feature-search-lkt
title: Build knowledge-tracing models by searching a theoretically justified feature set with stepwise or LASSO methods in LKT
description: "A workflow for creating student models: assemble research-supported features (counts of successes and failures, recency, recency-weighted proportions such as propdec and logitdec) crossed with student, knowledge compo..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
sources:
  - id: philip-i-pavlik-jr-and-luke-g-eglington-2023
    resource: "https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    title: "Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    author: Philip I. Pavlik Jr. and Luke G. Eglington
---

# Build knowledge-tracing models by searching a theoretically justified feature set with stepwise or LASSO methods in LKT

> **Strategy** · [All strategies](index.md)
> **Evidence** · 7 claims (6 for, 1 mixed) · 3 studies (3 design), `q2` · 0 of 3 report an effect size · 7 claims rest on one study

## Description
A workflow for creating student models: assemble research-supported features (counts of successes and failures, recency, recency-weighted proportions such as propdec and logitdec) crossed with student, knowledge component, and item components, then run BIC-based bidirectional stepwise search or LASSO regularization in the LKT R package. The authors report that 'both stepwise and LASSO methods work excellently to create, improve, and simplify student models using logistic regression'.

## Design Implications

### Context
#### Requirements
- Feature candidates must be theoretically justified rather than an arbitrary dump of all available features; the article states 'we choose a set of features that can be theoretically justified.'
#### Constraints
- Stepwise search is not global optimization; the article recommends using more than one starting point to identify essential features.
- For very large datasets the authors ran the stepwise search on a 5% subset because full searches were prohibitively slow.

### Target Learners
- practitioners and researchers building student models for adaptive learning systems

### Target Learning Goals
- accurate, explainable prediction of student correctness for adaptive practice decisions

## Claims

- [Adding k-means-compressed problem-difficulty-level intercepts raised the ASSISTments stepwise model's cross-validated AUC by about .06](../claims/difficulty-level-compression-assistments-auc-gain.md) [+W]
- [LKT-LASSO models with approximately 25 features outperformed DKT, SAKT, and IKT on two of three datasets, and fit benefits diminish as retained features increase](../claims/lkt-lasso25-feature-plateau.md) [+W]
- [Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets](../claims/lkt-search-outperforms-dkt-sakt-ikt.md) [+W]
- [In the cloze data, recency of the last verbatim repetition and log counts of correct responses were the strongest predictive features](../claims/recency-log-success-predict-cloze-performance.md) [+W]
- [BIC stepwise search simplified canonical AFM and BestLR starting models, and empty starts matched expert-chosen starts](../claims/stepwise-simplifies-canonical-lkt-models.md) [+W]
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](../claims/knowledge-tracing-model-choice-depends-on-dataset.md) [~W]
- [Memory-decay-based models fit fact-learning datasets better than models insensitive to memory decay](../claims/memory-features-improve-fit-for-fact-learning-datasets.md) [+W]

## Related Strategies

- [Compose LKT models by starting with a student-ability feature, adding KC/item difficulty intercepts, then adding and splitting dynamic learning features](lkt-model-composition-strategy.md)

## Examples
-

## Key Sources
- Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html
