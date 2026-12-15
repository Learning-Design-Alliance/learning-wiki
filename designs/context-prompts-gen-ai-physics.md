---
type: design
id: context-prompts-gen-ai-physics
title: "Context prompts: instructor-designed prompts defining role, task, and boundaries of a Gen AI interaction"
description: "The article's central framework is the context prompt: instructor-designed prompts that establish guidelines for generative AI to follow during student interactions."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: miguel-rodriguez-and-peter-wulff-2026
    resource: "https://arxiv.org/abs/2609.22578"
    title: "Miguel Rodriguez and Peter Wulff. (2026). Artificial Intelligence Driven Physics Assignments using Context Prompts. https://arxiv.org/abs/2609.22578"
    author: Miguel Rodriguez and Peter Wulff
---

# Context prompts: instructor-designed prompts defining role, task, and boundaries of a Gen AI interaction

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's central framework is the context prompt: instructor-designed prompts that establish guidelines for generative AI to follow during student interactions. The authors write that through a context prompt, instructors establish guidelines for Gen AI to follow that can guide students in exploration and reflection activities, and that it is important to provide Gen AI specific guidelines in order to scaffold it to stay on target. The prompt is prioritized at the start of the chat and maintained across the conversation.

## Design Implications

### Context
#### Requirements
- The context prompt must contain key elements of prompt engineering so that the outputs remain constrained and on-target
#### Constraints
- Gen AI models are not equal, and the choice of platform matters

### Target Learners
- university students in introductory physics

### Learning Goals
- conceptual understanding of physics topics through AI-guided dialogue

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Context prompt opens the chat** (frames): [Prompts](../elements/prompts.md). The instructor-designed context prompt establishes the guidelines the Gen AI follows for the student interaction.
2. **AI-guided exploration** (guides): [Guided Inquiry](../elements/guided-inquiry.md). The student explores introductory physics concepts through dialogue with the Gen AI, which the prompt scaffolds to stay on target.
3. **Reflection** (reflects): no wiki element named. The student reflects on the physics content within the same prompt-guided conversation.

## Related Designs
- 

## Examples
-

## Key Sources
- Miguel Rodriguez and Peter Wulff. (2026). Artificial Intelligence Driven Physics Assignments using Context Prompts. https://arxiv.org/abs/2609.22578
