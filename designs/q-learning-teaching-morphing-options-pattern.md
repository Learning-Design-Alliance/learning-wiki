---
type: design
id: q-learning-teaching-morphing-options-pattern
title: Five adaptive teaching morphing options selected by Q-learning to reshape the lesson page in place
description: GazeLearn-UI reshapes the learning page via a Q-learning policy acting every 3.5 seconds on the behavioural vector, drawing on five teaching morphing options.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: vemula-2026
    resource: "https://doi.org/10.22214/ijraset.2026.86367"
    title: "Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367"
    author: "Vemula, S., & Kummar S, P"
---

# Five adaptive teaching morphing options selected by Q-learning to reshape the lesson page in place

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
GazeLearn-UI reshapes the learning page via a Q-learning policy acting every 3.5 seconds on the behavioural vector, drawing on five teaching morphing options. As the article prints them: "Five teaching morphing options (MAINTAIN_FLOW, MORPH_SIMPLIFY_TEXT [Analogy Card], INJECT_INLINE_DIAGRAM [SVG Schematic], ENABLE_FOCUS_SPOTLIGHT [2.0x rate acceleration together with 32% reduced side-light intensity] and ESCALATE_CHALLENGE [Advanced Mathematical Formulation]) are available." The reward combines friction decrease, attention increase, a flow incentive and quiz-completion bonuses (+0.65 for checkpoint quizzes, +0.45 for AI-supported structures), learned with α=0.22, γ=0.85 and decaying ε-greedy exploration.

## Design Implications

### Context
#### Requirements
- A learned 5x5 Q-table stored in browser local storage; behavioural-state vector from the LSTM-Viterbi decoder; reward from friction/attention deltas and quiz bonuses.
#### Constraints
- Interventions are limited to the five enumerated morphing options; when Google Gemini support is unavailable, an offline CONCEPT_MAP fallback is generated.

### Target Learners
- postgraduate engineering students in browser-based self-directed learning

### Learning Goals
- maintaining flow, resolving confusion, and matching content difficulty to learner state

### Claims
- [Q Learning Ui Adaptation Recovery Quiz Sus](../claims/q-learning-ui-adaptation-recovery-quiz-sus.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Self-directed study** (engage): no wiki element named. The postgraduate engineering learner works through the lesson page in browser-based self-directed learning.
2. **Behavioural sensing** (monitor): no wiki element named. The LSTM-Viterbi decoder turns the learner's gaze behaviour into a behavioural-state vector.
3. **In-place morph** (adapt): [Adaptive Learning](../elements/adaptive-learning.md). Every 3.5 seconds the Q-learning policy reshapes the page with one of five morphing options.
4. **Checkpoint quiz** (assess): [Quizzes](../elements/quizzes.md). The learner completes checkpoint quizzes and AI-supported structures that earn completion bonuses.
5. **Reward update** (reinforce): no wiki element named. Friction and attention deltas plus quiz bonuses update the learned Q-table that drives the next morph.

## Related Designs
- 

## Examples
-

## Key Sources
- Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367
