---
type: claim
title: "For the expressive persona the adaptive system was rated significantly higher on character consistency; for the guarded persona its lower perceived-adaptivity rating was not statistically significant"
description: "For the expressive persona the adaptive system was rated significantly higher on character consistency; for the guarded persona its lower perceived-adaptivity rating was not statistically significant"
id: avp-subjective-ratings-persona-divergence
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: mixed
newest_evidence: 2026
sources:
  - id: angela-chen-2026
    resource: "https://doi.org/10.48550/arxiv.2606.10051"
    title: "Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu. (2026). Empirically Grounded Behavioral Adaptivity for LLM-Based Virtual Patients in Psychotherapy Training. https://arxiv.org/abs/2606.10051 [doi:10.48550/arxiv.2606.10051](https://doi.org/10.48550/arxiv.2606.10051)"
    author: Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu
    q: 2
    i: 2
    kind: causal
    rigour: 2
  - id: angela-chen-2026-2
    resource: "https://arxiv.org/abs/2606.10051"
    title: "Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu. (2026). Empirically Grounded Behavioral Adaptivity for LLM-Based Virtual Patients in Psychotherapy Training. https://arxiv.org/abs/2606.10051"
    author: Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu
    q: 2
    i: 2
    kind: design
    rigour: 2
---

# For the expressive persona the adaptive system was rated significantly higher on character consistency; for the guarded persona its lower perceived-adaptivity rating was not statistically significant

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2` · `i2` medium
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i2` For the expressive persona (Alex), the adaptive condition significantly outscored static on character consistency (d = 0.40) with a medium realism effect (d = 0.47). [→ Angela Chen 2026](#angela-chen-2026)
`q2 i2` For the guarded persona (Sam), the adaptive condition showed a reversed medium-sized disadvantage in perceived adaptivity (d = −0.50), not statistically significant. [→ Angela Chen 2026 (2)](#angela-chen-2026-2)

## Evidence

### Angela Chen 2026

Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu. (2026). Empirically Grounded Behavioral Adaptivity for LLM-Based Virtual Patients in Psychotherapy Training. https://arxiv.org/abs/2606.10051 [doi:10.48550/arxiv.2606.10051](https://doi.org/10.48550/arxiv.2606.10051)

`q2 · i2` · `causal · r2`

Post-interaction survey with 20 participants rating each condition on 5-point Likert items; for Alex the adaptive condition "received numerically higher ratings on all four dimensions". Printed effect sizes d = 0.40 (consistency) and d = 0.47 (realism) code medium impact.

> "the consistency advantage was significant (W= 0 ,p=.046 ,d= 0.40 ), and realism showed a medium effect (d= 0.47 )."

### Angela Chen 2026 (2)

Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu. (2026). Empirically Grounded Behavioral Adaptivity for LLM-Based Virtual Patients in Psychotherapy Training. https://arxiv.org/abs/2606.10051

`q2 · i2` · `design · r2`

Same survey, Sam persona: participants rated perceived adaptivity lower for adaptive (M= 2.70) than static (M= 3.20), p=.077, d=−0.50, not statistically significant. The article interprets this as participants reading calibrated restraint as unresponsiveness within a ≈10-turn window.

> "a reversed medium-sized disadvantage in perceived adaptivity (M= 2.70 adaptive vs.M= 3.20 static;W= 36 , p=.077 , d=−0.50 )"

## Discussion
Problems in the article itself, found on checking this page against it: The supplied text prints the consistency result as "p = baseline"; the wiki quotes p=.046, which could not be confirmed from it.

## Related Claims
- [The adaptive virtual patient produces a steadily climbing disclosure trajectory across a session while a prompt-only baseline with the same LLM and persona stays flat](avp-climbing-disclosure-vs-static-flat.md) — related
- [In the AVP, per-turn disclosure change responds to trainee exploration but not measurably to trainee empathy, and the static baseline shows no significant joint response](avp-exploration-drives-disclosure-change.md) — related
- [Two psychologists rated an AI virtual patient as realistic and said its immediate ACT feedback made them more aware of their intervention choices](expert-evaluation-realism-and-feedback-awareness.md) — related
- [Students learning with LLM-personalized content scored higher on a post-session knowledge assessment than students using standardized materials](page-personalized-content-knowledge-assessment-gain.md) — related
