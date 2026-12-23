---
type: claim
title: K-means clustering found inconsistent relationships between attention/engagement levels and score improvement, with lower attention or engagement sometimes associated with larger gains
description: K-means clustering found inconsistent relationships between attention/engagement levels and score improvement, with lower attention or engagement sometimes associated with larger gains
id: kmeans-attention-engagement-improvement-inconsistent
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
evidence_strength: weak
newest_evidence: 2024
sources:
  - id: omer-emin-cinar-2024
    resource: "https://doi.org/10.3390/electronics13234787"
    title: "Omer Emin Cinar, Karen Rafferty, David Cutting and Hui Wang. (2024). AI-Powered VR for Enhanced Learning Compared to Traditional Methods. Electronics 2024, 13(23), 4787. https://doi.org/10.3390/electronics13234787"
    author: Omer Emin Cinar, Karen Rafferty, David Cutting and Hui Wang
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: omer-emin-cinar-2024-2
    resource: "https://doi.org/10.3390/electronics13234787"
    title: "Omer Emin Cinar, Karen Rafferty, David Cutting and Hui Wang. (2024). AI-Powered VR for Enhanced Learning Compared to Traditional Methods. Electronics 2024, 13(23), 4787. https://doi.org/10.3390/electronics13234787"
    author: Omer Emin Cinar, Karen Rafferty, David Cutting and Hui Wang
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# K-means clustering found inconsistent relationships between attention/engagement levels and score improvement, with lower attention or engagement sometimes associated with larger gains

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In the control group, a cluster with slightly lower attention (0.38) showed substantial improvement (difference 3.5) while a moderate-attention cluster (0.4) showed minimal improvement (0.69). [→ Omer Emin Cinar 2024](#omer-emin-cinar-2024)
`q2 i?` In the sample group, a cluster with lower attention (0.45) showed significant improvement (difference 4.43), suggesting the influence of other factors. [→ Omer Emin Cinar 2024 (2)](#omer-emin-cinar-2024-2)

## Evidence

### Omer Emin Cinar 2024

Omer Emin Cinar, Karen Rafferty, David Cutting and Hui Wang. (2024). AI-Powered VR for Enhanced Learning Compared to Traditional Methods. Electronics 2024, 13(23), 4787. https://doi.org/10.3390/electronics13234787

`q2 · i?` · `causal · r1`

K-means clustering (k = 3 chosen by the Elbow Method) of control-group participants' post-test minus pre-test differences against EEG attention levels. The article interprets the clusters as showing that moderate attention "may not significantly contribute to improvement".

> "Those in Cluster 2 have a slightly lower average attention level of 0.38 but showed substantial improvement with a difference of 3.5. This indicates that even with lower attention levels, participants can achieve significant improvement, possibly due to other factors influencing their performance."

### Omer Emin Cinar 2024 (2)

Omer Emin Cinar, Karen Rafferty, David Cutting and Hui Wang. (2024). AI-Powered VR for Enhanced Learning Compared to Traditional Methods. Electronics 2024, 13(23), 4787. https://doi.org/10.3390/electronics13234787

`q2 · i?` · `causal · r1`

K-means clustering of sample-group participants' score differences against EEG attention levels. Engagement clusters showed similar inconsistency: the article states "even a slight increase in engagement does not necessarily lead to significant improvement".

> "Those in Cluster 3 have a slightly lower average attention level of 0.45 but showed significant improvement with a difference of 4.43. This cluster suggests that even lower attention levels can be associated with high improvement, indicating the influence of other factors."

## Discussion


## Learner Variables
- [Attention](../learner-variables/attention.md) — predictor: learners who differ on it differ in outcomes

## Related Claims
- [EEG-measured attention and engagement were higher on average for VR users than for booklet readers](eeg-higher-attention-engagement-vr.md) — reports the opposite
- [Fall clusters of coding-question students trend toward higher exam scores than report-writer clusters](clustering-report-writers-lower-exam-scores.md) — related
- [In-context learning did not consistently improve LLM annotation reliability over zero-shot prompting for engagement coding](icl-no-better-than-zero-shot-engagement-coding.md) — related
