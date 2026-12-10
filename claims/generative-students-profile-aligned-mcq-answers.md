---
type: claim
title: Generative students answer MCQs correctly when the correct answer is a mastered rule and have a high likelihood of errors when it is a confused rule
description: Generative students answer MCQs correctly when the correct answer is a mastered rule and have a high likelihood of errors when it is a confused rule
id: generative-students-profile-aligned-mcq-answers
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
  - id: lu-and-wang-2024-2
    resource: "https://doi.org/10.1145/3657604.3662031"
    title: "Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031"
    author: Xinyi Lu and Xu Wang
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: lu-and-wang-2024-3
    resource: "https://doi.org/10.1145/3657604.3662031"
    title: "Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031"
    author: Xinyi Lu and Xu Wang
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Generative students answer MCQs correctly when the correct answer is a mastered rule and have a high likelihood of errors when it is a confused rule

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Generative students are likely to answer correctly, 85.2% of the time, when the correct answer is a mastered rule and no confused rules are present in the distractors. [→ Lu and & Wang 2024](#lu-and-wang-2024)
`q2 i?` When the correct answer is a heuristic the student has shown confusion about, the generative student has a high likelihood of getting the question wrong. [→ Lu and & Wang 2024 (2)](#lu-and-wang-2024-2)
`q2 i?` Adding mastered rules to a profile while keeping the confusion pair constant makes the generative student more likely to correctly answer questions on unknown rules. [→ Lu and & Wang 2024 (3)](#lu-and-wang-2024-3)

## Evidence

### Lu and & Wang 2024

Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031

`q2 · i?` · `design · r2`

Quantitative analysis of generative students' responses by condition (Table 3): when the correct answer was a mastered rule with no confused rules in the distractors, students answered correctly "(85.2% of the time)".

> "When the correct answer of the MCQ is a mastered rule, and no confused rules are present in the distractors, the student is likely to answer correctly (85.2% of the time)."

### Lu and & Wang 2024 (2)

Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031

`q2 · i?` · `design · r2`

Analysis of the same generative-student response dataset (Table 3): when the correct answer was a confused rule, the generative student had "a high likelihood of getting it wrong".

> "When the correct answer is a heuristic that the student has shown confusion about, the student will have a high likelihood of getting it wrong."

### Lu and & Wang 2024 (3)

Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031

`q2 · i?` · `design · r2`

Semi-random creation of paired student profiles differing in one variable: "the more knowledgeable student will be more likely to correctly answer questions on unknown rules" after adding 2 mastered rules.

> "If we make this student more knowledgeable by adding 2 mastered rules, while keeping the original confusion pair, our experiment shows that the more knowledgeable student will be more likely to correctly answer questions on unknown rules."

## Discussion


## Related Claims
- [Generative students using a focused confusion prompt have a higher likelihood of answering questions on confused rules correctly](generative-students-focused-confusion-prompt.md) — related
- [LLMs' generation probabilities for multiple-choice distractors correlate moderately with how often students choose them](llm-distractor-likelihood-moderately-tracks-student-choices.md) — related
- [Behavior-knowledge alignment was high and similar across guided conditions (88.6% T1, 84.2% T2, 85.7% T3): participants who resolved a rule usually answered its quiz question correctly](high-behavior-knowledge-alignment-guided-conditions.md) — related
- [Only about 25% of students in the course correctly answered a proportional-reasoning question despite knowing exponent rules](proportional-reasoning-weak-despite-exponent-rules.md) — related
