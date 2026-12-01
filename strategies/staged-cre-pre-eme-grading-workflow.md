---
type: strategy
id: staged-cre-pre-eme-grading-workflow
title: "Staged grading workflow: CRE triage, stricter PRE or human checks for borderline cases, EME(QS) for diverse algorithmic solutions"
description: "The article recommends combining the three graders in a staged workflow: \"A lightweight CRE pass may quickly triage submissions, flagging clearly strong or weak attempts, whereas stricter PRE scoring (or a brief human..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
sources:
  - id: pathak-2025
    resource: "https://arxiv.org/abs/2503.23989"
    title: "Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989"
    author: Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv
---

# Staged grading workflow: CRE triage, stricter PRE or human checks for borderline cases, EME(QS) for diverse algorithmic solutions

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (5 for) · 2 studies (1 causal, 1 design), `q2` · 0 of 2 report an effect size · 5 claims rest on one study

## Description
The article recommends combining the three graders in a staged workflow: "A lightweight CRE pass may quickly triage submissions, flagging clearly strong or weak attempts, whereas stricter PRE scoring (or a brief human check) can be reserved for borderline cases." For summative settings where false positives are costly, PRE offers "a zero -tolerance stance on partial logic"; for large MOOC cohorts, CRE is a cost-effective choice; for diverse DSA classes, EME (QS) "attained the highest ICC3 in our DSA benchmark."

## Design Implications

### Context
#### Requirements
- Translating an existing rubric into the key–value format accepted by the graders
- Calibrating Leniency or ensemble size on roughly ten pilot submissions until the mean-normalised error falls within ±0.1
#### Constraints
- EME (QS) requires a three-model ensemble; PRE trades overall agreement for strictness

### Target Learners
- instructors and teaching assistants in programming courses

### Target Learning Goals
- automated grading of student code
- criterion-level feedback on programming assignments

## Claims

- [Pointwise rubric prompting is stricter than whole-rubric prompting: PRE slashes average scores while CRE stays near human leniency on OOP](../claims/pre-stricter-than-cre.md) [+W]
- [On the algorithmically diverse DSA dataset, question-specific rubrics outperform question-agnostic rubrics, but the two achieve comparable results on homogeneous OOP questions](../claims/qs-rubric-outperforms-qa-rubric-dsa-only.md) [+W]
- [EME grading improves with larger underlying LLM parameter counts, and correlation gains from ensemble size plateau after roughly three to four high-parameter models](../claims/eme-model-size-and-ensemble-plateau.md) [+W]
- [LLM-based grading techniques outperform the similarity-based CodeBERTScore baseline on both datasets](../claims/llm-graders-outperform-codebertscore.md) [+W]
- [Prompt composition shifts LLM grading bias: rubric-only prompts yield stricter grading, examples-only prompts more lenient grading, and combining both produces the best results](../claims/rubric-examples-prompt-variant-balances-grading-bias.md) [+W]

## Related Strategies

- [Use LLM grading for programmatic assessment and triage, not for unreviewed student-facing feedback](llm-grading-programmatic-assessment-triage.md)

## Examples
-

## Key Sources
- Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989
