---
type: design
id: scottish-bonspiel-vr-prototype
title: "Scottish Bonspiel VR: a two-level VR game with an LLM-based cultural heritage ambassador chatbot"
description: A web-based VR game built with Vite and A-Frame, hosted on Vercel, using an Oculus Quest 2 headset, an OpenLLM API with the GPT-4 model, Whisper speech-to-text, and Azure text-to-speech.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: ka-hei-carrie-lau-2024
    resource: "https://arxiv.org/abs/2408.09285"
    title: "Ka Hei Carrie Lau, Efe Bozkir, Hong Gao, and Enkelejda Kasneci. (2024). Evaluating Usability and Engagement of Large Language Models in Virtual Reality for Traditional Scottish Curling. https://arxiv.org/abs/2408.09285"
    author: Ka Hei Carrie Lau, Efe Bozkir, Hong Gao, and Enkelejda Kasneci
---

# Scottish Bonspiel VR: a two-level VR game with an LLM-based cultural heritage ambassador chatbot

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A web-based VR game built with Vite and A-Frame, hosted on Vercel, using an Oculus Quest 2 headset, an OpenLLM API with the GPT-4 model, Whisper speech-to-text, and Azure text-to-speech. Level 1 simulates the Grand Match on a frozen lake; Level 2 moves indoors and includes a Q&A session with either the ChatGPT or predefined chatbot. The chatbot avatar is "Dressed in an outfit inspired by the grand match era" to avoid the uncanny valley effect and enhance historical authenticity. Players aim and shoot a curling stone with a single button, guided by visual cues and head-tracked aiming.

## Design Implications

### Context
#### Requirements
- Oculus Quest 2 headset
- robust internet service for the LLM API and speech processing
#### Constraints
- open-ended feedback revealed technical issues such as voice not being recognized correctly and internet connection problems

### Target Learners
- adult students and general audiences interested in cultural heritage

### Learning Goals
- Scottish curling history
- climate change impact on traditional outdoor sports
- modern adaptations of intangible cultural heritage

### Claims
- [Llm Chatbot Higher Usability Vr Heritage](../claims/llm-chatbot-higher-usability-vr-heritage.md) [+M]
- [Llm Chatbot Higher Engagement Vr Heritage](../claims/llm-chatbot-higher-engagement-vr-heritage.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Level 1: Grand Match** (simulate): [Simulation](../elements/simulation.md). Enter the VR simulation of the Grand Match on a frozen lake.
2. **Aim and shoot** (practice): no wiki element named. Aim and shoot a curling stone with a single button, guided by visual cues and head-tracked aiming.
3. **Level 2: Ambassador Q&A** (converse): no wiki element named. Move indoors for a Q&A session with the ChatGPT or predefined heritage chatbot.

## Related Designs

- [VR go-kart healthy-eating experience with food-as-fuel psychoeducation and episodic future thinking](vr-gokart-healthy-eating-experience.md)

## Examples
-

## Key Sources
- Ka Hei Carrie Lau, Efe Bozkir, Hong Gao, and Enkelejda Kasneci. (2024). Evaluating Usability and Engagement of Large Language Models in Virtual Reality for Traditional Scottish Curling. https://arxiv.org/abs/2408.09285
