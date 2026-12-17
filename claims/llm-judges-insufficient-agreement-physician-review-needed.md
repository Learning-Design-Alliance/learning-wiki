---
type: claim
title: "No LLM judge tested reached the prespecified agreement with human labels on course items, and the best judge's agreement with physicians (κ=0.53–0.56 on differently defined composites) is preliminary, so physician review of content remains necessary"
description: "No LLM judge tested reached the prespecified agreement with human labels on course items, and the best judge's agreement with physicians (κ=0.53–0.56 on differently defined composites) is preliminary, so physician rev..."
id: llm-judges-insufficient-agreement-physician-review-needed
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: gundam-rohit-2026
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: gundam-rohit-2026-2
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# No LLM judge tested reached the prespecified agreement with human labels on course items, and the best judge's agreement with physicians (κ=0.53–0.56 on differently defined composites) is preliminary, so physician review of content remains necessary

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On 216 course items, no judge's point estimate reached the prespecified κ=0.5 on any rule; the highest κ was 0.49 (0.34–0.64). [→ Gundam Rohit 2026](#gundam-rohit-2026)
`q2 i?` Two physicians found a content defect in 12%–13% of 100 corpus items with mutual agreement κ=0.59; the best LLM judge (Claude Fable 5.1) agreed with them at κ=0.53–0.56 on composites that differ in definition. [→ Gundam Rohit 2026 (2)](#gundam-rohit-2026-2)

## Evidence

### Gundam Rohit 2026

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q2 · i?` · `causal · r2`

Evaluation of 4 LLM judges applying BenchMarker's per-rule prompts to 216 course items at temperature 0. The article reports "no judge's point estimate reached the prespecified κ=0.5 on any rule" and the highest κ was 0.49 (0.34–0.64).

> "On the 216 course items, no judge's point estimate reached the prespecified κ=0.5 on any rule, although intervals for the best-performing rules included that value (Table 5); the highest κ was 0.49 (0.34–0.64)"

### Gundam Rohit 2026 (2)

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q2 · i?` · `causal · r2`

Rating study: 2 physicians, trained on a written guide and 20-item calibration set, independently rated 100 corpus items on 5 questions, blinded to model and detector output. The article reports defects in 13 and 12 items with "κ=0.59; 95% CI, 0.31–0.80".

> "Rater 1 found a content defect in 13 items and rater 2 in 12, with 8 items in common (κ=0.59; 95% CI, 0.31–0.80)"

## Discussion


## Related Claims
- [Human-LLM agreement remains low across constructs (κ = 0.000 to 0.419), with self-efficacy showing the best alignment and Prior KSAs none](human-llm-agreement-low-construct-varying.md) — related
- [The LLM-judge scoring pipeline for the two metrics aligns with human labels and human raters](llm-judge-pipeline-validated-against-human-raters.md) — reports the opposite
- [The cross-family LLM judge panel agrees with human domain experts on every judged axis, reaching the expert ceiling on answer-holding](educlaw-bench-judge-panel-human-validation.md) — reports the opposite
- [LLM-judge evaluation of tutoring sycophancy shows systematic self-judge blind spots and missed sycophancy even under judge consensus](llm-judge-reliability-tutoring-sycophancy.md) — related
- [Inserting 10 item-writing guidelines into the generation prompt halves the odds of a structural flaw (adjusted OR 0.50), reducing prevalence from 23.4% to 13.6%, but does not demonstrably improve content quality](prompt-guidelines-halve-item-writing-flaws.md) — related
- [The rule-based detector agrees substantially with human labels on flaws with unambiguous surface forms (κ=0.63–0.93) and with independent readers on the presence of the 3 most frequently flagged cues (κ=0.90–0.94), but only fair or poorly on other rules](rule-based-flaw-detector-validation-agreement.md) — related
- [Blind expert verification shows no overall preference for human over LLM qualitative coding when sources are judged symmetrically](blind-verification-no-overall-human-preference.md) — related
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — a broader claim this one bears on
