---
type: claim
title: LECDPR outperforms ten baselines on ACC, AUC and F1 across the UCD, LectureBank and MOOC prerequisite-prediction benchmarks
description: LECDPR outperforms ten baselines on ACC, AUC and F1 across the UCD, LectureBank and MOOC prerequisite-prediction benchmarks
id: lecdpr-outperforms-baselines-three-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xiao-et-al-2026
    resource: "https://github.com/lecdpr/LECDPR"
    title: "Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR"
    author: Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LECDPR outperforms ten baselines on ACC, AUC and F1 across the UCD, LectureBank and MOOC prerequisite-prediction benchmarks

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across three public benchmark datasets, LECDPR usually outperformed all ten baseline methods on accuracy, AUC and F1. [→ Xiao et al. 2026](#xiao-et-al-2026)

## Evidence

### Xiao et al. 2026

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `design · r2`

Benchmark comparison in the results section: LECDPR and ten baselines (graph-based, text-based, and LLM-based) were reproduced under the same 8:1:1 data split on UCD, LectureBank and MOOC, where the model 'usually outperformed all other baseline methods on three datasets'.

> "In Table 2, we present the performance comparison results of all baseline methods on the three datasets. Our model usually outperformed all other baseline methods on three datasets."

## Discussion


## Related Claims
- [LECDPR hyperparameters on MOOC show inverted-U sensitivity, with performance peaking at wtarget 0.88, mask ratio 0.22, and learning rate 2.8e-5](lecdpr-hyperparameter-inverted-u-mooc.md) — related
- [ProPRL ranks first across all nine dataset–metric combinations on three prerequisite relation benchmarks, with relative improvements from 1.96% to 6.11% over the strongest baseline](proprl-state-of-the-art-prerequisite-relation-learning.md) — related
- [On LectureBank, LECDPR's two-stage prompting retains strong performance with a 1.5B LLM, while marginal gains vanish once the Qwen2 family exceeds 7B parameters](two-stage-prompting-robust-across-llm-scales.md) — related
