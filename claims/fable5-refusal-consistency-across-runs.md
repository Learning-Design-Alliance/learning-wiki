---
type: claim
title: Refusals by Claude Fable 5 were predominantly item-consistent across 3 runs, with 93 of 345 items refused in all runs and 14 items varying
description: Refusals by Claude Fable 5 were predominantly item-consistent across 3 runs, with 93 of 345 items refused in all runs and 14 items varying
id: fable5-refusal-consistency-across-runs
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
    kind: associational
    rigour: 2
  - id: sato-hiroyasu-2026-2
    resource: "https://doi.org/10.3352/jeehp.2026.23.29"
    title: "Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29"
    author: Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Refusals by Claude Fable 5 were predominantly item-consistent across 3 runs, with 93 of 345 items refused in all runs and 14 items varying

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Of 345 JNLEP items, 238 were answered in all 3 runs without refusal and 93 were refused in all 3 runs by Claude Fable 5. [→ Sato Hiroyasu 2026](#sato-hiroyasu-2026)
`q2 i?` Refusal behavior varied across runs for 14 questions, refused once or twice out of 3 runs. [→ Sato Hiroyasu 2026 (2)](#sato-hiroyasu-2026-2)

## Evidence

### Sato Hiroyasu 2026

Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29

`q2 · i?` · `associational · r2`

Item-level refusal classification across 3 independent API runs for all 345 JNLEP items: "238 of 345 questions (69.0%) were answered in all 3 runs without a refusal, whereas 93 questions (27.0%) were refused in all 3 runs."

> "At the item level, 238 of 345 questions (69.0%) were answered in all 3 runs without a refusal, whereas 93 questions (27.0%) were refused in all 3 runs."

### Sato Hiroyasu 2026 (2)

Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29

`q2 · i?` · `design · r2`

Run-to-run refusal variability in the same 345-item, 3-run Fable 5 benchmark, shown in Fig. 1A: "Refusal behavior varied across runs for 14 questions: 7 questions (2.0%) were refused once, and 7 (2.0%) were refused twice (Fig. 1A)."

> "Refusal behavior varied across runs for 14 questions: 7 questions (2.0%) were refused once, and 7 (2.0%) were refused twice (Fig. 1A)."

## Discussion


## Related Claims
- [Claude Fable 5 showed mean overall accuracy of 70.3% with refusals counted incorrect, versus 99.0% accuracy excluding refusals and a 29.0% mean refusal rate](fable5-overall-accuracy-versus-accuracy-excluding-refusals.md) — related
- [Refusal rates of Claude Fable 5 were strongly subject-dependent, highest in Biology (90.0%) and Pharmacology (69.2%) and lowest in Practice (2.5%)](fable5-refusal-rates-subject-dependent.md) — related
- [All 300 refusal responses from Claude Fable 5 were assigned to the bio category](fable5-refusals-all-bio-category.md) — related
- [Claude Fable 5 subject-wise overall accuracy was low in Biology, Pharmacology, Pharmaceutics, and Hygiene while its accuracy excluding refusals ranged from 95.1% to 100.0%](fable5-subject-wise-accuracy-contrast.md) — related
