---
type: design
id: phoenix-voice-llm-peer-agent-group-learning
title: "Phoenix: a voice-based, non-embodied LLM conversational peer agent for group learning"
description: "Phoenix is a \"voice-based, non-embodied conversational agent that joins real-time group discussions through spoken dialogue with multiple participants\", positioned as an equal peer supporting knowledge co-construction..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: ravi-2026
    resource: "https://arxiv.org/abs/2606.12805"
    title: "Ravi, P., Stevens, C., Hurt, B., Hanks, B., Lin, G., and Anderson, E. (2026). Exploring How Agent Voice Accents Shape Human-AI Collaboration in K-12 Group Learning. https://arxiv.org/abs/2606.12805"
    author: Ravi, P., Stevens, C., Hurt, B., Hanks, B., Lin, G., and Anderson, E
---

# Phoenix: a voice-based, non-embodied LLM conversational peer agent for group learning

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
Phoenix is a "voice-based, non-embodied conversational agent that joins real-time group discussions through spoken dialogue with multiple participants", positioned as an equal peer supporting knowledge co-construction rather than an authoritative tutor. Its architecture integrates Google speech-to-text, Microsoft Azure text-to-speech, and OpenAI's GPT-4.1-mini on a Django backend, with a GPT-4.1-mini-based gatekeeping classifier analyzing the eight most recent dialogue turns to decide when Phoenix should respond. Phoenix was implemented with Indian, British, and African American accents while keeping the LLM prompt and tasks constant.

## Design Implications

### Context
#### Requirements
- Runs on a shared laptop at the group table with a web interface displaying spoken output alongside a live transcript
- A gatekeeping classifier that analyzes the eight most recent dialogue turns to determine when the agent should respond
- The LLM generating responses is not informed of the synthesized accent type, to prevent accent-related cultural biases in outputs
#### Constraints
- Designed for one-off, lab-based workshop interactions in this study rather than longitudinal classroom use
- Technical constraints, including latency and limited model transparency, affected interaction flow and trust

### Target Learners
- K-12 teachers in small-group problem-solving tasks

### Learning Goals
- Collaborative problem-solving and consensus building
- Equitable, human-led participation in group discussion

### Claims
- [Accent Shapes Drawn Agent Form Human Vs Technology](../claims/accent-shapes-drawn-agent-form-human-vs-technology.md) [+M]
- [British Accent Agent Framed As Technological Helper](../claims/british-accent-agent-framed-as-technological-helper.md) [+M]
- [Indian Accent Agent Integrated As Trusted Peer](../claims/indian-accent-agent-integrated-as-trusted-peer.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Small-group task** (Sets up): [Collaborative Problem-Solving](../elements/collaborative-problem-solving.md). K-12 teachers work together at a table on a small-group problem-solving task.
2. **Live group dialogue** (Discusses): [Peer Interaction](../elements/peer-interaction.md). Participants hold a real-time spoken discussion that Phoenix joins as a participant.
3. **Turn gating** (Decides when to speak): no wiki element named. A classifier reviews the last eight dialogue turns to determine whether the agent should respond.
4. **Peer contribution** (Co-constructs): [Knowledge-Building Discourse](../elements/knowledge-building-discourse.md). Phoenix speaks as an equal peer to support the group's knowledge co-construction rather than acting as a tutor.

## Principles Applied
- [Peer Discussion](../principles/peer-discussion.md)

## Related Designs

- [Conversational pedagogical agent with AI-driven dialogue, lip-synchronised audio and conversation memory](ai-conversational-pedagogical-agent-system.md)
- [Embodied conversational agent Jack for restaurant-context English conversation practice](eca-jack-restaurant-l2-agent.md)

## Examples
-

## Key Sources
- Ravi, P., Stevens, C., Hurt, B., Hanks, B., Lin, G., and Anderson, E. (2026). Exploring How Agent Voice Accents Shape Human-AI Collaboration in K-12 Group Learning. https://arxiv.org/abs/2606.12805. [doi:10.48550/arxiv.2606.12805](https://doi.org/10.48550/arxiv.2606.12805)
