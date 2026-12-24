---
type: claim
title: "Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question"
description: "Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question"
id: dkt-input-output-representation-affects-performance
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

# Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Whether Deep Knowledge Tracing (DKT) takes in and predicts individual questions (items) or the skills they are tagged with (knowledge components, KCs) changed its accuracy considerably; skills in and questions out was best on five of the six datasets where it was run. [→ Theophile Gervet 2020](#theophile-gervet-2020)
`q2 i?` DKT was first presented as needing no expert-made list of skills, but it did best when given one. [→ Theophile Gervet 2020 (2)](#theophile-gervet-2020-2)

## Evidence

### Theophile Gervet 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Comparison of input and output choices (Table 14), with 5-fold cross-validation across students. Against skills in and skills out, predicting questions raised AUC from 0.704 to 0.772 on Squirrel, 0.774 to 0.829 on statics and 0.731 to 0.770 on ASSISTments 2017, made almost no difference on the Spanish data (0.831 to 0.832), and was slightly lower on ASSISTments 2009 (0.751 against 0.757). The other three datasets were run only with skills in and out.

> "Table 14 shows this choice considerably impacts performance, and the KC inputs and item outputs combination works best on most datasets (when the number of items is small enough for this combination to be tractable)."

### Theophile Gervet 2020 (2)

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Authors' interpretation of the Table 14 ablation: skills as inputs carry less information but help the model generalise, because each skill has many more students than each question. With questions as the output, feeding in questions instead of skills gave a lower AUC on all six datasets.

> "This finding means that DKT – although initially advertised as independent from any expert-designed structure (Piech et al., 2015) – relies on the KC model to perform optimally."

## Discussion


## Related Claims
- [Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more](dataset-size-moderates-lr-versus-dkt.md) — related
- [Deep Knowledge Tracing limited to one skill at a time still predicted answers better than logistic regression on two datasets where students work mostly in sequence, but not on two others](dkt-better-exploits-temporal-order.md) — related
- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
- [In a simulated-student test, a tutor using Deep Knowledge Tracing to decide mastery kept treating skills in multi-step problems as unmastered and assigned nearly every problem of one type](dkt-limitation-multi-step-mastery-learning.md) — related
- [The survey reports, citing Mongkhonvanit et al., that DKT achieved better performance when binarized MOOC video-engagement covariates were incorporated.](engagement-covariates-improve-deep-knowledge-tracing.md) — related
- [There is no universal optimal injection position for the collaborative prior; effectiveness is an architecture-sensitive design choice](injection-strategy-architecture-sensitive.md) — related
- [Hyperparameter sensitivity in PKT is an inherent characteristic of programming interaction data, varying across models and across assignments within the same model](pkt-hyperparameter-sensitivity-varies-by-model-and-assignment.md) — related
- [LLMs show a systematic optimism bias in knowledge tracing, predicting far more accurately for students who answer correctly than for those who answer incorrectly](llm-optimism-bias-knowledge-tracing.md) — related
- [A knowledge-tracing model using question identifiers without hand-made skill tags (DynEmb) predicted students' answers with a higher AUC than Deep Knowledge Tracing in seven of ten comparisons](dynemb-tracks-knowledge-without-skill-tags.md) — related
- [Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five](best-lr-and-dkt-lead-markov-methods-lag-nine-datasets.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — related
