---
type: claim
title: A fine-tuned RoBERTa-base classifier labels comment sentences as critique, suggestion, or rationale with 0.83 accuracy and 0.83 weighted F1, outperforming BERT, ALBERT, and DistilBERT
description: A fine-tuned RoBERTa-base classifier labels comment sentences as critique, suggestion, or rationale with 0.83 accuracy and 0.83 weighted F1, outperforming BERT, ALBERT, and DistilBERT
id: roberta-feedback-sentence-classifier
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
    kind: causal
    rigour: 1
---

# A fine-tuned RoBERTa-base classifier labels comment sentences as critique, suggestion, or rationale with 0.83 accuracy and 0.83 weighted F1, outperforming BERT, ALBERT, and DistilBERT

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` On a held-out test set of 167 sentences, RoBERTa-base achieved the best accuracy, precision, recall, and F1 among the experimented BERT-style models for feedback sentence classification. [→ Zhenhui Peng 2024](#zhenhui-peng-2024)

## Evidence

### Zhenhui Peng 2024

Zhenhui Peng, Qiaoyi Chen, Zhiyu Shen, Xiaojuan Ma, and Antti Oulasvirta. 2024. DesignQuizzer: A Community-Powered Conversational Agent for Learning Visual Design. Proc. ACM Hum.-Comput. Interact. 8, CSCW1, Article 44. https://doi.org/10.1145/3637321

`q2 · i?` · `causal · r1`

Supervised multi-class classification on 307 critique, 366 suggestion, and 155 rationale sentences using an 8-2 hold-out split (661 train, 167 test); the fine-tuned RoBERTa-base model achieved "a 0.83 accuracy, a 0.83 weighted F1, and a 0.81 macro F1 score". Table 3 shows RoBERTa-base outperforming BERT, ALBERT, and DistilBERT.

> "After fine-tuning, our sentence classifier achieves a 0.83 accuracy, a 0.83 weighted F1, and a 0.81 macro F1 score on the test set, indicating its appropriate validity."

## Discussion


## Related Claims
- [A fine-tuned bert-base-cased token classification model recognizes UI component and visual element keywords in feedback sentences with 0.88 accuracy and 0.71 F1](keyword-recognition-token-classification.md) — related
- [Only two EduBehaviors configurations reach macro-F1 comparable to the fine-tuned RoBERTa encoder (0.76) trained on expert-labelled TalkMoves data](edubehaviors-underperforms-finetuned-encoder.md) — related
- [Mistral-7B classifiers of news-comment types reached at least 0.75 accuracy and 0.71 F1-score per category on the examples used to tune their prompts](conewsreader-binary-classifier-accuracy-f1.md) — related
