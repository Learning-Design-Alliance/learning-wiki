---
type: claim
title: "A knowledge-tracing model that treats a question's knowledge components as one set beat AKT, which repeats the question for each component, by most where questions carry several components"
description: "A knowledge-tracing model that treats a question's knowledge components as one set beat AKT, which repeats the question for each component, by most where questions carry several components"
id: ktst-gains-largest-high-kc-ratio-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: kai-neubauer-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/961"
    title: "Neubauer, K., Rudolph, Y., & Brefeld, U. (2026). Principled Transformers for Predictive Performance in Knowledge Tracing. Journal of Educational Data Mining, 18(1), 89-112. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/961"
    author: "Neubauer, K., Rudolph, Y., & Brefeld, U."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A knowledge-tracing model that treats a question's knowledge components as one set beat AKT, which repeats the question for each component, by most where questions carry several components

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The set-based KTST (mean) model beat AKT, which repeats a question once per knowledge component, by AUC 0.739 to 0.671 on EdNet (2.24 components per question), 0.852 to 0.830 on AL2005 (1.36) and 0.799 to 0.784 on AS2009 (1.19), and by 0.004 to 0.006 on two datasets with about one component per question. [→ Kai Neubauer 2026](#kai-neubauer-2026)

## Evidence

### Kai Neubauer 2026

Neubauer, K., Rudolph, Y., & Brefeld, U. (2026). Principled Transformers for Predictive Performance in Knowledge Tracing. Journal of Educational Data Mining, 18(1), 89-112. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/961

`q2 · i?` · `design · r2`

The authors compared their own model with reproduced baselines on public datasets of student responses, including EdNet, AL2005, and AS2009, which have average knowledge-components-per-question ratios of 2.24, 1.36, and 1.19 respectively. The article reports differences "most pronounced on EdNet", where only IEKT, LPKT, and QIKT, which also use set-based representations, approach KTST results (AUC 0.726 to 0.734 against 0.739). On AS2009, changing only AKT's question representation to a set-based average while keeping its attention mechanism raised AUC from 0.784 to 0.796. The datasets differ in more than components per question, so the pattern across them is an association. The outcome is prediction of the next response, not learning.

> "The results confirm our hypothesis, with differences being most pronounced on EdNet, where IEKT, LPKT, and QIKT are the only baselines that are in the same ballpark as KTST results."

## Discussion


## Related Claims
- [A set-based transformer for knowledge tracing predicted students' next answers slightly better than 22 earlier models on seven of eight public datasets](ktst-state-of-the-art-auc-pykt-benchmark.md) — a broader claim this one bears on
- [AKT outperforms existing knowledge tracing methods on benchmark datasets in predicting future learner responses](akt-outperforms-kt-baselines-auc-benchmarks.md) — related
- [The survey reports, citing Pu and Becker, that removing students' repeated interactions on the same exercises reduced AKT's performance to close to that of DKVMN.](attentive-knowledge-tracing-benefits-from-repeated-interactions.md) — related
- [IKT-3 has better average AUC and RMSE than well-known knowledge tracing models, including deep learning ones, across three public datasets, though AKT-R beats it on ASSISTments 2012](ikt-outperforms-kt-models-auc-rmse.md) — related
