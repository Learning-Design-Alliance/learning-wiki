---
type: strategy
id: shuffle-options-remove-template-example-letters
title: In LLM-based item-generation workflows, shuffle answer options at delivery and remove example letters from output templates to eliminate position bias
description: "The article recommends that item banks and benchmarks built from generated items control answer-position bias at the pipeline level: \"Item banks that do not shuffle options, and benchmarks built from generated items,..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
sources:
  - id: gundam-rohit-2026
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
---

# In LLM-based item-generation workflows, shuffle answer options at delivery and remove example letters from output templates to eliminate position bias

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article recommends that item banks and benchmarks built from generated items control answer-position bias at the pipeline level: "Item banks that do not shuffle options, and benchmarks built from generated items, should report the template used and remove example letters or specify the key position." The conclusion adds that shuffling options at delivery would remove the template-induced position bias, which alphabetical ordering did not eliminate. This follows the finding that the template's example answer letter caused most of the excess of keys at position A.

## Design Implications

### Context
#### Requirements
- Item-generation pipelines must use an output template; the template's example answer field should be neutral or rotated
#### Constraints
- A different template may produce a different position bias; specifying the key position achieved compliance but doubled rationale–key mismatches

### Target Learners
- medical educators and assessment developers using LLM-generated items

### Target Learning Goals
- fair and unbiased multiple-choice assessment

## Claims

- [Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%](../claims/template-example-letter-causes-position-a-bias.md) [+M]

## Related Strategies
- 

## Examples
-

## Key Sources
- Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36
