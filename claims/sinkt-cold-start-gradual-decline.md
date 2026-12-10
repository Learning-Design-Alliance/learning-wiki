---
type: claim
title: "Under data sparsity, SINKT's performance declines more gradually than baselines as training students decrease"
description: "Under data sparsity, SINKT's performance declines more gradually than baselines as training students decrease"
id: sinkt-cold-start-gradual-decline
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

# Under data sparsity, SINKT's performance declines more gradually than baselines as training students decrease

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` In the cold-start analysis on ASSIST09, SINKT degrades more gracefully than DHKT and EERNNA when trained on fewer students' histories, retaining accurate representations from textual and structural information. [→ Fu et al. 2024](#fu-et-al-2024)

## Evidence

### Fu et al. 2024

Lingyue Fu, Hao Guan, Kounianhua Du, Jianghao Lin, Wei Xia, Weinan Zhang, Ruiming Tang, Yasheng Wang, and Yong Yu. 2024. SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model. In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management (CIKM '24). https://doi.org/10.1145/3627673.3679760

`q3 · i?` · `design · r2`

Cold-start experiment (Figure 5a) on ASSIST09 training DHKT, EERNNA and SINKT with reduced sets of students' learning histories and evaluating on the full test set. The article reports the "performance decline of SINKT is more gradual compared to baselines" as student count decreases.

> "as the number of students decreases, performance decline of SINKT is more gradual compared to baselines, which indicates that SINKT can still learn accurate concept/question representations using textual and structural information even with limited training data."

## Discussion


## Related Claims
- [Ablations show textual initialization, GAT structural encoding, jumping knowledge, and the GPT-4 concept graph each contribute to SINKT's performance](sinkt-ablation-module-contributions.md) — related
- [SINKT significantly outperforms 12 existing transductive KT models across four real-world datasets on both accuracy and AUC](sinkt-outperforms-transductive-kt-baselines.md) — a broader claim this one bears on
- [SINKT predicts responses to newly added, unseen questions better than existing KT models on the inductive KT task](sinkt-inductive-kt-unseen-questions.md) — related
