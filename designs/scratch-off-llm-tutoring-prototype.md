---
type: design
id: scratch-off-llm-tutoring-prototype
title: Interactive LLM tutoring prototype with scratch-off scaffolding reveal
description: An LLM-based tutoring prototype built as a design probe for studying interactive scaffolding.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: zixin-chen-2026
    resource: "https://doi.org/10.1145/3772363.3798931"
    title: "Zixin Chen, Haotian Li, Zhe Liu, Huamin Qu, and Xing Xie. 2026. From Passive Consumption to Active Interaction: Exploring Interactive LLM Scaffolding to Support Learning Engagement. In Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems (CHI EA '26). https://doi.org/10.1145/3772363.3798931"
    author: Zixin Chen, Haotian Li, Zhe Liu, Huamin Qu, and Xing Xie
---

# Interactive LLM tutoring prototype with scratch-off scaffolding reveal

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
An LLM-based tutoring prototype built as a design probe for studying interactive scaffolding. It has a Learning Material Zone for viewing the target proof and selecting the scaffolding condition, and a Chatbot Tutor Zone for question-driven interaction. "Under the interactive condition, scaffolded content within the responses (e.g., definitions or explanatory guidance) is initially masked and must be actively revealed through a mouse-based scratch-off interaction," while the non-interactive condition presents the same content as plain text. It uses the GPT-5.2 model with prompts encouraging hints, explanations, and step-by-step guidance, and switches to a quiz interface after the learning phase.

## Design Implications

### Context
#### Requirements
- The LLM must explicitly mark scaffolded content segments in its responses, which a client-side script detects to enable scratch-off interaction
#### Constraints
- Evaluated only in a controlled laboratory setting with eight computer science PhD students on two number theory proofs

### Target Learners
- college-level learners with undergraduate mathematics backgrounds

### Learning Goals
- comprehension of mathematical proofs
- engagement with scaffolded explanations

### Claims
- [Interactive Llm Scaffolding Quiz Score Trend](../claims/interactive-llm-scaffolding-quiz-score-trend.md) [+W]
- [Interactive Scaffolding No Workload Increase](../claims/interactive-scaffolding-no-workload-increase.md) [+M]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): running tutoring by software as an LLM chatbot whose scratch-off masking controls how much scaffolded content the tutor gives away while the learner works, with learning judged on an unaided post-phase quiz

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **View target proof** (orient): no wiki element named. The learner views the target proof in the Learning Material Zone and selects a scaffolding condition.
2. **Scratch-off tutor chat** (guide): [Provide guidance](../elements/provide-guidance.md). The learner drives question-driven interaction with the LLM chatbot tutor, actively scratching off masked scaffolded content to reveal hints and explanations.
3. **Post-phase quiz** (assess): [Assess performance](../elements/assess-performance.md). After the learning phase, the learner's comprehension is judged on an unaided quiz.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Zixin Chen, Haotian Li, Zhe Liu, Huamin Qu, and Xing Xie. 2026. From Passive Consumption to Active Interaction: Exploring Interactive LLM Scaffolding to Support Learning Engagement. In Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems (CHI EA '26). https://doi.org/10.1145/3772363.3798931
