---
type: claim
title: The rule-based detector agrees substantially with human labels on flaws with unambiguous surface forms (κ=0.63–0.93) and with independent readers on the presence of the 3 most frequently flagged cues (κ=0.90–0.94), but only fair or poorly on other rules
description: The rule-based detector agrees substantially with human labels on flaws with unambiguous surface forms (κ=0.63–0.93) and with independent readers on the presence of the 3 most frequently flagged cues (κ=0.90–0.94), bu...
id: rule-based-flaw-detector-validation-agreement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: gundam-rohit-2026
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 3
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

# The rule-based detector agrees substantially with human labels on flaws with unambiguous surface forms (κ=0.63–0.93) and with independent readers on the presence of the 3 most frequently flagged cues (κ=0.90–0.94), but only fair or poorly on other rules

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`–`q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` On 216 course items with external human labels, agreement was substantial for rules with unambiguous surface forms (κ=0.63–0.93) and fair or poor for the others, with a mean of 0.46 over the 10 mapped rules. [→ Gundam Rohit 2026](#gundam-rohit-2026)
`q3 i?` Two independent readers agreed with the detector's consensus at κ=0.94 for the longest-option key, 0.90 for word repetition, and 0.92 for absolute terms, with corpus-weighted precision of 0.85–0.95 and recall of 0.97–1.00. [→ Gundam Rohit 2026 (2)](#gundam-rohit-2026-2)

## Evidence

### Gundam Rohit 2026

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Detector validation against 3,737 human labels released with BenchMarker, using 216 course items as the test set. The article reports κ of "0.63–0.93" for unambiguous surface-form rules and a mean of 0.46 over the 10 mapped rules.

> "On the course items, agreement with external labels was substantial for rules with unambiguous surface forms (κ=0.63–0.93) and fair or poor for the other rules, with a mean of 0.46 over the 10 mapped rules"

### Gundam Rohit 2026 (2)

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q2 · i?` · `causal · r2`

Independent reader check (protocol amendment 7): 2 master's graduates each read 120 flag-enriched corpus items, answering one plain-language question per rule. The article reports detector–reader agreement at "κ=0.94 (0.87–1.00) for the longest-option key, 0.90 (0.81–0.98) for word repetition, and 0.92 (0.80–1.00) for absolute terms".

> "the 2 readers agreed with each other almost perfectly (κ, 0.96–0.98), and the detector agreed with their consensus at κ=0.94 (0.87–1.00) for the longest-option key, 0.90 (0.81–0.98) for word repetition, and 0.92 (0.80–1.00) for absolute terms"

## Discussion


## Related Claims
- [Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associated with shorter response time](flaw-counts-nbme-response-time-difficulty.md) — related
- [Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap](llm-mcq-plain-prompt-flaw-prevalence-vs-nbme.md) — related
- [No LLM judge tested reached the prespecified agreement with human labels on course items, and the best judge's agreement with physicians (κ=0.53–0.56 on differently defined composites) is preliminary, so physician review of content remains necessary](llm-judges-insufficient-agreement-physician-review-needed.md) — related
