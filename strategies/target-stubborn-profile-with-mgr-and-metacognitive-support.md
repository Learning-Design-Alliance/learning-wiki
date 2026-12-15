---
type: strategy
id: target-stubborn-profile-with-mgr-and-metacognitive-support
title: "Target 'stubborn'-profile students with multiple representations, spontaneous hints, and metacognitive support"
description: The article recommends that adaptive tutoring systems detect students fitting the stubborn profile — high error rates with low hint-seeking — and respond pedagogically.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
sources:
  - id: ryan-carlson-2012
    resource: "http://userwww.service.emory.edu/~dlinzer/poLCA/"
    title: "Ryan Carlson, Konstantin Genin, Martina Rau, and Richard Scheines. (2012). Student Profiling from Tutoring System Log Data: When do Multiple Graphical Representations Matter? http://userwww.service.emory.edu/~dlinzer/poLCA/"
    author: Ryan Carlson, Konstantin Genin, Martina Rau, and Richard Scheines
---

# Target 'stubborn'-profile students with multiple representations, spontaneous hints, and metacognitive support

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (5 for, 1 mixed) · 2 studies (2 causal), `q3` · 0 of 2 report an effect size · 6 claims rest on one study

## Description
The article recommends that adaptive tutoring systems detect students fitting the stubborn profile — high error rates with low hint-seeking — and respond pedagogically. "An adaptive learning environment ought to ensure that these students are targeted with multiple representations, and perhaps other forms of metacognitive support." An ITS could scaffold behavior by "spontaneously oﬀering hints to these students when they appear to need them the most", and teachers informed of the profile could encourage help-seeking. Future experiments could test spontaneous hint-support for this profile.

## Design Implications

### Context
#### Requirements
- An ITS (or teacher) must be able to identify the stubborn profile, which the article argues is feasible after roughly 60 problems of log data.
#### Constraints
- Not all stubborn students improve when given multiple representations, though the article says the vast majority do; the mechanism remains speculative and the proposed interventions await testing.

### Target Learners
- 4th and 5th grade students using an intelligent fractions tutor, particularly those with high error rates and low help-seeking

### Target Learning Goals
- Fraction learning; metacognitive help-seeking behavior

## Claims

- [The association between representation condition and learning outcome is concentrated in the 'stubborn' profile; other profiles are unaffected by condition.](../claims/condition-outcome-effect-in-stubborn-profile.md) [+M]
- [The EM classification stabilizes early: about 63% of the log data (roughly 60 problems, about two days of instruction) suffices to classify three quarters of students into their final profile.](../claims/em-profile-stabilizes-early.md) [+W]
- [Students in multiple graphical representation conditions show greater adjusted delayed post-test gains than students in the single representation condition.](../claims/mgr-condition-delayed-posttest-association.md) [+M]
- [Learning strategy (cluster membership) is independent of experimental representation condition, suggesting pre-existing learner profiles.](../claims/strategy-independent-of-condition.md) [~M]
- [Strategic profile predicts both delayed post-test learning gain and pre-test score, but the stubborn profile's pre-test scores do not differ from the rest of the population.](../claims/strategy-predicts-outcome-and-pretest.md) [+M]
- [A warning message about potential AI mistakes increases seventh-graders' hint requests in a math intelligent tutoring system](../claims/ai-fallibility-warning-increases-help-seeking.md) [+M]

## Related Patterns
- [AI Tutoring](../patterns/ai-tutoring.md): carries out Early tutored practice

## Related Strategies

- [Design adaptive LLM tutors that detect help-seeking situation and state and select response strategies accordingly](adaptive-context-sensitive-response-selection-strategy.md)
- [Help Seeking](help-seeking.md)
- [Encouraging Students to Ask for Help](encouraging_students_to_ask_for_help.md)
- [Adapt tutor responses to detected learner affect: leading hints for frustration, engaging hooks for boredom, and timed intervention for confusion](affect-sensitive-autotutor-responses.md)

## Examples
-

## Key Sources
- Ryan Carlson, Konstantin Genin, Martina Rau, and Richard Scheines. (2012). Student Profiling from Tutoring System Log Data: When do Multiple Graphical Representations Matter? http://userwww.service.emory.edu/~dlinzer/poLCA/
