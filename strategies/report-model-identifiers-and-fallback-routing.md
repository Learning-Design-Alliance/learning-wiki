---
type: strategy
id: report-model-identifiers-and-fallback-routing
title: Benchmark studies should report exact model identifiers, inference settings, and whether fallback routing is enabled
description: "An implementation recommendation for AI benchmark studies: report exact model identifiers, inference settings, and whether fallback routing is enabled, because otherwise \"model identity and refusal rates may be obscur..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
sources:
  - id: sato-hiroyasu-2026
    resource: "https://doi.org/10.3352/jeehp.2026.23.29"
    title: "Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29"
    author: Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko
---

# Benchmark studies should report exact model identifiers, inference settings, and whether fallback routing is enabled

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (5 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
An implementation recommendation for AI benchmark studies: report exact model identifiers, inference settings, and whether fallback routing is enabled, because otherwise "model identity and refusal rates may be obscured". The study evaluated models through APIs with fallback disabled so that raw refusals were recorded rather than silently answered by a fallback model, and documented the platform, model snapshot, evaluation dates, and inference parameters in Supplement 1 to improve reproducibility.

## Design Implications

### Context
#### Requirements
- API-based evaluation with the platform, exact model identifier or snapshot, evaluation dates, and inference settings documented
- Fallback routing disabled or explicitly reported so refusals are attributed to the evaluated model
#### Constraints
- In supported consumer applications with fallback routing enabled, prompts flagged by safeguards may be automatically routed to a different model, making it appear the request was answered

### Target Learners
- researchers evaluating generative AI in health professions education

### Target Learning Goals
- transparent and reproducible AI benchmarking

## Claims

- [Claude Fable 5 showed mean overall accuracy of 70.3% with refusals counted incorrect, versus 99.0% accuracy excluding refusals and a 29.0% mean refusal rate](../claims/fable5-overall-accuracy-versus-accuracy-excluding-refusals.md) [+W]
- [Refusals by Claude Fable 5 were predominantly item-consistent across 3 runs, with 93 of 345 items refused in all runs and 14 items varying](../claims/fable5-refusal-consistency-across-runs.md) [+W]
- [Refusal rates of Claude Fable 5 were strongly subject-dependent, highest in Biology (90.0%) and Pharmacology (69.2%) and lowest in Practice (2.5%)](../claims/fable5-refusal-rates-subject-dependent.md) [+W]
- [All 300 refusal responses from Claude Fable 5 were assigned to the bio category](../claims/fable5-refusals-all-bio-category.md) [+W]
- [Claude Fable 5 subject-wise overall accuracy was low in Biology, Pharmacology, Pharmaceutics, and Hygiene while its accuracy excluding refusals ranged from 95.1% to 100.0%](../claims/fable5-subject-wise-accuracy-contrast.md) [+W]

## Related Strategies

- [Use pedagogical knowledge benchmarks to guide model selection and fine-tuning for educational AI, with ethical guardrails and human-in-the-loop deployment](pedagogy-benchmark-guided-model-selection-strategy.md)
- [Instructors should test leading AI tools regularly, benchmark assignments against them, and assess unaided student performance in person](instructor-ai-benchmarking-and-in-person-assessment.md)

## Examples
-

## Key Sources
- Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29
