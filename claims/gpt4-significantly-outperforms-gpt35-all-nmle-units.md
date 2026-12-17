---
type: claim
title: "GPT-4's accuracy was significantly higher than GPT-3.5's in all four NMLE units (2018-2024)"
description: "GPT-4's accuracy was significantly higher than GPT-3.5's in all four NMLE units (2018-2024)"
id: gpt4-significantly-outperforms-gpt35-all-nmle-units
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-05
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: diao-y-2025
    resource: "https://doi.org/10.2196/77978"
    title: "Diao Y, Wu M, Xu J, Pan Y. (2025). Multiple Large Language Models’ Performance on the Chinese Medical Licensing Examination: Quantitative Comparative Study. JMIR Human Factors. https://doi.org/10.2196/77978"
    author: Diao Y, Wu M, Xu J, Pan Y.
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: diao-y-2025-2
    resource: "https://doi.org/10.2196/77978"
    title: "Diao Y, Wu M, Xu J, Pan Y. (2025). Multiple Large Language Models’ Performance on the Chinese Medical Licensing Examination: Quantitative Comparative Study. JMIR Human Factors. https://doi.org/10.2196/77978"
    author: Diao Y, Wu M, Xu J, Pan Y.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# GPT-4's accuracy was significantly higher than GPT-3.5's in all four NMLE units (2018-2024)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` GPT-4 outperformed GPT-3.5 comprehensively in all units and years of the Chinese NMLE, with statistically significant chi-square differences in each unit. [→ Diao Y 2025](#diao-y-2025)

## Evidence

### Diao Y 2025

Diao Y, Wu M, Xu J, Pan Y. (2025). Multiple Large Language Models’ Performance on the Chinese Medical Licensing Examination: Quantitative Comparative Study. JMIR Human Factors. https://doi.org/10.2196/77978

`q2 · i?` · `design · r2`

Chi-square test on correct and incorrect answers across all 4200 NMLE questions (2018-2024), comparing GPT-4 against GPT-3.5 per unit. GPT-4's average accuracies (66.57%, 69.05%, 71.71%, 80.67%) exceeded GPT-3.5's (61.24%, 58.67%, 56.86%, 66.38%); "GPT-4’s accuracy was significantly higher than that of GPT-3.5 in all units."

> "The results showed that GPT-4’s accuracy was significantly higher than that of GPT-3.5 in all units (unit 1: χ²₁=12.4, df=1; P<.001, unit 2: χ²₁=15.7, df=1; P<.001, unit 3: χ²₁=19.0, df=1; P<.001, and unit 4: χ²₁=23.1, df=1; P<.001)"

### Diao Y 2025 (2)

Diao Y, Wu M, Xu J, Pan Y. (2025). Multiple Large Language Models’ Performance on the Chinese Medical Licensing Examination: Quantitative Comparative Study. JMIR Human Factors. https://doi.org/10.2196/77978

`q2 · i?` · `design · r2`

Unit-level chi-square tests on each unit's questions; GPT-3.5's relative advantage in unit 4 was weaker (χ²₁=4.2, P=.04), while "GPT-4 had a clear and statistically significant edge" in unit 3 and unit 4.

> "GPT-4 had a clear and statistically significant edge in both unit 3 (χ²₁=27.6, df=1; P<.001) and unit 4 (χ²₁=19.9, df=1; P<.001)"

## Discussion


## Related Claims
- [GPT-4 and DeepSeek performed comparably on the NMLE, and both far exceeded GPT-3.5](gpt4-and-deepseek-comparable-both-beat-gpt35.md) — a broader claim this one bears on
- [GPT-4 performed comparably to average human NMLE examinees, DeepSeek slightly exceeded them, and no tested LLM reached the top-10% human threshold](llm-nmle-performance-versus-human-examinees.md) — related
- [GPT-4o achieves significantly higher overall accuracy than GPT-4 and GPT-3.5 on the 2020 and 2021 Chinese NMLE](gpt4o-highest-accuracy-chinese-nmle.md) — related
- [DeepSeek performance does not differ significantly across the four NMLE units for either model](deepseek-nmle-no-unit-differences.md) — related
