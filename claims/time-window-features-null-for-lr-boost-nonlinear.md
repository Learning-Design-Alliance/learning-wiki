---
type: claim
title: "Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression"
description: "Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression"
id: time-window-features-null-for-lr-boost-nonlinear
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: theophile-gervet-2020
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: theophile-gervet-2020-2
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: theophile-gervet-2020-3
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · associational `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Counts of recent practice within time windows (from the DAS3H model) added no predictive power to the best logistic regression model. [→ Theophile Gervet 2020](#theophile-gervet-2020)
`q2 i?` The same time-window counts raised a feedforward neural network's AUC by 0.048 on ASSISTments 2017 and 0.014 on ASSISTments 2012, with changes of 0.002 or less on the other three datasets tested. [→ Theophile Gervet 2020 (2)](#theophile-gervet-2020-2)
`q2 i?` The authors report that adding a student's total prior correct answers and attempts, over all skills, substantially improved prediction on all datasets. [→ Theophile Gervet 2020 (3)](#theophile-gervet-2020-3)

## Evidence

### Theophile Gervet 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `causal · r2`

Comparison of logistic regression and a two-layer neural network with different feature sets (Table 13), with 5-fold cross-validation across students. Time windows need timestamps, so they were tested on five of the nine datasets; there AUC changed by -0.004 to +0.003 when they were added to logistic regression.

> "Surprisingly, the time-window features introduced in DAS3H (best paper at EDM 2019) do not add any predictive power to our best logistic regression model (see Best-LR vs. TW-LR in Table 13)."

### Theophile Gervet 2020 (2)

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Same Table 13 ablation, comparing NoTW-FFW with Best-FFW: time windows helped only the neural network, and only on the two datasets where Deep Knowledge Tracing also led clearly; the authors read this as a nonlinear relation between past practice and correct answers.

> "time-window features boost the performance of a feedforward neural network on the assistments17 dataset by +0.048 AUC and on the assistments12 dataset by +0.014 AUC"

### Theophile Gervet 2020 (3)

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `associational · r2`

Same Table 13. The added counts are part of the best logistic regression model, which had a higher AUC than the earlier DAS3H model on all five datasets where both were run (for example 0.714 against 0.693 on ASSISTments 2017).

> "We consider a set of features absent from prior work: the total number of prior correct answers and attempts (total counts). These features substantially boost performance on all datasets."

## Discussion


## Related Claims

- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
- [The propdec adaptive student feature is highly colinear with a student intercept, capturing student individual differences without student parameters](propdec-colinear-with-student-intercept.md) — related
- [Models able to weight performance by recency fit better on the Assistments and KDD datasets, without explicit memory-decay terms being necessary](recency-weighting-models-better-assistments-kdd.md) — related
- [Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five](best-lr-and-dkt-lead-markov-methods-lag-nine-datasets.md) — related
- [Ablation study: removing any component lowers evaluation AUC, and removing all additional features yields the lowest public and private AUCs](ablation-all-features-maximize-auc.md) — related
- [Facial features of negative emotions predict low rapport, but additional modalities added no predictive power](facial-features-low-rapport-no-added-modalities.md) — related
- [Combining semantic and process features yields the best difficulty prediction; semantic embeddings alone trail the full model by 7.4–12.1 macro-F1 points on SAT Math](full-representation-beats-semantic-only-ablation.md) — related
- [Dialogue act features raise regression R² but do not significantly improve outcome prediction over a prior-performance baseline](da-features-not-significant-over-baseline.md) — related
- [Using performance on each individual question as features yields only a small improvement over a single-ability logistic regression model](small-gain-from-question-level-features.md) — related
- [Recovery-related behavioral features add only a small, unstable held-out Macro-F1 gain for final-success prediction in DTA logs (0.725 to 0.743), with negligible average window-sensitivity differences](dta-recovery-features-small-unstable-gain.md)
- [Adding students' hint-taking to a knowledge-tracing model raised its accuracy in predicting correct answers by only about 0.2 AUC percentage points in two tutoring datasets](auxiliary-hint-task-improves-knowledge-tracing.md) — related
- [Students' records on their earlier assignments predicted whether they would complete their next online maths assignment better than counts of their daily actions did](prior-assignment-statistics-most-predictive.md) — related
- [Deep Knowledge Tracing limited to one skill at a time still predicted answers better than logistic regression on two datasets where students work mostly in sequence, but not on two others](dkt-better-exploits-temporal-order.md) — related
- [Deep Knowledge Tracing predicted a new student's answers near its best after 10 answers where logistic regression needed 60, but stopped improving after about 1,000](dkt-long-term-information-and-faster-burn-in.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — related
