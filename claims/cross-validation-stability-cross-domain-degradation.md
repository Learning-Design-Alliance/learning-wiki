---
type: claim
title: Model performance is stable under five-fold cross-validation (mean r = 0.918) but degrades modestly on unseen academic genres (r = 0.891), with L1 generalization untested
description: Model performance is stable under five-fold cross-validation (mean r = 0.918) but degrades modestly on unseen academic genres (r = 0.891), with L1 generalization untested
id: cross-validation-stability-cross-domain-degradation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: yongming-wang-huan-zhao-2026
    resource: "https://doi.org/10.1038/s41598-026-53282-0"
    title: "Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0"
    author: "Yongming Wang & Huan Zhao"
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: yongming-wang-huan-zhao-2026-2
    resource: "https://doi.org/10.1038/s41598-026-53282-0"
    title: "Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0"
    author: "Yongming Wang & Huan Zhao"
    q: 3
    i: "?"
    kind: causal
    rigour: "?"
---

# Model performance is stable under five-fold cross-validation (mean r = 0.918) but degrades modestly on unseen academic genres (r = 0.891), with L1 generalization untested

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r?` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Five-fold cross-validation yielded mean Pearson r of 0.918 (SD = 0.011) and mean RMSE of 0.372 (SD = 0.018). [→ Yongming Wang & Huan Zhao 2026](#yongming-wang-huan-zhao-2026)
`q3 i?` Cross-domain evaluation on unseen academic genres dropped correlation from 0.923 to 0.891. [→ Yongming Wang & Huan Zhao 2026 (2)](#yongming-wang-huan-zhao-2026-2)

## Evidence

### Yongming Wang & Huan Zhao 2026

Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0

`q3 · i?` · `design · r2`

Five-fold cross-validation on the combined training and validation sets of the multi-source learner corpus (WECCL, ICLE, and institutional essays) yielded "a mean Pearson r of 0.918 (SD = 0.011)" and mean RMSE of 0.372 (SD = 0.018).

> "Five-fold cross-validation on the combined training and validation sets yielded a mean Pearson r of 0.918 (SD = 0.011) and mean RMSE of 0.372 (SD = 0.018), confirming the stability of model performance across different data partitions."

### Yongming Wang & Huan Zhao 2026 (2)

Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0

`q3 · i?` · `causal · r?`

Generalization testing on a cross-domain subset of 523 academic essays from a separate university (CEFR B1-C1) showed "correlation dropping from 0.923 to 0.891" on unseen academic genres, quantified by a generalization coefficient.

> "Performance degradation was modest, with correlation dropping from 0.923 to 0.891 when evaluating on academic genres unseen during training."

## Discussion


## Related Claims
- [Supervised ML/DL Bloom question classifiers trained on one dataset drop substantially in weighted F1 when tested on unseen datasets](supervised-bloom-classifiers-degrade-cross-dataset.md) — a broader claim this one bears on
- [Feature-based ML Bloom classifiers trained on IID data degrade sharply on out-of-distribution AI-assisted questions](ml-bloom-classifiers-degrade-ood-aeq.md) — a broader claim this one bears on
- [Grading skill transfers across exams: an adapter fine-tuned on one exam improves grading on the unseen other, though transfer stops short of in-domain performance](grading-skill-transfers-across-exams.md) — related
- [The proposed deep learning model achieves a Pearson correlation of 0.923 with human expert syntactic complexity ratings, outperforming rule-based (L2SCA) and baseline neural approaches](deep-learning-model-correlation-l2-syntactic-complexity.md) — related
