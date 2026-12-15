---
type: design
id: ai-integrated-diagnostic-reasoning-web-application
title: Custom-built web application integrating an AI chatbot into a three-part diagnostic reasoning case
description: A custom-built web application integrated a GPT-4o-powered AI chatbot into a three-part acute kidney injury case requiring iterative Bayesian reasoning.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: hayden-robert-2026
    resource: "https://doi.org/10.1186/s12909-026-09979-x"
    title: "Hayden Robert, Blanco Maria, Ramesh Saradha, Epstein Scott, Trowbridge Robert. (2026). Diagnostic reasoning with and without AI: automation bias in pre-clerkship medical students. BMC Medical Education. https://doi.org/10.1186/s12909-026-09979-x"
    author: Hayden Robert, Blanco Maria, Ramesh Saradha, Epstein Scott, Trowbridge Robert
---

# Custom-built web application integrating an AI chatbot into a three-part diagnostic reasoning case

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A custom-built web application integrated a GPT-4o-powered AI chatbot into a three-part acute kidney injury case requiring iterative Bayesian reasoning. Within each part of the case, students first ranked their differential diagnoses without AI access, and the integrated AI chatbot then became available for students to refine their reasoning and adjust their rankings on a voluntary basis. Students could submit up to 10 prompts across the whole case.

## Design Implications

### Context
#### Requirements
- Students must select and include relevant clinical information in their prompts, as the chatbot did not have automatic access to the clinical case data
#### Constraints
- The chatbot was powered by GPT-4o, the most capable model available at implementation in August 2025

### Target Learners
- Second-year pre-clerkship medical students

### Learning Goals
- Diagnostic reasoning
- Differential diagnosis ranking

### Claims
- 

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): students first commit to differential rankings without AI access, then use the chatbot's input to refine their reasoning and adjust rankings, repeating the commit-then-revise cycle across the three case parts

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Case part** (situate): [Case-Based Learning](../elements/case-based-learning.md). Work through each part of a three-part acute kidney injury case requiring iterative Bayesian reasoning.
2. **Unaided ranking** (commit): [Prediction](../elements/prediction.md). Rank their differential diagnoses on their own before the chatbot becomes available.
3. **Chatbot-assisted refinement** (refine): [Model Revision](../elements/model-revision.md). Voluntarily submit up to 10 chatbot prompts to refine their reasoning and adjust their rankings.

## Related Designs

- [Aspen: a prompt-engineered AI chatbot peer mentor for inquiry revision](aspen-ai-chatbot-peer-mentor.md)
- [Jordan Chatbot: a unit-specific GPT-4o pedagogical support agent grounded in constructivist and socio-cultural learning theory](jordan-chatbot-unit-specific-gpt4o-agent.md)
- [Custom-built online waves module with simulations integrated with a chatbot](waves-module-simulations-integrated-chatbot.md)
- [Custom LLM practice platform with validated offloading classifier for extent-of-support labeling](llm-practice-platform-offloading-classifier.md)
- [ExperiMentor: a custom GPT-based chatbot that generates and executes Python code for guided physics data analysis](experimentor-custom-gpt-physics-chatbot.md)

## Examples
-

## Key Sources
- Hayden Robert, Blanco Maria, Ramesh Saradha, Epstein Scott, Trowbridge Robert. (2026). Diagnostic reasoning with and without AI: automation bias in pre-clerkship medical students. BMC Medical Education. https://doi.org/10.1186/s12909-026-09979-x
