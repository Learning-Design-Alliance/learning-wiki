---
type: design
id: ai-vr-soft-skills-training-system-meta-quest-3
title: AI-driven VR soft skills training system on Meta Quest 3 with avatar, voice interaction, and ChatGPT-4o decision-tree scenarios
description: "A VR training application built in Unity 3D and C# for Meta Quest 3 goggles, featuring a realistic virtual trainer avatar, natural-language voice interaction via the headset microphone, and a training scenario represe..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: dawid-budnarowski-2025
    resource: "https://doi.org/10.3390/app15169067"
    title: "Dawid Budnarowski, Dawid Jereczek, Kalina Detka, and Iwona Wieczorek. (2025). Application of Artificial Intelligence and Virtual Reality in Soft Skills Training with Modeled Personality. Applied Sciences 15(16), 9067. https://doi.org/10.3390/app15169067"
    author: Dawid Budnarowski, Dawid Jereczek, Kalina Detka, and Iwona Wieczorek
---

# AI-driven VR soft skills training system on Meta Quest 3 with avatar, voice interaction, and ChatGPT-4o decision-tree scenarios

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
A VR training application built in Unity 3D and C# for Meta Quest 3 goggles, featuring a realistic virtual trainer avatar, natural-language voice interaction via the headset microphone, and a training scenario represented as a JSON-encoded decision tree loaded into OpenAI's ChatGPT-4o through an API. The voice pipeline runs speech-to-text, context-aware language processing, and text-to-speech synthesis, with integration on an AWS server using PHP. The article states it "enables real-time voice interaction, integrates AI to dynamically adapt the scenario based on user input, and provides real-time feedback", targeting negotiation, active listening, conflict management, and communication skills for professionals aged 22–45.

## Design Implications

### Context
#### Requirements
- Meta Quest 3 headset with built-in microphone and audio output; AWS server integration via a dedicated API; OpenAI ChatGPT-4o API access
#### Constraints
- LLM-generated avatar responses are susceptible to hallucinations and bias, which can provide trainees with misleading or factually incorrect information and diminish user trust

### Target Learners
- professionally active adults aged 22–45
- employees in teamwork- or people-oriented environments (HR, sales, medicine)

### Learning Goals
- negotiation skills
- active listening
- conflict management
- communication in multicultural environments

### Claims
- [Vr Training Larger Knowledge Gains Than Traditional](../claims/vr-training-larger-knowledge-gains-than-traditional.md) [+M]
- [Vr Training Behavioral Competence Gains](../claims/vr-training-behavioral-competence-gains.md) [+M]
- [Vr Training Knowledge Retention Four Weeks](../claims/vr-training-knowledge-retention-four-weeks.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **VR scenario dialogue** (practice): [Problem Scenario](../elements/problem-scenario.md). Converses aloud with the virtual trainer avatar inside the ChatGPT-4o decision-tree training scenario.
2. **AI-adapted branching** (decide): [Decision-Making](../elements/decision-making.md). Responds turn by turn so the AI adapts the scenario to what they say.
3. **Real-time feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receives immediate feedback on their performance within the ongoing interaction.

## Related Designs
- 

## Examples
-

## Key Sources
- Dawid Budnarowski, Dawid Jereczek, Kalina Detka, and Iwona Wieczorek. (2025). Application of Artificial Intelligence and Virtual Reality in Soft Skills Training with Modeled Personality. Applied Sciences 15(16), 9067. https://doi.org/10.3390/app15169067
