---
type: strategy
id: ai-tutor-scaffolded-machinist-dialogue
title: Configure an AI tutor with a machinist persona and scaffolded, proximity-triggered dialogue in a virtual workshop
description: "The article's AI tutor design sets ChatGPT-3.5 Turbo's \"Personality\" as \"machinist\" and \"Scene\" as \"machine workshop\" to ensure contextually relevant responses."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: ajibade-qa-2026
    resource: "https://doi.org/10.1007/s44217-026-01503-z"
    title: "Ajibade QA, Olawuyi OD, Sanusi T, Ajimotokan HA, Saidu NS, Abdulrahman KO, Oladosu KO. (2026). Development and effectiveness of a virtual workshop integrated with artificial intelligence for engineering workshop practices. Discover Education. https://doi.org/10.1007/s44217-026-01503-z"
    author: Ajibade QA, Olawuyi OD, Sanusi T, Ajimotokan HA, Saidu NS, Abdulrahman KO, Oladosu KO
---

# Configure an AI tutor with a machinist persona and scaffolded, proximity-triggered dialogue in a virtual workshop

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article's AI tutor design sets ChatGPT-3.5 Turbo's "Personality" as "machinist" and "Scene" as "machine workshop" to ensure contextually relevant responses. The tutor "employed scaffolded learning strategies, offering guiding questions before direct answers, and provided real-time feedback on procedural errors". Multimodal interaction is enabled through Meta XR's text-to-speech and speech-to-text so students can ask verbal questions while operating machines, and proximity-based triggers initiate contextual guidance when students approach specific machines. Dialogue content covers machining operations, tool selection, safety procedures and process optimisation.

## Design Implications

### Context
#### Requirements
- an OpenAI API integration (ChatGptManager script handling AskChatGPT calls) and Meta XR text-to-speech/speech-to-text prefabs within the Unity virtual environment
#### Constraints
- The persona and scene prompts were specific to a machine workshop context; the underlying model is ChatGPT-3.5 Turbo as pre-trained

### Target Learners
- undergraduate engineering students learning workshop practices

### Target Learning Goals
- procedural competence in machining operations, tool selection, safety procedures and process optimisation

## Claims

- [Resident-persona dialogues rated higher than poor-medical-student persona for authenticity and experience](../claims/resident-persona-outperforms-poor-student-persona.md) [+W]
- [GPT-4.0-Turbo outperformed GPT-3.5-Turbo in dialogue authenticity, user experience, and feedback quality](../claims/gpt4-outperforms-gpt35-vp-quality.md) [-W]

## Related Strategies

- [Future direction: integrate large language models into branching virtual simulations for realistic dialogue generation and adaptive feedback](llm-integration-branching-simulation-future-strategy.md)

## Examples
-

## Key Sources
- Ajibade QA, Olawuyi OD, Sanusi T, Ajimotokan HA, Saidu NS, Abdulrahman KO, Oladosu KO. (2026). Development and effectiveness of a virtual workshop integrated with artificial intelligence for engineering workshop practices. Discover Education. https://doi.org/10.1007/s44217-026-01503-z
