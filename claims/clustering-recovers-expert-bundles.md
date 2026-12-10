---
type: claim
title: Unsupervised hierarchical clustering of knowledge vectors recovers expert bundle structure without bundle labels
description: Unsupervised hierarchical clustering of knowledge vectors recovers expert bundle structure without bundle labels
id: clustering-recovers-expert-bundles
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: muntasir-hoq-2026
    resource: "https://doi.org/10.48550/arxiv.2607.05409"
    title: "Muntasir Hoq, Griffin Pitts, Zhangqi Duan, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Andrew Lan, Peter Brusilovsky and Bita Akram. (2026). Automated Recommendation of Programming Learning Content Using Pattern-based Knowledge Components. CSEDM'26: 10th Educational Data Mining in Computer Science Education Workshop. https://arxiv.org/abs/2607.05409 [doi:10.48550/arxiv.2607.05409](https://doi.org/10.48550/arxiv.2607.05409)"
    author: Muntasir Hoq, Griffin Pitts, Zhangqi Duan, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Andrew Lan, Peter Brusilovsky and Bita Akram
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: muntasir-hoq-2026-2
    resource: "https://arxiv.org/abs/2607.05409"
    title: "Muntasir Hoq, Griffin Pitts, Zhangqi Duan, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Andrew Lan, Peter Brusilovsky and Bita Akram. (2026). Automated Recommendation of Programming Learning Content Using Pattern-based Knowledge Components. CSEDM'26: 10th Educational Data Mining in Computer Science Education Workshop. https://arxiv.org/abs/2607.05409"
    author: Muntasir Hoq, Griffin Pitts, Zhangqi Duan, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Andrew Lan, Peter Brusilovsky and Bita Akram
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Unsupervised hierarchical clustering of knowledge vectors recovers expert bundle structure without bundle labels

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Agglomerative clustering reached a best bundle-level ARI of 0.605 with V-measure 0.933, and 76.4% of nearest-neighbor matches were same-bundle. [→ Muntasir Hoq 2026](#muntasir-hoq-2026)
`q2 i?` Most nearest-neighbor matches fell in the same expert bundle, with mismatches often reflecting broadly used patterns spanning topic boundaries. [→ Muntasir Hoq 2026 (2)](#muntasir-hoq-2026-2)

## Evidence

### Muntasir Hoq 2026

Muntasir Hoq, Griffin Pitts, Zhangqi Duan, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Andrew Lan, Peter Brusilovsky and Bita Akram. (2026). Automated Recommendation of Programming Learning Content Using Pattern-based Knowledge Components. CSEDM'26: 10th Educational Data Mining in Computer Science Education Workshop. https://arxiv.org/abs/2607.05409 [doi:10.48550/arxiv.2607.05409](https://doi.org/10.48550/arxiv.2607.05409)

`q2 · i?` · `design · r2`

Agglomerative hierarchical clustering with cosine distance and complete linkage on the PCEX knowledge vectors; the dendrogram preserved pairwise geometry with cophenetic correlation r = 0.819. ARI and V-measure were computed post hoc across distance-cut thresholds.

> "At thebundlelevel, the best ARI was 0.605 at 0.6 threshold with63clusters, indicating substantial agreement beyond chance."

### Muntasir Hoq 2026 (2)

Muntasir Hoq, Griffin Pitts, Zhangqi Duan, Arun Balajiee Lekshmi Narayanan, Mohammad Hassany, Andrew Lan, Peter Brusilovsky and Bita Akram. (2026). Automated Recommendation of Programming Learning Content Using Pattern-based Knowledge Components. CSEDM'26: 10th Educational Data Mining in Computer Science Education Workshop. https://arxiv.org/abs/2607.05409

`q2 · i?` · `design · r2`

Local neighborhood analysis identifying, for every program, its single nearest neighbor excluding self-matches and categorizing the match type. The authors note mismatches often reflect common control-flow patterns in Loops, Nested Loops, and Strings that span topics.

> "The distribution of nearest-neighbor types was: 76.4% same bundle, 11.9% same topic/different bundle, and 11.7% different topic."

## Discussion


## Related Claims
- [K-Means++ clustering of self-reported behavioral proxies yields six distinct, stable learner profiles (k = 6, Silhouette = 0.62)](six-behavioral-learner-profiles-kmeans-plus.md) — related
- [Cluster analysis of student-AI dialogue identifies three distinct collaboration profiles: Delegated Reasoning, Concerted Interpretation, and Delegated Elaboration](three-human-ai-cps-profiles-dr-ci-de.md) — related
- [Pattern-based KC similarity retrieves bundle-aligned programming learning items better than code-embedding and other KC baselines in both retrieval directions](pattern-kc-retrieval-outperforms-baselines.md) — related
- [Visualization analysis indicates the learned graph topology recovers interpretable relational structures such as modular node clusters and directed dependency hierarchies](adaptive-g-ukt-learned-topology-interpretable.md) — related
- [Vibe-coded websites built for 73 distinct businesses converge into roughly a dozen recurring visual designs despite an explicit originality incentive](vibe-coding-cohort-visual-concentration.md) — related
- [Latent representations cluster into interpretable behavior types at question level, with less distinguishable task-switching clusters at student level](process-bert-representations-cluster-behavior-types.md) — related
- [A GNN-based RL recommender learns to recover corpus structure and substantially outperforms a uniform random policy in the small-data regime on simulated learners](gnn-rl-policy-beats-random-small-data.md) — related
- [Clustering fine-tuned BERT embeddings of award descriptions yields an accurate automatic award labeler, with Agglomerative Clustering using Ward linkage performing best (Rand Index 0.990)](finetuned-bert-clustering-award-autolabeler.md) — related
- [In simulation, the MFM prior recovered the true number of latent learner clusters without pre-specification in 90% of replications](mfm-prior-cluster-enumeration-recovery.md) — related
- [Hierarchical clustering of effect equivalence coefficients was reported to identify two meta-groups: a Symbolic Reasoning group and a Commonsense Memorization group](instruction-meta-groups-symbolic-commonsense.md) — related
- Cosine similarity on Wasserstein task embeddings reconstructs task group structure, and policy reuse weights align with task similarity after fine-tuning — related
- [Iterative KC ontology induction grouped same-KC question pairs without labels, reaching 65% pair accuracy for Chemistry but only 17.5% for E-Learning](kc-ontology-induction-grouping-accuracy.md) — related
