---
type: design
id: number-fact-retrieval-task-arbitrary-facts
title: Number-fact retrieval task with eight arbitrary numeric facts
description: "An online task (built with PsychoJs, run on Pavlovia) in which participants learn the results of 8 novel numeric facts presented with the nonexistent operator '&' (e.g., \"3&8 = 29\"), using only single-digit operands a..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: gilad-schrift-2022
    resource: "https://doi.org/10.1038/s41539-022-00136-9"
    title: "Gilad Schrift, Dror Dotan and Nitzan Censor. (2022). Brief memory reactivations induce learning in the numeric domain. npj Science of Learning 7:18. https://doi.org/10.1038/s41539-022-00136-9"
    author: Gilad Schrift, Dror Dotan and Nitzan Censor
---

# Number-fact retrieval task with eight arbitrary numeric facts

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An online task (built with PsychoJs, run on Pavlovia) in which participants learn the results of 8 novel numeric facts presented with the nonexistent operator '&' (e.g., "3&8 = 29"), using only single-digit operands and 2-digit results with digits 2–9. Performance is quantified by a recall score where a correct result digit in the correct position scored 1 point and each correct digit in the incorrect position scored 0.5, scaled 0–100, plus response times and forced-choice tests with confidence ratings. It was used to mimic numeric fact learning in adults already familiar with elementary arithmetic.

## Design Implications

### Context
#### Requirements
- Participants already familiar with elementary arithmetic; facts generated with low between-fact similarity to avoid disrupting learning
#### Constraints
- The facts are arbitrary with no systematic rule, so the task isolates rote memorization rather than conceptual or rule-based arithmetic learning

### Target Learners
- Adults (ages 20-40) familiar with elementary arithmetic

### Learning Goals
- Memorization and rapid, accurate retrieval of numeric facts

### Claims
- [Reactivations Induce Numeric Fact Learning Gains](../claims/reactivations-induce-numeric-fact-learning-gains.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Learn the facts** (Encode): no wiki element named. Participants study the results of 8 novel numeric facts presented with the nonexistent operator '&'.
2. **Recall the results** (Retrieve): [Retrieval Practice](../elements/retrieval-practice.md). Participants recall the learned results, scored digit by digit for correct position and value.
3. **Forced-choice with confidence** (Recognize): no wiki element named. Participants complete forced-choice tests and rate their confidence in each answer.
4. **Score performance** (Assess): [Assess performance](../elements/assess-performance.md). Performance is quantified as a recall score scaled 0–100, alongside response times.

## Related Designs
- 

## Examples
-

## Key Sources
- Gilad Schrift, Dror Dotan and Nitzan Censor. (2022). Brief memory reactivations induce learning in the numeric domain. npj Science of Learning 7:18. https://doi.org/10.1038/s41539-022-00136-9
