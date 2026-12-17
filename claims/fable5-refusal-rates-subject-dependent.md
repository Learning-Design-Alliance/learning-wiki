---
type: claim
title: "Refusal rates of Claude Fable 5 were strongly subject-dependent, highest in Biology (90.0%) and Pharmacology (69.2%) and lowest in Practice (2.5%)"
description: "Refusal rates of Claude Fable 5 were strongly subject-dependent, highest in Biology (90.0%) and Pharmacology (69.2%) and lowest in Practice (2.5%)"
id: fable5-refusal-rates-subject-dependent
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

# Refusal rates of Claude Fable 5 were strongly subject-dependent, highest in Biology (90.0%) and Pharmacology (69.2%) and lowest in Practice (2.5%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Mean refusal rates of Claude Fable 5, averaged across 3 runs, differed sharply by JNLEP subject, from 90.0% in Biology down to 2.5% in Practice. [→ Sato Hiroyasu 2026](#sato-hiroyasu-2026)

## Evidence

### Sato Hiroyasu 2026

Sato Hiroyasu, Ogasawara Katsuhiko, Sakurai Hidehiko. (2026). Refusal-aware evaluation of frontier AI models available in June 2026 using the Japanese National License Examination for Pharmacists: a comparative study. J Educ Eval Health Prof, 23:29. https://doi.org/10.3352/jeehp.2026.23.29

`q2 · i?` · `design · r2`

Subject-wise refusal rates for Fable 5, averaged across 3 runs, from the 345-item benchmark and plotted in Fig. 1B: refusals were "most frequent in Biology (90.0%)", followed by Pharmacology (69.2%), and lowest in Practice (2.5%).

> "Refusals were most frequent in Biology (90.0%), followed by Pharmacology (69.2%), Pharmaceutics (49.2%), Hygiene (42.5%), and Chemistry (33.3%). Refusal rates were lower in Pathophysiology (14.2%), Physics (10.0%), Regulations (3.3%), and Practice (2.5%) (Fig. 1B)."

## Discussion


## Related Claims
- [Claude Fable 5 showed mean overall accuracy of 70.3% with refusals counted incorrect, versus 99.0% accuracy excluding refusals and a 29.0% mean refusal rate](fable5-overall-accuracy-versus-accuracy-excluding-refusals.md) — related
- [Claude Fable 5 subject-wise overall accuracy was low in Biology, Pharmacology, Pharmaceutics, and Hygiene while its accuracy excluding refusals ranged from 95.1% to 100.0%](fable5-subject-wise-accuracy-contrast.md) — related
- [Refusals by Claude Fable 5 were predominantly item-consistent across 3 runs, with 93 of 345 items refused in all runs and 14 items varying](fable5-refusal-consistency-across-runs.md) — related
- [All 300 refusal responses from Claude Fable 5 were assigned to the bio category](fable5-refusals-all-bio-category.md) — related
