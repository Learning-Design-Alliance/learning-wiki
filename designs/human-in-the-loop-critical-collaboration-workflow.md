---
type: design
id: human-in-the-loop-critical-collaboration-workflow
title: Human-in-the-loop human–AI–human collaboration workflow for critical prompt engineering
description: "A six-step structured workflow introduced in Week 3 to scaffold critical human–AI–human collaboration: cognitive activation before prompting, prompt formulation, AI output generation, critical evaluation with fact and..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: deliang-wang-and-cunling-bian-2026
    resource: "https://arxiv.org/abs/2607.28630"
    title: "Deliang Wang and Cunling Bian. (2026). Scaffolding Critical Engagement with GenAI: Transforming Ethnic Minority Preparatory Students’ Collaborative Discourse in Prompt Engineering Tasks. https://arxiv.org/abs/2607.28630"
    author: Deliang Wang and Cunling Bian
---

# Human-in-the-loop human–AI–human collaboration workflow for critical prompt engineering

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A six-step structured workflow introduced in Week 3 to scaffold critical human–AI–human collaboration: cognitive activation before prompting, prompt formulation, AI output generation, critical evaluation with fact and bias checking as gatekeeping, iterative refinement via new prompts, and group consensus on final internalization. The article states that "Drawing on the principle of cognitive activation, students were instructed to generate their own initial ideas before querying the AI", a step explicitly intended to mitigate offloading and reduce anchoring effects. Groups applied the workflow in a TikTok script co-creation task using DeepSeek.

## Design Implications

### Context
#### Requirements
- Groups treat AI outputs as provisional materials requiring fact-checking and scrutiny for potential bias rather than authoritative answers
- Students generate their own initial ideas before querying the AI
#### Constraints
- 

### Target Learners
- ethnic minority preparatory students in higher education

### Learning Goals
- critical evaluation of AI-generated content
- prompt engineering skill

### Claims
- [Scaffolded Strategy Talk Repurposed Critical Evaluation](../claims/scaffolded-strategy-talk-repurposed-critical-evaluation.md) [+M]
- [Prompt Self Efficacy Significant Increase](../claims/prompt-self-efficacy-significant-increase.md) [+M]

## Patterns Used
- [Structured AI Prompting Cycle](../patterns/structured-ai-prompting-cycle.md): the design's core sequence runs the cycle in its setting: students craft prompts for the TikTok script task, critically evaluate DeepSeek's output against fact-checking and bias criteria, refine via new prompts, and consolidate through group consensus on the final internalization
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): the workflow gates the AI: students generate their own initial ideas before any AI output (cognitive activation against offloading and anchoring), treat AI output as provisional material subject to human fact/bias gatekeeping, and reserve the final decision for the group consensus rather than the AI

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Cognitive activation** (activates prior ideas): [Invention](../elements/invention.md). Students generate their own initial ideas before querying the AI, to mitigate offloading and reduce anchoring.
2. **Prompt formulation** (crafts prompts): [Question Formulation](../elements/question-formulation.md). Students formulate prompts to query DeepSeek for the TikTok script co-creation task.
3. **AI output generation** (produces AI material): no wiki element named. The AI generates output that groups treat as provisional material rather than authoritative answers.
4. **Critical evaluation** (gatekeeps AI output): [Resource Evaluation](../elements/resource-evaluation.md). Students critically evaluate the AI output, fact-checking and checking for bias as gatekeeping.
5. **Iterative refinement** (refines via new prompts): [Model Revision](../elements/model-revision.md). Students refine the output through new prompts based on their evaluation.
6. **Group consensus** (consolidates final version): [Consensus Discussion](../elements/consensus-discussion.md). The group reaches consensus on the final internalization of the co-created script.

## Related Designs
- 

## Examples
-

## Key Sources
- Deliang Wang and Cunling Bian. (2026). Scaffolding Critical Engagement with GenAI: Transforming Ethnic Minority Preparatory Students’ Collaborative Discourse in Prompt Engineering Tasks. https://arxiv.org/abs/2607.28630
