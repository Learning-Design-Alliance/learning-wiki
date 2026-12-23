---
type: design
id: screen-free-reading-agent-design
title: Proposed screen-free reading agent with short sessions ending in a take-home question
description: "The paper proposes a conversational reading agent that \"works without a screen or with a screen that only shows the book, never video\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: cris-olmedo-2026
    resource: "https://orcid.org/0009-0008-7657-0751"
    title: "Cris Olmedo. (2026). Reading aloud with someone: Conversational agents for language and reading. Divina Machina Research Atelier, working paper DM-2026-29, version 1.0. https://orcid.org/0009-0008-7657-0751"
    author: Cris Olmedo
---

# Proposed screen-free reading agent with short sessions ending in a take-home question

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The paper proposes a conversational reading agent that "works without a screen or with a screen that only shows the book, never video". Sessions are short and end with a question the child can take to an adult, such as "will you tell Dad about it?", so that the conversation with the agent returns to conversation with people, as the paper says happens in social robotics for autism. The sample exchange is illustrative and not taken from any study.

## Design Implications

### Context
#### Requirements
- The agent must implement the multiple-input, error-attribution and confidence-threshold rules described in the paper.
#### Constraints
- The paper states the agent is not a replacement for speech and language therapy or professional assessment, and that the child's voice is sensitive biometric data.

### Target Learners
- children aged 3 to 6 with developmental language disorder
- children with dyslexia
- children with Down syndrome
- children using augmentative and alternative communication

### Learning Goals
- story comprehension and dialogic reading
- shared reading engagement
- language development

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Agent-led book talk** (converse): [Dialogic Reading](../elements/dialogic-reading.md). The child talks about the story with a screen-free conversational reading agent.
2. **Take-home question** (prompt): [Discussion Prompt](../elements/discussion-prompt.md). Each short session ends with a question the child can carry to an adult.
3. **Return to people** (transfer): no wiki element named. The child brings the question to an adult so talk moves from the agent back to people.

## Related Designs
- Multi Input Error Attribution Confidence Threshold

## Examples
-

## Key Sources
- Cris Olmedo. (2026). Reading aloud with someone: Conversational agents for language and reading. Divina Machina Research Atelier, working paper DM-2026-29, version 1.0. https://orcid.org/0009-0008-7657-0751
