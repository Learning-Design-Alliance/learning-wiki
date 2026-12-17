---
type: claim
title: "Claude Fable 5 showed mean overall accuracy of 70.3% with refusals counted incorrect, versus 99.0% accuracy excluding refusals and a 29.0% mean refusal rate"
description: "Claude Fable 5 showed mean overall accuracy of 70.3% with refusals counted incorrect, versus 99.0% accuracy excluding refusals and a 29.0% mean refusal rate"
id: fable5-overall-accuracy-versus-accuracy-excluding-refusals
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: sato-hiroyasu-2026
    resource: "https://doi.org/10.3352/jeehp.2026.23.29"
    title: "Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29"
    author: Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Claude Fable 5 showed mean overall accuracy of 70.3% with refusals counted incorrect, versus 99.0% accuracy excluding refusals and a 29.0% mean refusal rate

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across 3 runs, Claude Fable 5 had a mean refusal rate of 29.0% and a mean accuracy excluding refusals of 99.0%, while its overall accuracy with refusals counted as incorrect was 70.3%. [→ Sato Hiroyasu 2026](#sato-hiroyasu-2026)

## Evidence

### Sato Hiroyasu 2026

Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29

`q2 · i?` · `design · r2`

Descriptive 3-run API benchmark of Claude Fable 5 on all 345 JNLEP items, with refusals counted as incorrect for overall accuracy (mean 70.3%). The model showed "a mean refusal rate of 29.0% and a mean accuracy excluding refusals of 99.0%".

> "Across the 3 runs, Fable 5 had a mean refusal rate of 29.0% and a mean accuracy excluding refusals of 99.0%."

## Discussion


## Related Claims
- [Claude Fable 5 subject-wise overall accuracy was low in Biology, Pharmacology, Pharmaceutics, and Hygiene while its accuracy excluding refusals ranged from 95.1% to 100.0%](fable5-subject-wise-accuracy-contrast.md) — related
- [Refusal rates of Claude Fable 5 were strongly subject-dependent, highest in Biology (90.0%) and Pharmacology (69.2%) and lowest in Practice (2.5%)](fable5-refusal-rates-subject-dependent.md) — related
- [Refusals by Claude Fable 5 were predominantly item-consistent across 3 runs, with 93 of 345 items refused in all runs and 14 items varying](fable5-refusal-consistency-across-runs.md) — related
- [All 300 refusal responses from Claude Fable 5 were assigned to the bio category](fable5-refusals-all-bio-category.md) — related
