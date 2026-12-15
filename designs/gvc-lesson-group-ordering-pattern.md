---
type: design
id: gvc-lesson-group-ordering-pattern
title: Grammar-Vocabulary-Conversation lesson groups with fixed instructional ordering within Concept Blocks
description: Each Concept Block is organized as a sequence of GVC groups, each pairing a grammar lesson, a vocabulary lesson, and a conversation lesson.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: nicy-scaria-2026
    resource: "https://arxiv.org/abs/2604.22770"
    title: "Nicy Scaria, Silvester John Joseph Kennedy, and Deepak Subramani. (2026). Learning in Blocks: A Multi Agent Debate Assisted Personalized Adaptive Learning Framework for Language Learning. Preprint, to appear in International Conference on Artificial Intelligence in Education (LNAI). https://arxiv.org/abs/2604.22770"
    author: Nicy Scaria, Silvester John Joseph Kennedy, and Deepak Subramani
---

# Grammar-Vocabulary-Conversation lesson groups with fixed instructional ordering within Concept Blocks

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
Each Concept Block is organized as a sequence of GVC groups, each pairing a grammar lesson, a vocabulary lesson, and a conversation lesson. The curriculum enforces a fixed progression within each group: "The ordering constraint, Gt,i → V t,i → Ct,i, guarantees that structural and lexical knowledge precede use." A coverage condition requires that each conversation task's minimal lexical requirements draw only on vocabulary introduced in the current or prior groups, so task completion depends only on previously taught content. Conversation lessons operationalize grammatical rules and lexical sets in contextualized communicative use, with objectives derived from the CEFR Companion Volume.

## Design Implications

### Context
#### Requirements
- Conversation tasks must be specified with minimal lexical requirements covered by current or prior vocabulary lessons
- Learning objectives derived from CEFR descriptors
#### Constraints
- Instantiated and evaluated at CEFR A2 (Spoken Interaction) level

### Target Learners
- English learners working toward CEFR A2 proficiency

### Learning Goals
- Applying grammar rules and vocabulary in contextualized conversation

### Claims
- [Learning In Blocks Cohort Largest Gains](../claims/learning-in-blocks-cohort-largest-gains.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Grammar lesson** (teach structure): no wiki element named. Delivers the group's grammar lesson so structural knowledge is in place before any use.
2. **Vocabulary lesson** (teach lexis): no wiki element named. Introduces the lexical set the conversation task will draw on, covering its minimal lexical requirements.
3. **Conversation lesson** (apply in use): [Practice](../elements/practice.md). Has learners operationalize the taught grammar rules and lexical sets in contextualized communicative use.

## Related Designs
- 

## Examples
-

## Key Sources
- Nicy Scaria, Silvester John Joseph Kennedy, and Deepak Subramani. (2026). Learning in Blocks: A Multi Agent Debate Assisted Personalized Adaptive Learning Framework for Language Learning. Preprint, to appear in International Conference on Artificial Intelligence in Education (LNAI). https://arxiv.org/abs/2604.22770
