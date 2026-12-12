---
type: claim
title: Prediction-accuracy gains of hierarchical DBNs are smallest on the less hierarchical Spelling domain, where DBN performs in range with PFA
description: Prediction-accuracy gains of hierarchical DBNs are smallest on the less hierarchical Spelling domain, where DBN performs in range with PFA
id: dbn-spelling-gains-small-pfa-comparable
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: weak
newest_evidence: 2017
recheck_by: 2020
sources:
  - id: käser-2017
    resource: "https://doi.org/10.1109/TLT.2017.2689017"
    title: "Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017"
    author: Käser, T., Klingler, S., Schwing, A. G., and Gross, M.
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: käser-2017-2
    resource: "https://doi.org/10.1109/TLT.2017.2689017"
    title: "Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017"
    author: Käser, T., Klingler, S., Schwing, A. G., and Gross, M.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Prediction-accuracy gains of hierarchical DBNs are smallest on the less hierarchical Spelling domain, where DBN performs in range with PFA

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the Spelling data set, performance differences between DBN, BKTC, AFM and PFA were small: the DBN's significant RMSE improvement over BKTC was only 0.1 percent, and DBN performed in range with PFA on AUC. [→ Käser 2017](#kaser-2017)
`q2 i?` On the Spelling data set the DBN models outperformed AFM and BKTC on AUC but performed in range with PFA, and AUC values for all models were lower than on the other data sets. [→ Käser 2017 (2)](#kaser-2017-2)

## Evidence

### Käser 2017

Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017

`q2 · i?` · `design · r2`

Cross-validated comparison on the Dybuster Spelling data set: 'Performance differences between the four models tend to be low for the Spelling data set', with the DBN's significant RMSE improvement over BKTC dropping to 0.1 percent.

> "Performance differences between the four models tend to be low for the Spelling data set. While still being significant, the absolute improvement in RMSE of the DBN models compared to BKTC drops to 0.1 percent."

### Käser 2017 (2)

Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017

`q2 · i?` · `design · r2`

On the same Spelling data set, the DBN models 'outperform AFM and BKTC regarding the AUC' (0.5808 versus 0.5029 for BKTC) 'and perform in range with PFA' (0.5790); AUC values for all models were lower than on the other data sets.

> "The DBN models again outperform AFM and BKTC regarding the AUC (AUCC4 ¼ 0.5808, AUCBKTC¼ 0.5029, AUCPFA ¼ 0.5495) and perform in range with PFA (AUCPFA ¼ 0.5790)."

## Discussion


## Related Claims
- [BKT's low resolution in the Brier decomposition mainly explains the DBN's RMSE advantage over BKT](dbn-advantage-driven-by-resolution-brier.md) — related
- [DBN models with skill hierarchies significantly outperform BKT, AFM and PFA in prediction accuracy across the evaluated learning domains](dbn-outperforms-bkt-pfa-prediction-accuracy.md) — related
- [Under a threshold-based mastery policy, hierarchical DBN models reach similar or higher scores than BKT with reasonable effort, while PFA requires very high effort](dbn-instructional-policy-effort-score.md) — related
- [No single learner model was best across the six datasets, justifying a broad multi-model approach](no-single-learner-model-best-across-datasets.md) — a broader claim this one bears on
