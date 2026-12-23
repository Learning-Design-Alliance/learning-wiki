---
type: claim
title: "The AnveshanaAI dataset shows high annotation quality, including 97% effective utilization of Bloom's taxonomy levels"
description: "The AnveshanaAI dataset shows high annotation quality, including 97% effective utilization of Bloom's taxonomy levels"
id: anveshanai-annotation-quality-metrics
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: rakesh-thakur-2025
    resource: "https://doi.org/10.48550/arXiv.2509.23811"
    title: "Rakesh Thakur, Diksha Khandelwal, Shreya Tiwari. (2025). ANVESHANAAI: A MULTIMODAL PLATFORM FOR ADAPTIVE AI/ML EDUCATION THROUGH AUTOMATED QUESTION GENERATION AND INTERACTIVE ASSESSMENT. arXiv preprint. [doi:10.48550/arXiv.2509.23811](https://doi.org/10.48550/arXiv.2509.23811)"
    author: Rakesh Thakur, Diksha Khandelwal, Shreya Tiwari
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The AnveshanaAI dataset shows high annotation quality, including 97% effective utilization of Bloom's taxonomy levels

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Annotation quality analysis of the dataset shows near-complete utilization of difficulty levels (91%) and Bloom's taxonomy levels (97%), with low concentration indices indicating balanced representation. [→ Rakesh Thakur 2025](#rakesh-thakur-2025)

## Evidence

### Rakesh Thakur 2025

Rakesh Thakur, Diksha Khandelwal, Shreya Tiwari. (2025). ANVESHANAAI: A MULTIMODAL PLATFORM FOR ADAPTIVE AI/ML EDUCATION THROUGH AUTOMATED QUESTION GENERATION AND INTERACTIVE ASSESSMENT. arXiv preprint. [doi:10.48550/arXiv.2509.23811](https://doi.org/10.48550/arXiv.2509.23811)

`q2 · i?` · `design · r2`

Multi-dimensional annotation quality analysis (Table 1) of 10,845 dataset entries across category, difficulty, and Bloom level dimensions. The analysis reports "97% effective uti- lization (5.84/6 levels)" for Bloom levels with concentration index 0.011, and 91% utilization across four difficulty levels.

> "dimension shows outstanding cognitive completeness with 97% effective uti- lization (5.84/6 levels) and minimal concentration (0.011), confirming comprehensive coverage of cognitive complexity levels"

## Discussion


## Related Claims
- [Category and difficulty annotations are strongly correlated (Cramér's V = 0.596), while Bloom's level is only weakly associated with other dimensions (0.166–0.172)](anveshanai-cross-dimensional-correlations.md) — related
- [Gradient-based token importance analysis shows the fine-tuned model assigns high importance to semantically meaningful tokens such as explanation, research-quality, and Bloom](anveshanai-xai-token-importance.md) — related
- [Adding short textual annotations to a VR learning environment does not significantly improve learning outcome on any level of Bloom's taxonomy](annotations-no-significant-main-effect-vrle.md) — related
