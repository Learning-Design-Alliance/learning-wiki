---
type: strategy
id: llm-assistive-drafting-halo-scenarios
title: Use LLMs with detailed, structured prompts as assistive drafting tools for high-acuity low-occurrence (HALO) simulation scenarios, with iterative expert feedback
description: The authors recommend using LLMs as assistive drafting tools to expand the scarce library of HALO resuscitation scenarios, with outputs undergoing rigorous expert review and iterative refinement.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: xu-c-2026
    resource: "https://doi.org/10.1186/s13049-026-01632-2"
    title: "Xu C, Zhou M, Wang D, Zhang Q, Liu J-Q, Fung G, Wong M, Xue Y, Schmölzer GM, Cheung P-Y. (2026). Feasibility and challenges of large language model (LLM)-generated neonatal resuscitation simulations: a multicenter exploratory study. Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine. https://doi.org/10.1186/s13049-026-01632-2"
    author: Xu C, Zhou M, Wang D, Zhang Q, Liu J-Q, Fung G, Wong M, Xue Y, Schmölzer GM, Cheung P-Y
---

# Use LLMs with detailed, structured prompts as assistive drafting tools for high-acuity low-occurrence (HALO) simulation scenarios, with iterative expert feedback

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (2 for, 2 mixed, 2 against) · 1 study (1 design), `q2` · 1 of 1 report an effect size · 6 claims rest on one study

## Description
The authors recommend using LLMs as assistive drafting tools to expand the scarce library of HALO resuscitation scenarios, with outputs undergoing rigorous expert review and iterative refinement. They note that "Refining prompts through iterative testing and human fine-tuning represents an emerging practice" that can enhance LLM performance, and that the study's prompt used a task decomposition approach with templates.

## Design Implications

### Context
#### Requirements
- structured, task-decomposition prompts describing the simulation plan components
- iterative educator feedback incorporated to refine model outputs
#### Constraints
- LLM outputs are inherently variable because generation is probabilistic; performance reflects the models only at the time of testing

### Target Learners
- NRP instructors and NICU practitioners

### Target Learning Goals
- preparedness for rare, high-acuity neonatal resuscitation events

## Claims

- [ChatGPT-4o-generated neonatal resuscitation simulation scenarios received overall evaluation scores comparable to NRP scenarios as rated by blinded instructors](../claims/chatgpt-scenarios-comparable-to-nrp-overall.md) [+W]
- [ChatGPT-generated scenarios scored significantly higher than NRP scenarios on debriefing design (r = 0.25)](../claims/chatgpt-superior-debriefing-design.md) [+W]
- [Instructor qualitative feedback found ChatGPT strong in objectives and structured debriefing but deficient in consistent provision of dynamic vital signs](../claims/chatgpt-vital-signs-provision-deficiency.md) [~W]
- [DeepSeek-R1 scenarios scored lower than NRP scenarios on information provision, problem-solving efficacy, and scenario fidelity](../claims/deepseek-lower-information-problem-solving-fidelity.md) [-W]
- [DeepSeek-R1 scenarios scored lower than NRP scenarios in overall evaluation (r = 0.28)](../claims/deepseek-lower-overall-than-nrp.md) [-W]
- [AI hallucination scores did not differ between ChatGPT-4o and DeepSeek-R1, and both LLMs exhibited NRP algorithm deviations](../claims/llm-hallucination-no-difference-both-deviate.md) [~W]

## Related Strategies

- [Expert-supervised AI-assisted virtual patient authoring via constrained prompting and iterative follow-up prompting](expert-supervised-iterative-prompting-vp-authoring.md)
- [Teachers iteratively refine LLM-simulated student ideas with classroom context before instructional use](iterative-teacher-llm-refinement-strategy.md)
- [Treat AI-generated lesson plans as drafts requiring teacher evaluation, adaptation, and pedagogical judgment](ai-lesson-plans-as-drafts-requiring-teacher-adaptation.md)
- [Deploy AI-generated questions only for formative self-assessment with structured expert review before use](expert-review-before-ai-question-deployment.md)
- [Use GPT-4o to assist instructors in drafting lesson plans and generating test questions around specific clinical knowledge points, with expert oversight](gpt4o-lesson-plan-and-item-generation-strategy.md)
- [Position AI writing-support systems as adjuncts to supervision and prompts for reflective dialogue rather than authoritative sources of truth](ai-writing-support-as-adjunct-to-supervision.md)

## Examples
-

## Key Sources
- Xu C, Zhou M, Wang D, Zhang Q, Liu J-Q, Fung G, Wong M, Xue Y, Schmölzer GM, Cheung P-Y. (2026). Feasibility and challenges of large language model (LLM)-generated neonatal resuscitation simulations: a multicenter exploratory study. Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine. https://doi.org/10.1186/s13049-026-01632-2
