---
type: claim
title: No single learner model was best across the six datasets, justifying a broad multi-model approach
description: No single learner model was best across the six datasets, justifying a broad multi-model approach
id: no-single-learner-model-best-across-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2021
source_checked: 2026-10-27
recheck_by: 2024
sources:
  - id: philip-i-pavlik-2021
    resource: "https://doi.org/10.1109/TLT.2021.3128569"
    title: "Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569"
    author: Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# No single learner model was best across the six datasets, justifying a broad multi-model approach

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2021 · checked against its sources 2026-10-27 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across six learning technology datasets, the best-fitting model differed by dataset, showing no specific model is likely best for all circumstances. [→ Philip I. Pavlik 2021](#philip-i-pavlik-2021)

## Evidence

### Philip I. Pavlik 2021

Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569

`q2 · i?` · `design · r2`

Cross-dataset model comparison fitting 12 models to six datasets with 100 split-half holdout validation runs per model and bootstrapped paired t-tests. The article reports "distinct differences between the best ﬁtting models for the cloze and tone datasets", supporting a broad approach considering multiple model features and learning context.

> "The distinct differences between the best ﬁtting models for the cloze and tone datasets highlight the need for an overarching framework that allows various knowledge-tracing features to be compared."

## Discussion


## Related Claims
- The AFM+S model, which explicitly models non-zero tail error, fits simulated student data better than the standard AFM — a narrower finding that bears on this claim
- [Memory-decay-based models fit fact-learning datasets better than models insensitive to memory decay](memory-features-improve-fit-for-fact-learning-datasets.md) — a narrower finding that bears on this claim
- [The survey reports, citing Pavlik et al., that no single knowledge tracing model was always the best, and that a better model must consider multiple student features and the learning context.](no-single-knowledge-tracing-model-is-always-best.md) — possibly the same claim (merge candidate)
- [The PPE memory model was the best-fitting model for the Andes physics dataset, with the recency feature also beneficial](ppe-best-fitting-andes-physics.md) — a narrower finding that bears on this claim
- [For Chinese tone learning, simpler models insensitive to memory decay fit as well as or better than memory-feature models](simpler-models-sufficient-for-tone-learning.md) — a narrower finding that bears on this claim
- [Models able to weight performance by recency fit better on the Assistments and KDD datasets, without explicit memory-decay terms being necessary](recency-weighting-models-better-assistments-kdd.md) — a narrower finding that bears on this claim
- MS-BKT performs similarly to classic BKT on held-out data, with classic BKT better on most of six datasets but differences not very large — related
- Dataset size moderates the LR-versus-DKT comparison: Best-LR dominates in low and medium data regimes and DKT takes over in the high data regime — related
- [The combined model with both PEV and student-level proportional decay typically fit better than either feature alone](combined-pev-student-proportion-best-fit.md) — related
- [Learner models with individual-difference features (PEV, student-level proportional correctness) improve cross-validated fit on six educational datasets](individual-difference-features-improve-fit-six-datasets.md) — related
- [On the real EAPS algebra dataset, CFM-P was not clearly better than AFM-P, and AFM-P essentially performed as a conjunctive model through negative skill estimates](afm-acts-conjunctive-eaps-real-data.md) — a narrower finding that bears on this claim
- [On simulated conjunctive data, CFM-PMLE was as good as or better than AFM-PMLE in mean cross-validation error, with the largest gap when all skill probabilities were high (.9, .9, .9)](cfm-beats-afm-simulated-conjunctive-data.md) — a narrower finding that bears on this claim
- [DBN models with skill hierarchies significantly outperform BKT, AFM and PFA in prediction accuracy across the evaluated learning domains](dbn-outperforms-bkt-pfa-prediction-accuracy.md) — related
- [Prediction-accuracy gains of hierarchical DBNs are smallest on the less hierarchical Spelling domain, where DBN performs in range with PFA](dbn-spelling-gains-small-pfa-comparable.md) — a narrower finding that bears on this claim
