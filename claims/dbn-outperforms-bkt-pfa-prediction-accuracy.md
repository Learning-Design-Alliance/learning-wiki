---
type: claim
title: DBN models with skill hierarchies significantly outperform BKT, AFM and PFA in prediction accuracy across the evaluated learning domains
description: DBN models with skill hierarchies significantly outperform BKT, AFM and PFA in prediction accuracy across the evaluated learning domains
id: dbn-outperforms-bkt-pfa-prediction-accuracy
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
  - id: käser-2017-3
    resource: "https://doi.org/10.1109/TLT.2017.2689017"
    title: "Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017"
    author: Käser, T., Klingler, S., Schwing, A. G., and Gross, M.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# DBN models with skill hierarchies significantly outperform BKT, AFM and PFA in prediction accuracy across the evaluated learning domains

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across the Number Representation, Physics and Algebra data sets, constrained DBN models with skill hierarchies achieved significantly better RMSE and AUC than BKTC, AFM and PFA. [→ Käser 2017](#kaser-2017)
`q2 i?` On the Physics data set the DBN showed significant and substantial AUC improvements over all alternative models, with AUC 0.7021 versus 0.4991 for BKTC. [→ Käser 2017 (2)](#kaser-2017-2)

## Evidence

### Käser 2017

Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017

`q2 · i?` · `design · r2`

Cross-validated comparison on the Number Representation data set: the constrained DBN achieved 'the reduction of the RMSE by 3.8 percent' versus BKTC and a large AUC improvement (0.5995 to 0.7026); all constrained DBN models significantly outperformed BKTC, AFM and PFA on both measures.

> "We highlight the reduction of the RMSE by 3.8 percent and the large improvement achieved in AUC (AUCBKTC¼ 0:5995, AUCC2 ¼ 0:7026)."

### Käser 2017 (2)

Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017

`q2 · i?` · `design · r2`

Cross-validated comparison on the USNA Physics data set from the Andes2 tutor: the DBN showed significant 'improvements of the AUC over all alternative' models (0.7021 versus 0.4991 for BKTC, 0.5807 for PFA, 0.5425 for AFM).

> "For the Physics data set, we observe significant and sub- stantial improvements of the AUC over all alternative mod- els (AUCC3 ¼ 0.7021, AUCBKTC¼ 0.4991, AUCPFA ¼ 0.5807, AUCAFM ¼ 0.5425)."

### Käser 2017 (3)

Käser, T., Klingler, S., Schwing, A. G., and Gross, M. (2017). Dynamic Bayesian Networks for Student Modeling. IEEE Transactions on Learning Technologies, Vol. 10, No. 4, October-December 2017. https://doi.org/10.1109/TLT.2017.2689017

`q2 · i?` · `design · r2`

Cross-validated comparison on the Algebra data set from the KDD Cup 2010 challenge: the article reports that 'all DBN model configurations significantly outperform all other models regarding the RMSE and the AUC' on this mathematics dataset.

> "On the Algebra data set, all DBN model configurations significantly outperform all other models regarding the RMSE and the AUC."

## Discussion


## Related Claims
- [BKT's low resolution in the Brier decomposition mainly explains the DBN's RMSE advantage over BKT](dbn-advantage-driven-by-resolution-brier.md) — a narrower finding that bears on this claim
- [Under a threshold-based mastery policy, hierarchical DBN models reach similar or higher scores than BKT with reasonable effort, while PFA requires very high effort](dbn-instructional-policy-effort-score.md) — a narrower finding that bears on this claim
- [Prediction-accuracy gains of hierarchical DBNs are smallest on the less hierarchical Spelling domain, where DBN performs in range with PFA](dbn-spelling-gains-small-pfa-comparable.md) — related
- [No single learner model was best across the six datasets, justifying a broad multi-model approach](no-single-learner-model-best-across-datasets.md) — related
- [The survey reports, citing Pavlik et al., that no single knowledge tracing model was always the best, and that a better model must consider multiple student features and the learning context.](no-single-knowledge-tracing-model-is-always-best.md) — related
