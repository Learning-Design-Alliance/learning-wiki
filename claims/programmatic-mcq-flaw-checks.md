---
type: claim
title: Several MCQ item-writing flaws are identifiable programmatically without a human evaluator
description: Several MCQ item-writing flaws are identifiable programmatically without a human evaluator
id: programmatic-mcq-flaw-checks
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-09
evidence_strength: weak
newest_evidence: 2018
recheck_by: 2021
sources:
  - id: costello-e-2018
    resource: "https://doi.org/10.1186/s13104-018-3959-4"
    title: "Costello E, Holland JC, Kirwan C. (2018). Evaluation of MCQs from MOOCs for common item writing flaws. BMC Research Notes. https://doi.org/10.1186/s13104-018-3959-4"
    author: Costello E, Holland JC, Kirwan C.
    q: 1
    i: "?"
    kind: associational
    rigour: 1
---

# Several MCQ item-writing flaws are identifiable programmatically without a human evaluator

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r1` · `q1`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` The article identifies five checkable-without-human flaw indicators: number of correct options, whether the correct option is the longest, number of options, presence of 'all of the above'/'none of the above', and position of the correct option. [→ Costello E 2018](#costello-e-2018)

## Evidence

### Costello E 2018

Costello E, Holland JC, Kirwan C. (2018). Evaluation of MCQs from MOOCs for common item writing flaws. BMC Research Notes. https://doi.org/10.1186/s13104-018-3959-4

`q1 · i?` · `associational · r1`

Definitional/descriptive statement about the dataset's quantitative items workbook, which records these programmatically computed features for each MCQ, including option counts calculated "by counting the number of characters in each option". No test or effect is reported.

> "Additional item writing flaws exist that can be identified without a human evaluator. These are: the number of possible correct options (1 is optimal); whether the correct option is the longest, as the longest is often the correct answer"

## Discussion


## Related Claims
- [Half of MCQs sampled from 18 MOOCs contain at least one item-writing flaw](half-mooc-mcqs-have-item-writing-flaws.md) — related
- [Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap](llm-mcq-plain-prompt-flaw-prevalence-vs-nbme.md) — a narrower finding that bears on this claim
- [Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associated with shorter response time](flaw-counts-nbme-response-time-difficulty.md) — a narrower finding that bears on this claim
- [Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%](template-example-letter-causes-position-a-bias.md) — related
