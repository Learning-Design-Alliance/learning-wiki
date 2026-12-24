---
type: claim
title: Expert-designed knowledge-component models add little to the accuracy of logistic-regression learner models on most tutoring datasets
description: On seven of nine tutoring-system datasets, adding the datasets' expert-designed knowledge-component features to a logistic-regression learner model raised prediction accuracy by 0.01 AUC or less, which the authors read as a sign of low-quality knowledge-component models.
id: expert-kc-models-add-little-to-performance-prediction
aliases: [expert-kc-model-adds-little-predictive-power]
status: review
generated:
  by: "process:article-ingest"
  at: 2026-11-05
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: gervet-et-al-2020
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is deep learning the best approach to knowledge tracing? *Journal of Educational Data Mining, 12*(3), 31–54. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    n: 9 tutoring-system datasets
    kind: design
    rigour: 2
  - id: theophile-gervet-2020
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: theophile-gervet-2020-2
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Expert-designed knowledge-component models add little to the accuracy of logistic-regression learner models on most tutoring datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2` · n=9 tutoring-system datasets
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

A knowledge-component (KC) model tags each question with the skills or concepts it exercises; adaptive systems use it to decide what a learner has mastered. The finding concerns the KC models that came with these datasets, not KC modelling in general.

## Subclaims

`q2 i?` On seven of nine datasets, the logistic regression model with KC features (Best-LR) gained +0.01 AUC or less over the same model without them (NoKC-LR); only the two KDD Cup 2010 datasets (algebra05, bridge06) gained about +0.03 AUC. [→ Gervet et al. 2020](#gervet-et-al-2020)

`q2 i?` On four of nine datasets, a model using only KC features (performance factors analysis) did not beat a model using only item difficulty (item response theory), the condition the authors expect a suitable KC model to meet. [→ Gervet et al. 2020](#gervet-et-al-2020)

`q2 i?` Counts of a learner's prior correct answers and attempts across all questions, a feature absent from earlier models, substantially improved prediction on all nine datasets, while time-window features added no predictive power to the logistic regression model. [→ Gervet et al. 2020](#gervet-et-al-2020)

`q2 i?` On seven of nine datasets, adding the expert-made skill tags (knowledge components, KCs) raised the AUC of the best logistic regression model by about 0.01 or less. [→ Theophile Gervet 2020](#theophile-gervet-2020)

`q2 i?` The tags added more (+0.03 AUC) only on the two KDD Cup 2010 algebra datasets, and on 4 of 9 datasets a model using only skill tags did worse than one using only question difficulty, which the authors take as a sign of low-quality skill tagging. [→ Theophile Gervet 2020 (2)](#theophile-gervet-2020-2)

## Evidence

### Gervet et al. 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is deep learning the best approach to knowledge tracing? *Journal of Educational Data Mining, 12*(3), 31–54. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · ablation study of prediction models on existing datasets` · `i? · differences reported in AUC, not as a standardised effect size` · `n=9 tutoring-system datasets` · `design · r2`

In an ablation study within a comparison of learner performance models, the authors fitted logistic regression and two-layer feedforward network models with different sets of features (item, KC, total counts, KC counts, time windows) on nine tutoring and online-practice datasets (ASSISTments, KDD Cup 2010, an engineering statics course, Squirrel AI mathematics, Spanish vocabulary), with five-fold cross-validation across learners. They say the small contribution of KC features surprised them and is consistent with Lindsey et al. (2014). They did not cross-validate across items, which is where a KC model is what lets a model generalise to new items, so the test may understate what a good KC model contributes.

### Theophile Gervet 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Comparison of the best logistic regression model with and without skill features (Best-LR and NoKC-LR, Table 13), with 5-fold cross-validation across students. Students were new but questions were not, so the test does not show how much skill tags help with questions the model has never seen, which the authors name as a limitation. Deep Knowledge Tracing did use the skill tags to advantage in the same report.

> "On seven out of nine datasets, our best logistic regression model using KC features (Best-LR) provides a boost of +0.01 AUC or less relative to a baseline not using KC features (NoKC-LR)."

### Theophile Gervet 2020 (2)

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Same comparison. On the KDD Cup 2010 datasets AUC rose from 0.802 to 0.831 and from 0.769 to 0.803. The check on tagging quality compares Performance Factors Analysis, which uses only skill features, with Item Response Theory, which uses question difficulty.

> "The only two datasets where the expert-designed KC model adds significant predictive power (+0.03 AUC) are the KDD Cup 2010 Challenge datasets (algebra05 and bridge06)."

## Discussion

The authors suggest that the knowledge-component model, together with the adaptive instructional policy, is often a weaker link in tutoring systems than the performance prediction model. The result is about predicting the next answer; it does not test whether refining a KC model improves learning.

## Related Claims

- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — the same study
- [On some tutoring datasets, the most accurate learner performance models are severely biased outside the interval containing most of the data, which limits their use in adaptive policies and open learner models](learner-models-miscalibrated-outside-data-interval.md) — the same study
- [A logistic regression model using topic success and topic skip features predicts next-exercise success with 80% accuracy](logistic-regression-predicts-next-exercise-success-80-percent.md) — related
- [DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013](dash-items-vs-kc-comparable-auc.md) — related
- [Prior ITS assessment work focused on predicting immediate next performance rather than long-term retention](its-work-focused-on-immediate-performance.md) — related
- [Conjunctive and disjunctive structural models extend KC practice modeling to tasks requiring multiple knowledge components](conjunctive-disjunctive-kc-structural-models.md) — related
- [Refining an expert's mapping of tutor questions to skills from student response data improved prediction of new students' answers in four of five maths tutoring datasets, by small margins](dafm-fine-tuned-improves-prediction-over-afm.md) — related
- [Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question](dkt-input-output-representation-affects-performance.md) — related
- [Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression](time-window-features-null-for-lr-boost-nonlinear.md) — related
- [Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five](best-lr-and-dkt-lead-markov-methods-lag-nine-datasets.md) — related
- [In one small equation-solving dataset, a knowledge-tracing model that worked out the skills from problem text predicted answers as well as one using expert-assigned skills](skill-discovery-matches-expert-skills-fewer-kcs.md) — related
- [Human expert review is the most credible but slowest and most resource-intensive evaluation method](human-expert-review-most-credible-slowest.md) — related
- [Meta-behavioral pattern extraction outperforms knowledge-concept-based collaborative extraction, which fails to consistently boost performance due to data sparsity](meta-behavioral-extraction-beats-kc-based-variants.md) — related
- [A knowledge-tracing model using question identifiers without hand-made skill tags (DynEmb) predicted students' answers with a higher AUC than Deep Knowledge Tracing in seven of ten comparisons](dynemb-tracks-knowledge-without-skill-tags.md) — related
- [On five tutoring datasets, a knowledge-tracing model using question and skill information (DynEmb) predicted students' next answers up to 5.43% better in AUC than the best of matrix factorization and Deep Knowledge Tracing, with no gain in one of ten comparisons](dynemb-outperforms-dkt-and-bmf-baselines.md) — related
- [Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more](dataset-size-moderates-lr-versus-dkt.md) — related
