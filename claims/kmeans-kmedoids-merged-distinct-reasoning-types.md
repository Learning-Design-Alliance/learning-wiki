---
type: claim
title: k-means and k-medoids clustering merged conceptually distinct mechanistic reasoning types, making them less effective than HDBSCAN for this data
description: k-means and k-medoids clustering merged conceptually distinct mechanistic reasoning types, making them less effective than HDBSCAN for this data
id: kmeans-kmedoids-merged-distinct-reasoning-types
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: martin-2025
    resource: "https://doi.org/10.1007/s40593-024-00440-y"
    title: "Martin, P. P., Kranz, D., & Graulich, N. (2025). Revealing Rubric Relations: Investigating the Interdependence of a Research-Informed and a Machine Learning-Based Rubric in Assessing Student Reasoning in Chemistry. International Journal of Artificial Intelligence in Education, 35, 1465–1503. https://doi.org/10.1007/s40593-024-00440-y"
    author: "Martin, P. P., Kranz, D., & Graulich, N."
    q: 2
    i: "?"
    kind: associational
    rigour: 1
---

# k-means and k-medoids clustering merged conceptually distinct mechanistic reasoning types, making them less effective than HDBSCAN for this data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r1` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` k-means and k-medoids clustering merged conceptually distinct mechanistic reasoning types into the same clusters and were less effective than HDBSCAN at revealing nuanced differences in students' reasoning. [→ Martin 2025](#martin-2025)

## Evidence

### Martin 2025

Martin, P. P., Kranz, D., & Graulich, N. (2025). Revealing Rubric Relations: Investigating the Interdependence of a Research-Informed and a Machine Learning-Based Rubric in Assessing Student Reasoning in Chemistry. International Journal of Artificial Intelligence in Education, 35, 1465–1503. https://doi.org/10.1007/s40593-024-00440-y

`q2 · i?` · `associational · r1`

Algorithm comparison reported in the ML-Based Rubric methods section: the authors applied k-means and k-medoids alongside HDBSCAN and found they "merged conceptually distinct mechanistic reasoning types into the same clusters", based on qualitative evaluation of the solutions.

> "These algorithms merged conceptually distinct mechanistic reasoning types into the same clusters, so these algorithms were less effective in revealing nuanced differences in students' reasoning about reaction mechanisms."

## Discussion


## Related Claims
- [HDBSCAN clustering of BERT embeddings yielded fifteen clusters capturing the content and complexity of students' mechanistic reasoning](hdbscan-clusters-capture-reasoning-content-and-complexity.md) — related
- [Research-informed and ML-based rubrics assess students' mechanistic reasoning comparably, supporting ML techniques in rubric development](ml-and-research-informed-rubrics-assess-comparably.md) — related
- [A hybrid K-Means/HDBSCAN clustering method outperforms K-Means and HDBSCAN alone on silhouette score and Davies-Bouldin Index for physics strategy essays](hybrid-clustering-outperforms-kmeans-hdbscan-essays.md) — related
- [In an exploratory clustering of 48 students, the three with the broadest familiarity across manufacturing, 3D printing and powder bed fusion averaged the highest pre-learning scores](hdbscan-familiarity-profiles-prelearning.md) — a narrower finding that bears on this claim
