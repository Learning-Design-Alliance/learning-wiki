---
type: claim
title: The adaptive virtual patient produces a steadily climbing disclosure trajectory across a session while a prompt-only baseline with the same LLM and persona stays flat
description: The adaptive virtual patient produces a steadily climbing disclosure trajectory across a session while a prompt-only baseline with the same LLM and persona stays flat
id: avp-climbing-disclosure-vs-static-flat
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-05
sources:
  - id: angela-chen-2026
    resource: "https://doi.org/10.48550/arxiv.2606.10051"
    title: "Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu. (2026). Empirically Grounded Behavioral Adaptivity for LLM-Based Virtual Patients in Psychotherapy Training. https://arxiv.org/abs/2606.10051 [doi:10.48550/arxiv.2606.10051](https://doi.org/10.48550/arxiv.2606.10051)"
    author: Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The adaptive virtual patient produces a steadily climbing disclosure trajectory across a session while a prompt-only baseline with the same LLM and persona stays flat

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` In a within-subjects human study, AVP disclosure climbed from guarded toward medium over the session while the static prompt-only VP remained nearly flat. [→ Angela Chen 2026](#angela-chen-2026)

## Evidence

### Angela Chen 2026

Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu. (2026). Empirically Grounded Behavioral Adaptivity for LLM-Based Virtual Patients in Psychotherapy Training. https://arxiv.org/abs/2606.10051 [doi:10.48550/arxiv.2606.10051](https://doi.org/10.48550/arxiv.2606.10051)

`q2 · i?` · `causal · r2`

Within-subjects evaluation (20 clinicians and trainees, 80 sessions, 1,033 turns) comparing AVP and a static prompt-only VP; decile-averaged evaluator-coded disclosure showed "the A VP climbs from ≈1.0 (Guarded)" while the SVP stayed near its starting level. No standardized effect size is printed for this trajectory contrast.

> "the A VP climbs from ≈1.0 (Guarded) at the start of a session to ≈2.0 (Medium Disclosure) by the 80% mark, while the SVP starts already at≈1.7 and remains nearly flat."

## Discussion
Problems in the article itself, found on checking this page against it: The supplied text prints the consistency result as "p = baseline"; the wiki quotes p=.046, which could not be confirmed from it.

## Related Claims

- [Higher-skill trainees elicit faster-climbing AVP disclosure trajectories, directionally supporting skill sensitivity, though the formal interaction test is underpowered](avp-skill-sensitivity-directional.md) — related
- [For the expressive persona the adaptive system was rated significantly higher on character consistency; for the guarded persona its lower perceived-adaptivity rating was not statistically significant](avp-subjective-ratings-persona-divergence.md) — related
- [The AVP's generated text matches its intended internal disclosure level about twice as often as the static baseline (0.651 vs. 0.311 agreement)](avp-faithful-realization-alignment.md) — related
- [In the AVP, per-turn disclosure change responds to trainee exploration but not measurably to trainee empathy, and the static baseline shows no significant joint response](avp-exploration-drives-disclosure-change.md) — related
- [The deployed empirically motivated weight vector outperforms equal, empathy-only, and exploration-only weightings in evaluator agreement, with exploration carrying most of the adaptive signal](avp-weight-ablation-exploration-dominant.md) — related
- [AURA's within-session reinforcement learning improved composite response quality over non-adaptive baselines (p = 0.044, d = 0.66), with fewer specification prompts and more validation behavior](aura-rl-improves-response-quality.md) — related
- [Standalone LLM tutors replicate Phase II's profile: strong single-interaction intelligence without systematic control over the learning trajectory](standalone-llm-tutors-lack-trajectory-control.md) — related
- [Two psychologists rated an AI virtual patient as realistic and said its immediate ACT feedback made them more aware of their intervention choices](expert-evaluation-realism-and-feedback-awareness.md) — related
- [LLM coders replicate many human discursive moves but lack questioning, adaptive responsiveness, and emotional expressiveness](claim-llms-replicate-discursive-moves-lack-questioning.md)
- [Reviewed GenAI virtual patients show underdeveloped emotional-behavioral complexity, limited adaptability beyond dialog, and no memory across interactions](genai-vp-emotional-complexity-and-memory-limitations.md) — related
- [Coherence is the weakest Dialogue Authenticity Scale dimension for LLM-based virtual patients, compromised by limited inferential reasoning and role-constraint violations](coherence-weakest-dimension-limited-inferential-reasoning.md) — related
