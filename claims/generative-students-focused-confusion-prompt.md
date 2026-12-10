---
type: claim
title: Generative students using a focused confusion prompt have a higher likelihood of answering questions on confused rules correctly
description: Generative students using a focused confusion prompt have a higher likelihood of answering questions on confused rules correctly
id: generative-students-focused-confusion-prompt
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: lu-and-wang-2024
    resource: "https://doi.org/10.1145/3657604.3662031"
    title: "Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031"
    author: Xinyi Lu and Xu Wang
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Generative students using a focused confusion prompt have a higher likelihood of answering questions on confused rules correctly

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Generative student profiles built with the focused confusion prompt, which includes examples of easy questions answered correctly, show a higher likelihood of answering questions correctly than profiles with the original confusion prompt. [→ Lu and & Wang 2024](#lu-and-wang-2024)

## Evidence

### Lu and & Wang 2024

Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031

`q2 · i?` · `design · r2`

Comparison of generative students using the original versus the focused confusion prompt (Table 4): profiles with the focused confusion prompt "have a higher likelihood of answering the questions correctly"; GS21 was predicted correct on Q14 where GS1 was predicted incorrect.

> "The GPT-4 output is aligned with the expectation, as shown in Table 4. The student profiles with the focused confusion prompt have a higher likelihood of answering the questions correctly."

## Discussion


## Related Claims
- [Generative students answer MCQs correctly when the correct answer is a mastered rule and have a high likelihood of errors when it is a confused rule](generative-students-profile-aligned-mcq-answers.md) — related
