---
type: claim
title: Generative and real students show overlapping hard and easy questions and considerable overlap in frequently picked wrong options
description: Generative and real students show overlapping hard and easy questions and considerable overlap in frequently picked wrong options
id: generative-students-hard-question-overlap
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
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
---

# Generative and real students show overlapping hard and easy questions and considerable overlap in frequently picked wrong options

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The generative and real students' datasets overlap on 3 hard questions and 2 easy questions identified by average-score thresholds. [→ Lu and & Wang 2024](#lu-and-wang-2024)
`q2 i?` The real-student and generative-student datasets show considerable overlap in the frequent wrong options students picked on hard questions. [→ Lu and & Wang 2024 (2)](#lu-and-wang-2024-2)

## Evidence

### Lu and & Wang 2024

Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031

`q2 · i?` · `design · r2`

Identification of easy and hard questions by average-score thresholds across the datasets (Table 5): "3 overlaps between the generative and real students' datasets among the hard questions identified, and 2 overlaps among the easy questions identified."

> "We see 3 overlaps between the generative and real students' datasets among the hard questions identified, and 2 overlaps among the easy questions identified."

### Lu and & Wang 2024 (2)

Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031

`q2 · i?` · `design · r2`

Error analysis of the distractor distribution on hard questions (Table 7): "considerable overlap in the wrong options students picked between the real student and generative student response datasets", which instructors could use to improve question clarity.

> "There is considerable overlap in the wrong options students picked between the real student and generative student response datasets."

## Discussion


## Related Claims
- [LLM-generated categories of incorrect explanations do not align with the multiple-choice distractors of the original EMCS questions](llm-incorrect-explanation-categories-differ-from-mc-distractors.md) — related
- [LLMs systematically underestimate fraction items whose difficulty is driven by misconceptions (the \"Easy Trap\")](easy-trap-fraction-items-underestimated-by-llms.md) — related
