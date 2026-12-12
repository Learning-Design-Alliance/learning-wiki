---
type: claim
title: LLM-generated KCs yield learning curves consistent with the power law of practice and fit it better than human-written KCs (weighted R2 of 0.21 versus 0.18)
description: LLM-generated KCs yield learning curves consistent with the power law of practice and fit it better than human-written KCs (weighted R2 of 0.21 versus 0.18)
id: llm-generated-kcs-power-law-learning-curves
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
    kind: associational
    rigour: 2
---

# LLM-generated KCs yield learning curves consistent with the power law of practice and fit it better than human-written KCs (weighted R2 of 0.21 versus 0.18)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On CodeWorkout, both ground truth and predicted error rates generally decline as attempts increase, aligning with the power law of practice. [→ Duan et al. 2026](#duan-et-al-2026)
`q2 i?` LLM-generated KCs achieve a weighted R2 of 0.21 versus 0.18 for human-written baseline KCs under PFA models, better fitting the power law of practice. [→ Duan et al. 2026 (2)](#duan-et-al-2026-2)

## Evidence

### Duan et al. 2026

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `design · r2`

Learning curve analysis on CodeWorkout: GPT-4o labeled KC-level correctness on incorrect submissions, and error rates were averaged across students per attempt index. "Both ground truth and predicted error rates generally decline as attempts increase, aligning with the power law of practice."

> "In all cases, both ground truth and predicted error rates generally decline as attempts increase, aligning with the power law of practice."

### Duan et al. 2026 (2)

Zhangqi Duan, Nigel Fernandez, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Rafaella Sampaio de Alencar, Peter Brusilovsky, Bita Akram, and Andrew Lan. (2026). Automated Knowledge Component Generation and Interpretable Knowledge Tracing in Coding Problems. Findings of the Association for Computational Linguistics: ACL 2026. https://github.com/umass-ml4ed/kcgen-kt

`q2 · i?` · `associational · r2`

Quantitative fit following prior work: PFA models fitted per KC on CodeWorkout. LLM-generated KCs achieve "a weighted R2 of 0.21 versus 0.18 using baseline KCs", indicating a better power-law fit than human-written KCs.

> "LLM-generated KCs achieve a weighted R2 of 0.21 versus 0.18 using baseline KCs on CodeWorkout, which shows that LLM-generated KCs better fit the power law of practice."

## Discussion


## Related Claims
- [KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems](kcgen-kt-generated-kcs-outperform-baselines.md) — related
- [LLMKT's predicted knowledge change curves on CoMTA are mixed across the 15 most frequent KCs, though overall they mostly resemble the power law of practice when dialogues have sufficient turns.](llmkt-knowledge-change-curves-show-mixed-trends-resembling-power-law-of-practice.md) — related
- [Separating ability estimation from correctness prediction yields smoother, more stable learning trajectories than probability-based mastery estimation](ability-difficulty-separation-stable-learning-trajectories.md) — related
- [Conjunctive and disjunctive structural models extend KC practice modeling to tasks requiring multiple knowledge components](conjunctive-disjunctive-kc-structural-models.md) — related
