---
type: product
id: medical-item-writing-flaws-benchmark
title: Medical Item-Writing Flaws benchmark
description: A Zenodo- and GitHub-released corpus of LLM-generated medical MCQs with rule-based flaw labels, human annotations, ratings, detector code, and analysis data produced by Gundam Rohit and collaborators.
product_kind: dataset
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
---

# Medical Item-Writing Flaws benchmark

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 7 claims (7 for) · 2 studies (1 causal, 1 associational), `q1`–`q3` · 0 of 2 report an effect size · 7 claims rest on one study

## Description
A Zenodo- and GitHub-released corpus of LLM-generated medical MCQs with rule-based flaw labels, human annotations, ratings, detector code, and analysis data produced by Gundam Rohit and collaborators.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->

### Claims

- [Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap](../claims/llm-mcq-plain-prompt-flaw-prevalence-vs-nbme.md) [+M]
- [The rule-based detector agrees substantially with human labels on flaws with unambiguous surface forms (κ=0.63–0.93) and with independent readers on the presence of the 3 most frequently flagged cues (κ=0.90–0.94), but only fair or poorly on other rules](../claims/rule-based-flaw-detector-validation-agreement.md) [+M]
- [No LLM judge tested reached the prespecified agreement with human labels on course items, and the best judge's agreement with physicians (κ=0.53–0.56 on differently defined composites) is preliminary, so physician review of content remains necessary](../claims/llm-judges-insufficient-agreement-physician-review-needed.md) [+W]
- [Among retired NBME items, the prespecified 14-rule flaw count was not associated with response time, and its association with easier items did not persist after adjustment; a post-hoc 4-rule cueing count was associated with shorter response time](../claims/flaw-counts-nbme-response-time-difficulty.md) [+W]
- [Inserting 10 item-writing guidelines into the generation prompt halves the odds of a structural flaw (adjusted OR 0.50), reducing prevalence from 23.4% to 13.6%, but does not demonstrably improve content quality](../claims/prompt-guidelines-halve-item-writing-flaws.md) [+W]
- [Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%](../claims/template-example-letter-causes-position-a-bias.md) [+W]
- [Several MCQ item-writing flaws are identifiable programmatically without a human evaluator](../claims/programmatic-mcq-flaw-checks.md) [+W]

## Related Products and Programmes

- [Open Zenodo dataset of 204 MOOC MCQs with dual-evaluator flaw ratings](open-zenodo-dataset-of-204-mooc-mcqs-with-dual-evaluator-flaw-ratings.md)

## Key Sources
- Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36
