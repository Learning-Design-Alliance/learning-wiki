---
type: claim
title: LLM-based grading techniques outperform the similarity-based CodeBERTScore baseline on both datasets
description: LLM-based grading techniques outperform the similarity-based CodeBERTScore baseline on both datasets
id: llm-graders-outperform-codebertscore
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: pathak-2025
    resource: "https://arxiv.org/abs/2503.23989"
    title: "Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989"
    author: Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLM-based grading techniques outperform the similarity-based CodeBERTScore baseline on both datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` LLM-based techniques outperform CodeBERTScore significantly across evaluation metrics on both the OOP and DSA datasets. [→ Pathak 2025](#pathak-2025)

## Evidence

### Pathak 2025

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

Overall observations section comparing all implemented techniques on the OOP and DSA datasets against the no-LLM similarity baseline. The article states "LLM-based techniques outperform CodeBERTScore significantly and impressively" and that "CodeBERTScore obtains weak scores across all evaluation metrics."

> "We observe that LLM-based techniques outperform CodeBERTScore significantly and impressively. CodeBERTScore obtains weak scores across all evaluation metrics."

## Discussion


## Related Claims
- [On the algorithmically diverse DSA dataset, question-specific rubrics outperform question-agnostic rubrics, but the two achieve comparable results on homogeneous OOP questions](qs-rubric-outperforms-qa-rubric-dsa-only.md) — related
- [Providing any rubric (question-agnostic or question-specific) improves LLM grading over the no-rubric CodeJudge technique](rubric-presence-improves-llm-grading.md) — related
- [Pointwise rubric prompting is stricter than whole-rubric prompting: PRE slashes average scores while CRE stays near human leniency on OOP](pre-stricter-than-cre.md) — related
