---
type: design
id: three-phase-chatbot-sdl-structure
title: Three-phase chatbot self-directed learning structure ending in case-based alarm scenarios
description: "The chatbot program is organized into three phases: the first two deliver SDL content for knowledge acquisition through natural conversation, greetings, emoticons, support messages, photos, and videos, while \"the thir..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: han-jeong-won-2025
    resource: "https://doi.org/10.1186/s12909-025-07316-2"
    title: "Han Jeong-won, Park Junhee, Lee Hanna. (2025). Development and effects of a chatbot education program for self-directed learning in nursing students. BMC Medical Education. https://doi.org/10.1186/s12909-025-07316-2"
    author: Han Jeong-won, Park Junhee, Lee Hanna
---

# Three-phase chatbot self-directed learning structure ending in case-based alarm scenarios

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The chatbot program is organized into three phases: the first two deliver SDL content for knowledge acquisition through natural conversation, greetings, emoticons, support messages, photos, and videos, while "the third stage, structured as case-based learning, students can explore and learn about nursing care for situations in which alarms occur during mechanical ventilation." Three scenarios cover high-pressure, low-pressure, and high respiration alarm cases, with feedback regardless of response correctness.

## Design Implications

### Context
#### Requirements
- Content structured from a prior literature analysis identifying mechanical ventilation learning content; preliminary survey with an ICU nurse and a nursing student informed interface adjustments
#### Constraints
- Scenarios are limited to the three alarm case types the authors built (high-pressure, low-pressure, high respiration)

### Target Learners
- fourth-year undergraduate nursing students

### Learning Goals
- mechanical ventilation nursing knowledge and alarm response decision-making
- self-directed learning

### Claims
- [Chatbot Sdl Raises Clinical Reasoning Competency](../claims/chatbot-sdl-raises-clinical-reasoning-competency.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **SDL content I** (acquire knowledge): no wiki element named. Delivers self-directed learning content for knowledge acquisition through natural conversation.
2. **SDL content II** (acquire knowledge): no wiki element named. Continues SDL content delivery with greetings, emoticons, support messages, photos, and videos.
3. **Case-based alarm scenarios** (apply knowledge): [Case-Based Learning](../elements/case-based-learning.md). Explores and learns nursing care for situations in which alarms occur during mechanical ventilation across three scenarios, with feedback regardless of response correctness.

## Related Designs
- 

## Examples
-

## Key Sources
- Han Jeong-won, Park Junhee, Lee Hanna. (2025). Development and effects of a chatbot education program for self-directed learning in nursing students. BMC Medical Education. https://doi.org/10.1186/s12909-025-07316-2
