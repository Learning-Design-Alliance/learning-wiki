---
type: claim
title: "AI agreement with expert evaluators on time-based pass/fail is moderate for the bean drop exercise, lower than for peg transfer"
description: "AI agreement with expert evaluators on time-based pass/fail is moderate for the bean drop exercise, lower than for peg transfer"
id: ai-moderate-agreement-bean-drop-assessment
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-07
evidence_strength: weak
newest_evidence: 2022
source_checked: 2026-12-24
recheck_by: 2025
sources:
  - id: belmar-francisca-2022
    resource: "https://doi.org/10.1007/s00464-022-09576-1"
    title: "Belmar Francisca, Gaete María Inés, Escalona Gabriel, Carnier Martín, Durán Valentina, Villagrán Ignacio, Asbun Domenech, Cortés Matías, Neyem Andrés, Crovari Fernando, Alseidi Adnan, Varas Julián. (2022). Artificial intelligence in laparoscopic simulation: a promising future for large-scale automated evaluations. Surgical Endoscopy. https://doi.org/10.1007/s00464-022-09576-1"
    author: Belmar Francisca, Gaete María Inés, Escalona Gabriel, Carnier Martín, Durán Valentina, Villagrán Ignacio, Asbun Domenech, Cortés Matías, Neyem Andrés, Crovari Fernando, Alseidi Adnan, Varas Julián
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# AI agreement with expert evaluators on time-based pass/fail is moderate for the bean drop exercise, lower than for peg transfer

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2022 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For the bean drop exercise, AI assessments agreed with expert evaluators on 79.69% of test videos, with a Cohen's Kappa of 0.59 indicating moderate agreement with the gold standard. [→ Belmar Francisca 2022](#belmar-francisca-2022)

## Evidence

### Belmar Francisca 2022

Belmar Francisca, Gaete María Inés, Escalona Gabriel, Carnier Martín, Durán Valentina, Villagrán Ignacio, Asbun Domenech, Cortés Matías, Neyem Andrés, Crovari Fernando, Alseidi Adnan, Varas Julián. (2022). Artificial intelligence in laparoscopic simulation: a promising future for large-scale automated evaluations. Surgical Endoscopy. https://doi.org/10.1007/s00464-022-09576-1

`q2 · i?` · `design · r2`

Agreement analysis on 64 randomly selected bean drop test videos not used in training, comparing AI pass/fail categorizations against expert evaluators using Cohen's Kappa. Pass or fail rested on completion time only (under 24 seconds); dropped objects were not counted because the algorithm labelled them unreliably. The study reports "a 79.69% agreement" and kappa 0.59.

> "Meanwhile, for the bean drop, a 79.69% agreement with expert evaluators was observed, with a Cohen’s Kappa coefficient of 0.59, which means the algorithm has a moderate agreement with the current gold standard"

## Discussion


## Related Claims
- [An AI algorithm shows almost perfect agreement with expert evaluators in time-based pass/fail assessment of peg transfer laparoscopic simulation videos](ai-almost-perfect-agreement-peg-transfer-assessment.md) — related
- [An LLM-based AI Evaluator agrees with expert human raters on collaboration transcripts at a level similar to inter-expert agreement](llm-evaluator-agreement-matches-expert-raters.md) — related
- [NLP models in LA studies typically reach moderate agreement (mean Cohen's kappa 0.54) and mean accuracy 0.79, with deep learning models outperforming others in most studies from 2021 onward](nlp-la-performance-kappa-accuracy-benchmarks.md) — a broader claim this one bears on
- [Flashcard G-coefficient indicated almost perfect agreement (91%) in the quiz group but only moderate agreement (47%) in the study-quiz group](flashcard-g-coefficient-agreement.md) — related
