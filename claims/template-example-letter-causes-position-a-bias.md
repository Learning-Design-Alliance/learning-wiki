---
type: claim
title: "Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%"
description: "Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%"
id: template-example-letter-causes-position-a-bias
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
  - id: gundam-rohit-2026-3
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Under the plain prompt whose template showed "answer": "A", 7 of 15 models placed the key at A in 61%–94% of items, while the 525 NBME 5-option items showed no departure from a uniform key distribution. [→ Gundam Rohit 2026](#gundam-rohit-2026)
`q3 i?` The pooled proportion of keys at A was 54% under the plain template, 23% under the neutral template, and 17% under the rotated template, attributing most of the excess to the example letter. [→ Gundam Rohit 2026 (2)](#gundam-rohit-2026-2)
`q3 i?` Alphabetical ordering of options did not remove the bias: under the guided prompt 43% of keys remained at A, and the key stayed at A in 37% of alphabetized items. [→ Gundam Rohit 2026 (3)](#gundam-rohit-2026-3)

## Evidence

### Gundam Rohit 2026

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Corpus-level key-position analysis of the main corpus (400 items per model×condition cell) against the NBME reference. The article reports 7 of 15 models placed the key at A in "61%–94% of items" under the plain prompt, while NBME keys were uniformly distributed.

> "The 525 5-option NBME items showed no departure from a uniform key distribution (χ2=4.8; P=0.31). Under the plain prompt, whose template showed "answer": "A", 7 of 15 models placed the key at A in 61%–94% of items"

### Gundam Rohit 2026 (2)

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Template arm (3,600 items: neutral template for 3,000, rotating example letter for 600) isolated the template's example answer field. The article reports the pooled proportion of keys at A fell from "54% under the plain template, 23% under the neutral template, and 17% under the rotated template".

> "The example letter accounted for most of the excess at A: the pooled proportion of keys at A was 54% under the plain template, 23% under the neutral template, and 17% under the rotated template"

### Gundam Rohit 2026 (3)

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Analysis of the guided-prompt corpus, in which the 10th guideline requested alphabetical option ordering. The article reports 82.1% of items had alphabetized options yet "the pooled proportion of keys at A was 43%", so ordering did not eliminate the bias.

> "Under the guided prompt, which requested alphabetical ordering, 82.1% of items had alphabetized options, and the pooled proportion of keys at A was 43% (Table 3); the key remained at A in 37% of the alphabetized items (and in 71% of the rest), so alphabetical ordering did not remove the bias"

## Discussion


## Related Claims
- [Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associated with shorter response time](flaw-counts-nbme-response-time-difficulty.md) — related
- [Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap](llm-mcq-plain-prompt-flaw-prevalence-vs-nbme.md) — related
- [LLM choice of Latin versus non-Latin script for multiple-choice selectors is inconsistent and influenced by the prompt's example letter](non-latin-script-selector-inconsistency.md) — related
- [Smaller local LLMs show a minor position bias toward option ordering and partially guessing-like error variation, but accuracy remains relatively stable across permutations and repeated sampling runs](minor-position-bias-and-partial-guessing-in-small-llms.md) — related
- [Inserting 10 item-writing guidelines into the generation prompt halves the odds of a structural flaw (adjusted OR 0.50), reducing prevalence from 23.4% to 13.6%, but does not demonstrably improve content quality](prompt-guidelines-halve-item-writing-flaws.md) — related
- [Several MCQ item-writing flaws are identifiable programmatically without a human evaluator](programmatic-mcq-flaw-checks.md) — related
