---
type: claim
title: Providing any rubric (question-agnostic or question-specific) improves LLM grading over the no-rubric CodeJudge technique
description: Providing any rubric (question-agnostic or question-specific) improves LLM grading over the no-rubric CodeJudge technique
id: rubric-presence-improves-llm-grading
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

# Providing any rubric (question-agnostic or question-specific) improves LLM grading over the no-rubric CodeJudge technique

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Both question-agnostic and question-specific rubric techniques outperform the no-rubric technique (CodeJudge) on the OOP and DSA datasets. [→ Pathak 2025](#pathak-2025)

## Evidence

### Pathak 2025

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

Overall observations from the results tables on both datasets: CodeJudge (no rubric) achieves respectable correlation and κB scores, but "providing a rubric gives the LLM grader an anchor around which to evaluate or grade the code, thereby increasing performance significantly when a rubric is provided."

> "While CodeJudge achieves respectable correlation and𝜅𝐵 scores, providing a rubric gives the LLM grader an anchor around which to evaluate or grade the code, thereby increasing performance significantly when a rubric is provided"

## Discussion


## Related Claims
- [LLM-based grading techniques outperform the similarity-based CodeBERTScore baseline on both datasets](llm-graders-outperform-codebertscore.md) — related
- [On the algorithmically diverse DSA dataset, question-specific rubrics outperform question-agnostic rubrics, but the two achieve comparable results on homogeneous OOP questions](qs-rubric-outperforms-qa-rubric-dsa-only.md) — related
