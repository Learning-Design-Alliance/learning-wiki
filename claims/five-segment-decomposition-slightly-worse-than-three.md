---
type: claim
title: "LLM-generated tutor-training lessons built in five segments were rated slightly lower than those built in three segments, across only three lessons"
description: "LLM-generated tutor-training lessons built in five segments were rated slightly lower than those built in three segments, across only three lessons"
id: five-segment-decomposition-slightly-worse-than-three
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
newest_evidence: 2025
sources:
  - id: jionghao-lin-2025
    resource: "https://doi.org/10.48550/arxiv.2506.17356"
    title: "Jionghao Lin, Jiarui Rao, Sandy Yiyang Zhao, Yuting Wang, Ashish Gurung, Amanda Barany, Jaclyn Ocumpaugh, Ryan S. Baker, and Kenneth R. Koedinger. (2025). Automatic Large Language Models Creation of Interactive Learning Lessons. arXiv preprint. https://arxiv.org/abs/2506.17356 [doi:10.48550/arxiv.2506.17356](https://doi.org/10.48550/arxiv.2506.17356)"
    author: Jionghao Lin, Jiarui Rao, Sandy Yiyang Zhao, Yuting Wang, Ashish Gurung, Amanda Barany, Jaclyn Ocumpaugh, Ryan S. Baker, and Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLM-generated tutor-training lessons built in five segments were rated slightly lower than those built in three segments, across only three lessons

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The five-segment approach, the highest level of task decomposition, was rated slightly lower on average than the three-segment approach (13.33 against 14.67) across three lessons, with no significance test. [→ Jionghao Lin 2025](#jionghao-lin-2025)

## Evidence

### Jionghao Lin 2025

Jionghao Lin, Jiarui Rao, Sandy Yiyang Zhao, Yuting Wang, Ashish Gurung, Amanda Barany, Jaclyn Ocumpaugh, Ryan S. Baker, and Kenneth R. Koedinger. (2025). Automatic Large Language Models Creation of Interactive Learning Lessons. arXiv preprint. https://arxiv.org/abs/2506.17356 [doi:10.48550/arxiv.2506.17356](https://doi.org/10.48550/arxiv.2506.17356)

`q2 · i?` · `design · r2`

Human rating study of LLM-generated lessons across segmentation levels (Table 1 average ratings: three segments 14.67, five segments 13.33). Each average covers three lessons, and no significance test is reported. The authors say the gap may come from too much decomposition or from inconsistent ratings.

> "Interestingly, the five-segment approach (Five Seg.), which represents the highest level of task decomposition, performed slightly worse than the three-segment approach."

## Discussion


## Related Claims
- [Task decomposition into three segments yields the highest-rated LLM-generated tutor training lessons, while single-step generation yields the lowest](three-segment-decomposition-highest-rated-llm-lessons.md) — related
- [Feedback quality in LLM-generated lessons improved with three or more segments compared to one- or two-segment prompting](feedback-improves-three-or-more-segments.md) — related
- [Model-level judge quality is non-monotonic in dataset size: the 13,882-pair v1.1 yields the best model (6.39), while both expansion to ~20,000 pairs (6.33) and aggressive curation to 7,130 pairs (6.12) reduce quality](non-monotonic-quality-volume-iks-instruct.md) — a narrower finding that bears on this claim
