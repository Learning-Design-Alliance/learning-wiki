---
type: claim
title: A fine-tuned bert-base-cased token classification model recognizes UI component and visual element keywords in feedback sentences with 0.88 accuracy and 0.71 F1
description: A fine-tuned bert-base-cased token classification model recognizes UI component and visual element keywords in feedback sentences with 0.88 accuracy and 0.71 F1
id: keyword-recognition-token-classification
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
evidence_strength: moderate
sources:
  - id: zhenhui-peng-2024
    title: Zhenhui Peng 2024
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A fine-tuned bert-base-cased token classification model recognizes UI component and visual element keywords in feedback sentences with 0.88 accuracy and 0.71 F1

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` A BIO-tagging model fine-tuned on 828 labeled sentences identifies UI component and visual element keywords at 0.88 accuracy, 0.71 F1, 0.80 precision, and 0.64 recall on a 20% test split. [→ Zhenhui Peng 2024](#zhenhui-peng-2024)

## Evidence

### Zhenhui Peng 2024

Zhenhui Peng, Qiaoyi Chen, Zhiyu Shen, Xiaojuan Ma, and Antti Oulasvirta. 2024. DesignQuizzer: A Community-Powered Conversational Agent for Learning Visual Design. Proc. ACM Hum.-Comput. Interact. 8, CSCW1, Article 44. https://doi.org/10.1145/3637321

`q2 · i?` · `design · r2`

Token classification task on 828 labeled critique/suggestion/rationale sentences tagged with BIO labels from 837 UI component and 583 visual element keywords, trained on 80% and tested on 20%; the model "achieved a 0.88 accuracy, a 0.71 F1, a 0.80 precision, and a 0.64 recall score".

> "It achieved a 0.88 accuracy, a 0.71 F1, a 0.80 precision, and a 0.64 recall score on the test set, suggesting an acceptable performance for a classification problem."

## Discussion


## Related Claims
- [A fine-tuned RoBERTa-base classifier labels comment sentences as critique, suggestion, or rationale with 0.83 accuracy and 0.83 weighted F1, outperforming BERT, ALBERT, and DistilBERT](roberta-feedback-sentence-classifier.md) — related
- [A BERT-representation logistic regression entity recognizer reached precision 0.84, recall 0.82 and F1 0.83 on the mathematical questioning dataset](bert-logistic-regression-entity-recognition-performance.md) — a broader claim this one bears on
