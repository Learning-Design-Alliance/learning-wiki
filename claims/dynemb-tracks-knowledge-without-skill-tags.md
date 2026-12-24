---
type: claim
title: "A knowledge-tracing model using question identifiers without hand-made skill tags (DynEmb) predicted students' answers with a higher AUC than Deep Knowledge Tracing in seven of ten comparisons"
description: "A knowledge-tracing model using question identifiers without hand-made skill tags (DynEmb) predicted students' answers with a higher AUC than Deep Knowledge Tracing in seven of ten comparisons"
id: dynemb-tracks-knowledge-without-skill-tags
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
---

# A knowledge-tracing model using question identifiers without hand-made skill tags (DynEmb) predicted students' answers with a higher AUC than Deep Knowledge Tracing in seven of ten comparisons

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Using question embeddings only, DynEmb had a higher AUC than Deep Knowledge Tracing (DKT), which relies on skill tags, in seven of ten comparisons on five tutoring datasets, and a lower one in three. Adding skill tags raised DynEmb's AUC in nine of the ten. [→ Liangbei Xu and Mark A. Davenport 2020](#liangbei-xu-and-mark-a-davenport-2020)

## Evidence

### Liangbei Xu and Mark A. Davenport 2020

Xu, L., & Davenport, M. A. (2020). Dynamic Knowledge Embedding and Tracing. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020). https://eric.ed.gov/?id=ED607819

`q2 · i? · AUC only, no standardised effect size` · `design · r2`

Table 2 compares models on past answers from two ASSISTments and three Cognitive Tutor datasets. With question embeddings only, DynEmb's AUC ranged from 0.692 to 0.868 and DKT's from 0.661 to 0.856; the largest gaps were 0.738 against 0.661 (ASSISTment09, most recent answers) and 0.803 against 0.773 (Algebra I 2005, new students), and DKT was ahead by 0.002 to 0.018 in three comparisons. No significance test is printed. The authors also say, without printing figures, that DKT and another tag-based model (DKVMN) did much worse and were costly to train when question identifiers replaced their skill tags.

> "in our experi- ments we have observed that if we replace the (frequently repeating) concept/skill tags in DKT and DKVMN with the (much less frequently repeating) question identiﬁers, then both DKT and DKVMN will have signiﬁcant performance degradation and require intensive computational resources to train."

## Discussion

## Related Claims

- [Current best learner performance models are severely biased outside the interval containing most of the data, hindering downstream adaptive policies and open learner models](learner-models-miscalibrated-outside-data-interval.md) — the general claim this finding bears on, with the studies behind it
- [The survey reports, citing Pu and Becker, that removing students' repeated interactions on the same exercises reduced AKT's performance to close to that of DKVMN.](attentive-knowledge-tracing-benefits-from-repeated-interactions.md) — related
- [On five tutoring datasets, a knowledge-tracing model using question and skill information (DynEmb) predicted students' next answers up to 5.43% better in AUC than the best of matrix factorization and Deep Knowledge Tracing, with no gain in one of ten comparisons](dynemb-outperforms-dkt-and-bmf-baselines.md) — related
- [Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question](dkt-input-output-representation-affects-performance.md) — related
- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
