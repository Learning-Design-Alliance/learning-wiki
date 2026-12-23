---
type: claim
title: "A question classification model achieves 87% balanced accuracy distinguishing open-ended from closed-ended interview questions, surpassing the prior 72% state of the art"
description: "A question classification model achieves 87% balanced accuracy distinguishing open-ended from closed-ended interview questions, surpassing the prior 72% state of the art"
id: question-classification-87-balanced-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: hassan-2023
    resource: "https://doi.org/10.1038/s41598-023-47368-2"
    title: "Hassan, S.Z., Shafiee Sabet, S., Riegler, M.A., Baugerud, G.A., Ko, H., Salehi, P., Røed, R.K., Johnson, M., Halvorsen, P. (2023). Enhancing investigative interview training using a child avatar system: a comparative study of interactive environments. Scientific Reports. https://doi.org/10.1038/s41598-023-47368-2"
    author: Hassan, S.Z., Shafiee Sabet, S., Riegler, M.A., Baugerud, G.A., Ko, H., Salehi, P., Røed, R.K., Johnson, M., Halvorsen, P.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A question classification model achieves 87% balanced accuracy distinguishing open-ended from closed-ended interview questions, surpassing the prior 72% state of the art

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The proposed binary classifier reached 87% balanced accuracy and outperformed the Haginoya et al. model (72% balanced accuracy) and a random baseline. [→ Hassan 2023](#hassan-2023)

## Evidence

### Hassan 2023

Hassan, S.Z., Shafiee Sabet, S., Riegler, M.A., Baugerud, G.A., Ko, H., Salehi, P., Røed, R.K., Johnson, M., Halvorsen, P. (2023). Enhancing investigative interview training using a child avatar system: a comparative study of interactive environments. Scientific Reports. https://doi.org/10.1038/s41598-023-47368-2

`q2 · i?` · `design · r2`

Evaluation on 40 mock transcripts (400 closed and 2,015 open-ended questions) compared the proposed model against a random baseline and Haginoya et al.'s model; the proposed model achieved macro F1 0.78, weighted F1 0.87, balanced accuracy 0.87, and MCC 0.55, "surpassing the state-of-the-art results of 72%."

> "Achieving a balanced accuracy of 87% in classifying these two categories is a notable accomplishment, surpassing the state-of-the-art results of 72% reported by Haginoya et al."

## Discussion


## Related Claims
- [Zero-shot LLMs perform only marginally above random in five-class competency classification but exceed 70% accuracy on binary classification](zero-shot-llm-granularity-competency-classification.md) — related
