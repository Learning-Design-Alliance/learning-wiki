---
type: claim
title: "Students randomly assigned to an AI instructional agent scored higher on an immediate post-test than students taught in person by a human teacher"
description: "Students randomly assigned to an AI instructional agent scored higher on an immediate post-test than students taught in person by a human teacher"
id: ai-agent-higher-posttest-scores-rct
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: fei-qin-2025
    resource: "https://doi.org/10.48550/arXiv.2505.22526"
    title: "Fei Qin, Zhanxin Hao, Jifan Yu, Zhiyuan Liu, Yu Zhang. (2025). AI instructional agent improves student's perceived learner control and learning outcome: Empirical evidence from a randomized controlled trial. arXiv. [doi:10.48550/arXiv.2505.22526](https://doi.org/10.48550/arXiv.2505.22526)"
    author: Fei Qin, Zhanxin Hao, Jifan Yu, Zhiyuan Liu, Yu Zhang
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Students randomly assigned to an AI instructional agent scored higher on an immediate post-test than students taught in person by a human teacher

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` The AI group outperformed the human teacher group on the proportion of post-test items correct (M difference = 0.128, p < .01); whether it also outperformed the MOOC group is unclear, because the article's text and its Table 2 disagree. [→ Fei Qin 2025](#fei-qin-2025)

## Evidence

### Fei Qin 2025

Fei Qin, Zhanxin Hao, Jifan Yu, Zhiyuan Liu, Yu Zhang. (2025). AI instructional agent improves student's perceived learner control and learning outcome: Empirical evidence from a randomized controlled trial. arXiv. [doi:10.48550/arXiv.2505.22526](https://doi.org/10.48550/arXiv.2505.22526)

`q3 · i?` · `causal · r2`

In the same RCT (n = 125 analyzed), post-test scores from 16 retained multiple-choice items were compared across the three conditions via ANOVA and Tukey HSD; the AI group scored significantly higher than the human teacher group. The text also reports a 0.112 advantage over the MOOC group, but Table 2 lists that same 0.112 as the MOOC group's advantage over the human teacher group and lists no AI-MOOC difference. The test was given right after the lesson. No effect size printed.

> "In addition, significant group differences were also found in post-test scores, F(2, 122) = 7.673, p < .01. Students in the AI group achieved significantly higher post-test scores than those in the human teacher group (M difference =
0.128, p < .01), and also outperformed the MOOC group (M difference = 0.112, p < .01)."

## Discussion
Problems in the article itself, found on checking this page against it: For post-test scores the text gives M difference = 0.112 (p < .01) as AI over MOOC, but Table 2 labels the same 0.112 "MOOC-human" beside "AI-human" 0.128. Both cannot be right; if the table is right, AI and MOOC differ by about 0.016 and only the human-teacher contrast stands. The conclusion claims an advantage over the MOOC group only for perceived control.

## Related Claims

- [Across 133 studies, mostly in higher education and with ChatGPT, learners who use a language model score higher on knowledge and skill outcomes than those who do not (g = 0.75), with widely varying results](qualification-moderators-role-duration.md) — the general claim this finding bears on, with the studies behind it
- [In an RCT, students taught by an AI instructional agent reported significantly higher perceived learner control than students taught by a human teacher or a MOOC with chatbot](ai-agent-higher-perceived-learner-control-rct.md) — related
- [AI agent students interacted more frequently with the system and completed the learning task in less time than the other groups](ai-agent-higher-interaction-shorter-duration.md) — related
