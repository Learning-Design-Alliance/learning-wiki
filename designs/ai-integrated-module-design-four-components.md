---
type: design
id: ai-integrated-module-design-four-components
title: AI-integrated module design combining lesson plans, videos, AI exercises, and curated readings
description: "The course redesign organizes each module around \"four core components that support scaffolded learning—lesson plans, short videos, AI-focused exercises, and curated readings\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: hosseini-2026
    resource: "https://arxiv.org/abs/2605.05472"
    title: "Hosseini, H. (2026). The Pedagogy of AI Mistakes: Fostering Higher-Order Thinking. https://arxiv.org/abs/2605.05472"
    author: Hosseini, H
---

# AI-integrated module design combining lesson plans, videos, AI exercises, and curated readings

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course redesign organizes each module around "four core components that support scaffolded learning—lesson plans, short videos, AI-focused exercises, and curated readings". Lesson plans state explicit learning outcomes framed by What/Why/How questions; 4–10 minute videos create a flipped-classroom dynamic; weekly AI Modules include prompting strategies, failure-mode analysis, and a recurring Santa's Workshop case study; curated readings reinforce foundations. Together these "systematically advance students from foundational knowledge to higher-order analysis, evaluation, and creation, aligning with Bloom's Taxonomy of learning".

## Design Implications

### Context
#### Requirements
- Modules must include AI-focused exercises that require students to inspect, diagnose, and revise AI-generated outputs
#### Constraints
- The design was deployed in a single-section, asynchronously delivered undergraduate database design course

### Target Learners
- undergraduate computer science students in a database design course

### Learning Goals
- database design competency (ER modeling, normalization, SQL, NoSQL)
- prompt engineering and AI error analysis
- metacognitive reflection

### Claims
- [Ai Learning Companion Critique Refinement Framework](ai-learning-companion-critique-refinement-framework.md) [+M]

## Patterns Used
- [Structured AI Prompting Cycle](../patterns/structured-ai-prompting-cycle.md): its weekly AI modules teach prompting strategies and run exercises where students inspect, diagnose, and revise AI-generated outputs (e.g., the Santa's Workshop case), cycling prompt–evaluate–refine

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Frame outcomes** (orient): no wiki element named. State explicit learning outcomes framed by What/Why/How questions in lesson plans.
2. **Watch short videos** (present): no wiki element named. Watch 4–10 minute videos that create a flipped-classroom dynamic before applying ideas.
3. **Work AI modules** (practice): [Erroneous Examples](../elements/erroneous-examples.md). Inspect, diagnose, and revise AI-generated outputs, cycling prompt–evaluate–refine through the Santa's Workshop case.
4. **Read curated texts** (reinforce): [Assigned Readings](../elements/assigned-readings.md). Engage curated readings that reinforce foundational knowledge.

## Related Designs
- 

## Examples
-

## Key Sources
- Hosseini, H. (2026). The Pedagogy of AI Mistakes: Fostering Higher-Order Thinking. https://arxiv.org/abs/2605.05472. [doi:10.48550/arxiv.2605.05472](https://doi.org/10.48550/arxiv.2605.05472)
