---
type: claim
title: KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems
description: KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems
id: kcgen-kt-generated-kcs-outperform-baselines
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
---

# KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across two real-world code submission datasets, KCGen-KT with generated KCs outperforms human-written KCs on both correctness prediction and code prediction with statistical significance (p < 0.05). [→ Duan et al. 2026](#duan-et-al-2026)
`q2 i?` KCGen-KT with either human-written or generated KCs outperforms strong KT methods that do not use KCs, including TIKTOC* and Code-DKT. [→ Duan et al. 2026 (2)](#duan-et-al-2026-2)

## Evidence

### Duan et al. 2026

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `design · r2`

Quantitative evaluation comparing KT methods on two real-world datasets of student code submissions to open-ended programming problems (CodeWorkout Java; FalconCode Python). KCGen-KT with generated KCs beat human-written KCs "by a consistent margin on both datasets and across both tasks, with statistical significance (p < 0.05)."

> "More importantly, KCGen-KT with our generated KCs outperforms human-written KCs by a consistent margin on both datasets and across both tasks, with statistical significance (p < 0.05)."

### Duan et al. 2026 (2)

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `design · r2`

Same quantitative evaluation on both datasets; the framework using either KC set beat KT methods without KCs. The quote names the beaten baselines: "other strong KT methods that do not use KCs, including TITKOC* and Code-DKT."

> "Our proposed framework, KCGen-KT with either human-written or generated KCs, outperforms other strong KT methods that do not use KCs, including TITKOC* and Code-DKT."

## Discussion


## Related Claims
- [KC generation input ablations: correct student submissions are crucial, while incorrect solutions and very few submissions hurt KT performance](kc-generation-input-ablations-affect-kt-performance.md) — related
- [LLM-generated KCs yield learning curves consistent with the power law of practice and fit it better than human-written KCs (weighted R2 of 0.21 versus 0.18)](llm-generated-kcs-power-law-learning-curves.md) — related
- [Human evaluation finds LLM-generated KCs more interpretable than human-written KCs, with comparable mapping precision and equal-or-greater coverage](human-evaluation-llm-generated-kc-quality.md) — related
- [Higher KC abstraction levels consistently yield the lowest knowledge tracing performance across all metrics and datasets](overly-abstract-kcs-reduce-kt-performance.md) — related
