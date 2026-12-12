---
type: claim
title: Under a threshold-based mastery policy, hierarchical DBN models reach similar or higher scores than BKT with reasonable effort, while PFA requires very high effort
description: Under a threshold-based mastery policy, hierarchical DBN models reach similar or higher scores than BKT with reasonable effort, while PFA requires very high effort
id: dbn-instructional-policy-effort-score
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: moderate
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

# Under a threshold-based mastery policy, hierarchical DBN models reach similar or higher scores than BKT with reasonable effort, while PFA requires very high effort

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the Subtraction data set, the DBN model achieved a considerably higher score than BKTC (0.81 versus a flat maximum of 0.68) with a reasonable effort of 10.07 practice opportunities. [→ Käser 2017](#kaser-2017)
`q2 i?` The PFA model predicted performance much more conservatively, reaching scores around 0.8 only at an average effort above 15 practice opportunities. [→ Käser 2017 (2)](#kaser-2017-2)

## Evidence

### Käser 2017

Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017

`q2 · i?` · `design · r2`

Teal-framework policy evaluation on the Subtraction data set: the DBN 'achieves a considerably higher score' (0.81) 'than the BKTC model with a reasonable effort' of 10.07 practice opportunities.

> "The DBN model again achieves a considerably higher score (S ¼ 0:81) than the BKTC model with a reasonable effort E ¼ 10:07."

### Käser 2017 (2)

Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017

`q2 · i?` · `design · r2`

Same Teal-framework evaluation on the Subtraction data set: PFA 'predicts student performance much more conservatively than the other models', reaching 'scores around' 0.8 only 'for an average effort' above 15.

> "The PFA model predicts student performance much more conservatively than the other models, resulting in high efforts necessary to reach ^pt > R: The PFA model achieves scores around S ¼ 0:8 for an average effort E > 15."

## Discussion


## Related Claims
- [DBN models with skill hierarchies significantly outperform BKT, AFM and PFA in prediction accuracy across the evaluated learning domains](dbn-outperforms-bkt-pfa-prediction-accuracy.md) — a broader claim this one bears on
- [Prediction-accuracy gains of hierarchical DBNs are smallest on the less hierarchical Spelling domain, where DBN performs in range with PFA](dbn-spelling-gains-small-pfa-comparable.md) — related
- [Commonly used mastery thresholds conflate the degree of achieved knowledge with the uncertainty of the knowledge estimate](mastery-threshold-conflates-knowledge-and-uncertainty.md) — related
- [BKT applied to multi-degree knowledge data yields high guess and slip parameters and premature mastery declarations at the 0.95 threshold](bkt-premature-mastery-binary-assumption.md) — related
