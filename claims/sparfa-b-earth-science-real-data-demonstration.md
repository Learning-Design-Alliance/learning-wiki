---
type: claim
title: "SPARFA-B recovered interpretable concept factors from real-world Grade 8 Earth science responses with only 13.5% of graded learner-question responses observed"
description: "SPARFA-B recovered interpretable concept factors from real-world Grade 8 Earth science responses with only 13.5% of graded learner-question responses observed"
id: sparfa-b-earth-science-real-data-demonstration
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: lan-et-al-2014
    resource: "https://jmlr.org/papers/v15/lan14a.html"
    title: "Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk. (2014). Sparse Factor Analysis for Learning and Content Analytics. Journal of Machine Learning Research 15 (2014) 1959-2008. https://jmlr.org/papers/v15/lan14a.html"
    author: Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: lan-et-al-2014-2
    resource: "https://jmlr.org/papers/v15/lan14a.html"
    title: "Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk. (2014). Sparse Factor Analysis for Learning and Content Analytics. Journal of Machine Learning Research 15 (2014) 1959-2008. https://jmlr.org/papers/v15/lan14a.html"
    author: Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# SPARFA-B recovered interpretable concept factors from real-world Grade 8 Earth science responses with only 13.5% of graded learner-question responses observed

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Applied to sparse, incomplete Grade 8 Earth science response data, SPARFA-B retrieved the factors W, C, and M using 5 latent concepts, with tags enabling human-readable interpretation of the estimated concepts. [→ Lan et al. 2014](#lan-et-al-2014)
`q2 i?` The analyzed data set comprised 145 Grade 8 learners from a single school district answering 80 manually tagged questions, with only 13.5% of graded learner-question responses observed. [→ Lan et al. 2014 (2)](#lan-et-al-2014-2)

## Evidence

### Lan et al. 2014

Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk. (2014). Sparse Factor Analysis for Learning and Content Analytics. Journal of Machine Learning Research 15 (2014) 1959-2008. https://jmlr.org/papers/v15/lan14a.html

`q2 · i?` · `design · r2`

Real-world data analysis of Grade 8 Earth science responses from the STEMscopes science curriculum platform: the authors "applied the SPARFA-B algorithm to retrieve the factors W, C, and M using 5 latent concepts", yielding a sparse question-concept graph and per-concept tag weights.

> "We applied the SPARFA-B algorithm to retrieve the factors W, C, and M using 5 latent concepts."

### Lan et al. 2014 (2)

Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk. (2014). Sparse Factor Analysis for Learning and Content Analytics. Journal of Machine Learning Research 15 (2014) 1959-2008. https://jmlr.org/papers/v15/lan14a.html

`q2 · i?` · `design · r2`

Observational analysis of real-world graded learner-question response data from a science curriculum platform: "only 13.5% of all graded learner–question responses were observed" across 145 Grade 8 learners and 80 manually tagged Earth science questions.

> "The data set consists of 145 Grade 8 learners from a single school district answering a manually tagged set of 80 questions on Earth science; only 13.5% of all graded learner–question responses were observed."

## Discussion


## Related Claims
- [Synthetic-data experiments validate SPARFA factor estimation and benchmark against the K-SVD+ dictionary-learning baseline](sparfa-synthetic-validation-ksvd-benchmark.md) — related
- [Adaptive G-UKT had the highest AUC of the knowledge tracing models compared on four benchmark datasets, but only its gain on the dense dataset was large](adaptive-g-ukt-competitive-performance-sparse-regimes.md) — related
