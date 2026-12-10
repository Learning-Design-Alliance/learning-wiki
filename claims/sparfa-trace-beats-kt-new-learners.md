---
type: claim
title: SPARFA-Trace outperforms knowledge tracing in predicting responses for new learners in an OpenStax Tutor computer engineering course
description: SPARFA-Trace outperforms knowledge tracing in predicting responses for new learners in an OpenStax Tutor computer engineering course
id: sparfa-trace-beats-kt-new-learners
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: lan-2013
    resource: "https://arxiv.org/abs/1312.5734v1"
    title: "Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G. (2013). Time-varying Learning and Content Analytics via Sparse Factor Analysis. https://arxiv.org/abs/1312.5734v1"
    author: Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G.
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: lan-2013-2
    resource: "https://arxiv.org/abs/1312.5734v1"
    title: "Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G. (2013). Time-varying Learning and Content Analytics via Sparse Factor Analysis. https://arxiv.org/abs/1312.5734v1"
    author: Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# SPARFA-Trace outperforms knowledge tracing in predicting responses for new learners in an OpenStax Tutor computer engineering course

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On Dataset 1, SPARFA-Trace achieved higher prediction accuracy, prediction likelihood, and area under the ROC curve than knowledge tracing (KT) when predicting responses for previously unobserved new learners. [→ Lan 2013](#lan-2013)

## Evidence

### Lan 2013

Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G. (2013). Time-varying Learning and Content Analytics via Sparse Factor Analysis. https://arxiv.org/abs/1312.5734v1

`q2 · i?` · `design · r2`

Five-fold cross-validation prediction experiment on Dataset 1, an OpenStax Tutor computer engineering course, comparing SPARFA-Trace against KT for new learners without prior response history; the article reports that 'SPARFA-Trace outperforms KT on all performance metrics for Dataset 1'.

> "We can see that SPARFA-Trace outperforms KT on all performance metrics for Dataset 1."

### Lan 2013 (2)

Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G. (2013). Time-varying Learning and Content Analytics via Sparse Factor Analysis. https://arxiv.org/abs/1312.5734v1

`q2 · i?` · `design · r2`

Same cross-validation experiment, area-under-the-ROC-curve metric from Table 1: KT scored '0.5989 ± 0.0056' while SPARFA-Trace scored '0.8157 ± 0.0028'.

> "Area under the ROC curve 0.5989 ± 0.0056 0.8157 ± 0.0028"

## Discussion


## Related Claims
- [SPARFA-Trace predicts unobserved learner responses comparably to SPARFA-M across two OpenStax Tutor course datasets, with mixed accuracy results](sparfa-trace-vs-sparfa-m-prediction.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — related
- [LLMKT outperforms existing knowledge tracing methods at predicting student turn correctness in the CoMTA and MathDial tutoring dialogue datasets, and generally outperforms DKT-Sem.](llmkt-outperforms-existing-kt-methods-on-tutoring-dialogues.md) — related
- [Knowledge tracing performance on tutoring dialogues is relatively low, with a maximum of around 76% AUC, which the authors take to show dialogueKT is a challenging task.](dialogue-kt-performance-is-relatively-low-compared-to-standard-kt.md) — related
- [COTUTOR outperforms BKT, DKT, and Code-DKT across all evaluation metrics on the EdNet KT1 benchmark](cotutor-outperforms-baselines-ednet-benchmark.md) — related
