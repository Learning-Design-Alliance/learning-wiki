---
type: design
id: word-list-free-recall-recognition-task
title: Word-list declarative memory task with free recall and recognition at immediate and 24-hour delayed tests
description: "A declarative memory task in which subjects viewed \"a series of 60 unrelated German nouns each presented for 4 s on a computer screen\" with explicit instruction to learn them for immediate and delayed recall 24 hours..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
sources:
  - id: de-quervain-2000
    resource: "https://doi.org/10.1038/73873"
    title: "de Quervain, D. J.-F., Roozendaal, B., Nitsch, R., McGaugh, J. L. & Hock, C. (2000). Acute cortisone administration impairs retrieval of long-term declarative memory in humans. Nat Neurosci 3, 313–314. https://doi.org/10.1038/73873"
    author: "de Quervain, D. J.-F., Roozendaal, B., Nitsch, R., McGaugh, J. L. & Hock, C"
---

# Word-list declarative memory task with free recall and recognition at immediate and 24-hour delayed tests

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A declarative memory task in which subjects viewed "a series of 60 unrelated German nouns each presented for 4 s on a computer screen" with explicit instruction to learn them for immediate and delayed recall 24 hours after learning. Memory was assessed by free recall, in which subjects wrote down all remembered words, and by recognition, in which subjects identified original words from a larger list with 60 additional words.

## Design Implications

### Context
#### Requirements
- Explicit instruction to learn the words for immediate and delayed recall
- A larger recognition list containing 60 additional distractor words
#### Constraints
- Word list consists of unrelated German nouns
- Delayed test occurs 24 hours after learning

### Target Learners
- Healthy adult volunteers

### Learning Goals
- Declarative long-term memory for word lists (free recall and recognition)

### Claims
- [Acute Cortisone Impaired Retrieval Declarative Memory](../claims/acute-cortisone-impaired-retrieval-declarative-memory.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Task instruction** (instruct): no wiki element named. Learners are told explicitly to learn the words for immediate and delayed recall.
2. **Study the word list** (encode): no wiki element named. Learners view 60 unrelated German nouns, each presented for 4 seconds on screen.
3. **Immediate free recall** (assess): [Constructed-Response Assessment Items](../elements/constructed-response-assessment-items.md). Learners write down all the words they remember from the list.
4. **Immediate recognition** (assess): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Learners identify the original words from a larger list with 60 additional distractors.
5. **24-hour delayed test** (assess retention): no wiki element named. Learners retake free recall and recognition 24 hours after learning.

## Related Designs
- 

## Examples
-

## Key Sources
- de Quervain, D. J.-F., Roozendaal, B., Nitsch, R., McGaugh, J. L. & Hock, C. (2000). Acute cortisone administration impairs retrieval of long-term declarative memory in humans. Nat Neurosci 3, 313–314. https://doi.org/10.1038/73873
