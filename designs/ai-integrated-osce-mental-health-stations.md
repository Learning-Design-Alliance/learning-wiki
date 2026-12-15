---
type: design
id: ai-integrated-osce-mental-health-stations
title: AI-integrated objective structured clinical examination with three simulation-based stations plus care-plan writing
description: "An OSCE structure embedding the AI-simulated patient across stations: a live voice interaction assessing therapeutic communication with a structured rubric, a viva voce on clinical presentation and management, and a v..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: amina-ahmad-2026
    resource: "https://doi.org/10.2196/78161"
    title: "Amina Ahmad, Janisha Kavumpurath, Raheesa Kader, Muna Altamimi, Monia El Hajj, Fatma Refaat Ahmed Ahmed, Muhammad Arsyad Subu, Taliaa Yafei, Hind Rashed Ali, Idil Saleh, Nabeel Al-Yateem. (2026). Voices of Innovation: Reflective Report on Integrating Artificial Intelligence–Simulated Mental Health Patient Scenarios Into Undergraduate Nursing Education in the United Arab Emirates. JMIR Medical Education. https://doi.org/10.2196/78161"
    author: Amina Ahmad, Janisha Kavumpurath, Raheesa Kader, Muna Altamimi, Monia El Hajj, Fatma Refaat Ahmed Ahmed, Muhammad Arsyad Subu, Taliaa Yafei, Hind Rashed Ali, Idil Saleh, Nabeel Al-Yateem
---

# AI-integrated objective structured clinical examination with three simulation-based stations plus care-plan writing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An OSCE structure embedding the AI-simulated patient across stations: a live voice interaction assessing therapeutic communication with a structured rubric, a viva voce on clinical presentation and management, and a voice-only guided full mental status examination using behavioral cues such as "fidgets with hands" and "avoids eye contact". Students received 5 minutes of preparation per randomly assigned case and 30 minutes afterward to record findings and formulate a nursing care plan. The authors present this as ensuring assessment consistency.

## Design Implications

### Context
#### Requirements
- A pool of prepared case scenarios containing presenting problem, history, diagnosis, medications, and risk factors
#### Constraints
- The current implementation included no formal validation, reliability testing, or outcome comparisons

### Target Learners
- undergraduate nursing students in mental health practicum

### Learning Goals
- therapeutic communication
- mental status examination
- clinical reasoning
- care planning

### Claims
- [Ai Osce Standardization Assertion](../claims/ai-osce-standardization-assertion.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Case preparation** (prepare): [Problem Scenario](../elements/problem-scenario.md). Receives a randomly assigned case from the prepared scenario pool and prepares for five minutes before the stations.
2. **Therapeutic communication station** (interact): [Role-Playing](../elements/role-playing.md). Holds a live voice interaction with the AI-simulated patient, assessed on therapeutic communication against a structured rubric.
3. **Viva voce station** (assess): [Assess performance](../elements/assess-performance.md). Answers an oral viva voce on clinical presentation and management.
4. **Mental status examination station** (examine): [Simulation](../elements/simulation.md). Conducts a voice-only guided full mental status examination, reading behavioral cues from the AI-simulated patient.
5. **Care plan writing** (document): [Application of Knowledge](../elements/application-of-knowledge.md). Records findings and formulates a nursing care plan for the assigned case within thirty minutes.

## Related Designs
- 

## Examples
-

## Key Sources
- Amina Ahmad, Janisha Kavumpurath, Raheesa Kader, Muna Altamimi, Monia El Hajj, Fatma Refaat Ahmed Ahmed, Muhammad Arsyad Subu, Taliaa Yafei, Hind Rashed Ali, Idil Saleh, Nabeel Al-Yateem. (2026). Voices of Innovation: Reflective Report on Integrating Artificial Intelligence–Simulated Mental Health Patient Scenarios Into Undergraduate Nursing Education in the United Arab Emirates. JMIR Medical Education. https://doi.org/10.2196/78161
