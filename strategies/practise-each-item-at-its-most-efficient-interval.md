---
type: strategy
id: practise-each-item-at-its-most-efficient-interval
title: Practise each item at its most efficient interval
description: Software tracks an estimated memory strength for every item and brings each back for a recall test when waiting longer would lower the gain per second.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: pavlik-2008
    resource: "https://doi.org/10.1037/1076-898X.14.2.101"
    title: "Pavlik, P. I., Jr., & Anderson, J. R. (2008). Using a Model to Compute the Optimal Schedule of Practice. Journal of Experimental Psychology: Applied, 14(2), 101-117. https://doi.org/10.1037/1076-898X.14.2.101"
    author: "Pavlik, P. I., Jr., & Anderson, J. R"
---

# Practise each item at its most efficient interval

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (5 for, 1 mixed) · 3 studies (2 design, 1 causal), `q1`–`q3` · 1 of 3 report an effect size · 6 claims rest on one study

## Description
Software tracks an estimated memory strength for every item and brings each back for a recall test when waiting longer would lower the gain per second. Items that have become too weak get a study trial, and new items enter only when none is due. The abstract states that "As practice repetitions accumulate for each item, items become stable in memory and this optimal interval increases", so early repetitions are close together.

## Design Implications

### Context
#### Requirements
- A quantitative memory model with parameters fitted to similar material
- Recall tests followed by restudy only when the answer is wrong
#### Constraints
- Tested with Japanese-English word pairs, paid adult participants and a one-week final delay

### Target Learners
- Adults learning foreign vocabulary with a computer tutor

### Target Learning Goals
- Recalling vocabulary quickly and accurately after a delay

### Affordances
- [Practice Efficiency Account Of Optimal Spacing](../theories/act-r-activation-model-of-spacing.md)

## Claims

- [Vocabulary practised on a schedule optimized for gain per second is recalled faster a week later than vocabulary practised with flashcards or Atkinson's schedule](../claims/model-optimized-practice-schedule-faster-one-week-recall.md) [+M]
- [Scheduling each vocabulary pair when its expected long-term gain per second of practice peaks gives higher recall a week later than flashcard cycling or Atkinson's model-based schedule](../claims/model-optimized-practice-schedule-higher-one-week-recall.md) [+M]
- [Learners on an optimized schedule with narrower spacing complete more practice trials in the same time than learners using flashcards or Atkinson's schedule](../claims/model-optimized-practice-schedule-more-trials-same-time.md) [+M]
- [Setting a practice schedule with prior estimates of item difficulty improves performance during learning but shows no effect on recall a week later](../claims/prior-item-difficulty-estimates-help-practice-not-one-week-recall.md) [~M]
- [In a simulation built on vocabulary-app review logs, a cost-minimising review scheduler reached a target number of durable words in fewer days than other schedules under both a hand-built and a neural memory model](../claims/cost-minimizing-scheduler-advantage-holds-across-memory-models.md) [+W]
- [In a simulation built on vocabulary-app review logs, a scheduler that minimises expected review time brought 6,000 words to a one-year half-life in fewer days than Anki-style, threshold and MEMORIZE schedules](../claims/cost-minimizing-scheduler-fewer-review-days-simulation.md) [+W]

## Related Strategies

- [Use validated computational models of spacing to predict forgetting and tailor the content and timing of training for individual learners](model-based-tailored-training-scheduling.md)

## Examples
-

## Key Sources
- Pavlik, P. I., Jr., & Anderson, J. R. (2008). Using a Model to Compute the Optimal Schedule of Practice. Journal of Experimental Psychology: Applied, 14(2), 101-117. https://doi.org/10.1037/1076-898X.14.2.101
