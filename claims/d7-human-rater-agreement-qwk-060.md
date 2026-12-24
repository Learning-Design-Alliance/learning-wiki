---
type: claim
title: "Two human raters of the ASAP D7 essays agreed at 0.60 QWK on average across four rubrics, from 0.54 for Style to 0.69 for Ideas"
description: "Two human raters of the ASAP D7 essays agreed at 0.60 QWK on average across four rubrics, from 0.54 for Style to 0.69 for Ideas"
id: d7-human-rater-agreement-qwk-060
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

# Two human raters of the ASAP D7 essays agreed at 0.60 QWK on average across four rubrics, from 0.54 for Style to 0.69 for Ideas

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Agreement between the two human raters averaged 0.60 QWK across the four rubrics; separately, the scores of different rubrics agreed with each other at 0.46 to 0.79 QWK, so the rubrics overlap. [→ Kumar 2020](#kumar-2020)

## Evidence

### Kumar 2020

Kumar, V. S., & Boulanger, D. (2020). Automated Essay Scoring and the Deep Learning Black Box: How Are Rubric Scores Determined? International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-020-00211-5

`q2 · i?` · `design · r2`

Descriptive analysis of D7's hand-graded rubric scores. Table 10 prints agreement between the two human raters: Ideas 0.69, Organization 0.58, Style 0.54, Conventions 0.57, average 0.60. Table 7 prints a different figure, the agreement between the scores of different rubrics (Ideas–Organization 0.79 highest; Ideas–Conventions 0.46 lowest).

> "Table 7 also indicates that the rubrics generally have moderate-strong levels of agreement, suggesting that an AES system could naively predict 4 as the rubric score for each rubric and a holistic score of 16"

## Discussion

## Related Claims

- [Raters differed significantly in severity/leniency in the MFRM analysis](raters-differed-severity-mfrm.md) — the general claim this finding bears on, with the studies behind it
- [Feature-based MLP deep learning models predict ASAP D7 rubric scores with an average QWK of 0.72 against human raters' resolved scores, exceeding the 0.60 average agreement between the two human raters](aes-d7-rubric-qwk-072-exceeds-human-agreement.md) — related
- [Out-of-the-box LLMs agree with human essay grades far less than human raters agree with each other](llm-essay-scoring-weak-human-agreement.md) — reports the opposite
- [The introduction reports that deep learning and NLP techniques predicted fine-grained rubric scores of student essays with success well beyond the agreement level between two human raters](deep-learning-essay-scoring-beyond-human-rater-agreement.md) — related
