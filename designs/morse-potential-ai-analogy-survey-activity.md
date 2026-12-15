---
type: design
id: morse-potential-ai-analogy-survey-activity
title: AI-integrated analogy-generation survey activity on the Morse potential curve
description: "A 14-question open-ended online extra-credit activity (worth 1% of the course grade) administered via Qualtrics in Week 11 of a first-semester calculus-based physics course with Spring 2024 enrollment N = 1446."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: amogh-sirnoorkar-2025
    resource: "https://arxiv.org/abs/2511.04290"
    title: "Amogh Sirnoorkar, Winter Allen, Syed Furqan Abbas Hashmi, and N. Sanjay Rebello. (2025). Examining Student and AI Generated Personalized Analogies in Introductory Physics. https://arxiv.org/abs/2511.04290"
    author: Amogh Sirnoorkar, Winter Allen, Syed Furqan Abbas Hashmi, and N. Sanjay Rebello
---

# AI-integrated analogy-generation survey activity on the Morse potential curve

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A 14-question open-ended online extra-credit activity (worth 1% of the course grade) administered via Qualtrics in Week 11 of a first-semester calculus-based physics course with Spring 2024 enrollment N = 1446. Students explained the Morse potential curve themselves, to second graders, and in preferred contexts, then repeated the tasks with generative AI, compared paired responses side by side, and reflected on perceived ease and usefulness. AI tasks were designed to align with three UNESCO-derived criteria for responsible AI use: non-critical accuracy, verifiability via course materials, and student responsibility through critiquing AI content.

## Design Implications

### Context
#### Requirements
- Access to a generative AI platform and course materials students can use to verify AI outputs; the Morse potential curve must already have been introduced in class
#### Constraints
- Data analysis retained 839 of 1243 respondents after removing 404 incomplete responses; 25 AI responses were excluded as contextually irrelevant due to improper prompting

### Target Learners
- first-semester calculus-based physics students, primarily future engineers

### Learning Goals
- explaining the Morse potential curve through spontaneous and self-generated analogies and critiquing AI-generated explanations

### Claims
- [Ai Explanations Predominantly Analogies Morse](../claims/ai-explanations-predominantly-analogies-morse.md) [+M]
- [Perceived Ease Preferred Contexts Versus Second Graders](../claims/perceived-ease-preferred-contexts-versus-second-graders.md) [+M]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): students first commit to their own explanations of the Morse potential curve, then repeat the tasks with generative AI, juxtapose the paired responses side by side, and critique them by reflecting on ease, usefulness, and AI accuracy against course materials

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Self-explain the curve** (generate): [Generative Processing](../elements/generative-processing.md). Students explain the Morse potential curve in their own words.
2. **Explain to second graders** (simplify): [Elaboration](../elements/elaboration.md). Students re-explain the curve for a young audience.
3. **Explain in preferred contexts** (connect): [Analogies and prior knowledge activation](../elements/analogies-and-prior-knowledge-activation.md). Students generate analogies drawn from contexts they choose themselves.
4. **Repeat with generative AI** (compare-source): no wiki element named. Students prompt generative AI to perform the same explanation tasks.
5. **Compare paired responses** (contrast): [Comparing Cases](../elements/comparing-cases.md). Students examine their own and the AI's explanations side by side.
6. **Reflect on ease and usefulness** (evaluate): [Self-Assessment](../elements/self-assessment.md). Students judge how easy and useful each response felt.

## Related Designs
- 

## Examples
-

## Key Sources
- Amogh Sirnoorkar, Winter Allen, Syed Furqan Abbas Hashmi, and N. Sanjay Rebello. (2025). Examining Student and AI Generated Personalized Analogies in Introductory Physics. https://arxiv.org/abs/2511.04290
