---
type: claim
title: Students in both question-chain groups earned significantly higher course grades than the free-form control group
description: Students in both question-chain groups earned significantly higher course grades than the free-form control group
id: question-chain-higher-achievement-genai-course
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: xiuyu-lin-2026
    resource: "https://doi.org/10.1186/s41239-026-00632-7"
    title: "Xiuyu Lin, Shan Li, Yijing Zhu, Hang Ju and Guozhu Ding. (2026). Effects of question-chain prompting on self-regulated learning, metacognition, and achievement in a generative AI environment. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-026-00632-7"
    author: Xiuyu Lin, Shan Li, Yijing Zhu, Hang Ju and Guozhu Ding
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: xiuyu-lin-2026-2
    resource: "https://doi.org/10.1186/s41239-026-00632-7"
    title: "Xiuyu Lin, Shan Li, Yijing Zhu, Hang Ju and Guozhu Ding. (2026). Effects of question-chain prompting on self-regulated learning, metacognition, and achievement in a generative AI environment. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-026-00632-7"
    author: Xiuyu Lin, Shan Li, Yijing Zhu, Hang Ju and Guozhu Ding
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Students in both question-chain groups earned significantly higher course grades than the free-form control group

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Xiuyu Lin 2026: groups were assigned but students were analysed as independent · Xiuyu Lin 2026 (2): groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` Academic achievement differed significantly among groups (F = 3.807, p = .035), with the control group scoring lower than both chain groups. [→ Xiuyu Lin 2026](#xiuyu-lin-2026)
`q2 i?` The two chain groups did not differ in achievement (mean difference = 0.375, p = .808). [→ Xiuyu Lin 2026 (2)](#xiuyu-lin-2026-2)

## Evidence

### Xiuyu Lin 2026

Xiuyu Lin, Shan Li, Yijing Zhu, Hang Ju and Guozhu Ding. (2026). Effects of question-chain prompting on self-regulated learning, metacognition, and achievement in a generative AI environment. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-026-00632-7

`q2 · i?` · `causal · r2`

One-way ANOVA on course grades (script writing and production design, double-rated by two instructors) for 83 undergraduates. Post hoc: control vs Exp. 1 mean difference = -3.833, p = .015; control vs Exp. 2 mean difference = -3.458, p = .043.

> "The control group obtained a mean score of 86.67 (SD = 2.915), whereas Experimental Group 1 and Experimental Group 2 obtained mean scores of 90.50 (SD = 3.705) and 90.13 (SD = 3.182), respectively."

### Xiuyu Lin 2026 (2)

Xiuyu Lin, Shan Li, Yijing Zhu, Hang Ju and Guozhu Ding. (2026). Effects of question-chain prompting on self-regulated learning, metacognition, and achievement in a generative AI environment. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-026-00632-7

`q2 · i?` · `causal · r1`

LSD post hoc comparison of the two chain groups' grades (Table 6): mean difference = 0.375, p = .808; equivalence was not tested.

> "The difference between Experimental Group 1 and Experimental Group 2 was not significant (mean difference = 0.375, p = .808)."

## Discussion
Problems in the article itself, found on checking this page against it: The printed achievement ANOVA (F = 3.807, p = .035) does not fit 83 students (df 2, 80 gives p = .026); it fits about 30 graded units (df 2, 27), so grades were probably analysed per film group. The SDs printed for regulation of cognition (0.07-0.10) cannot be SDs given F = 3.323 and are probably standard errors.

## Related Claims

- [Across the reviewed corpus, explanation-first and solution-withholding designs, graduated hints, and test- and rubric-grounded assessment are consistently associated with more positive reported outcomes than unconstrained chat interfaces](genai-design-patterns-outcome-valence.md) — the general claim this finding bears on, with the studies behind it
- [GenAI logs of both question-chain groups contained more learning-strategy and learning-monitoring behaviors than a free-form questioning group's, and the mix of the two differed significantly across groups](question-chain-increases-srl-behaviors-genai-logs.md) — related
- [Question-chain groups rated their own knowledge of cognition significantly higher than the control group did, with no significant difference between the two chain forms](question-chain-knowledge-of-cognition.md) — related
- [Question-chain groups rated their own regulation of cognition significantly higher than the control group did, with no significant difference between the two chain forms](question-chain-regulation-of-cognition.md) — related
