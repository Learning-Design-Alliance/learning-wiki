---
type: claim
title: Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associated with shorter response time
description: Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associate...
id: flaw-counts-nbme-response-time-difficulty
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: gundam-rohit-2026
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: gundam-rohit-2026-2
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associated with shorter response time

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The 14-rule count and composite were not associated with response time (−1.5 seconds per flaw, P=0.55; any flaw, −0.6 seconds, P=0.84), and the count's association with lower difficulty (−0.056 per flaw, P=0.04) did not persist after adjustment for option length (P=0.20). [→ Gundam Rohit 2026](#gundam-rohit-2026)
`q2 i?` A post-hoc 4-rule cueing count was associated with shorter response time (−6.9 seconds; 95% CI, −11.8 to −2.0; q=0.012), and absolute terms and word repetition were associated with faster responses while the longest-option cue was not. [→ Gundam Rohit 2026 (2)](#gundam-rohit-2026-2)

## Evidence

### Gundam Rohit 2026

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q2 · i?` · `associational · r2`

Regression of NBME difficulty and response time on flaw indicators among 667 retired USMLE items, adjusted for examination step, item type, and stem length with heteroskedasticity-consistent standard errors. The article reports no association with response time and a difficulty association that "did not persist after adjustment for option length".

> "the prespecified 14-rule count and composite were not associated with response time (−1.5 seconds per flaw, P=0.55; any flaw, −0.6 seconds, P=0.84), and the count's association with lower difficulty, meaning easier items (−0.056 per flaw, P=0.04), did not persist after adjustment for option length (P=0.20)"

### Gundam Rohit 2026 (2)

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q2 · i?` · `associational · r2`

Post-hoc regression on the same 667 NBME items using a 4-rule cueing count. The article reports an association with "shorter response time (−6.9 seconds; 95% CI, −11.8 to −2.0; q=0.012)" and faster responses for absolute terms and word repetition but not the longest-option cue.

> "A post-hoc 4-rule cueing count was associated with shorter response time (−6.9 seconds; 95% CI, −11.8 to −2.0; q=0.012). Absolute terms (n=21) and word repetition (n=51) were associated with faster responses (−14.3 and −10.4 seconds); the longest-option cue (n=20) was not"

## Discussion


## Related Claims
- [Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap](llm-mcq-plain-prompt-flaw-prevalence-vs-nbme.md) — related
- [Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%](template-example-letter-causes-position-a-bias.md) — related
- [The rule-based detector agrees substantially with human labels on flaws with unambiguous surface forms (κ=0.63–0.93) and with independent readers on the presence of the 3 most frequently flagged cues (κ=0.90–0.94), but only fair or poorly on other rules](rule-based-flaw-detector-validation-agreement.md) — related
- [Two-distractor MCQs contain fewer item-writing flaws and more frequently have all distractors functional compared with three-distractor MCQs](two-distractor-items-fewer-flaws-more-functional.md) — related
- [Several MCQ item-writing flaws are identifiable programmatically without a human evaluator](programmatic-mcq-flaw-checks.md) — a broader claim this one bears on
