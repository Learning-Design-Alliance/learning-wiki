---
type: claim
title: L2C outperformed both the Rule-based Fading and Minimally-invasive Assistance baselines on lap time and failure count
description: L2C outperformed both the Rule-based Fading and Minimally-invasive Assistance baselines on lap time and failure count
id: l2c-outperforms-rbf-mia-baselines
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
    q: 3
    i: 2
    kind: causal
    rigour: 2
---

# L2C outperformed both the Rule-based Fading and Minimally-invasive Assistance baselines on lap time and failure count

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i2` medium
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i2` Between-group Welch tests with Holm correction showed L2C outperforming MIA and RBF on both lap time and failure count, with Hedges' g between 0.60 and 0.76. [→ Wei Wang 2026](#wei-wang-2026)

## Evidence

### Wei Wang 2026

Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam. (2026). AI Coaching for Accelerating Human Skill Development with Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2606.25337 [doi:10.48550/arxiv.2606.25337](https://doi.org/10.48550/arxiv.2606.25337)

`q3 · i2` · `causal · r2`

Welch two-sample t-tests with Holm correction across the three randomly assigned coach groups (N=33) in the drone-racing user study. All four contrasts favor L2C with Hedges' g = -0.63, -0.60, -0.76, and -0.67, described as "medium-to-large effect sizes between 0.60 and 0.76".

> "On lap time, L2C outperformed MIA (∆ =−21.7%, Hedges’g=−0.63) and RBF (∆ =−16.6%, g=−0.60); on failure count, L2C outperformed MIA (∆ =−2.41failures per lap,g=−0.76) and RBF (∆ =−1.52failures per lap,g=−0.67)"

## Discussion


## Related Claims
- [In a drone-racing study with 11 learners per AI coach, learners coached by rule-based fading improved only in failure count, and those given minimally invasive assistance improved reliably in neither lap time nor failure count](baselines-weak-or-absent-skill-gains.md) — related
- [Learners rated the adaptive L2C coach higher than two other AI coaches on perceived safety, perceived improvement, agency and satisfaction, though no significance test was reported](l2c-higher-subjective-ratings.md) — related
- [Learners' lap times and failure counts in drone racing fell after coaching by L2C, an adaptive AI coach, but its advantage over two other AI coaches was not statistically significant](l2c-within-subject-lap-time-failure-gains.md) — related
- [The L2C coach adaptively modulates assistance by estimated learner skill and physical context, concentrating intervention around gates](l2c-adaptive-assistance-by-skill-and-context.md) — related
