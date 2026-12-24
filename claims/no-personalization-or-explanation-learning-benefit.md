---
type: claim
title: Adding personalized LLM explanations to generic ones showed no learning benefit, and explaining the correct answer did not reliably outperform showing the correct answer
description: Adding personalized LLM explanations to generic ones showed no learning benefit, and explaining the correct answer did not reliably outperform showing the correct answer
id: no-personalization-or-explanation-learning-benefit
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: asher-2026
    resource: "https://github.com/the-oak-lab/scaffolded-error-correction"
    title: "Asher, M. W., Cao, M., & Carvalho, P. F. (2026). Turning Errors into Successes: Designing LLM Tutoring Around Scaffolded Error Correction. https://github.com/the-oak-lab/scaffolded-error-correction"
    author: "Asher, M. W., Cao, M., & Carvalho, P. F."
    q: 3
    i: "?"
    kind: causal
    rigour: 3
  - id: asher-2026-2
    resource: "https://github.com/the-oak-lab/scaffolded-error-correction"
    title: "Asher, M. W., Cao, M., & Carvalho, P. F. (2026). Turning Errors into Successes: Designing LLM Tutoring Around Scaffolded Error Correction. https://github.com/the-oak-lab/scaffolded-error-correction"
    author: "Asher, M. W., Cao, M., & Carvalho, P. F."
    q: 3
    i: "?"
    kind: causal
    rigour: 3
---

# Adding personalized LLM explanations to generic ones showed no learning benefit, and explaining the correct answer did not reliably outperform showing the correct answer

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r3` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` The Explanation contrast (correct answer vs. the three explanation conditions) was not significant on any of the three posttest measures. [→ Asher 2026](#asher-2026)
`q3 i?` The Personalization contrast (personalized vs. generic explanation) was not significant for any performance outcome. [→ Asher 2026 (2)](#asher-2026-2)

## Evidence

### Asher 2026

Asher, M. W., Cao, M., & Carvalho, P. F. (2026). Turning Errors into Successes: Designing LLM Tutoring Around Scaffolded Error Correction. https://github.com/the-oak-lab/scaffolded-error-correction

`q3 · i?` · `causal · r3`

Preregistered regression analyses (N = 400) with planned orthogonal contrasts: the explanation-versus-correct-answer contrast was "not significant" on all three posttest outcomes; equivalence was not tested.

> "Our hypothesis that explaining the correct answer would help beyond stating it (H3) was not supported. The Explanation contrast was not significant on the practice-aligned questions, t(392) = 1.68, p = .094, the pretest-aligned question, t(392) = -0.52, p = .603, or the challenge question, t(392) = -1.33, p = .185."

### Asher 2026 (2)

Asher, M. W., Cao, M., & Carvalho, P. F. (2026). Turning Errors into Successes: Designing LLM Tutoring Around Scaffolded Error Correction. https://github.com/the-oak-lab/scaffolded-error-correction

`q3 · i?` · `causal · r3`

Same preregistered regression analyses: the contrast of LLM-personalized error explanations against pre-written generic explanations was "not significant for any performance outcome, ps ≥ .261".

> "The Personalization contrast, which compared personalized explanations with explanatory feedback, was also not significant for any performance outcome, ps ≥ .261."

## Discussion


## Related Claims
- [Pipeline-generated LLM explanations of an ILP-learned active learning strategy do not improve human task performance over self-learning in any of three domains](llm-pipeline-explanations-no-advantage-over-self-learning.md) — related
- [Concise expert-written explanations significantly outperform both self-learning and pipeline-generated explanations among high-baseline learners](expert-explanations-benefit-high-baseline-learners.md) — related
- [Adding diagram application explanations to practice showed no additive learning benefits over diagram interaction alone](diagram-application-explanations-no-additive-benefit.md) — related
- [Order of exploration and instruction did not affect procedural knowledge](procedural-knowledge-unaffected-by-order.md) — related
- [Explaining one's own potentially incorrect ideas can reduce learning, while explaining known-correct content supports it](explaining-own-incorrect-ideas-reduces-learning.md) — related
