---
type: design
id: calibrated-hybrid-feedback-model-eap
title: Calibrated hybrid feedback model for EAP writing instruction
description: The article proposes a hybrid model of feedback provision in which language instructors leverage generative AI to support formative assessment while maintaining pedagogical oversight.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: reza-farzi-2026
    resource: "https://doi.org/10.18192/olbij.v15i1.7773"
    title: "Reza Farzi. (2026). Human–AI Collaboration in Academic Writing Instruction: Calibrated Feedback Model for EAP. OLBI Journal. https://doi.org/10.18192/olbij.v15i1.7773"
    author: Reza Farzi
---

# Calibrated hybrid feedback model for EAP writing instruction

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes a hybrid model of feedback provision in which language instructors leverage generative AI to support formative assessment while maintaining pedagogical oversight. It works through calibrated prompts and pedagogical (re-)framing, so that GenAI supplies immediate comments on student writing and the instructor supplies depth and pedagogical value. The model is grounded in the study's finding that GenAI "can supplement human feedback effectively but will not replace it."

## Design Implications

### Context
#### Requirements
- Calibrated prompts designed by the instructor
- Instructor pedagogical oversight of the feedback process
#### Constraints
- GenAI supplements rather than replaces human feedback
- Intended for academic writing instruction in EAP contexts

### Target Learners
- first-year EAP students in higher education

### Learning Goals
- academic argumentative writing
- formative feedback on second language writing

### Claims
- [Chatgpt Feedback Aligns With Human Scoring But Weak On Rhetorical Structure](../claims/chatgpt-feedback-aligns-with-human-scoring-but-weak-on-rhetorical-structure.md) [+M]
- [Students Prefer Hybrid Ai Instructor Feedback](../claims/students-prefer-hybrid-ai-instructor-feedback.md) [+M]

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): delivering formative feedback on EAP writing, where the instructor sets the AI's role through calibrated prompts, students produce their writing before AI comments appear, and the instructor critically evaluates and pedagogically reframes every AI output so the human decision supersedes the AI's

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Student writing** (produce): no wiki element named. Write academic argumentative pieces that the hybrid feedback process responds to.
2. **GenAI comments** (immediate comments): [Immediate Feedback](../elements/immediate-feedback.md). Receive immediate AI-generated comments on their writing, produced through the instructor's calibrated prompts.
3. **Instructor reframing** (deepen): [Provide Feedback](../elements/provide-feedback.md). Receive the instructor's pedagogically reframed feedback that adds depth and pedagogical value on top of the AI comments.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs

- [Hybrid TA-plus-ChatGPT mediation model for AI-supported instruction](hybrid-ta-chatgpt-mediation-model.md)

## Examples
-

## Key Sources
- Reza Farzi. (2026). Human–AI Collaboration in Academic Writing Instruction: Calibrated Feedback Model for EAP. OLBI Journal. https://doi.org/10.18192/olbij.v15i1.7773
