---
type: claim
title: "Every ChatGPT response provides logical justification for its answer selection, and internal question information appears in 96.8% of responses"
description: "Every ChatGPT response provides logical justification for its answer selection, and internal question information appears in 96.8% of responses"
id: chatgpt-responses-logical-justification-internal-info
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: gilson-et-al-2023
    resource: "https://doi.org/10.2196/45312"
    title: "Aidan Gilson, Conrad W Safranek, Thomas Huang, Vimig Socrates, Ling Chi, Richard Andrew Taylor, David Chartash. (2023). How Does ChatGPT Perform on the United States Medical Licensing Examination (USMLE)? The Implications of Large Language Models for Medical Education and Knowledge Assessment. JMIR Medical Education. https://doi.org/10.2196/45312"
    author: Aidan Gilson, Conrad W Safranek, Thomas Huang, Vimig Socrates, Ling Chi, Richard Andrew Taylor, David Chartash
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Every ChatGPT response provides logical justification for its answer selection, and internal question information appears in 96.8% of responses

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Logical justification was present in 100% of ChatGPT outputs on both NBME data sets, independent of correctness, and internal information was present in 96.8% (183/189) of questions with no significant difference between correct and incorrect responses (P=.25 and P=.07). [→ Gilson et al. 2023](#gilson-et-al-2023)

## Evidence

### Gilson et al. 2023

Aidan Gilson, Conrad W Safranek, Thomas Huang, Vimig Socrates, Ling Chi, Richard Andrew Taylor, David Chartash. (2023). How Does ChatGPT Perform on the United States Medical Licensing Examination (USMLE)? The Implications of Large Language Models for Medical Education and Knowledge Assessment. JMIR Medical Education. https://doi.org/10.2196/45312

`q2 · i?` · `design · r2`

Qualitative analysis (Table 3) of ChatGPT responses on the NBME data sets using three binary narrative-coherence variables coded collaboratively by the authors, with uncertain labels reconciled. The article reports logical reasoning true in 100% of outputs and internal information in "96.8% (183/189)".

> "We found that every response provided by ChatGPT provided a logical explanation of its answer selection, independent of the correctness of the response. Additionally, across both NBME-Free-Step1 and NBME-Free-Step2 data sets, for both correct and incorrect responses, ChatGPT used information internal to the question in 96.8% (183/189) of questions."

## Discussion


## Related Claims
- [GPT-4's chain-of-thought reasoning, captured via structured output, was consistently reliable and appeared to provide logical, context-grounded justification usable for prompt tuning and end-user insight](gpt4-cot-reasoning-reliable-transparent.md) — related
- [Despite generally accurate feedback, the LLM's scoring explanations could be unpredictable and prone to logical inconsistency, failing to award points even when citing the correct rubric directive](llm-logical-inconsistency-scoring-feedback.md) — related
- [Correct ChatGPT answers use information external to the question far more often than incorrect answers on both NBME data sets](external-info-markers-correct-chatgpt-answers.md) — related
