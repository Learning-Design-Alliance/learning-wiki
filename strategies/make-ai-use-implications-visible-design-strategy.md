---
type: strategy
id: make-ai-use-implications-visible-design-strategy
title: Design AI learning assistants to make the implications of AI use visible rather than restricting assistance
description: "The article derives practical design recommendations for reducing deskilling risk without restricting LLM use: \"designers should make the implications of AI use visible, make complete-answer requests more deliberate,..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
sources:
  - id: sebastian-maier-2026
    resource: "https://arxiv.org/abs/2609.20143"
    title: "Sebastian Maier, Kai Schwabe, Manuel Schneider, and Stefan Feuerriegel. (2026). Designing Against Deskilling: Metacognitive Feedback Reduces Cognitive Offloading to LLM Assistants. arXiv. https://arxiv.org/abs/2609.20143"
    author: Sebastian Maier, Kai Schwabe, Manuel Schneider, and Stefan Feuerriegel
---

# Design AI learning assistants to make the implications of AI use visible rather than restricting assistance

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
The article derives practical design recommendations for reducing deskilling risk without restricting LLM use: "designers should make the implications of AI use visible, make complete-answer requests more deliberate, and support learning-oriented help-seeking." The mechanism is to keep assistance unrestricted while supporting learners' own regulation of how much cognitive work to hand over, rather than constraining what the assistant may provide, which the article notes can demotivate lower-proficiency learners or be circumvented.

## Design Implications

### Context
#### Requirements
- The assistant must leave offloading as an active, deliberate choice, providing complete answers only on explicit request, so feedback can target the learner's own decisions.
#### Constraints
- The evidence base is a single online experiment with adult participants practicing fraction arithmetic; the reward-style incentive approach showed no significant benefit for either preregistered outcome.

### Target Learners
- Adult learners using LLM assistants for practice-based skill development

### Target Learning Goals
- Reducing answer offloading; preserving unaided performance after AI-assisted practice

### Affordances
- Cognitive Offloading Llm Assisted Learning Answer Offloading

## Related Patterns
- [AI Tutoring](../patterns/ai-tutoring.md): carries out Configure the tutor

## Related Strategies

- [AI-assisted learning systems should scaffold cognitive development rather than replace it, and require active student contribution to preserve ownership](genai-systems-scaffold-not-replace-cognitive-development.md)
- [Calibrate assistant support forms to preserve users' cognitive participation rather than making every interaction tutor-like](calibrate-llm-support-forms-for-cognitive-participation.md)
- [Design AI configurations that preserve generative work: feedback-only audiences, generate-then-compare, and calibrated teaching interactions](preserve-generative-work-ai-configurations.md)
- [Supersede restriction-based education and advance toward education that makes new generations aware of the negative consequences of technology use.](move-beyond-restriction-based-screen-education.md)
- [Replace complete AI-generated solutions with active-learning scaffolding when students request help during programming practice](active-scaffolding-instead-of-llm-complete-solutions.md)

## Examples
-

## Key Sources
- Sebastian Maier, Kai Schwabe, Manuel Schneider, and Stefan Feuerriegel. (2026). Designing Against Deskilling: Metacognitive Feedback Reduces Cognitive Offloading to LLM Assistants. arXiv. https://arxiv.org/abs/2609.20143
