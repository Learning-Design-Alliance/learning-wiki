---
type: claim
title: "On five tutoring datasets, a knowledge-tracing model using question and skill information (DynEmb) predicted students' next answers up to 5.43% better in AUC than the best of matrix factorization and Deep Knowledge Tracing, with no gain in one of ten comparisons"
description: "On five tutoring datasets, a knowledge-tracing model using question and skill information (DynEmb) predicted students' next answers up to 5.43% better in AUC than the best of matrix factorization and Deep Knowledge Tracing, with no gain in one of ten comparisons"
id: dynemb-outperforms-dkt-and-bmf-baselines
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: liangbei-xu-and-mark-a-davenport-2020
    resource: "https://eric.ed.gov/?id=ED607819"
    title: "Xu, L., & Davenport, M. A. (2020). Dynamic Knowledge Embedding and Tracing. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020). https://eric.ed.gov/?id=ED607819"
    author: "Xu, L., & Davenport, M. A."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: liangbei-xu-and-mark-a-davenport-2020-2
    resource: "https://eric.ed.gov/?id=ED607819"
    title: "Xu, L., & Davenport, M. A. (2020). Dynamic Knowledge Embedding and Tracing. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020). https://eric.ed.gov/?id=ED607819"
    author: "Xu, L., & Davenport, M. A."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# On five tutoring datasets, a knowledge-tracing model using question and skill information (DynEmb) predicted students' next answers up to 5.43% better in AUC than the best of matrix factorization and Deep Knowledge Tracing, with no gain in one of ten comparisons

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On two ASSISTments and three Cognitive Tutor datasets, DynEmb with question and skill information had a higher AUC than the best baseline in nine of ten comparisons and equalled it in the tenth. Gains were 1.61% to 5.43% for new students and 0.00% to 3.72% for the most recent answers. [→ Liangbei Xu and Mark A. Davenport 2020](#liangbei-xu-and-mark-a-davenport-2020)

## Evidence

### Liangbei Xu and Mark A. Davenport 2020

Xu, L., & Davenport, M. A. (2020). Dynamic Knowledge Embedding and Tracing. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020). https://eric.ed.gov/?id=ED607819

`q2 · i? · relative AUC gains only, no standardised effect size` · `design · r2`

Experiment 1 (future response prediction) on five datasets from ASSISTments and Cognitive Tutor (574 to 28,998 students each), comparing DynEmb against offline and online BMF and DKT using AUC under 'New User' and 'Most Recent' evaluation. The authors report that DynEmb "signiﬁcantly outper- forms the best baseline in all datasets in terms of AUC", with Table 2 showing improvements up to 5.43% (Algebra I 2005, New User). No significance test or interval is printed, and the same table shows no gain (0.00%) on ASSISTment09 in the Most Recent evaluation. The test is of prediction from past records; no effect on students' learning was measured.

> "We observe that DynEmb signiﬁcantly outper- forms the best baseline in all datasets in terms of AUC on the three datasets up to 5.43%."

### Liangbei Xu and Mark A. Davenport 2020 (2)

Xu, L., & Davenport, M. A. (2020). Dynamic Knowledge Embedding and Tracing. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020). https://eric.ed.gov/?id=ED607819

`q2 · i? · relative AUC gains only, no standardised effect size` · `design · r2`

Table 2 reports per-dataset AUC for BMF (offline and online), DKT, and DynEmb with question-only and concatenated embeddings; e.g., Algebra I 2005 New User AUC of 0.815 versus 0.773 for DKT, a 5.43% relative improvement (0.042 in AUC).

> "Table 2: Future response prediction experiment: Table comparing the performance of DynEmb (concatenating question and skill embedding) with baselines, in terms of AUC. DynEmb outperforms the best baseline by up to 5.43%."

## Discussion


## Related Claims
- [A knowledge-tracing model using question identifiers without hand-made skill tags (DynEmb) predicted students' answers with a higher AUC than Deep Knowledge Tracing in seven of ten comparisons](dynemb-tracks-knowledge-without-skill-tags.md) — related
- [Current best learner performance models are severely biased outside the interval containing most of the data, hindering downstream adaptive policies and open learner models](learner-models-miscalibrated-outside-data-interval.md) — related
- [CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)](catboost-best-performing-risk-classifier.md) — related
- [Agent-generated descriptions significantly improve prediction of student dropout in a lesson, outperforming all other measured approaches](agent-descriptions-improve-dropout-prediction.md) — related
- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
