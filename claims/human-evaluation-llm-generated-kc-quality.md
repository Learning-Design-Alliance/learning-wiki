---
type: claim
title: Human evaluation finds LLM-generated KCs more interpretable than human-written KCs, with comparable mapping precision and equal-or-greater coverage
description: Human evaluation finds LLM-generated KCs more interpretable than human-written KCs, with comparable mapping precision and equal-or-greater coverage
id: human-evaluation-llm-generated-kc-quality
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
    kind: design
    rigour: 2
  - id: duan-et-al-2026-2
    resource: "https://github.com/umass-ml4ed/kcgen-kt"
    title: "Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt"
    author: Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: duan-et-al-2026-3
    resource: "https://github.com/umass-ml4ed/kcgen-kt"
    title: "Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt"
    author: Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Human evaluation finds LLM-generated KCs more interpretable than human-written KCs, with comparable mapping precision and equal-or-greater coverage

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Annotators judged 98.6% of LLM-generated KCs interpretable versus 94.6% of baseline human-written KCs. [→ Duan et al. 2026](#duan-et-al-2026)
`q2 i?` Problem-KC mapping precision was 93.2% for the LLM-generated set versus 92.5% for the baseline set. [→ Duan et al. 2026 (2)](#duan-et-al-2026-2)
`q2 i?` The LLM-generated KC set was judged to have equal or higher coverage of essential KCs in 96% of head-to-head comparisons. [→ Duan et al. 2026 (3)](#duan-et-al-2026-3)

## Evidence

### Duan et al. 2026

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `design · r2`

Human evaluation with two annotators experienced in teaching college-level Java programming, covering the CodeWorkout problems. "94.6% of baseline KCs and 98.6% of LLM-generated KCs are labeled as interpretable."

> "On average, 94.6% of baseline KCs and 98.6% of LLM-generated KCs are labeled as interpretable."

### Duan et al. 2026 (2)

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `design · r2`

Problem-KC mapping precision task: annotators labeled each KC relevant or irrelevant to its problem. "The average precision is 92.5% for the baseline set and is 93.2% for the LLM-generated set" with 89.3% agreement.

> "Results show that the average precision is 92.5% for the baseline set and is 93.2% for the LLM-generated set with an inter-annotator agreement of 89.3%."

### Duan et al. 2026 (3)

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `design · r2`

Recall task: annotators compared the two KC sets head-to-head for coverage of essential skills. "The LLM-generated set is judged to have equal or higher coverage in 96% of the cases, with 92% agreement."

> "For recall, the LLM-generated set is judged to have equal or higher coverage in 96% of the cases, with 92% agreement."

## Discussion


## Related Claims
- [Human expert evaluators preferred original dataset KCs over LLM-generated KC annotations only 5% of the time](human-evaluators-prefer-llm-kc-annotations.md) — related
- [Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains](human-experts-prefer-llm-generated-kcs.md) — related
- [KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems](kcgen-kt-generated-kcs-outperform-baselines.md) — related
