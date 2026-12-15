---
type: design
id: lexical-decision-feedback-training-pattern
title: Three-session feedback-based lexical decision training with pre-post reading-speed diagnostics
description: The training pattern comprises three daily sessions of a lexical decision task — 1600 five-letter stimuli per week, including 800 SUBTLEX-DE words, 400 pseudowords, and 400 consonant strings — with immediate feedback...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: benjamin-gagl-klara-gregorová-2024
    resource: "https://doi.org/10.1038/s41539-024-00237-7"
    title: "Benjamin Gagl & Klara Gregorová. (2024). Investigating lexical categorization in reading based on joint diagnostic and training approaches for language learners. npj Science of Learning 9:29. https://doi.org/10.1038/s41539-024-00237-7"
    author: "Benjamin Gagl & Klara Gregorová"
---

# Three-session feedback-based lexical decision training with pre-post reading-speed diagnostics

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The training pattern comprises three daily sessions of a lexical decision task — 1600 five-letter stimuli per week, including 800 SUBTLEX-DE words, 400 pseudowords, and 400 consonant strings — with immediate feedback (green/red squares after each response), preceded and followed by a standardized SLS reading speed assessment. Only the pre-test and first session data are used for outcome prediction. This task structure trains lexical categorization while monitoring general reading speed change at the sentence level.

## Design Implications

### Context
#### Requirements
- Stimuli drawn randomly from a lexicon to represent natural variation in word characteristics, increasing feature generalizability.
- A standardized sentence-level reading speed test (adult SLS) for pre-post diagnostics.
- In control comparisons, at least 14 days between the two randomized training weeks.
#### Constraints
- The post-test placement differed across experiments (day 3 in Experiment 1, day 4 in Experiments 2 and 3), which the authors handled with a design-change variable in the predictive model.

### Target Learners
- adult non-native German language learners

### Learning Goals
- lexical categorization skill
- reading speed

### Claims
- [Lc Training Reading Speed Gains Language Learners](../claims/lc-training-reading-speed-gains-language-learners.md) [+M]

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing the 1600-stimulus lexical decision practice across three daily sessions while preserving total practice, a ≥14-day gap between the two randomized training weeks, and the pre-post SLS assessment horizon in its control comparisons

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-test SLS assessment** (baseline diagnostic): [Assess performance](../elements/assess-performance.md). Take the standardized SLS reading speed assessment before training begins.
2. **Lexical decision sessions** (practice): [Part-task practice](../elements/part-task-practice.md). Complete three daily sessions judging 1600 five-letter words, pseudowords, and consonant strings per week.
3. **Per-response feedback** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). See a green or red square immediately after each lexical decision response.
4. **Post-test SLS assessment** (measure gains): [Assess performance](../elements/assess-performance.md). Retake the standardized SLS reading speed assessment to capture sentence-level reading speed change.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Benjamin Gagl & Klara Gregorová. (2024). Investigating lexical categorization in reading based on joint diagnostic and training approaches for language learners. npj Science of Learning 9:29. https://doi.org/10.1038/s41539-024-00237-7
