---
type: design
id: teachable-agent-arithmetic-game-environment
title: Teachable agent game environment combining learning-by-doing and learning-by-teaching for arithmetic
description: "A digital learning game environment of 48 two-player card and board games where \"the mathematical content is intrinsically interwoven with the game idea\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-28
sources:
  - id: pareto-2014
    resource: "https://doi.org/10.1007/s40593-014-0018-8"
    title: "Pareto, L. (2014). A Teachable Agent Game Engaging Primary School Children to Learn Arithmetic Concepts and Reasoning. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-014-0018-8"
    author: Pareto, L
---

# Teachable agent game environment combining learning-by-doing and learning-by-teaching for arithmetic

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A digital learning game environment of 48 two-player card and board games where "the mathematical content is intrinsically interwoven with the game idea". Students play games based on a graphical model of arithmetic and can teach an agent to play via show-mode and try-mode. The agent asks situation-specific multiple-choice questions organized into five categories reflecting progression in mathematical thinking, from game idea to advanced strategic thinking. The design combines the motivational power of games with the reflective power of a teachable agent posing deep questions.

## Design Implications

### Context
#### Requirements
- Students must be able to play the games and respond to the agent's multiple-choice questions during regular math classes
#### Constraints
- Question difficulty follows the agent's knowledge level; progression requires satisfactory answers
- The agent looks ahead at most two steps to simulate human rather than optimal play

### Target Learners
- primary school students grades 1-6
- students with difficulties in mathematics grades 7-8

### Learning Goals
- conceptual understanding of the base-10 number system
- arithmetic operations and their connections
- causal and strategic mathematical reasoning

### Claims
- [Teachable Agent Game Significant Math Gains](../claims/teachable-agent-game-significant-math-gains.md) [+M]
- [Young Students Successful Agent Tutors](../claims/young-students-successful-agent-tutors.md) [+M]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): the in-game teachable agent tutors students by posing situation-specific multiple-choice questions, keeping the learner doing the mathematical reasoning while progression is gated on satisfactory unaided answers and the agent plays sub-optimally (two-step lookahead) to stay within the learner's reach

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Play the games** (do): [Learning Mechanic](../elements/learning-mechanic.md). Play two-player card and board games built on a graphical model of arithmetic.
2. **Teach the agent** (teach): [Peer Teaching](../elements/peer-teaching.md). Teach the agent to play using show-mode and try-mode.
3. **Answer the agent's questions** (reflect): [Conceptual Questioning](../elements/conceptual-questioning.md). Answer the agent's situation-specific multiple-choice questions that push from game idea to strategic thinking.
4. **Progress through categories** (advance): [Adaptive Mastery Learning](../elements/adaptive-mastery-learning.md). Move through the five categories as difficulty follows the agent's knowledge level and satisfactory answers unlock progression.

## Principles Applied
- [Game-based Learning](../principles/game-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Pareto, L. (2014). A Teachable Agent Game Engaging Primary School Children to Learn Arithmetic Concepts and Reasoning. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-014-0018-8
