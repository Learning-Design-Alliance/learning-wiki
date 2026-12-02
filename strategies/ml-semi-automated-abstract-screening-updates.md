---
type: strategy
id: ml-semi-automated-abstract-screening-updates
title: Use trained supervised ML algorithms to semi-automate abstract screening when updating existing systematic reviews or meta-analyses
description: The article recommends training supervised ML classifiers on manually labeled abstracts from an existing meta-analysis and applying them to classify new abstracts when updating the review, prioritizing relevant abstra...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
sources:
  - id: olga-chernikova-2024
    resource: "https://doi.org/10.1016/j.chb.2024.108215"
    title: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215"
    author: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer"
---

# Use trained supervised ML algorithms to semi-automate abstract screening when updating existing systematic reviews or meta-analyses

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (4 for, 2 mixed) · 2 studies (1 causal, 1 design), `q2` · 0 of 2 report an effect size · 6 claims rest on one study

## Description
The article recommends training supervised ML classifiers on manually labeled abstracts from an existing meta-analysis and applying them to classify new abstracts when updating the review, prioritizing relevant abstracts so human raters screen far fewer studies. It argues updates are especially suited to automation because "a great deal of labeled or coded data already exists from previously conducting the meta-analysis", and that algorithms are unaffected by fatigue and facilitate "objective, reproducible, and transparent classification."

## Design Implications

### Context
#### Requirements
- Existing manually coded abstracts and eligibility documentation from a prior review
- Human oversight of algorithm disagreements and adequacy checks to ensure accuracy and relevance
#### Constraints
- Tools are particularly effective for updating reviews when significant primary data already exists; for entirely new reviews, other tools and software should also be considered
- Algorithms were trained without prompts or prior information such as eligibility criteria; Bayesian approaches might improve performance

### Target Learners
- Researchers conducting systematic literature reviews and meta-analyses in education and educational psychology

### Target Learning Goals
- Reducing screening workload while maintaining objectivity, transparency, and quality of study selection

## Claims

- [A feedforward neural network achieved the best test-set performance for abstract eligibility classification, with recall of 0.8 and precision of 0.72](../claims/fnn-best-abstract-classification-performance.md) [+W]
- [Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time](../claims/ml-screening-reduces-workload-follow-up.md) [+W]
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](../claims/random-forest-poor-abstract-classification.md) [~W]
- [Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting](../claims/rlr-test-performance-abstract-screening.md) [~W]
- [The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression](../claims/svm-highest-recall-test-set.md) [+W]
- [The LR+SBERT model achieved the highest specificity and estimated time savings at 95% sensitivity among the tested learning algorithms](../claims/lr-sbert-highest-specificity-screening.md) [+W]

## Related Strategies

- [Direct generalization efforts toward collaborative annotation and semi-supervised learning to reduce annotation time across new problems](collaborative-annotation-semisupervised-generalization.md)
- [Rapidly update a systematic review by training the model on the initial review's included papers](rapid-systematic-review-update-prior-inclusions.md)

## Examples
-

## Key Sources
- Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215
