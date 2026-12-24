---
type: claim
title: "In a drone-racing study with 11 learners per AI coach, learners coached by rule-based fading improved only in failure count, and those given minimally invasive assistance improved reliably in neither lap time nor failure count"
description: "In a drone-racing study with 11 learners per AI coach, learners coached by rule-based fading improved only in failure count, and those given minimally invasive assistance improved reliably in neither lap time nor failure count"
id: baselines-weak-or-absent-skill-gains
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: wei-wang-2026
    resource: "https://doi.org/10.48550/arxiv.2606.25337"
    title: "Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam. (2026). AI Coaching for Accelerating Human Skill Development with Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2606.25337 [doi:10.48550/arxiv.2606.25337](https://doi.org/10.48550/arxiv.2606.25337)"
    author: Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam
    q: 1
    i: "?"
    kind: causal
    rigour: 2
---

# In a drone-racing study with 11 learners per AI coach, learners coached by rule-based fading improved only in failure count, and those given minimally invasive assistance improved reliably in neither lap time nor failure count

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` Minimally-invasive Assistance (MIA) showed no reliable change in either lap time or failure count from pre- to post-coaching. [→ Wei Wang 2026](#wei-wang-2026)

## Evidence

### Wei Wang 2026

Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam. (2026). AI Coaching for Accelerating Human Skill Development with Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2606.25337 [doi:10.48550/arxiv.2606.25337](https://doi.org/10.48550/arxiv.2606.25337)

`q1 · i?` · `causal · r2`

Paired pre/post tests for the Minimally-invasive Assistance baseline group in the same user study. Neither outcome showed reliable change: lap time p = 0.62 (dz = -0.15), failure count p = 0.38 (dz = -0.28). For Rule-based Fading, failure count fell (dz = -0.78, p = 0.027) but lap time did not change reliably (dz = -0.41, p = 0.21). Differences between the coaches were not significant (p between 0.09 and 0.16).

> "For MIA, paired tests showed no reliable change in either lap time (mean reduction 6.2% withp= 0.62andd z =−0.15) or failure count (mean reduction 1.11 failures per lap withp= 0.38andd z =−0.28)"

## Discussion


## Related Claims
- [L2C outperformed both the Rule-based Fading and Minimally-invasive Assistance baselines on lap time and failure count](l2c-outperforms-rbf-mia-baselines.md) — related
- [Learners' lap times and failure counts in drone racing fell after coaching by L2C, an adaptive AI coach, but its advantage over two other AI coaches was not statistically significant](l2c-within-subject-lap-time-failure-gains.md) — related
- [Learners rated the adaptive L2C coach higher than two other AI coaches on perceived safety, perceived improvement, agency and satisfaction, though no significance test was reported](l2c-higher-subjective-ratings.md) — related
