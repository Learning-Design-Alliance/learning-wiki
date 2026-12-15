---
type: design
id: peer-instruction-concept-tests-qm-framework
title: Peer instruction with concept tests as a formative assessment framework for quantum mechanics
description: "Peer instruction, popularized by Mazur, structures lecture time around multiple-choice concept tests tied to core concepts: students first answer individually, then \"discuss with a partner the answers to the concept t..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: chandralekha-singh-and-guangtian-zhu-2010
    resource: "https://www.compadre.org/PER/"
    title: "Chandralekha Singh and Guangtian Zhu. (2010). Improving Students’ Understanding of Quantum Mechanics by Using Peer Instruction Tools. 2010 PERC Proceedings. https://www.compadre.org/PER/"
    author: Chandralekha Singh and Guangtian Zhu
---

# Peer instruction with concept tests as a formative assessment framework for quantum mechanics

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Peer instruction, popularized by Mazur, structures lecture time around multiple-choice concept tests tied to core concepts: students first answer individually, then "discuss with a partner the answers to the concept test questions and then they are polled" by clickers, cards, or hands before instructor-led discussion guided by the answer distribution. The authors adapt this framework to QM, embedding research-based concept tests at 10-15 minute intervals in lectures and exploiting verbal, graphical, and mathematical representations in sequences.

## Design Implications

### Context
#### Requirements
- Concept test questions prepared in advance with distractors based on common difficulties
- Instructor discussion of correct answers after polling, adapted to the distribution of student answers
#### Constraints
- Some questions require basic knowledge of calculus and linear algebra; complicated mathematical manipulations are not involved in any concept tests

### Target Learners
- junior-senior level undergraduate quantum mechanics students

### Learning Goals
- conceptual understanding of quantum mechanics, including bound and scattering states

### Claims
- [Qm Concept Tests Outperform Traditional Instruction](../claims/qm-concept-tests-outperform-traditional-instruction.md) [+M]

## Patterns Used
- [Peer Instruction](../patterns/peer-instruction.md): structuring QM lecture time around individual votes on research-based multiple-choice concept tests, peer discussion, revote, and instructor-led explanation guided by the answer distribution

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Individual vote** (initial commitment): [Individual Response](../elements/individual-response.md). Answers a research-based multiple-choice concept test alone before any discussion.
2. **Peer discussion** (compare answers): [Peer Discussion](../elements/peer-discussion.md). Discusses the concept test answers with a partner to work through disagreements.
3. **Revote** (re-poll): [ConcepTest](../elements/conceptest.md). Votes again on the concept test by clickers, cards, or hands.
4. **Instructor-led discussion** (consolidate): [Class Discussion](../elements/class-discussion.md). Hears the correct answers explained, adapted to the distribution of student answers.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)
- [Peer Discussion](../principles/peer-discussion.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Chandralekha Singh and Guangtian Zhu. (2010). Improving Students’ Understanding of Quantum Mechanics by Using Peer Instruction Tools. 2010 PERC Proceedings. https://www.compadre.org/PER/
