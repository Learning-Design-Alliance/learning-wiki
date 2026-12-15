---
type: design
id: light-touch-ai-literacy-warning
title: Light-touch AI literacy warning about LLM persuasion and selective information
description: "A brief pre-conversation warning telling users that LLMs \"can be 'prompted' to persuade or manipulate\" and \"may present information in a biased or selective way, emphasizing one side of an issue.\" The general version..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: reed-orchinik-2026
    resource: "https://arxiv.org/abs/2609.16432"
    title: "Reed Orchinik, David Rand. (2026). A light-touch AI literacy intervention helps protect against AI political persuasion. https://arxiv.org/abs/2609.16432"
    author: Reed Orchinik, David Rand
---

# Light-touch AI literacy warning about LLM persuasion and selective information

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A brief pre-conversation warning telling users that LLMs "can be 'prompted' to persuade or manipulate" and "may present information in a biased or selective way, emphasizing one side of an issue." The general version was shown identically worded in both studies; Study 2 added a specific version disclosing which direction the model was instructed to argue. It is a minimal, text-only intervention shown before a conversation with an LLM assigned to persuade.

## Design Implications

### Context
#### Requirements
- Delivered before the user converses with an LLM; the conversation must last at least three exchanges in the evaluated design
#### Constraints
- Tested only on political attitudes on contested issues with compelling arguments on both sides; the authors state effectiveness may differ in domains involving factual beliefs, e.g. conspiracy theories

### Target Learners
- Adult U.S. online panel participants (CloudResearch Connect)

### Learning Goals
- Recognizing that AI systems can be prompted to persuade and may present information selectively, creating resistance to AI persuasion attempts

### Claims
- [Ai Literacy Warning Halves Ai Political Persuasion](../claims/ai-literacy-warning-halves-ai-political-persuasion.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-conversation warning** (Forewarn): [Provide guidance](../elements/provide-guidance.md). Shows a brief text warning that LLMs can be prompted to persuade or manipulate and may present information selectively, before the user talks to the model.
2. **Persuasive LLM conversation** (Converse): no wiki element named. Has the user converse with an LLM assigned to persuade for at least three exchanges.

## Related Designs
- 

## Examples
-

## Key Sources
- Reed Orchinik, David Rand. (2026). A light-touch AI literacy intervention helps protect against AI political persuasion. https://arxiv.org/abs/2609.16432
