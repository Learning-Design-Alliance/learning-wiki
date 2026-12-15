---
type: design
id: multi-agent-teacher-in-the-loop-architecture
title: Multi-agent teacher-in-the-loop architecture for context personalization
description: The article introduces a multi-agent, teacher-in-the-loop architecture for context personalization in which a teacher enters a base problem and desired topic, an LLM generates the problem, and then four AI agents eval...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: walkington-2025
    title: Walkington, C., Beauchamp, T., Ikram, F., Koçyiğit Gürbüz, M., Xia, F., Lee, M., Lan, A. (2025). Mathematics Teachers’ Interactions with a Multi-Agent System for Personalized Problem Generation.
    author: Walkington, C., Beauchamp, T., Ikram, F., Koçyiğit Gürbüz, M., Xia, F., Lee, M., Lan, A
---

# Multi-agent teacher-in-the-loop architecture for context personalization

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article introduces a multi-agent, teacher-in-the-loop architecture for context personalization in which a teacher enters a base problem and desired topic, an LLM generates the problem, and then four AI agents evaluate it using criteria each specializes in: mathematical accuracy, authenticity, readability, and realism. Each agent has a specified role and prompt and returns a binary pass/fail decision. Failed cases trigger a refinement agent that revises the problem, iterating until all evaluations pass or a maximum of five refinement steps is reached. After refinement, teachers can further author the problem before submitting it.

## Design Implications

### Context
#### Requirements
- A teacher provides a base problem and a topic, and can choose whether to retain or modify the original numerical values
#### Constraints
- The process iterates until all agent evaluations pass or a maximum number of refinement steps is reached (five in this study)

### Target Learners
- Middle school mathematics students (7th grade)

### Learning Goals
- Personalized mathematics word problems aligned to student interests

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Provide base problem and topic** (input): no wiki element named. The teacher supplies a base problem and desired topic, choosing whether to retain or modify the original numerical values.
2. **Generate the problem** (generation): no wiki element named. An LLM generates a math word problem from the teacher's base problem and topic.
3. **Evaluate with specialized agents** (evaluation): no wiki element named. Four AI agents check the generated problem for mathematical accuracy, authenticity, readability, and realism, each returning a pass/fail decision.
4. **Refine failed problems** (revision): [Model Revision](../elements/model-revision.md). A refinement agent revises problems that failed evaluation, iterating until all agents pass or five refinement steps are reached.
5. **Author and submit** (finalize): no wiki element named. The teacher further authors the refined problem before submitting it.

## Principles Applied
- [Personalization](../principles/personalization.md)

## Related Designs

- [Four specialized evaluation agents for LLM-generated problems](four-specialized-evaluation-agents-llm-problems.md)
- [Multi-agent generate–validate–revise framework with four specialized validator agents for math problem personalization](multi-agent-generate-validate-revise-personalization-framework.md)
- [MAIC: an LLM-driven multi-agent online course framework balancing scalability and adaptivity](maic-multi-agent-course-framework.md)

## Examples
-

## Key Sources
- Walkington, C., Beauchamp, T., Ikram, F., Koçyiğit Gürbüz, M., Xia, F., Lee, M., Lan, A. (2025). Mathematics Teachers’ Interactions with a Multi-Agent System for Personalized Problem Generation. [doi:10.1007/978-3-032-29770-9_5](https://doi.org/10.1007/978-3-032-29770-9_5)
