---
type: claim
title: Teaching a ChatGPT agent does not significantly improve code correctness compared with writing code independently from videos
description: Teaching a ChatGPT agent does not significantly improve code correctness compared with writing code independently from videos
id: chatgpt-teachable-agent-no-correctness-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2024
source_checked: 2026-12-06
sources:
  - id: angxuan-chen-2024
    resource: "https://doi.org/10.48550/arxiv.2412.15226"
    title: "Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226 [doi:10.48550/arxiv.2412.15226](https://doi.org/10.48550/arxiv.2412.15226)"
    author: Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Teaching a ChatGPT agent does not significantly improve code correctness compared with writing code independently from videos

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2024 · checked against its sources 2026-12-06 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` There was no statistically significant difference in code correctness between the teachable-agent group and the video-only control group; equivalence was not tested. [→ Angxuan Chen 2024](#angxuan-chen-2024)

## Evidence

### Angxuan Chen 2024

Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226 [doi:10.48550/arxiv.2412.15226](https://doi.org/10.48550/arxiv.2412.15226)

`q2 · i?` · `causal · r1`

ANCOVA on the correctness dimension of the pseudocode test found "no significant difference in code correctness between the two groups" (F = 2.98, p > 0.05, η2 = 0.19); the printed η2 was not a significant effect.

> "However, there was no significant difference in code correctness between the two groups (F = 2.98, p > 0.05, η2 = 0.19)."

## Discussion
Problems in the article itself, found on checking this page against it: The printed eta squared values cannot be right: with 41 students in two groups, F = 35.54, 7.39, 4.32, 37.26 and 18.97 imply partial eta squared of about 0.48, 0.16, 0.10, 0.50 and 0.33, not the printed 0.74, 0.37, 0.26, 0.75 and 0.61.

## Related Claims
- [University students who taught a ChatGPT agent after watching instructional videos scored higher on pseudocode clearness and readability, but not correctness, than students who had only the videos](chatgpt-teachable-agent-code-clearness-readability.md) — related
- [In one small programming study, students who taught a ChatGPT teachable agent achieved greater knowledge gains than students who learned the same material from online videos](chatgpt-teachable-agent-knowledge-gains.md) — related
- [Teaching a ChatGPT agent does not significantly change students' test anxiety](chatgpt-teaching-test-anxiety-no-difference.md) — related
- [Students teaching the ChatGPT agent passed the online judge with fewer code submission attempts than control students](chatgpt-teachable-agent-fewer-submission-attempts.md) — related
- [Teaching a ChatGPT agent improves students' self-regulated learning, specifically self-efficacy and use of cognitive strategies](chatgpt-teaching-self-efficacy-cognitive-strategies.md) — related
