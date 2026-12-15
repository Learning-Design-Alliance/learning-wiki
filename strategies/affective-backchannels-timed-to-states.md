---
type: strategy
id: affective-backchannels-timed-to-states
title: Use affective backchannels (congratulating, encouraging, sympathizing, reassuring) timed to conversation states to support L2 learners emotionally
description: "This strategy prescribes deploying four categories of affective backchannels at specific conversation states: Congratulatory AB when the conversation goes well, Encouraging AB when the learner hesitates or remains sil..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
sources:
  - id: emmanuel-ayedoun-2018
    resource: "https://doi.org/10.1007/s40593-018-0171-6"
    title: "Emmanuel Ayedoun, Yuki Hayashi, Kazuhisa Seta. (2018). Adding Communicative and Affective Strategies to an Embodied Conversational Agent to Enhance Second Language Learners' Willingness to Communicate. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-018-0171-6"
    author: Emmanuel Ayedoun, Yuki Hayashi, Kazuhisa Seta
---

# Use affective backchannels (congratulating, encouraging, sympathizing, reassuring) timed to conversation states to support L2 learners emotionally

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
This strategy prescribes deploying four categories of affective backchannels at specific conversation states: Congratulatory AB when the conversation goes well, Encouraging AB when the learner hesitates or remains silent, Sympathetic AB when the learner's utterance does not match expectations, and Reassuring AB when the learner faces much difficulty. The intent is that conveying interest or sympathy 'might reduce anxiety and encourage learners to take risks in using the target language'. ABs are chosen stochastically within the triggered category.

## Design Implications

### Context
#### Requirements
- Detection of the learner's conversation state (silent, asking for help, NUNA, UNA, or successful turn) to trigger the appropriate AB category
#### Constraints
- The system only approximates learner states rather than determining them accurately, following the argument that an approximation can still make a system more empathetic

### Target Learners
- Anxious or reticent L2 learners

### Target Learning Goals
- Reducing L2 communication anxiety and encouraging risk-taking in target-language use

### Affordances
- [Dimaca Dialogue Management Model](../designs/dimaca-dialogue-management-model.md)

## Claims

- [Even the AB-only version of the agent showed potential to enhance learners' WTC to some extent](../claims/ab-only-partial-wtc-enhancement.md) [+W]
- [The CS+AB agent version produced significantly higher expected desire to communicate than both the CS-only and AB-only versions](../claims/cs-ab-higher-desire-to-communicate.md) [+W]
- [The CS+AB agent version produced significantly higher expected confidence than the CS-only version](../claims/cs-ab-higher-expected-confidence-than-cs.md) [+W]
- [The CS+AB agent version produced lower expected anxiety than the CS-only version, with only a trend towards significance](../claims/cs-ab-lower-expected-anxiety-trend.md) [+W]

## Related Patterns
- [Motivational Scaffolding](../patterns/motivational-scaffolding.md): carries out Support the learner

## Related Strategies
- 

## Examples
-

## Key Sources
- Emmanuel Ayedoun, Yuki Hayashi, Kazuhisa Seta. (2018). Adding Communicative and Affective Strategies to an Embodied Conversational Agent to Enhance Second Language Learners' Willingness to Communicate. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-018-0171-6
