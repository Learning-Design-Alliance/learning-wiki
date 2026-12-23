---
type: claim
title: "The 2024 dispersion-based confidence filter retained 84.1% of exams, but repeatability was not sufficient evidence of scoring correctness"
description: "The 2024 dispersion-based confidence filter retained 84.1% of exams, but repeatability was not sufficient evidence of scoring correctness"
id: repeatability-not-evidence-of-correctness
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: gerd-kortemeyer-2026
    resource: "https://arxiv.org/abs/2611.35894"
    title: "Gerd Kortemeyer. (2026). What a difference two years make: AI-assisted scoring of a handwritten physics exam. arXiv. https://arxiv.org/abs/2611.35894"
    author: Gerd Kortemeyer
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# The 2024 dispersion-based confidence filter retained 84.1% of exams, but repeatability was not sufficient evidence of scoring correctness

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q1 i?` A repeated transcription error could produce a small score dispersion, so the 2024 whole-exam selection based on low standard deviation did not guarantee correct awards. [→ Gerd Kortemeyer 2026](#gerd-kortemeyer-2026)

## Evidence

### Gerd Kortemeyer 2026

Gerd Kortemeyer. (2026). What a difference two years make: AI-assisted scoring of a handwritten physics exam. arXiv. https://arxiv.org/abs/2611.35894

`q1 · i?` · `design · r2`

Analysis of the 2024 whole-exam confidence selection, which required a summed standard deviation below 10 points and an AI total above one point and "retained 212 of 252 exams, or 84.1%". The article concludes self-consistency does not establish correctness of individual awards.

> "As it turned out, a repeated error in the transcription could nevertheless yield a small score dispersion, so repeatability was not sufficient evidence of correctness."

## Discussion


## Related Claims
- [Psychometric measures can be used, without reference to ground truth, to iteratively improve an AI grading rubric by identifying outlier rubric items](psychometric-rubric-refinement-ai-grading.md) — related
- [Raising the answer-confidence threshold reduces the number of retained MCQs but substantially improves their quality](answer-confidence-threshold-trades-quantity-for-quality.md) — related
- [LLM handwriting recognition of scanned physics solutions is decent but not sufficiently reliable for grading real exam papers](llm-handwriting-recognition-unreliable-for-grading.md) — related
- [In the authors' practical test, vision-capable LLMs recognized handwritten examination letters with high accuracy, with Gemini 3 Flash best at about 98.84% (35 errors in 3009 letters)](vision-llm-letter-recognition-98-84-percent.md) — related
