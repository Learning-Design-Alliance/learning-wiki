---
type: design
id: uml-common-language-design-discussion
title: UML as a common language for discussing software design, analogized to Feynman diagrams
description: "The APC uses the Unified Modelling Language in a lecture combined with paper-and-pencil exercises to establish \"a common language for discussing software design issues which goes beyond writing down code or pseudo-code\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: s-kluth-2015
    resource: "https://arxiv.org/abs/1505.04604"
    title: "S Kluth, M G Pia, T Schoerner-Sadenius, P Steinbach. (2015). How do particle physicists learn the programming concepts they need? https://arxiv.org/abs/1505.04604"
    author: S Kluth, M G Pia, T Schoerner-Sadenius, P Steinbach
---

# UML as a common language for discussing software design, analogized to Feynman diagrams

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The APC uses the Unified Modelling Language in a lecture combined with paper-and-pencil exercises to establish "a common language for discussing software design issues which goes beyond writing down code or pseudo-code". UML concepts are discussed as analogous to developing formulae or Feynman diagrams to simplify understanding a physics problem, and UML diagrams are then consistently used to present more advanced topics throughout the school.

## Design Implications

### Context
#### Requirements
- Only the UML subset needed to discuss design issues on paper or blackboard is presented, given its detailed formal definition
#### Constraints
- The lecture presents only what is needed for pencil-and-paper design discussion, not the full formal definition

### Target Learners
- physicists without formal computer-science education

### Learning Goals
- structured discussion of software architecture and design

### Claims
- [Carpentry Style Design Principles Exercises](carpentry-style-design-principles-exercises.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **UML lecture** (establish language): [Conceptual Overviews](../elements/conceptual-overviews.md). Presents only the UML subset needed to discuss design issues on paper or blackboard.
2. **Physics analogy** (connect): [Analogies](../elements/analogies.md). Discusses UML concepts as analogous to developing formulae or Feynman diagrams to simplify understanding a physics problem.
3. **Paper-and-pencil exercises** (practice): no wiki element named. Learners sketch UML diagrams by hand to discuss software design issues.
4. **UML across the school** (sustain): no wiki element named. Uses UML diagrams consistently to present more advanced topics throughout the school.

## Related Designs
- 

## Examples
-

## Key Sources
- S Kluth, M G Pia, T Schoerner-Sadenius, P Steinbach. (2015). How do particle physicists learn the programming concepts they need? https://arxiv.org/abs/1505.04604
