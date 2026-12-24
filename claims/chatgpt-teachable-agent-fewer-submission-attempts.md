---
type: claim
title: Students teaching the ChatGPT agent passed the online judge with fewer code submission attempts than control students
description: Students teaching the ChatGPT agent passed the online judge with fewer code submission attempts than control students
id: chatgpt-teachable-agent-fewer-submission-attempts
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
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
---

# Students teaching the ChatGPT agent passed the online judge with fewer code submission attempts than control students

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Platform log data showed the experimental group averaged 1.95 code submission attempts versus 2.90 for the control group. [→ Angxuan Chen 2024](#angxuan-chen-2024)

## Evidence

### Angxuan Chen 2024

Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226 [doi:10.48550/arxiv.2412.15226](https://doi.org/10.48550/arxiv.2412.15226)

`q2 · i?` · `causal · r1`

Descriptive log data from the backend auto-judging platform: "the experimental group (EG) had an average of 1.95 code submission attempts, whereas the CG had an average of 2.90 attempts"; no inferential test is reported for this contrast.

> "Data from the backend auto-judging platform also revealed that the experimental group (EG) had an average of 1.95 code submission attempts, whereas the CG had an average of 2.90 attempts, indicating that the experimental group passed the auto-judgement with fewer attempts."

## Discussion
Problems in the article itself, found on checking this page against it: The printed eta squared values cannot be right: with 41 students in two groups, F = 35.54, 7.39, 4.32, 37.26 and 18.97 imply partial eta squared of about 0.48, 0.16, 0.10, 0.50 and 0.33, not the printed 0.74, 0.37, 0.26, 0.75 and 0.61.

## Related Claims
- [The experimental group answered achievement tests faster (6.18 minutes) than the control group (7.51 minutes)](cft-hypertext-design-faster-test-completion.md) — related
- [In one small programming study, students who taught a ChatGPT teachable agent achieved greater knowledge gains than students who learned the same material from online videos](chatgpt-teachable-agent-knowledge-gains.md) — related
- [Teaching a ChatGPT agent does not significantly improve code correctness compared with writing code independently from videos](chatgpt-teachable-agent-no-correctness-gain.md) — related
- [Teaching a ChatGPT agent does not significantly change students' test anxiety](chatgpt-teaching-test-anxiety-no-difference.md) — related
- [Pass-rate change right after feedback was near zero on average, and the chance of improving did not differ significantly between AI hints, AI test cases and no AI feedback](baseline-post-feedback-gains-near-zero-no-condition-differences.md) — related
- [Natural language AI feedback is associated with faster convergence to correct solutions](nl-feedback-faster-convergence-correctness.md) — related
