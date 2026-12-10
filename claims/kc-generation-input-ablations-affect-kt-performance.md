---
type: claim
title: "KC generation input ablations: correct student submissions are crucial, while incorrect solutions and very few submissions hurt KT performance"
description: "KC generation input ablations: correct student submissions are crucial, while incorrect solutions and very few submissions hurt KT performance"
id: kc-generation-input-ablations-affect-kt-performance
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
  - id: duan-et-al-2026-2
    resource: "https://github.com/umass-ml4ed/kcgen-kt"
    title: "Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt"
    author: Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan
    q: 2
    i: "?"
    kind: causal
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

# KC generation input ablations: correct student submissions are crucial, while incorrect solutions and very few submissions hurt KT performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Removing correct student submissions from KC generation decreases performance on both KT tasks. [→ Duan et al. 2026](#duan-et-al-2026)
`q2 i?` Incorporating incorrect solutions during KC generation hurts performance, likely because error-encoding KCs introduce noise. [→ Duan et al. 2026 (2)](#duan-et-al-2026-2)
`q2 i?` Providing fewer student submissions per problem during KC generation worsens performance, which increases and saturates after more than five submissions. [→ Duan et al. 2026 (3)](#duan-et-al-2026-3)

## Evidence

### Duan et al. 2026

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `causal · r2`

Ablation study on CodeWorkout, the representative dataset, examining KC generation inputs. Removing correct student submissions lowered performance on both tasks, showing "the problem statement alone is insufficient to capture all necessary KCs."

> "Including correct submissions is crucial; removing them results in a performance decrease on both KT tasks, indicating that the problem statement alone is insufficient to capture all necessary KCs."

### Duan et al. 2026 (2)

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `causal · r2`

Same ablation; adding incorrect solutions alongside correct ones to capture mistake-related KCs "hurts performance", which the authors attribute to error-encoding KCs introducing noise into the soft-token-based model.

> "However, this ablation hurts performance, likely because KCs derived from incorrect solutions encode errors or misconceptions, thereby introducing noise into the soft-token-based model."

### Duan et al. 2026 (3)

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `design · r2`

Appendix D ablation on CodeWorkout varying how many student submissions per problem seed KC generation. One or two submissions performed worse; "the performance increases and saturates after more than five submissions."

> "Table 6 shows the results, where we see that using fewer submissions, such as one and two, results in worse performance, while the performance increases and saturates after more than five submissions."

## Discussion


## Related Claims
- [Higher KC abstraction levels consistently yield the lowest knowledge tracing performance across all metrics and datasets](overly-abstract-kcs-reduce-kt-performance.md) — related
- [KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems](kcgen-kt-generated-kcs-outperform-baselines.md) — related
- [Including full question text yields the best NTKT performance; removing text degrades AUC (ID-only 77.06% vs full text 90.32%)](question-text-improves-kt-accuracy.md) — related
