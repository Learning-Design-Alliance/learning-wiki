---
type: strategy
id: three-stage-api-prompting-llm-training-dialogue
title: Three-stage API prompt engineering separating session context, decision-tree state, and user utterance to control LLM-driven training dialogue
description: "The article's strategy for keeping an LLM-driven avatar pedagogically on-script: the prompt is divided into three logical parts—a \"system\" message with global metadata and learning objective, an \"assistant\" message ca..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
sources:
  - id: dawid-budnarowski-2025
    resource: "https://doi.org/10.3390/app15169067"
    title: "Dawid Budnarowski, Dawid Jereczek, Kalina Detka, and Iwona Wieczorek. (2025). Application of Artificial Intelligence and Virtual Reality in Soft Skills Training with Modeled Personality. Applied Sciences 15(16), 9067. https://doi.org/10.3390/app15169067"
    author: Dawid Budnarowski, Dawid Jereczek, Kalina Detka, and Iwona Wieczorek
---

# Three-stage API prompt engineering separating session context, decision-tree state, and user utterance to control LLM-driven training dialogue

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
The article's strategy for keeping an LLM-driven avatar pedagogically on-script: the prompt is divided into three logical parts—a "system" message with global metadata and learning objective, an "assistant" message carrying the serialized decision-tree node (branch index, response options, next steps), and a "user" message with the speech-to-text transcript. The authors state this separation lets them "maintain tight control over the conversation flow while still leveraging ChatGPT's generative capabilities" and avoid overloading the model with unnecessary data each turn.

## Design Implications

### Context
#### Requirements
- The training scenario must be encoded as a JSON decision tree whose nodes carry scenario identifier, difficulty level, and expected next steps; access to the ChatGPT-4o API
#### Constraints
- Despite this mitigation, the article states biases and stereotypes in generated responses may still distort research results; real-time content filtering is planned but not yet implemented

### Target Learners
- developers of AI-driven training simulations
- professionally active adults in VR soft skills training

### Target Learning Goals
- maintaining scenario-aligned, pedagogically relevant dialogue in AI-simulated interpersonal training

## Related Strategies

- Ai Vr Soft Skills Training System Meta Quest 3
- [Integrate LLM-driven avatars and multimodal feedback to enable dynamic, context-dependent sales dialogue practice](llm-avatars-future-vr-sales-training.md)
- [Hybrid training pathways that pair GPT questioning practice with human or avatar-delivered non-verbal cues](hybrid-gpt-nonverbal-cue-training-pathways.md)
- [Use iterative prompt engineering mirroring human coders' labeling processes to refine LLM classification prompts](iterative-prompt-engineering-mirroring-human-coder-refinement.md)
- [Structured prompt framework for LLM-assisted inductive coding (role assignment, format specification, reasoning-based prompting)](structured-prompt-framework-inductive-coding.md)
- [Match LLM temperature settings to construct characteristics when coding educational dialogue](match-llm-temperature-to-construct-characteristics.md)
- [Constrain GenAI storytelling with a structured four-block prompt protocol and staged quality screening to keep adaptive narrative support within an approved cultural knowledge boundary](bounded-genai-storytelling-prompt-protocol-strategy.md)

## Examples
-

## Key Sources
- Dawid Budnarowski, Dawid Jereczek, Kalina Detka, and Iwona Wieczorek. (2025). Application of Artificial Intelligence and Virtual Reality in Soft Skills Training with Modeled Personality. Applied Sciences 15(16), 9067. https://doi.org/10.3390/app15169067
