---
type: claim
title: "In an exploratory clustering of 48 students, the three with the broadest familiarity across manufacturing, 3D printing and powder bed fusion averaged the highest pre-learning scores"
description: "In an exploratory clustering of 48 students, the three with the broadest familiarity across manufacturing, 3D printing and powder bed fusion averaged the highest pre-learning scores"
id: hdbscan-familiarity-profiles-prelearning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: yang-2026
    resource: "https://doi.org/10.1007/s10639-026-13972-8"
    title: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8"
    author: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# In an exploratory clustering of 48 students, the three with the broadest familiarity across manufacturing, 3D printing and powder bed fusion averaged the highest pre-learning scores

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Yang 2026: no comparison group (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` The three-student cluster with moderate manufacturing and AM familiarity and conceptual but not hands-on PBF knowledge had the highest average pre-learning score (63.64%), while clusters with misaligned familiarity scored lower. [→ Yang 2026](#yang-2026)

## Evidence

### Yang 2026

Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8

`q2 · i?` · `causal · r1`

Unsupervised HDBSCAN clustering of 48 participants' self-rated familiarity profiles (Silhouette score 0.9482, 3 noise points removed) against pre-learning performance; Cluster 1 averaged 63.64% pre-learning performance while misaligned clusters scored 36.36% and 27.27%. Clusters held 2 to 9 students. The article's text says Cluster 1 had the least conceptual PBF knowledge, but its Table 5 codes that cluster as familiar with PBF conceptually, the highest PBF familiarity of any cluster. The article frames this as exploratory and hypothesis-generating.

> "Participants in Cluster 1, who demonstrated moderate familiarity with manufacturing and AM, coupled with the least conceptual knowledge of PBF, consistently achieved the highest performance scores."

## Discussion
Problems in the article itself, found on checking this page against it: Table 3's standard deviations for the declarative and procedural percentages (1.03% to 2.95%) cannot be SDs: the printed t of 2.0974 only follows if they are variances. The text says only pre-learning total score predicted a post-learning outcome, but Table 7 shows pre-learning declarative score also did (p < 0.01).

## Related Claims
- [Self-rated technical familiarity did not reliably predict pre-learning performance](self-rated-familiarity-null-predictor.md) — reports the opposite
- [A hybrid K-Means/HDBSCAN clustering method outperforms K-Means and HDBSCAN alone on silhouette score and Davies-Bouldin Index for physics strategy essays](hybrid-clustering-outperforms-kmeans-hdbscan-essays.md) — related
- [k-means and k-medoids clustering merged conceptually distinct mechanistic reasoning types, making them less effective than HDBSCAN for this data](kmeans-kmedoids-merged-distinct-reasoning-types.md) — a broader claim this one bears on
- [HDBSCAN clustering of BERT embeddings yielded fifteen clusters capturing the content and complexity of students' mechanistic reasoning](hdbscan-clusters-capture-reasoning-content-and-complexity.md) — a broader claim this one bears on
