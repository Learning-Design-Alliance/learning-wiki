---
type: design
id: genai-driven-stress-relief-serious-game-framework
title: Gen-AI driven design framework for serious games for stress relief
description: "The article proposes a design framework in which generative AI drives the core gameplay of a stress-relief serious game: an LLM-powered NPC conducts multi-turn CBT-informed dialogue (\"empathic acceptance—Socratic guid..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: ting-chen-hsu-2026
    resource: "https://arxiv.org/abs/2605.11562"
    title: "Ting-Chen Hsu. (2026). A generative AI driven interactive narrative serious game for stress relief and its randomized controlled pilot study. https://arxiv.org/abs/2605.11562"
    author: Ting-Chen Hsu
---

# Gen-AI driven design framework for serious games for stress relief

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes a design framework in which generative AI drives the core gameplay of a stress-relief serious game: an LLM-powered NPC conducts multi-turn CBT-informed dialogue ("empathic acceptance—Socratic guidance—cognitive restructuring"), a scene design agent personalizes virtual scenes from the player's stated stress situation, an image-generation agent renders those scenes, and built-in mini-games serve as micro-interventions invoked on emotional bias. As the abstract states, "This study proposes a Gen-AI driven design framework for serious games for stress relief." The framework aims at personalized coping-strategy practice, immersion, engagement and scalable content generation.

## Design Implications

### Context
#### Requirements
- Integration of an LLM via API with preset prompts encoding CBT-informed dialogue rules, scoring rubrics and safety triggers
- A game engine client able to parse structured model output and drive NPC behaviour
#### Constraints
- The framework was evaluated only in a 14-day pilot with 20 college students, so its findings are exploratory

### Target Learners
- college students experiencing moderate to high stress

### Learning Goals
- stress relief
- cognitive emotion regulation

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **State stress situation** (personalize): no wiki element named. The player states their stress situation and a scene design agent personalizes virtual scenes around it.
2. **Enter rendered scene** (immerse): no wiki element named. An image-generation agent renders the personalized scenes the player then plays in.
3. **CBT dialogue with NPC** (guide): [Provide guidance](../elements/provide-guidance.md). An LLM-powered NPC conducts multi-turn CBT-informed dialogue, moving from empathic acceptance through Socratic guidance to cognitive restructuring.
4. **Mini-game micro-intervention** (regulate): [Emotion Regulation](../elements/emotion-regulation.md). Built-in mini-games are invoked as micro-interventions when the player shows emotional bias.

## Related Designs
- Reverie Genai Cbt Serious Game

## Examples
-

## Key Sources
- Ting-Chen Hsu. (2026). A generative AI driven interactive narrative serious game for stress relief and its randomized controlled pilot study. https://arxiv.org/abs/2605.11562
