---
type: claim
title: "A fine-tuned T5-small summarization model extracts meaningful critique, suggestion, and rationale sentences from design-community comments with ROUGE-1 F1 of 59.90% on the test split and 80.98% against ground truth after full fine-tuning"
description: "A fine-tuned T5-small summarization model extracts meaningful critique, suggestion, and rationale sentences from design-community comments with ROUGE-1 F1 of 59.90% on the test split and 80.98% against ground truth af..."
id: t5-small-comment-summarization-rouge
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
    rigour: 2
---

# A fine-tuned T5-small summarization model extracts meaningful critique, suggestion, and rationale sentences from design-community comments with ROUGE-1 F1 of 59.90% on the test split and 80.98% against ground truth after full fine-tuning

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Fine-tuning T5-small on 200 labeled comments yields a summarization model whose outputs are meaningful feedback on UI designs, outperforming distilbart-cnn-12-6 on the test set (46.23% vs. 59.90% ROUGE-1 F1). [→ Zhenhui Peng 2024](#zhenhui-peng-2024)

## Evidence

### Zhenhui Peng 2024

Zhenhui Peng, Qiaoyi Chen, Zhiyu Shen, Xiaojuan Ma, and Antti Oulasvirta. 2024. DesignQuizzer: A Community-Powered Conversational Agent for Learning Visual Design. Proc. ACM Hum.-Comput. Interact. 8, CSCW1, Article 44. https://doi.org/10.1145/3637321

`q2 · i?` · `causal · r2`

Model comparison on the authors' labeled comment dataset (200 comments from r/UI_Design) with a 7-3 training-testing split; T5-small reached "59.90% regarding ROUGE-1 F1 score" versus 46.23% for distilbart-cnn-12-6. The final model fine-tuned on all 200 comments achieved ROUGE-1/2/L/L-sum of 80.98%/81.53%/80.98%/82.29%.

> "We experimented with the pre-trained "sshleifer/distilbart-cnn-12-6" model [99] and "T5-small" model [80] using a 7-3 training-testing split method and found that the later one achieves better performance on the test set (e.g., 46.23% vs. 59.90% regarding ROUGE-1 F1 score [58])."

## Discussion


## Related Claims
-
