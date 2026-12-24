---
type: claim
title: "University students who taught a ChatGPT agent after watching instructional videos scored higher on pseudocode clearness and readability, but not correctness, than students who had only the videos"
description: "University students who taught a ChatGPT agent after watching instructional videos scored higher on pseudocode clearness and readability, but not correctness, than students who had only the videos"
id: chatgpt-teachable-agent-code-clearness-readability
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: angxuan-chen-2024
    resource: "https://doi.org/10.48550/arxiv.2412.15226"
    title: "Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226 [doi:10.48550/arxiv.2412.15226](https://doi.org/10.48550/arxiv.2412.15226)"
    author: Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: angxuan-chen-2024-2
    resource: "https://arxiv.org/abs/2412.15226"
    title: "Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226"
    author: Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# University students who taught a ChatGPT agent after watching instructional videos scored higher on pseudocode clearness and readability, but not correctness, than students who had only the videos

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Angxuan Chen 2024: the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` The experimental group scored significantly higher than the control group on code clearness and readability in the pseudocode test (F = 7.39, η2 = 0.37). [→ Angxuan Chen 2024](#angxuan-chen-2024)
`q2 i?` A second significant dimension contrast in Table 3 also favored the experimental group (F = 4.32, η2 = 0.26), though the table mislabels this row as Clearness. [→ Angxuan Chen 2024 (2)](#angxuan-chen-2024-2)

## Evidence

### Angxuan Chen 2024

Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226 [doi:10.48550/arxiv.2412.15226](https://doi.org/10.48550/arxiv.2412.15226)

`q2 · i?` · `causal · r1`

ANCOVA on pseudocode-test scores assigned by two experienced scorers; the experimental group "scored significantly higher in code clearness and readability compared to the control group" (F = 7.39, p < 0.01, η2 = 0.37). The printed η2 does not follow from the printed F: with 41 students, F = 7.39 implies a partial η2 of about 0.16, so no impact is coded.

> "The ANCOV A results (See Table 3) revealed that participants in the experimental group, who learned programming with the teachable agent, scored significantly higher in code clearness and readability compared to the control group, which learned through online videos (F = 7.39, p < 0.01, η2 = 0.37)."

### Angxuan Chen 2024 (2)

Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226

`q2 · i?` · `causal · r1`

Table 3's third scored dimension shows a significant difference between the 20 students who taught the agent and the 21 who had only the videos (F = 4.32, η2 = 0.26); the table labels this row Clearness, duplicating the first row's label, an apparent typo for the readability dimension described in the text. The printed η2 does not follow from the printed F (4.32 implies about 0.10), and the unadjusted means are close (2.91 vs 2.81), so no impact is coded.

> "Clearness EG 20 2.91 1.23 2.95 0.03 4.32** 0.26CG 21 2.81 0.58 2.83 0.02"

## Discussion
Problems in the article itself, found on checking this page against it: Printed statistics do not fit together: eta squared values do not follow from the F values at n=41, F=4.32 is marked p<.01 (about .045), and adjusted standard errors (0.01-0.05) are too small for the SDs and group sizes

Problems in the article itself, found on checking this page against it: The printed eta squared values cannot be right: with 41 students in two groups, F = 35.54, 7.39, 4.32, 37.26 and 18.97 imply partial eta squared of about 0.48, 0.16, 0.10, 0.50 and 0.33, not the printed 0.74, 0.37, 0.26, 0.75 and 0.61.

## Related Claims
- [Teaching a ChatGPT agent does not significantly improve code correctness compared with writing code independently from videos](chatgpt-teachable-agent-no-correctness-gain.md) — related
- [In one small programming study, students who taught a ChatGPT teachable agent achieved greater knowledge gains than students who learned the same material from online videos](chatgpt-teachable-agent-knowledge-gains.md) — related
- [Teaching a ChatGPT agent does not significantly change students' test anxiety](chatgpt-teaching-test-anxiety-no-difference.md) — related
