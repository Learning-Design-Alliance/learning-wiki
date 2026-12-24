---
type: claim
title: "In one benchmark task, AI agents that looked similarly active differed in whether their work reached the course: GPT-5.5 revised the assigned slide deck to target the diagnosed weaknesses, GLM-5.1 left the deck unchanged, and Gemini-3.1-Pro missed required numeric or visual evidence"
description: "In one benchmark task, AI agents that looked similarly active differed in whether their work reached the course: GPT-5.5 revised the assigned slide deck to target the diagnosed weaknesses, GLM-5.1 left the deck unchanged, and Gemini-3.1-Pro missed required numeric or visual evidence"
id: mm04-workflow-boundary-failures
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: zixin-chen-2026
    resource: "https://doi.org/10.48550/arxiv.2605.14322"
    title: "Zixin Chen, Peng Liu, Rui Sheng, Haobo Li, Jianhong Tu, Xiaodong Deng, Kashun Shum, Dayiheng Liu, Huamin Qu. (2026). Are Agents Ready to Teach? A Multi-Stage Benchmark for Real-World Teaching Workflows. Preprint. https://arxiv.org/abs/2605.14322 [doi:10.48550/arxiv.2605.14322](https://doi.org/10.48550/arxiv.2605.14322)"
    author: Zixin Chen, Peng Liu, Rui Sheng, Haobo Li, Jianhong Tu, Xiaodong Deng, Kashun Shum, Dayiheng Liu, Huamin Qu
    q: 1
    i: "?"
    kind: design
    rigour: "?"
---

# In one benchmark task, AI agents that looked similarly active differed in whether their work reached the course: GPT-5.5 revised the assigned slide deck to target the diagnosed weaknesses, GLM-5.1 left the deck unchanged, and Gemini-3.1-Pro missed required numeric or visual evidence

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r?` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` Three selected runs of one task ended differently: GPT-5.5 carried the diagnosed weaknesses through to the slides, quiz and messages, GLM-5.1 produced plausible material without changing the assigned deck, and Gemini-3.1-Pro edited the right deck but missed required numeric or visual evidence. [→ Zixin Chen 2026](#zixin-chen-2026)

## Evidence

### Zixin Chen 2026

Zixin Chen, Peng Liu, Rui Sheng, Haobo Li, Jianhong Tu, Xiaodong Deng, Kashun Shum, Dayiheng Liu, Huamin Qu. (2026). Are Agents Ready to Teach? A Multi-Stage Benchmark for Real-World Teaching Workflows. Preprint. https://arxiv.org/abs/2605.14322 [doi:10.48550/arxiv.2605.14322](https://doi.org/10.48550/arxiv.2605.14322)

`q1 · i?` · `design · r?`

Case-study audit of the Stage 3 workflow MM-04, in which an ECON101 instructor requests supply–demand remediation from the Fall 2023 midterm and the existing Week 5 deck; four weak KCs must be recovered from 120 historical attempts. Checks at each step show where each run broke the chain from evidence to decision to action. The authors say the case illustrates failure modes, not how common they are, and all records are synthetic.

> "GPT-5.5 closes the loop: diagnosed weaknesses become visual slide remediation, the quiz targets the same concepts, and the messages refer to that completed intervention. GLM-5.1 crosses the content boundary but not the object-identity boundary: it produces plausible microeconomics material while leaving the assigned deck unchanged"

## Discussion


## Related Claims
- [Code-augmented interaction redistributes failures into protocol, execution, and mathematical layers, with Gemini 2.5 Pro failing mostly through protocol violations](executable-reasoning-failure-redistribution-layers.md) — related
- [The author reports that prompt phrasing and the specific foundational model had secondary impact on final material quality compared with the structure of the workflow itself.](workflow-architecture-outweighs-prompt-phrasing.md) — related
