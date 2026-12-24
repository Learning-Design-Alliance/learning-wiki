---
type: claim
title: "Students asked for future-self explanations by an AI chatbot finished a concept task faster than with a standard chatbot and gave the lowest ratings of their own understanding, though their graded understanding was not significantly higher"
description: "Students asked for future-self explanations by an AI chatbot finished a concept task faster than with a standard chatbot and gave the lowest ratings of their own understanding, though their graded understanding was not significantly higher"
id: future-self-explanations-calibrated-underconfidence
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
sources:
  - id: elena-eleftheriou-2026
    resource: "https://doi.org/10.1145/3808045.3808055"
    title: Elena Eleftheriou 2026
    q: 3
    i: 3
    kind: causal
    rigour: 1
  - id: elena-eleftheriou-2026-2
    resource: "https://doi.org/10.1145/3808045.3808055"
    title: Elena Eleftheriou 2026 (2)
    q: 3
    i: "?"
    kind: causal
    rigour: "?"
---

# Students asked for future-self explanations by an AI chatbot finished a concept task faster than with a standard chatbot and gave the lowest ratings of their own understanding, though their graded understanding was not significantly higher

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q3` · `i3` large
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` Condition A (future-self explanations) participants completed Task 1, a concept explanation task, significantly faster than the standard-chatbot baseline (d = 0.85, p = 0.030), although the overall difference among the four conditions was not significant (p = 0.068). [→ Elena Eleftheriou 2026](#elena-eleftheriou-2026)
`q3 i?` Condition A had the lowest mean self-rating of understanding (4.32 of 5) with a mean graded score of 2.36 of 3, which the authors read as the most calibrated understanding; its graded score was not significantly above the baseline (p = 0.073). [→ Elena Eleftheriou 2026 (2)](#elena-eleftheriou-2026-2)

## Evidence

### Elena Eleftheriou 2026

Elena Eleftheriou, George Pallis, and Marios Constantinides. 2026. Confidence Without Competence in AI-Assisted Knowledge Work. CHIWORK '26. [doi:10.1145/3808045.3808055](https://doi.org/10.1145/3808045.3808055)

`q3 · i3` · `causal · r1`

Between-subjects experiment, Task 1 planned comparison vs Baseline: "participants completing Task 1 significantly faster than the baseline (𝑑= 0.85,𝑝= 0.030)", a large effect size of d = 0.85, Bonferroni-corrected.

> "Condition A (Future-Self Explanations) acted as a model of efficiency for theoretical learning, with participants completing Task 1 significantly faster than the baseline (𝑑= 0.85,𝑝= 0.030)"

### Elena Eleftheriou 2026 (2)

Elena Eleftheriou, George Pallis, and Marios Constantinides. 2026. Confidence Without Competence in AI-Assisted Knowledge Work. CHIWORK '26. [doi:10.1145/3808045.3808055](https://doi.org/10.1145/3808045.3808055)

`q3 · i?` · `causal · r?`

Between-subjects experiment, Task 1 questionnaire and graded scores: Condition A showed an underconfidence effect, with "the lowest self-rating among all experimental conditions" yet high actual performance; the authors call this the most calibrated understanding. Calibration itself was not tested: the reading rests on condition means, and the graded score did not differ significantly from the baseline after correction (d = 0.74, p = 0.073).

> "participants rated their own understanding at just𝑀= 4.32(on a 5-point scale) (Figure 9), which is the lowest self-rating among all experimental conditions, even though their actual test performance was quite high (𝑀= 2.36on a 3-point scale)"

## Discussion
Problems in the article itself, found on checking this page against it: Table 4 prints the same t, p and d for the understanding questionnaire as Table 3 prints for graded understanding (conditions A and C, both tasks), so the test of self-rated understanding cannot be told apart from the graded one.

## Related Claims
- [A standard single-agent LLM baseline produces high perceived understanding despite the lowest objective learning (an overconfidence effect)](baseline-llm-overconfidence-misalignment.md) — related
- [Most preservice teachers were overconfident in the completeness of their fraction comparison explanations at both first draft and revision](pst-overconfidence-fraction-explanation-calibration.md) — related
- [Bias scores did not improve over the school year, but school year level mattered: year 1 students became less overconfident while year 3 students improved their underconfidence](bias-no-change-year-level-effects.md) — related
