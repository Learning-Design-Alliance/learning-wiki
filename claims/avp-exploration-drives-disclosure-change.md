---
type: claim
title: In the AVP, per-turn disclosure change responds to trainee exploration but not measurably to trainee empathy, and the static baseline shows no significant joint response
description: In the AVP, per-turn disclosure change responds to trainee exploration but not measurably to trainee empathy, and the static baseline shows no significant joint response
id: avp-exploration-drives-disclosure-change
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
    kind: design
    rigour: 2
---

# In the AVP, per-turn disclosure change responds to trainee exploration but not measurably to trainee empathy, and the static baseline shows no significant joint response

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` OLS regression of per-turn disclosure change found exploration drove AVP state change while the empathy coefficient was effectively zero; in the static VP exploration was only marginal and the joint model not significant. [→ Angela Chen 2026](#angela-chen-2026)

## Evidence

### Angela Chen 2026

Angela Chen, Siwei Jin, Catherine Bao, Canwen Wang, Yi-Chia Wang, Robert E. Kraut, Tongshuang Wu, and Haiyi Zhu. (2026). Empirically Grounded Behavioral Adaptivity for LLM-Based Virtual Patients in Psychotherapy Training. https://arxiv.org/abs/2606.10051 [doi:10.48550/arxiv.2606.10051](https://doi.org/10.48550/arxiv.2606.10051)

`q2 · i?` · `design · r2`

OLS regression with cluster-robust SEs on session (530 turn-pairs, 40 AVP sessions; 423 turn-pairs, 40 SVP sessions) of evaluated disclosure change on empathy total and exploration. The quote shows "exploration drives the change ( ˆβexp = +0.281"; the exploration coefficient is positive and significant, but it is unstandardized and no standardized effect size is printed, so the magnitude is coded `i?`.

> "In A VP, exploration drives the change ( ˆβexp = +0.281 , p<10 −6) while the empathy coefficient is effectively zero (ˆβemp = +0.004,p=.87 )"

## Discussion
Problems in the article itself, found on checking this page against it: The supplied text prints the consistency result as "p = baseline"; the wiki quotes p=.046, which could not be confirmed from it.

## Learner Variables
- [Social Awareness and Relationship Skills](../learner-variables/social-awareness-and-relationship-skills.md) — predictor: learners who differ on it differ in outcomes

## Related Claims
- [The adaptive virtual patient produces a steadily climbing disclosure trajectory across a session while a prompt-only baseline with the same LLM and persona stays flat](avp-climbing-disclosure-vs-static-flat.md) — related
- [The AVP's generated text matches its intended internal disclosure level about twice as often as the static baseline (0.651 vs. 0.311 agreement)](avp-faithful-realization-alignment.md) — related
- [Higher-skill trainees elicit faster-climbing AVP disclosure trajectories, directionally supporting skill sensitivity, though the formal interaction test is underpowered](avp-skill-sensitivity-directional.md) — related
- [The deployed empirically motivated weight vector outperforms equal, empathy-only, and exploration-only weightings in evaluator agreement, with exploration carrying most of the adaptive signal](avp-weight-ablation-exploration-dominant.md) — related
- [For the expressive persona the adaptive system was rated significantly higher on character consistency; for the guarded persona its lower perceived-adaptivity rating was not statistically significant](avp-subjective-ratings-persona-divergence.md) — related
- [Two psychologists rated an AI virtual patient as realistic and said its immediate ACT feedback made them more aware of their intervention choices](expert-evaluation-realism-and-feedback-awareness.md) — related
- [In a self-selected survey, most students said a staged-feedback system left design decisions to them and did not reveal too much too early, but 39.3% found it too indirect and 42.9% reported repetition](staged-feedback-survey-perceptions.md) — related
