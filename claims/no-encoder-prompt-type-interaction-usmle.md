---
type: claim
title: No statistically significant interaction between encoders and question prompt type, with substantial-to-nearly-perfect physician interrater agreement
description: No statistically significant interaction between encoders and question prompt type, with substantial-to-nearly-perfect physician interrater agreement
id: no-encoder-prompt-type-interaction-usmle
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2023
sources:
  - id: kung-th-2023
    title: Kung TH 2023
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: kung-th-2023-2
    title: Kung TH 2023 (2)
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# No statistically significant interaction between encoders and question prompt type, with substantial-to-nearly-perfect physician interrater agreement

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r2`, 1 design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Kung TH 2023: no comparison group (read from the study by two models, 2026-12-13)

## Subclaims
`q2 i?` Ordinary 2-way ANOVA found no statistically significant interactions between encoders and question prompt type, whether encoders were analyzed as individuals (n = 8) or expertise groups (n = 4). [→ Kung TH 2023](#kung-th-2023)
`q2 i?` Physician interrater agreement was substantial for OE prompts (κ range 0.74 to 0.81) and nearly perfect for MC prompts (κ >0.9). [→ Kung TH 2023 (2)](#kung-th-2023-2)

## Evidence

### Kung TH 2023

Kung TH, Cheatham M, Medenilla A, Sillos C, De Leon L, Elepaño C, et al. (2023) Performance of ChatGPT on USMLE: Potential for AI-assisted medical education using large language models. PLOS Digit Health 2(2): e0000198. https://doi.org/10.1371/journal.pdig.0000198

`q2 · i?` · `causal · r2`

Post hoc ordinary 2-way ANOVA of AI response accuracy evaluated systematic covariation between the 8 inputters (also grouped as physician, medical student, nurse, or nonmedical generalist) and prompt type. "no statistically significant interactions" were found; inter-individual variation dominated but was insignificant relative to residual error.

> "At the encoding stage, there were no statistically significant interactions between encoders and question prompt type, regardless of whether encoders were analyzed as individuals or when grouped by level of medical expertise (S3 Data)."

### Kung TH 2023 (2)

Kung TH, Cheatham M, Medenilla A, Sillos C, De Leon L, Elepaño C, et al. (2023) Performance of ChatGPT on USMLE: Potential for AI-assisted medical education using large language models. PLOS Digit Health 2(2): e0000198. https://doi.org/10.1371/journal.pdig.0000198

`q2 · i?` · `design · r2`

Interrater agreement between two blinded physician adjudicators was computed with the Cohen kappa statistic for OE and MC questions. Agreement was "substantial for OE prompts" (κ 0.74–0.81) and "nearly perfect for MC prompts" (κ >0.9).

> "physician agreement was substantial for OE prompts (κ range from 0.74 to 0.81) and nearly perfect for MC prompts (κ >0.9) (S4 Data)."

## Discussion


## Related Claims
- [The scenario-based assessment showed high inter-rater reliability between the two interviewer raters (weighted kappa 0.88)](scenario-assessment-inter-rater-reliability-kappa-088.md) — related
- [GPT-4 achieved almost perfect inter-rater reliability with faculty after three iterations of rubric engineering on three of four medical school OEQ questions](gpt4-almost-perfect-irr-after-rubric-engineering.md) — related
- [Rubric-based assessment showed substantial to almost-perfect inter-rater reliability across all three time points](rubric-interrater-reliability-visualization-assessment.md) — related
- [The checklist assessment showed strong interrater reliability, contributing validation evidence](checklist-interrater-reliability-kappa-0875.md) — related
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [Model choice, prompting configuration, and rubric component all significantly affect LLM-human agreement, with significant interactions](mixed-effects-model-significant-main-and-interaction-effects.md) — reports the opposite
- [Human inter-rater agreement for FRISCO essay scoring was reliable, with mean kappa 0.78–0.84 and percentage of agreement above 75% in all six dimensions](frisco-rater-agreement-reliable.md) — related
- [Both LLMs showed high interrater reliability on orthopedic MCQs (ChatGPT κ=0.81; DeepSeek κ=0.78)](llm-interrater-reliability-orthopedic-mcqs-kappa.md) — related
