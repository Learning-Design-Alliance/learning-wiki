---
type: design
id: agentic-edge-content-generation-framework
title: A four-agent hierarchical framework for decentralized, culturally adaptive educational content generation on edge devices
description: "The article introduces an autonomous agent-orchestrated framework using \"four specialized CrewAI agents with hierarchical coordination\" for educational content generation on edge devices."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: ravi-gupta-2025
    resource: "https://arxiv.org/abs/2511.07437"
    title: "Ravi Gupta, Guneet Bhatia. (2025). Agentic Educational Content Generation for African Languages on Edge Devices. https://arxiv.org/abs/2511.07437"
    author: Ravi Gupta, Guneet Bhatia
---

# A four-agent hierarchical framework for decentralized, culturally adaptive educational content generation on edge devices

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article introduces an autonomous agent-orchestrated framework using "four specialized CrewAI agents with hierarchical coordination" for educational content generation on edge devices. The agents are a Curriculum Planning Agent using Markov Decision Processes for learning pathways, a Content Generation Agent interfacing with African Language Models using RLHF, a Linguistic Adaptation Agent, and an Assessment Synthesis Agent generating adaptive assessments using item response theory. Coordination occurs via message-passing for state synchronization.

## Design Implications

### Context
#### Requirements
- Requires edge hardware capable of running the African language models locally, and community partnership for cultural review of generated content
#### Constraints
- Designed for resource-constrained environments with limited internet connectivity; content generation depends on the small African language models it interfaces with

### Target Learners
- learners in Sub-Saharan Africa, including rural communities with unreliable internet

### Learning Goals
- access to culturally responsive educational content and assessments in indigenous African languages

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pathway planning** (plans pathway): no wiki element named. The learner is given a learning pathway that the Curriculum Planning Agent sequences with Markov Decision Processes.
2. **Content generation** (generates content): no wiki element named. The learner works through educational content that the Content Generation Agent produces by interfacing with African Language Models refined through RLHF.
3. **Linguistic adaptation** (adapts language): no wiki element named. The Linguistic Adaptation Agent tailors the generated content to the learner's indigenous African language and cultural context.
4. **Adaptive assessment** (assesses performance): [Assess performance](../elements/assess-performance.md). The learner's progress is measured with adaptive assessments that the Assessment Synthesis Agent generates using item response theory.

## Related Designs
- 

## Examples
-

## Key Sources
- Ravi Gupta, Guneet Bhatia. (2025). Agentic Educational Content Generation for African Languages on Edge Devices. https://arxiv.org/abs/2511.07437
