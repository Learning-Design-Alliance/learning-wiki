---
type: claim
title: "Learners' tutoring dialogues with the curiosity-oriented CURIOBOT were rated more exploratory by LLM judges than dialogues with baseline LLM tutors, across three model families"
description: "Learners' tutoring dialogues with the curiosity-oriented CURIOBOT were rated more exploratory by LLM judges than dialogues with baseline LLM tutors, across three model families"
id: curiosity-interventions-increase-exploratory-learner-behaviors
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-22
sources:
  - id: ganganath-2026
    resource: "https://doi.org/10.48550/arxiv.2606.22349"
    title: "Ganganath, G., Bolonghege, P., Lyu, Q., Varakantham, P., & Kandappu, T. (2026). Curiosity as Linguistic Intervention: Using LLM Tutoring Dialogues to Influence Exploratory Learning Behavior. https://arxiv.org/abs/2606.22349 [doi:10.48550/arxiv.2606.22349](https://doi.org/10.48550/arxiv.2606.22349)"
    author: "Ganganath, G., Bolonghege, P., Lyu, Q., Varakantham, P., & Kandappu, T."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Learners' tutoring dialogues with the curiosity-oriented CURIOBOT were rated more exploratory by LLM judges than dialogues with baseline LLM tutors, across three model families

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-22 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` Across all three model families, LLM judges rated learners' dialogue turns higher on all four learner-side dimensions (L1–L4) with CURIOBOT than with the baseline tutor, with all differences significant at p<0.005; ratings rose for exploratory questioning (+21–32%), curiosity (+26–35%), agency (+30–34%), and productive struggle (+44–47%). [→ Ganganath 2026](#ganganath-2026)

## Evidence

### Ganganath 2026

Ganganath, G., Bolonghege, P., Lyu, Q., Varakantham, P., & Kandappu, T. (2026). Curiosity as Linguistic Intervention: Using LLM Tutoring Dialogues to Influence Exploratory Learning Behavior. https://arxiv.org/abs/2606.22349 [doi:10.48550/arxiv.2606.22349](https://doi.org/10.48550/arxiv.2606.22349)

`q2 · i?` · `causal · r2`

Controlled 3×3×3 factorial study (§5.1) with 45 participants and 270 tutoring conversations comparing CURIOBOT, a baseline tutor and commercial study modes across Claude, Gemini, and GPT; each participant met every tutoring variant in counterbalanced order. Three LLM judges scored the transcripts on 7-point scales, which the authors name as a primary limitation; learning was not tested. The article reports gains in "exploratory questioning (L1: +21–32%)" and productive struggle (L2: +44–47%); only p-values printed, no effect sizes.

> "Across all three model families, CURIOBOTconsistently improves all learner-side dimensions ( L1–L4) relative to Baseline, with all differences significant at p <0.005."

## Discussion


## Learner Variables
- [Interest](../learner-variables/interest.md) — outcome: instruction changes it

## Related Claims
- [Learner-side gains from curiosity modulation generalize across model families, academic domains, and topic complexity levels](curiosity-gains-generalize-across-models-domains-complexity.md) — related
- [Commercially optimized study-oriented modes achieve higher learner-side scores than baseline, and CURIOBOT shifts general-purpose LLM behavior toward those patterns via prompting alone](study-oriented-modes-upper-bound-reference.md) — related
- [Learner-side gains from curiosity modulation persist even when tutor-side instructional quality remains unchanged or degrades, suggesting curiosity operates as a partially independent interaction-level mechanism](learner-gains-persist-despite-tutor-quality-degradation.md) — related
- [Curiosity-modulated tutoring produces roughly 2.4× more conversational turns than baseline under fixed time budgets](curiosity-modulation-increases-conversational-turns.md) — related
