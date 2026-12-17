---
type: claim
title: "Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap"
description: "Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap"
id: llm-mcq-plain-prompt-flaw-prevalence-vs-nbme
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
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Under a plain prompt, 23.4% of 12,000 LLM-generated items had at least one structural flaw and none of the 6 format flaws appeared, while 17.3% of NBME 5-option items were flagged. [→ Gundam Rohit 2026](#gundam-rohit-2026)
`q3 i?` The longest-option cue accounted for about 80% of the percentage-point difference between LLM and NBME items; excluding that rule reduced the gap from 6.1 to 1.2 percentage points. [→ Gundam Rohit 2026 (2)](#gundam-rohit-2026-2)

## Evidence

### Gundam Rohit 2026

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Corpus-level prevalence analysis of 12,000 LLM-generated vignette items across 8 specialties, scored by a 14-rule detector. The article reports "23.4% (95% CI, 22.3%–24.5%) of items had at least 1 flaw" under the plain prompt, with no format flaws detected.

> "Under a single-best-answer prompt with a fixed 5-option template, the detector found none of the 6 format flaws in 12,000 items (Table 2). Cueing flaws persisted: under the plain prompt, a key of at least 4 words was more than 25% longer than every distractor in 10.9% of items, word repetition was flagged in 8.3%, and 23.4% (95% CI, 22.3%–24.5%) of items had at least 1 flaw"

### Gundam Rohit 2026 (2)

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Logistic regression comparing 12,000 LLM items with 525 NBME 5-option items on source. Excluding the longest-option rule reduced the flaw gap to "1.2 percentage points (16.2% vs. 15.0%)" and the OR to 1.09 (95% CI, 0.85–1.40); the composite difference did not persist after adjustment for option length.

> "The longest-option cue accounted for about 80% of the percentage-point difference between the sources: excluding that rule reduced the gap from 6.1 to 1.2 percentage points (16.2% vs. 15.0%) and the odds ratio (OR) from 1.46 (95% CI, 1.15–1.84) to 1.09 (95% CI, 0.85–1.40)"

## Discussion


## Related Claims
- [Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associated with shorter response time](flaw-counts-nbme-response-time-difficulty.md) — related
- [Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%](template-example-letter-causes-position-a-bias.md) — related
- [The rule-based detector agrees substantially with human labels on flaws with unambiguous surface forms (κ=0.63–0.93) and with independent readers on the presence of the 3 most frequently flagged cues (κ=0.90–0.94), but only fair or poorly on other rules](rule-based-flaw-detector-validation-agreement.md) — related
- [Several MCQ item-writing flaws are identifiable programmatically without a human evaluator](programmatic-mcq-flaw-checks.md) — a broader claim this one bears on
- [Inserting 10 item-writing guidelines into the generation prompt halves the odds of a structural flaw (adjusted OR 0.50), reducing prevalence from 23.4% to 13.6%, but does not demonstrably improve content quality](prompt-guidelines-halve-item-writing-flaws.md) — related
- [Two-distractor MCQs contain fewer item-writing flaws and more frequently have all distractors functional compared with three-distractor MCQs](two-distractor-items-fewer-flaws-more-functional.md) — related
- [7.7% of orthopedic MCQs produced completely false responses from both LLMs, suggesting item construction flaws](mcqs-failed-by-both-llms-suggest-item-flaws.md) — related
