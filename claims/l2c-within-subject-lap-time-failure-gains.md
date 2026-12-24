---
type: claim
title: "Learners' lap times and failure counts in drone racing fell after coaching by L2C, an adaptive AI coach, but its advantage over two other AI coaches was not statistically significant"
description: "Learners' lap times and failure counts in drone racing fell after coaching by L2C, an adaptive AI coach, but its advantage over two other AI coaches was not statistically significant"
id: l2c-within-subject-lap-time-failure-gains
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
sources:
  - id: wei-wang-2026
    resource: "https://doi.org/10.48550/arxiv.2606.25337"
    title: "Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam. (2026). AI Coaching for Accelerating Human Skill Development with Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2606.25337 [doi:10.48550/arxiv.2606.25337](https://doi.org/10.48550/arxiv.2606.25337)"
    author: Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam
    q: 1
    i: 3
    kind: causal
    rigour: 2
  - id: wei-wang-2026-2
    resource: "https://arxiv.org/abs/2606.25337"
    title: "Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam. (2026). AI Coaching for Accelerating Human Skill Development with Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2606.25337"
    author: Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam
    q: 1
    i: 3
    kind: causal
    rigour: 2
---

# Learners' lap times and failure counts in drone racing fell after coaching by L2C, an adaptive AI coach, but its advantage over two other AI coaches was not statistically significant

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q1` · `i3` large
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q1 i3` After about 40 minutes of L2C coaching, learners' lap times dropped by 27.9% on average (dz = -1.08, p = 0.005). [→ Wei Wang 2026](#wei-wang-2026)
`q1 i3` After L2C coaching, per-lap failure count was lower by a mean of 3.52 failures (dz = -2.13, p < 0.001). [→ Wei Wang 2026 (2)](#wei-wang-2026-2)

## Evidence

### Wei Wang 2026

Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam. (2026). AI Coaching for Accelerating Human Skill Development with Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2606.25337 [doi:10.48550/arxiv.2606.25337](https://doi.org/10.48550/arxiv.2606.25337)

`q1 · i3` · `causal · r2`

Within-subject paired t-test in the L2C group (11 of the 33 learners, who were randomly assigned to three AI coaches), comparing pre- and post-coaching unassisted test laps. The article reports "a mean reduction of 27.9%" with Cohen's dz = -1.08 (large) and p = 0.005. Between groups, L2C's larger gains in lap time and failure count (Hedges' g 0.60 to 0.76) were not significant (p between 0.09 and 0.16).

> "a paired-samplest-test comparing pre- and post-coaching lap times yielded a mean reduction of 27.9% withp= 0.005and Cohen’sd z =−1.08(large)"

### Wei Wang 2026 (2)

Wei Wang, Enlin Gu, Antonio Loquercio, Haimin Hu, Rahul Mangharam. (2026). AI Coaching for Accelerating Human Skill Development with Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2606.25337

`q1 · i3` · `causal · r2`

Paired t-test on per-lap failure count (collisions and timeouts) for the L2C group in the same user study, pre- versus post-coaching. The article reports "a mean reduction of 3.52 failures per lap" with Cohen's dz = -2.13 (very large), p < 0.001.

> "a paired t-test on per-lap failure count yielded a mean reduction of 3.52 failures per lap withp<0.001and Cohen’sd z =−2.13(very large)"

## Discussion


## Related Claims
- [In a drone-racing study with 11 learners per AI coach, learners coached by rule-based fading improved only in failure count, and those given minimally invasive assistance improved reliably in neither lap time nor failure count](baselines-weak-or-absent-skill-gains.md) — related
- [Learners rated the adaptive L2C coach higher than two other AI coaches on perceived safety, perceived improvement, agency and satisfaction, though no significance test was reported](l2c-higher-subjective-ratings.md) — related
- [L2C outperformed both the Rule-based Fading and Minimally-invasive Assistance baselines on lap time and failure count](l2c-outperforms-rbf-mia-baselines.md) — related
- [The L2C coach adaptively modulates assistance by estimated learner skill and physical context, concentrating intervention around gates](l2c-adaptive-assistance-by-skill-and-context.md) — related
