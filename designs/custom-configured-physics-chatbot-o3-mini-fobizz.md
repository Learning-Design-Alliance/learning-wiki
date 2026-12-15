---
type: design
id: custom-configured-physics-chatbot-o3-mini-fobizz
title: Custom-configured pedagogical AI chatbot for physics problem solving (OpenAI o3-mini via Fobizz)
description: "The study's chatbot condition used OpenAI's o3-mini model accessed via the Fobizz platform, with pedagogical behavior shaped through an iterative prompt-refinement cycle."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: e-becker-2025
    resource: "https://arxiv.org/abs/2508.06254"
    title: "E. Becker, J. Wünsche, J. M. Veith, J. Schrader, and P. Bitzenbauer. (2025). From Cognitive Relief to Affective Engagement: An Empirical Comparison of AI Chatbots and Instructional Scaffolding in Physics Education. https://arxiv.org/abs/2508.06254"
    author: E. Becker, J. Wünsche, J. M. Veith, J. Schrader, and P. Bitzenbauer
---

# Custom-configured pedagogical AI chatbot for physics problem solving (OpenAI o3-mini via Fobizz)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The study's chatbot condition used OpenAI's o3-mini model accessed via the Fobizz platform, with pedagogical behavior shaped through an iterative prompt-refinement cycle. Each cycle evaluated responses to simulated student inputs against three criteria: "its ability to accurately assess a student's current understanding", posing guiding reflective questions rather than direct corrections, and a "build on what's right" principle of affirming correct reasoning before prompting reconsideration of flawed parts. The final system prompt instructed the chatbot to act as a supportive tutor guiding students toward independent problem solving and conceptual understanding.

## Design Implications

### Context
#### Requirements
- Pedagogical behavior depends on meticulous prompt engineering through iterative refinement cycles evaluated against expert-tutoring criteria.
#### Constraints
- The chatbot's practical effectiveness is dependent on the quality of its pedagogical design and underlying model; the authors note current AI tutors are not yet a perfect substitute for an expert human tutor.

### Target Learners
- ninth-grade physics students

### Learning Goals
- independent problem solving
- conceptual understanding of buoyancy

### Claims
- [Chatbot Affective Gains Over Textbook Physics](../claims/chatbot-affective-gains-over-textbook-physics.md) [+M]
- [Chatbot Tiered Support Reduce Cognitive Load Vs Textbook Physics](../claims/chatbot-tiered-support-reduce-cognitive-load-vs-textbook-physics.md) [+M]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): Running a conversational AI tutor whose pedagogical policy—shaped through iterative prompt refinement—guides ninth-grade physics students toward independent problem solving by assessing their understanding, asking guiding reflective questions instead of giving direct corrections, and building on what students got right

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Assess understanding** (diagnose): [Assess performance](../elements/assess-performance.md). The chatbot accurately assesses the student's current understanding of the physics problem.
2. **Guide with reflective questions** (guide): [Structured Questioning](../elements/structured-questioning.md). The chatbot poses guiding reflective questions rather than directly correcting the student.
3. **Build on what's right** (feedback): [Provide Feedback](../elements/provide-feedback.md). The chatbot affirms correct reasoning before prompting reconsideration of flawed parts.
4. **Toward independent problem solving** (fade support): no wiki element named. The tutor guides students toward independent problem solving and conceptual understanding.

## Related Designs
- 

## Examples
-

## Key Sources
- E. Becker, J. Wünsche, J. M. Veith, J. Schrader, and P. Bitzenbauer. (2025). From Cognitive Relief to Affective Engagement: An Empirical Comparison of AI Chatbots and Instructional Scaffolding in Physics Education. https://arxiv.org/abs/2508.06254
