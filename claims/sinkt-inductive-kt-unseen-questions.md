---
type: claim
title: SINKT predicts responses to newly added, unseen questions better than existing KT models on the inductive KT task
description: SINKT predicts responses to newly added, unseen questions better than existing KT models on the inductive KT task
id: sinkt-inductive-kt-unseen-questions
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
sources:
  - id: fu-et-al-2024
    title: Fu et al. 2024
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# SINKT predicts responses to newly added, unseen questions better than existing KT models on the inductive KT task

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` When one quarter of questions are held out of training, SINKT achieves higher accuracy and AUC on unseen questions than DHKT and EERNNA, which fall below an AUC of 0.6. [→ Fu et al. 2024](#fu-et-al-2024)

## Evidence

### Fu et al. 2024

Lingyue Fu, Hao Guan, Kounianhua Du, Jianghao Lin, Wei Xia, Weinan Zhang, Ruiming Tang, Yasheng Wang, and Yong Yu. 2024. SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model. In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management (CIKM '24). https://doi.org/10.1145/3627673.3679760

`q3 · i?` · `design · r2`

Inductive KT experiment (RQ2, Table 3) on the Programming dataset: 1/4 of questions removed from training, DHKT and EERNNA given random embedding initialization for unseen questions. The article reports SINKT performs better while baselines are "achieving an AUC of less than 0.6".

> "The experiment demonstrates that the SINKT performs better in predicting unseen questions, whereas the existing KT models struggle significantly with this task, achieving an AUC of less than 0.6."

## Discussion


## Related Claims
- [Under data sparsity, SINKT's performance declines more gradually than baselines as training students decrease](sinkt-cold-start-gradual-decline.md) — related
- [SINKT significantly outperforms 12 existing transductive KT models across four real-world datasets on both accuracy and AUC](sinkt-outperforms-transductive-kt-baselines.md) — a broader claim this one bears on
- [KAR3L predicts recall on unseen flashcards via semantic inference, beating the only other capable models in all metrics](kar3l-unseen-card-semantic-inference.md) — related
