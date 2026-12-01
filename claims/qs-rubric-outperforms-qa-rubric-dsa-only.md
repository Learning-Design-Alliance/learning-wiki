---
type: claim
title: On the algorithmically diverse DSA dataset, question-specific rubrics outperform question-agnostic rubrics, but the two achieve comparable results on homogeneous OOP questions
description: On the algorithmically diverse DSA dataset, question-specific rubrics outperform question-agnostic rubrics, but the two achieve comparable results on homogeneous OOP questions
id: qs-rubric-outperforms-qa-rubric-dsa-only
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: mixed
newest_evidence: 2025
sources:
  - id: pathak-2025
    resource: "https://arxiv.org/abs/2503.23989"
    title: "Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989"
    author: Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: pathak-2025-2
    resource: "https://arxiv.org/abs/2503.23989"
    title: "Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989"
    author: Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# On the algorithmically diverse DSA dataset, question-specific rubrics outperform question-agnostic rubrics, but the two achieve comparable results on homogeneous OOP questions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` On the DSA dataset, moving from a question-agnostic rubric (EME-QA) to a question-specific rubric (EME-QS) lifts ICC3 from 0.560 to 0.819 and Pearson r from 0.562 to 0.825. [→ Pathak 2025](#pathak-2025)
`q2 i?` On the OOP dataset, question-specific and question-agnostic rubrics achieve comparable results with EME, indicating homogeneous implementation-oriented questions are graded reliably even with question-agnostic rubrics. [→ Pathak 2025 (2)](#pathak-2025-2)

## Evidence

### Pathak 2025

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

Evaluation of EME with question-agnostic versus question-specific rubrics on the DSA dataset (150 student submissions from the Geeks for Geeks practice website), reported in the results tables. The article reports "lifts ICC3 from 0.560→ 0.819 and boosts Pearson𝑟 by+0.26 points (0.562→ 0.825)."

> "moving from a question-agnostic rubric (EME-QA) to a question-specific rubric (EME-QS) lifts ICC3 from 0.560→ 0.819 and boosts Pearson𝑟 by+0.26 points (0.562→ 0.825)."

### Pathak 2025 (2)

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

Results on the OOP dataset (80 graded exam submissions) show comparable performance for question-specific EME(QS) and question-agnostic EME(QA) rubric approaches; the article attributes this to the fact that "the OOP dataset contains homoge- neous implementation-oriented questions."

> "As the OOP dataset contains homoge- neous implementation-oriented questions, the results in- dicate that such questions are graded reliably even with question-agnostic rubrics."

## Discussion


## Related Claims
- [LLM-based grading techniques outperform the similarity-based CodeBERTScore baseline on both datasets](llm-graders-outperform-codebertscore.md) — related
- [Pointwise rubric prompting is stricter than whole-rubric prompting: PRE slashes average scores while CRE stays near human leniency on OOP](pre-stricter-than-cre.md) — related
- [Providing any rubric (question-agnostic or question-specific) improves LLM grading over the no-rubric CodeJudge technique](rubric-presence-improves-llm-grading.md) — related
