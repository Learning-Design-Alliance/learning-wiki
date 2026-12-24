---
type: claim
title: EPAM simulation with about 1,000 patterns recalls chess positions about as well as the Class A player but significantly poorer than the Master
description: EPAM simulation with about 1,000 patterns recalls chess positions about as well as the Class A player but significantly poorer than the Master
id: epam-simulation-matches-human-chunk-recall
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: moderate
newest_evidence: 1973
recheck_by: 1976
sources:
  - id: chase-1973
    resource: "https://doi.org/10.1016/b978-0-12-170150-5.50011-1"
    title: "Chase, W. G., & Simon, H. A. (1973). The mind's eye in chess. Carnegie-Mellon University. https://doi.org/10.1016/b978-0-12-170150-5.50011-1)60421-4"
    author: "Chase, W. G., & Simon, H. A."
    q: 2
    i: "?"
    kind: associational
    rigour: 1
  - id: chase-1973-2
    resource: "https://doi.org/10.1016/b978-0-12-170150-5.50011-1"
    title: "Chase, W. G., & Simon, H. A. (1973). The mind's eye in chess. Carnegie-Mellon University. https://doi.org/10.1016/b978-0-12-170150-5.50011-1)60421-4"
    author: "Chase, W. G., & Simon, H. A."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: chase-1973-3
    resource: "https://doi.org/10.1016/b978-0-12-170150-5.50011-1"
    title: "Chase, W. G., & Simon, H. A. (1973). The mind's eye in chess. Carnegie-Mellon University. https://doi.org/10.1016/b978-0-12-170150-5.50011-1)60421-4"
    author: "Chase, W. G., & Simon, H. A."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# EPAM simulation with about 1,000 patterns recalls chess positions about as well as the Class A player but significantly poorer than the Master

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r1` · `q2`
> **Currency** · newest study 1973 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 1976**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The simulation, with a repertoire of about 1,000 patterns, recalled a similar percentage of pieces as the Class A player but significantly fewer than the Master. [→ Chase 1973](#chase-1973)
`q2 i?` The simulation remembered and forgot largely the same pieces as the Master, recalling about half the pieces the Master placed and few of the pieces the Master missed. [→ Chase 1973 (2)](#chase-1973-2)
`q2 i?` The simulation's within-chunk placements showed the same relation structure as the humans' short-latency and within-glance data, and its between-chunk placements were random like the humans' long-latency data. [→ Chase 1973 (3)](#chase-1973-3)

## Evidence

### Chase 1973

Chase, W. G., & Simon, H. A. (1973). The mind's eye in chess. Carnegie-Mellon University. https://doi.org/10.1016/b978-0-12-170150-5.50011-1)60421-4

`q2 · i?` · `associational · r1`

Comparison of percentage of pieces placed correctly by Master, Class A player, and the theory on the five middle game and nine quiet positions (Table 8): the simulation "does about as well as the Class A player, but significantly poorer than the Master", with a similar proportionate improvement on quiet positions.

> "The simulation, with a repertoire of about 1,000 patterns, does about as well as the Class A player, but significantly poorer than the Master."

### Chase 1973 (2)

Chase, W. G., & Simon, H. A. (1973). The mind's eye in chess. Carnegie-Mellon University. https://doi.org/10.1016/b978-0-12-170150-5.50011-1)60421-4

`q2 · i?` · `causal · r1`

Piece-overlap analysis between simulation and human recall: "the simulation recalled 51% of pieces placed by the Master in the five middle game positions and 60% in the nine quiet positions", but only about 30% of the pieces the Master missed.

> "For example, the simulation recalled 51% of pieces placed by the Master in the five middle game positions and 60% in the nine quiet positions, but only about 30% of the pieces that the Master missed in these positions."

### Chase 1973 (3)

Chase, W. G., & Simon, H. A. (1973). The mind's eye in chess. Carnegie-Mellon University. https://doi.org/10.1016/b978-0-12-170150-5.50011-1)60421-4

`q2 · i?` · `causal · r1`

Comparison of chess-relation statistics for the simulation's within-chunk and between-chunk placements against the human players' short-latency/within-glance and long-latency/between-glance data for the five middle game positions: "the same kinds of correlations occurred for the within- chunk placements", with between-chunk placements random.

> "the same kinds of correlations occurred for the within- chunk placements as for the short-latency and within- glance data of the human players, and the between-chunk placements were pretty much random"

## Discussion


## Related Claims
- [Chunks defined by the 2-second criterion tend to remain intact on subsequent recall trials](chess-chunks-stable-across-trials.md) — related
- [Better chess players recall both larger and more chunks, disconfirming the hypothesis of an equal memory span across skill levels](chess-experts-larger-and-more-chunks.md) — a broader claim this one bears on
- [Chess players recall more pieces from coherent middle-game positions as skill increases, while recall of randomized positions is uniformly poor](chess-skill-recall-coherent-positions-gradient.md) — related
- [Chess masters reproduce real game positions from brief exposure with high accuracy, but their advantage disappears with random board arrangements](chess-expert-memory-disappears-random-boards.md) — related
- [Expert performance rests on a large base of domain-specific patterns accessed by recognition, not on general reasoning alone](expertise-depends-on-domain-specific-pattern-base.md) — a broader claim this one bears on
- [Experts' superior memory for domain materials disappears when the materials are randomly rearranged](expert-memory-advantage-disappears-random-arrangement.md) — a broader claim this one bears on
- [Recall after a five-second view of game positions varies with playing strength from master to novice](chess-recall-varies-with-playing-strength.md) — related
- [A computer model of chess memory (CHREST) showed a small but robust increase in recall of random chess positions as its chunks grew in number and size](chess-random-positions-masters-slight-advantage.md) — related
- [MOSAIC's chunk-combination error patterns conform to those of young children acquiring syntax](mosaic-syntactic-error-patterns-conform.md) — related
