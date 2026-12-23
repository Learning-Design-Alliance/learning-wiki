---
type: strategy
id: knowledge-adaptive-reading-three-records-strategy
title: "Knowledge-adaptive reading method: keep three records of evidence apart, tie tasks to the source, contract every executable check, and test with delayed unaided tasks"
description: The paper proposes a knowledge-adaptive reading method in which a system models its reader, asks unaided questions, then teaches or skips each unit of a paper relative to the reader.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: george-koomullil-2026
    resource: "https://arxiv.org/abs/2612.13798"
    title: "George Koomullil. (2026). Human Understanding at Machine Speed: A Decision Model of Research Comprehension, with Conditional Bounds and Simulations. arXiv preprint. https://arxiv.org/abs/2612.13798"
    author: George Koomullil
---

# Knowledge-adaptive reading method: keep three records of evidence apart, tie tasks to the source, contract every executable check, and test with delayed unaided tasks

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (5 for, 1 mixed) · 1 study (1 theoretical), `q1` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
The paper proposes a knowledge-adaptive reading method in which a system models its reader, asks unaided questions, then teaches or skips each unit of a paper relative to the reader. Its stated design commitments are that "the method keeps three records of evidence apart (before help, with help, and independent checks), ties explanations and tasks to the source, gives every executable check a contract that states its scope, and counts all of the reader's time." Keeping unaided, assisted, and independent evidence separate prevents attributing the assistant's help to the reader; a fixed contract bounds what each automated grader can certify. The accompanying protocol specifies staged studies — instrument calibration, a test of the complete method, and mechanism explanation — reporting time and delayed quality together, adjusted for prior knowledge.

## Design Implications

### Context
#### Requirements
- Validation of unit probes, extraction of prerequisite graphs from articles, and matching units across papers are required and are taken as open problems by the method itself; delayed, unaided tasks on changed problems are needed to measure the outcome.
#### Constraints
- The method is proposed and not carried out: no benchmark with validated tasks exists, no part beyond the simulated diagnosis is implemented, and no reader has been tested; the paper does not show that fitting a paper to a reader beats a good fixed method.

### Target Learners
- researchers reading research articles

### Target Learning Goals
- durable, delayed, unaided use of what a research article contains

### Affordances
- Decision Problem Reader Modeling Research Comprehension

## Claims

- [Exactly recovering a reader's state on published proof graphs requires questions for 40 to 79 percent of units in the worst case, so short assessment must aim at decisions rather than state](../claims/exact-reader-state-recovery-needs-40-79-percent-of-units.md) [+W]
- [In the paper's uniform-stock model, retention compounds: keeping 70, 90 and 95 percent between papers leaves a reader knowing 19, 47 and 66 percent of the next paper's units](../claims/proposition2-retention-compounds-through-knowledge.md) [+W]
- [In simulation, a scalar reader model trails a graph reader model at ten questions in every tested case, and catches up with more questions only when the graph or state model is wrong](../claims/scalar-reader-model-trails-graph-model-at-ten-questions.md) [+W]
- [In simulated diagnosis, an adaptive system with ten questions achieves about 70 percent of an omniscient tutor's saving when its reader model fits, but only about 15 percent with readers of another kind](../claims/simulated-diagnosis-70pct-of-tutor-saving-when-model-fits.md) [+W]
- [In scenarios of the paper's time model, five levers give 2.23-fold paper throughput and a 1.46-fold index of newly retained units if returns cost 0.04 of a reading, and 1.81 and 1.18 at the proposed 0.13 return cost](../claims/time-model-scenarios-lever-throughput-and-retained-index.md) [+W]
- [On small graphs solved exactly with readers held fixed, a wrong reader model costs more than a one-step-lookahead questioning policy](../claims/wrong-model-costs-more-than-one-step-lookahead.md) [~W]

## Related Strategies

- [Trial AI tutoring against delayed, unaided, common-schedule mastery confirmation rather than immediate scores](delayed-unaided-mastery-estimand-trials.md)

## Examples
-

## Key Sources
- George Koomullil. (2026). Human Understanding at Machine Speed: A Decision Model of Research Comprehension, with Conditional Bounds and Simulations. arXiv preprint. https://arxiv.org/abs/2612.13798
