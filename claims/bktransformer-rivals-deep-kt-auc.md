---
type: claim
title: "A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets"
description: "A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets"
id: bktransformer-rivals-deep-kt-auc
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: mixed
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: badrinath-2023
    resource: "https://eric.ed.gov/?id=EJ1458433"
    title: "Badrinath, A., & Pardos, Z. (2023). Optimizing Bayesian Knowledge Tracing with Neural Network Parameter Generation. https://eric.ed.gov/?id=EJ1458433"
    author: "Badrinath, A., & Pardos, Z."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across four tutoring datasets, BKTransformer's test AUC averaged 0.5% higher than DKT's, 1.1% higher than SAKT's and 7.0% higher than that of BKT fitted by expectation maximization; DKT did better on one dataset (AST12) and SAKT tied on two. [→ Badrinath 2023](#badrinath-2023)

## Evidence

### Badrinath 2023

Badrinath, A., & Pardos, Z. (2023). Optimizing Bayesian Knowledge Tracing with Neural Network Parameter Generation. https://eric.ed.gov/?id=EJ1458433

`q2 · i? · the article prints no standardised effect size for this finding` · `design · r2`

Test-set AUC and RMSE (Table 3) for BKTransformer, DKT, SAKT and BKT fitted by expectation maximization (EM) on ASSISTments 2009-10 and 2012-13 and Cognitive Tutor Algebra and Bridge to Algebra 2008-09 (3,310 to 46,674 students each). BKTransformer's AUC was 0.892, 0.689, 0.788 and 0.833 on those datasets, against 0.806, 0.668, 0.741 and 0.778 for BKT-EM. The margins over the deep models were small: on ASSISTments 2012-13 DKT was ahead (AUC 0.695), and SAKT had the same AUC on both Cognitive Tutor datasets. None of BKTransformer's fitted parameters broke the paper's three plausibility rules on the two datasets checked, where EM's broke them 3.3% and 19.4% of the time on average. The outcome is accuracy in predicting the next answer, not student learning.

> "On average, BKTransformer outperforms DKT by 0.5%, SAKT by 1.1%, and BKT-EM by 7.0% in terms of AUC."

## Discussion

## Related Claims

- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — the general claim this finding bears on, with the studies behind it
- [Self-attentive knowledge tracing predicted students' answers no better than Deep Knowledge Tracing on any of nine tutoring datasets, contrary to an earlier report of large gains](sakt-underperforms-dkt-all-datasets.md) — related
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](bkt-extensions-close-to-state-of-art-auc.md) — related
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent](optimnn-lower-rmse-than-em-cgd-sgd.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
