---
type: claim
title: A standard single-agent LLM baseline produces high perceived understanding despite the lowest objective learning (an overconfidence effect)
description: A standard single-agent LLM baseline produces high perceived understanding despite the lowest objective learning (an overconfidence effect)
id: baseline-llm-overconfidence-misalignment
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
sources:
  - id: elena-eleftheriou-2026
    resource: "https://doi.org/10.1145/3808045.3808055"
    title: Elena Eleftheriou 2026
    q: 3
    i: "?"
    kind: causal
    rigour: 1
---

# A standard single-agent LLM baseline produces high perceived understanding despite the lowest objective learning (an overconfidence effect)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Participants using the standard baseline reported high perceived understanding while achieving the lowest actual grades in the study, creating a failure curve as tasks hardened. [→ Elena Eleftheriou 2026](#elena-eleftheriou-2026)

## Evidence

### Elena Eleftheriou 2026

Elena Eleftheriou, George Pallis, and Marios Constantinides. 2026. Confidence Without Competence in AI-Assisted Knowledge Work. CHIWORK '26. [doi:10.1145/3808045.3808055](https://doi.org/10.1145/3808045.3808055)

`q3 · i?` · `causal · r1`

Between-subjects evaluation of Deep3 with 85 participants: the Baseline condition showed an overconfidence effect, with "high perceived understanding (𝑀= 4.65in Task 1)" against the lowest graded understanding of all conditions on both tasks. No effect size is printed for this gap.

> "Participants reported high perceived understanding (𝑀= 4.65in Task 1) but achieved the lowest actual grades in the study (𝑀= 1.90for Task 1; 𝑀= 1.40for Task 2)"

## Discussion


## Related Claims
- [Adding a second writing agent increased reported cognitive load, and writing confidence did not increase monotonically with support, with the Single condition reporting the lowest confidence](second-agent-increases-cognitive-load-writing.md) — related
- [Students asked for future-self explanations by an AI chatbot finished a concept task faster than with a standard chatbot and gave the lowest ratings of their own understanding, though their graded understanding was not significantly higher](future-self-explanations-calibrated-underconfidence.md) — related
- [Verbalized self-reported confidence is overconfident in the mid-confidence range, while consistency-based confidence shows good average calibration but localized failure regions](verbalizing-overconfidence-consistency-local-failures.md) — a broader claim this one bears on
