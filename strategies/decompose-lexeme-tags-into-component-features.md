---
type: strategy
id: decompose-lexeme-tags-into-component-features
title: Decompose lexeme tags into denser component features (part of speech, tense, gender, case) plus corpus frequency and word length
description: Based on the finding that sparse lexeme tag indicator features failed to improve predictions and appeared to frustrate learners through overfitting, the authors recommend representing words with denser, more generic f...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
sources:
  - id: burr-settles-and-brendan-meeder-2016
    resource: "https://github.com/duolingo/halflife-regression"
    title: "Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression"
    author: Burr Settles and Brendan Meeder
---

# Decompose lexeme tags into denser component features (part of speech, tense, gender, case) plus corpus frequency and word length

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 against) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Based on the finding that sparse lexeme tag indicator features failed to improve predictions and appeared to frustrate learners through overfitting, the authors recommend representing words with denser, more generic features of tag components instead. The article states "it may be better to decompose lexeme tags into denser and more generic features of tag components (e.g., part of speech, tense, gender, case), and also use corpus frequency, word length, etc." This representation might capture useful regularities without the negative side-effects of sparse indicators.

## Design Implications

### Context
#### Requirements
- A lexeme tagger pipeline that can expose tag components (the Duolingo tagger uses a finite state transducer plus a hidden Markov model)
#### Constraints
- The authors note retrieving all lexeme components was inefficient in the production system, so indicator variables on tag IDs were used instead

### Target Learners
- second language learners on large-scale online platforms

### Target Learning Goals
- personalized prediction of word recall and practice scheduling

### Affordances
- [Half Life Regression Model](../theories/exponential-forgetting-curve-with-item-difficulty.md)

## Claims

- [Dropping lexeme tag features (HLR-lex) significantly increased all three daily retention metrics in a 3.3-million-student experiment](../claims/hlr-lex-retention-increase-experiment.md) [-M]

## Related Strategies
- 

## Examples
-

## Key Sources
- Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression
