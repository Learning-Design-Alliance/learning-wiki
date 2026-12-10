---
type: claim
title: Higher KC abstraction levels consistently yield the lowest knowledge tracing performance across all metrics and datasets
description: Higher KC abstraction levels consistently yield the lowest knowledge tracing performance across all metrics and datasets
id: overly-abstract-kcs-reduce-kt-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: duan-et-al-2026
    resource: "https://github.com/umass-ml4ed/kcgen-kt"
    title: "Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt"
    author: Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Higher KC abstraction levels consistently yield the lowest knowledge tracing performance across all metrics and datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Evaluating KCGen-KT under multiple KC abstraction levels on both datasets, the highest abstraction levels consistently lead to the lowest performance across all metrics. [→ Duan et al. 2026](#duan-et-al-2026)

## Evidence

### Duan et al. 2026

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `causal · r2`

Ablation evaluating KCGen-KT under multiple KC abstraction levels on both datasets. The highest abstraction level performed worst: "the highest abstraction levels consistently lead to the lowest performance across all metrics and datasets."

> "Table 3 shows that the highest abstraction levels consistently lead to the lowest performance across all metrics and datasets."

## Discussion


## Related Claims
- [Kc Generation Input Ablations Affect Kt Performance](kc-generation-input-ablations-affect-kt-performance.md)
- [KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems](kcgen-kt-generated-kcs-outperform-baselines.md) — related
