---
type: claim
title: Aggregate-only representations of the same regulatory processes did not recover the same learner grouping as the segmented temporal representation, though aggregate features predicted profile labels above chance
description: Aggregate-only representations of the same regulatory processes did not recover the same learner grouping as the segmented temporal representation, though aggregate features predicted profile labels above chance
id: temporal-versus-aggregate-srl-representation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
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

# Aggregate-only representations of the same regulatory processes did not recover the same learner grouping as the segmented temporal representation, though aggregate features predicted profile labels above chance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Aggregate-only PAM clustering agreed little with the DTW-PAM temporal profiles (ARI = 0.017; 57.9% raw agreement). [→ Onur Ramazan 2026](#onur-ramazan-2026)
`q2 i?` Aggregate features predicted temporal profile labels above chance (accuracy = 0.845, balanced accuracy = 0.732, macro-F1 = 0.746). [→ Onur Ramazan 2026 (2)](#onur-ramazan-2026-2)

## Evidence

### Onur Ramazan 2026

Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević. (2026). Tracing Temporal Profiles of Self-Regulated Learning in AI-Scaffolded Multi-Source Writing. arXiv preprint. https://arxiv.org/abs/2612.31569

`q2 · i?` · `associational · r2`

Aggregate-baseline comparison (RQ3) using total regulatory durations and event counts from the same 601-student trace data. The article states this shows "whole-task aggregate indicators did not recover the same learner grouping as the segmented temporal representation".

> "Aggregate-only clustering based on total regulatory durations and event counts showed little agreement with the DTW-PAM temporal profiles (ARI = 0.017) with 57.9% raw agreement after one-to-one label alignment."

### Onur Ramazan 2026 (2)

Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević. (2026). Tracing Temporal Profiles of Self-Regulated Learning in AI-Scaffolded Multi-Source Writing. arXiv preprint. https://arxiv.org/abs/2612.31569

`q2 · i?` · `associational · r2`

Aggregate-feature classification of the same cluster-derived labels. The article concludes aggregate indicators "captured part of the profile distinction" but did not reproduce the temporal grouping.

> "At the same time, aggregate features predicted the temporal profile labels above chance (accuracy = 0.845, 95% CI [0.790, 0.895], balanced accuracy = 0.732, 95% CI [0.649, 0.818], macro-F1 = 0.746, 95% CI [0.658, 0.823])."

## Discussion


## Related Claims
- [DTW-PAM clustering of COPES-grounded regulatory trajectories identified two temporal SRL profiles in AI-scaffolded multi-source writing, labeled Search-Oriented Regulators and Time-Monitoring Regulators](temporal-srl-profiles-search-time-monitoring.md) — related
- [The identified temporal profiles were sensitive to sample perturbation and temporal granularity, so individual profile assignments should not be treated as stable](temporal-srl-profiles-sensitive-to-granularity.md) — a narrower finding that bears on this claim
- [High-school physics learners fall into four time-aggregated representation-selection strategies: no elaborated feedback, all three representations, verbal-dominant, and moderate mixed use](four-mer-selection-strategy-clusters.md) — related
- [Time-resolved analysis reveals no distinct temporal representation-selection patterns; frequent feedback users tend to open all three representations simultaneously](no-time-resolved-mer-patterns-frequent-users-all-three.md) — related
- [Trace data can capture the temporal progress of regulation as learners engage in learning tasks over time](trace-data-capture-temporal-regulation.md) — a broader claim this one bears on
