---
type: design
id: eysenck-trait-model-virtual-agent-design
title: "Eysenck's personality trait model as a framework for designing distinct virtual agent types with expressive and reactive features"
description: "The article applies Eysenck's trait model to categorize virtual interviewer personalities into distinct types (choleric, phlegmatic, sanguine), arguing it is preferable to the Big Five model because it 'allows for cla..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: wenxiu-geng-2024
    resource: "https://doi.org/10.1007/s10055-024-01076-y"
    title: "Wenxiu Geng, Chao Zhou, Yulong Bian. (2024). Change gently: an agent-based virtual interview training for college students with great shyness. Virtual Reality. https://doi.org/10.1007/s10055-024-01076-y"
    author: Wenxiu Geng, Chao Zhou, Yulong Bian
---

# Eysenck's personality trait model as a framework for designing distinct virtual agent types with expressive and reactive features

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article applies Eysenck's trait model to categorize virtual interviewer personalities into distinct types (choleric, phlegmatic, sanguine), arguing it is preferable to the Big Five model because it 'allows for classifying personalities into distinct types.' Each type is instantiated through physical appearance, behavioral features, and verbal features (expressive traits), plus reactive traits that vary evaluative feedback based on the user's mental state. This extends prior agent design methods by incorporating Theory of Mind principles to enable agents to respond to user psychological states.

## Design Implications

### Context
#### Requirements
- A psychological theory grounding personality attribution is needed for plausible agent design
- Reactive features require real-time sensing of user mental state (attention and meditation via EEG)
#### Constraints
- The melancholic type was not implemented because melancholic individuals are rare in interview scenarios

### Target Learners
- College students practicing interviews with diverse interviewer personalities

### Learning Goals
- Adapting to different interviewer personality types
- Managing anxiety across varied social interaction styles

### Claims
- [Eysenck Personality Virtual Interviewer Agents](../claims/eysenck-personality-virtual-interviewer-agents.md) [+M]
- [Agent Reactive Feedback Attention Meditation](../claims/agent-reactive-feedback-attention-meditation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Meet a typed interviewer** (practice): no wiki element named. Practices an interview with a virtual interviewer whose distinct Eysenck type is expressed through its appearance, behavior, and speech.
2. **Mental-state sensing** (sensing): no wiki element named. Has the agent read the learner's mental state in real time from EEG attention and meditation signals.
3. **Reactive evaluative feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receives evaluative feedback that varies with the sensed mental state instead of staying fixed.
4. **Across personality types** (adaptation): no wiki element named. Repeats the practice with diverse interviewer personalities, adapting to each type and managing anxiety.

## Related Designs
- 

## Examples
-

## Key Sources
- Wenxiu Geng, Chao Zhou, Yulong Bian. (2024). Change gently: an agent-based virtual interview training for college students with great shyness. Virtual Reality. https://doi.org/10.1007/s10055-024-01076-y
