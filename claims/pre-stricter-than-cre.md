---
type: claim
title: "Pointwise rubric prompting is stricter than whole-rubric prompting: PRE slashes average scores while CRE stays near human leniency on OOP"
description: "Pointwise rubric prompting is stricter than whole-rubric prompting: PRE slashes average scores while CRE stays near human leniency on OOP"
id: pre-stricter-than-cre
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
  - id: pathak-2025-2
    resource: "https://arxiv.org/abs/2503.23989"
    title: "Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989"
    author: Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Pointwise rubric prompting is stricter than whole-rubric prompting: PRE slashes average scores while CRE stays near human leniency on OOP

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the OOP dataset, PRE (one rubric point at a time) slashes average scores by 11.5/35 marks (leniency = −0.329), whereas CRE (whole rubric) hovers near human leniency (0.081). [→ Pathak 2025](#pathak-2025)
`q2 i?` The authors explain that single-criterion prompts force the model to assign zero unless the exact logic is present, whereas whole-rubric prompts let it award partial credit. [→ Pathak 2025 (2)](#pathak-2025-2)

## Evidence

### Pathak 2025

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

OOP dataset results (Table 2) on the new Leniency metric (Mean Normalized Error). PRE's average scores drop by "11.5/35 marks (leniency =−0.329)" while CRE "hovers near human leniency (0.081)."

> "PRE (feeding one rubric point at a time) slashes average scores by 11.5/35 marks (leniency =−0.329), whereas CRE (feeding the whole rubric) hovers near human leniency (0.081)."

### Pathak 2025 (2)

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

Authors' interpretation of why "PRE is harsher than CRE": "Single-criterion prompts force the model to assign zero unless the exact logic is present, whereas whole-rubric prompts let it award partial credit, mirroring human evaluator behaviour."

> "Single-criterion prompts force the model to assign zero unless the exact logic is present, whereas whole-rubric prompts let it award partial credit, mirroring human evaluator behaviour."

## Discussion


## Related Claims
- [LLM-based grading techniques outperform the similarity-based CodeBERTScore baseline on both datasets](llm-graders-outperform-codebertscore.md) — related
- [Prompt composition shifts LLM grading bias: rubric-only prompts yield stricter grading, examples-only prompts more lenient grading, and combining both produces the best results](rubric-examples-prompt-variant-balances-grading-bias.md) — related
- [On the algorithmically diverse DSA dataset, question-specific rubrics outperform question-agnostic rubrics, but the two achieve comparable results on homogeneous OOP questions](qs-rubric-outperforms-qa-rubric-dsa-only.md) — related
- [In one study of five LLMs scoring 60 undergraduate essays on IELTS rubric dimensions, systematic underestimation of human scores was the dominant bias trend, with some models also compressing scores into a narrow range](llm-essay-scoring-systematic-underestimation.md) — related
- [Providing a mark scheme substantially improves LLM grading accuracy and consistency, with GPT-4 shifting closest to human grades](mark-scheme-improves-llm-grading.md) — related
