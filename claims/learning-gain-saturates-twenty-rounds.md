---
type: claim
title: "With LLM-simulated students, normalized learning gain from an LLM maths tutor rose from 4 to 20 dialogue rounds and levelled off thereafter"
description: "With LLM-simulated students, normalized learning gain from an LLM maths tutor rose from 4 to 20 dialogue rounds and levelled off thereafter"
id: learning-gain-saturates-twenty-rounds
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: weak
newest_evidence: 2025
sources:
  - id: yang-wu-2025
    resource: "https://doi.org/10.48550/arXiv.2511.15163"
    title: "Yang Wu, Rujing Yao, Tong Zhang, Yufei Shi, Zhuoren Jiang, Zhushan Li, Xiaozhong Liu. (2025). Teaching According to Students’ Aptitude: Personalized Mathematics Tutoring via Persona-, Memory-, and Forgetting-Aware LLMs. arXiv. [doi:10.48550/arXiv.2511.15163](https://doi.org/10.48550/arXiv.2511.15163)"
    author: Yang Wu, Rujing Yao, Tong Zhang, Yufei Shi, Zhuoren Jiang, Zhushan Li, Xiaozhong Liu
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# With LLM-simulated students, normalized learning gain from an LLM maths tutor rose from 4 to 20 dialogue rounds and levelled off thereafter

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` In a simulation in which GPT-4o-mini played the students, normalized learning gain rose steadily from 4 to 20 dialogue rounds and gradually levelled off, with diminishing returns beyond 20 rounds. [→ Yang Wu 2025](#yang-wu-2025)

## Evidence

### Yang Wu 2025

Yang Wu, Rujing Yao, Tong Zhang, Yufei Shi, Zhuoren Jiang, Zhushan Li, Xiaozhong Liu. (2025). Teaching According to Students’ Aptitude: Personalized Mathematics Tutoring via Persona-, Memory-, and Forgetting-Aware LLMs. arXiv. [doi:10.48550/arXiv.2511.15163](https://doi.org/10.48550/arXiv.2511.15163)

`q1 · i?` · `design · r2`

Numerical result shown in Figure 3 (left) plotting Δ-NLG against number of dialogue turns on the Assist2017 dataset. The students were simulated by GPT-4o-mini, conditioned on each student's persona and learning history, so no human learning was measured. The article reports performance "increases steadily from 4 to 20 rounds and gradually saturates thereafter", motivating the default 20-round sessions; no effect size is printed.

> "Performance increases steadily from 4 to 20 rounds and gradually saturates thereafter, indicating that multi-turn interaction is essential for achieving stable learning improvement."

## Discussion


## Related Claims
- [Dialogue quality, indexed by Type-Token Ratio, increases with the number of AI interaction rounds](ttr-increases-with-interaction-rounds.md) — a narrower finding that bears on this claim
