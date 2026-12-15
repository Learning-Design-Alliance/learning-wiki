---
type: design
id: seven-trialogue-designs-two-agents
title: Seven trialogue designs for two-agent conversations with a human learner, adaptively administered by learner knowledge
description: Trialogues involve a human interacting with two agents, typically a tutor agent and a student peer agent.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-17
sources:
  - id: graesser-2016
    resource: "https://doi.org/10.1007/s40593-015-0086-4"
    title: "Graesser, A. C. (2016). Conversations with AutoTutor Help Students Learn. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-015-0086-4"
    author: Graesser, A. C
---

# Seven trialogue designs for two-agent conversations with a human learner, adaptively administered by learner knowledge

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Trialogues involve a human interacting with two agents, typically a tutor agent and a student peer agent. Graesser et al. (2015b) identified seven designs: (1) vicarious learning with human observer; (2) vicarious learning with limited human participation via yes/no or single-word prompts; (3) tutor agent interacting with human and student agent; (4) expert agent staging a competition between human and peer agent; (5) human teaches a student agent with tutor facilitation; (6) human interacts with two peer agents varying in proficiency; and (7) human interacts with two agents expressing contradictions or different views. The two agents can model good questions and answers or stage arguments that create cognitive disequilibrium, productive confusion, and deeper learning. The student agent can also fill in missing words when the human's answer is incomplete, circumventing negative short feedback.

## Design Implications

### Context
#### Requirements
- Two agents that can take on different roles, typically one tutor and one student peer, with conversation mechanisms adaptive and flexible like AutoTutor
#### Constraints
- The article states research needs to be conducted to assess empirically the conditions under which different trialogue designs facilitate learning and motivation

### Target Learners
- learners with limited knowledge (vicarious designs)
- more capable students attempting deeper knowledge (designs 5 and 7)

### Learning Goals
- modeling good answers and reasoning, deeper learning through cognitive disequilibrium and productive confusion, motivation through game competition

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Vicarious observation** (models expert dialogue): [Modeling](../elements/modeling.md). Observes a conversation between a tutor agent and a student peer agent without participating.
2. **Limited vicarious participation** (primed minimal responding): no wiki element named. Watches the agent dialogue while contributing only yes/no or single-word prompts.
3. **Tutored trialogue** (guides the exchange): no wiki element named. Converses with a student peer agent while a tutor agent steers the interaction.
4. **Game competition** (motivates through contest): no wiki element named. Competes against the peer agent in a contest staged by an expert agent.
5. **Teaching the tutee** (teaches to learn): [Peer Teaching](../elements/peer-teaching.md). Teaches a student agent, with a tutor agent facilitating the instruction.
6. **Varied-peer dialogue** (compares peer proficiency): [Peer Discussion](../elements/peer-discussion.md). Discusses with two peer agents that differ in proficiency.
7. **Contradiction trialogue** (provokes disequilibrium): [Cognitive Conflict](../elements/cognitive-conflict.md). Confronts conflicting views from two agents, creating productive confusion and deeper learning.

## Related Designs

- [Conversational pedagogical agent with AI-driven dialogue, lip-synchronised audio and conversation memory](ai-conversational-pedagogical-agent-system.md)

## Examples
-

## Key Sources
- Graesser, A. C. (2016). Conversations with AutoTutor Help Students Learn. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-015-0086-4
