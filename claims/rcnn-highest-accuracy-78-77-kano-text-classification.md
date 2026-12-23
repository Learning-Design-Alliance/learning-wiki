---
type: claim
title: "The TextRCNN model with randomly initialized word embeddings achieved the highest classification accuracy of 78.77% among seven deep learning models tested"
description: "The TextRCNN model with randomly initialized word embeddings achieved the highest classification accuracy of 78.77% among seven deep learning models tested"
id: rcnn-highest-accuracy-78-77-kano-text-classification
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: zhejun-zhang-2024
    resource: "https://doi.org/10.3390/ai5010018"
    title: "Zhejun Zhang, Huiying Chen, Ruonan Huang, Lihong Zhu, Shengling Ma, Larry Leifer, Wei Liu. (2024). Automated Classification of User Needs for Beginner User Experience Designers: A Kano Model and Text Analysis Approach Using Deep Learning. AI, 5(1), 364-382. https://doi.org/10.3390/ai5010018"
    author: Zhejun Zhang, Huiying Chen, Ruonan Huang, Lihong Zhu, Shengling Ma, Larry Leifer, Wei Liu
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The TextRCNN model with randomly initialized word embeddings achieved the highest classification accuracy of 78.77% among seven deep learning models tested

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Among seven deep learning models trained on two Kano-labeled datasets with two embedding methods, TextRCNN with randomly initialized word embeddings achieved the highest test accuracy of 78.77%. [→ Zhejun Zhang 2024](#zhejun-zhang-2024)

## Evidence

### Zhejun Zhang 2024

Zhejun Zhang, Huiying Chen, Ruonan Huang, Lihong Zhu, Shengling Ma, Larry Leifer, Wei Liu. (2024). Automated Classification of User Needs for Beginner User Experience Designers: A Kano Model and Text Analysis Approach Using Deep Learning. AI, 5(1), 364-382. https://doi.org/10.3390/ai5010018

`q2 · i?` · `design · r2`

Model comparison on the study's own Kano-labeled datasets (word and character versions, split 6:2:2), testing seven models with random or pre-trained embeddings. The article reports the TextRCNN model "achieved the highest classification accuracy of 78.77%"; no effect size is printed.

> "The test results, shown in Figure 6 , revealed that the TextRCNN model, using randomly initialized word embeddings, achieved the highest classification accuracy of 78.77%."

## Discussion


## Related Claims
- [Tree embedding-based encoding with a classifier achieves the highest math operation classification accuracy on the CogTutor OK subset and remains effective on incorrect steps](tree-embedding-classifier-best-operation-classification.md) — related
- [A fine-tuned BERT outperforms the leading tree-embedding baseline (TE+C) on algebra error classification without needing syntax trees](bert-outperforms-tree-embedding-error-classification.md) — related
- [In the full-data setting, no validation-selected semantic configuration exceeds baseline DKT test AUC on any evaluated dataset](semantic-initialization-no-fulldata-auc-gain.md) — related
