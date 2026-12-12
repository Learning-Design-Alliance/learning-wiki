---
type: claim
title: ASAP contest performance comparisons across datasets were neither effective nor balanced because each dataset had a unique underlying writing construct; performance should be analyzed per writing task
description: ASAP contest performance comparisons across datasets were neither effective nor balanced because each dataset had a unique underlying writing construct; performance should be analyzed per writing task
id: asap-comparison-not-balanced-per-task
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: kumar-2020
    resource: "https://doi.org/10.1007/s40593-020-00211-5"
    title: "Kumar, V. S., & Boulanger, D. (2020). Automated Essay Scoring and the Deep Learning Black Box: How Are Rubric Scores Determined? International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-020-00211-5"
    author: "Kumar, V. S., & Boulanger, D."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# ASAP contest performance comparisons across datasets were neither effective nor balanced because each dataset had a unique underlying writing construct; performance should be analyzed per writing task

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The article argues the ASAP contest's global average-QWK ranking obscured dataset differences and that AES performance should be analyzed per writing task instead of globally. [→ Kumar 2020](#kumar-2020)

## Evidence

### Kumar 2020

Kumar, V. S., & Boulanger, D. (2020). Automated Essay Scoring and the Deep Learning Black Box: How Are Rubric Scores Determined? International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-020-00211-5

`q2 · i?` · `design · r2`

Background-section argument grounded in Table 1's dataset characteristics (grades 7–10, essay types persuasive/source-based/expository/narrative, mean word counts 94–622, differing scoring scales). The authors also cite Perelman's demonstration that meaningless text with many words can mislead AES systems.

> "This article argues that the performance comparison process was neither effective nor balanced since, as Table 1 demonstrates, each dataset had a unique underlying writing construct. Instead, AES performance should be analyzed per writing task instead of being analyzed globally."

## Discussion


## Related Claims
- [Out-of-the-box LLMs agree with human essay grades far less than human raters agree with each other](llm-essay-scoring-weak-human-agreement.md) — related
- [Newer LLM generations do not consistently agree better with human essay graders](no-consistent-generational-improvement-llm-grading.md) — related
- [With single-type writing tasks, many students who would pass with one task type fail with another](claim-single-task-writing-misclassification.md) — related
