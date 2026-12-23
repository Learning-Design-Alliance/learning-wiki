---
type: claim
title: The identified temporal profiles were sensitive to sample perturbation and temporal granularity, so individual profile assignments should not be treated as stable
description: The identified temporal profiles were sensitive to sample perturbation and temporal granularity, so individual profile assignments should not be treated as stable
id: temporal-srl-profiles-sensitive-to-granularity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: onur-ramazan-2026
    resource: "https://arxiv.org/abs/2612.31569"
    title: "Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević. (2026). Tracing Temporal Profiles of Self-Regulated Learning in AI-Scaffolded Multi-Source Writing. arXiv preprint. https://arxiv.org/abs/2612.31569"
    author: Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: onur-ramazan-2026-2
    resource: "https://arxiv.org/abs/2612.31569"
    title: "Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević. (2026). Tracing Temporal Profiles of Self-Regulated Learning in AI-Scaffolded Multi-Source Writing. arXiv preprint. https://arxiv.org/abs/2612.31569"
    author: Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# The identified temporal profiles were sensitive to sample perturbation and temporal granularity, so individual profile assignments should not be treated as stable

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Bootstrap cluster stability was limited (mean ARI = 0.204, 95% CI [-0.034, 1.000]), so exact profile assignments were sensitive to sample perturbation. [→ Onur Ramazan 2026](#onur-ramazan-2026)
`q2 i?` A two-profile solution was preferred at 2-, 3- and 5-minute windows, but learner-assignment agreement across window lengths was low (2- vs 3-minute ARI = -0.018; 5- vs 3-minute ARI = -0.042). [→ Onur Ramazan 2026 (2)](#onur-ramazan-2026-2)

## Evidence

### Onur Ramazan 2026

Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević. (2026). Tracing Temporal Profiles of Self-Regulated Learning in AI-Scaffolded Multi-Source Writing. arXiv preprint. https://arxiv.org/abs/2612.31569

`q2 · i?` · `associational · r2`

Robustness analysis of the DTW-PAM solution under resampling in the 601-student dataset. The article says the identified patterns should be treated as task-level temporal configurations rather than stable durable learner attributes.

> "Bootstrap stability was limited (mean ARI = 0.204, 95% CI [-0.034, 1.000]), indicating that exact profile assignments were sensitive to sample perturbation."

### Onur Ramazan 2026 (2)

Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević. (2026). Tracing Temporal Profiles of Self-Regulated Learning in AI-Scaffolded Multi-Source Writing. arXiv preprint. https://arxiv.org/abs/2612.31569

`q2 · i?` · `associational · r2`

Sensitivity analysis repeating clustering with 2-, 3- and 5-minute windows; the article concludes temporal granularity materially affects profile membership and the 3-minute solution is one defensible representation rather than a uniquely stable partition.

> "The 2-minute and 3-minute solutions had ARI = -0.018 and 62.2% raw agreement after one-to-one label alignment whereas the 5-minute and 3-minute solutions had ARI = -0.042 and 68.6% raw agreement after one-to-one label alignment."

## Discussion


## Related Claims
- [DTW-PAM clustering of COPES-grounded regulatory trajectories identified two temporal SRL profiles in AI-scaffolded multi-source writing, labeled Search-Oriented Regulators and Time-Monitoring Regulators](temporal-srl-profiles-search-time-monitoring.md) — related
- [Aggregate-only representations of the same regulatory processes did not recover the same learner grouping as the segmented temporal representation, though aggregate features predicted profile labels above chance](temporal-versus-aggregate-srl-representation.md) — a broader claim this one bears on
- [Student behaviour profiles vary week to week rather than representing stable semester-long behaviour types](student-profiles-vary-week-to-week.md) — a broader claim this one bears on
- [Between-profile differences in writing-related task production were small, indicating temporal SRL patterns were not primarily reducible to writing quantity](writing-production-small-across-srl-profiles.md) — related
- [The two temporal profiles differed in internal regulatory organization: Search-Oriented Regulators showed repeated searching while Time-Monitoring Regulators showed recurrent searching and time-monitoring motifs](srl-profile-motif-organization.md) — related
- [Profile membership was not explained by overall scaffold exposure and showed only a small association with country or task language, appearing in all countries](srl-profiles-not-explained-by-scaffold-exposure.md) — related
