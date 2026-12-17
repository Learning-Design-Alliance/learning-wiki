---
type: claim
title: A research-grounded prompt revision improved scores for 10 of 11 models, with gains of 6.6 to 16.2 percentage points
description: A research-grounded prompt revision improved scores for 10 of 11 models, with gains of 6.6 to 16.2 percentage points
id: prompt-revision-improves-tutoring-scores-ten-of-eleven
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: h-chad-lane-2026
    resource: "https://doi.org/10.48550/arXiv.2607.05571"
    title: "H. Chad Lane, Bryson Kageler. (2026). CSTutorBench: Benchmarking Small Language Models as Tutors for Block-Based Programming. SLM4ED'26: The 1st Workshop of Small Language Models for Education. https://github.com/InviteInstitute/CSTutorBench [doi:10.48550/arXiv.2607.05571](https://doi.org/10.48550/arXiv.2607.05571)"
    author: H. Chad Lane, Bryson Kageler
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A research-grounded prompt revision improved scores for 10 of 11 models, with gains of 6.6 to 16.2 percentage points

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Moving from the initial prompt (Trial 1) to the revised prompt (Trial 2) improved 10 of 11 models by 6.6–16.2 percentage points (mean 11.2); qwen3-coder:30b was the sole exception, decreasing by 1.5 points. [→ H. Chad Lane 2026](#h-chad-lane-2026)

## Evidence

### H. Chad Lane 2026

H. Chad Lane, Bryson Kageler. (2026). CSTutorBench: Benchmarking Small Language Models as Tutors for Block-Based Programming. SLM4ED'26: The 1st Workshop of Small Language Models for Education. https://github.com/InviteInstitute/CSTutorBench [doi:10.48550/arXiv.2607.05571](https://doi.org/10.48550/arXiv.2607.05571)

`q2 · i?` · `design · r2`

Trial 1 vs. Trial 2 comparison of overall scores for 11 models on the same 17 benchmark questions. The revision primarily improved the type-specific criteria along with tone, formatting, and targetedness, while accuracy, actionability, and vocabulary saw minimal change. No effect sizes are printed.

> "10 of 11 models improved from Trial 1 to Trial 2, with gains ranging from 6.6 to 16.2 percentage points (mean: 11.2); qwen3-coder:30b was the sole exception, decreasing by 1.5 points."

## Discussion


## Related Claims
- [Current LLMs fall short of human experts in predicting classroom intervention outcomes](llms-below-expert-outcome-prediction.md) — related
- [Model family and instruction-tuning approach appear better predictors of tutoring quality than parameter count alone](model-family-beats-parameter-count-for-tutoring-quality.md) — related
- [Revising the feedback prompt toward essay-grounded guidance was associated with more specific feedback in an observational before–after comparison](prompt-revision-increased-feedback-specificity.md) — related
