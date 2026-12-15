---
type: design
id: chemistry-first-consistent-patterns-principle
title: Anchor AI instruction in chemical scenarios and reuse consistent coding patterns to manage novice cognitive load
description: The course integrates Python instruction directly with chemical examples rather than treating programming as a separate prerequisite, and anchors every topic in a chemical scenario students might encounter in their ow...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: zhiling-zheng-2025
    resource: "https://zhenglab.wustl.edu/chem5080"
    title: "Zhiling Zheng. (2025). Developing an AI Course for Synthetic Chemistry Students. https://zhenglab.wustl.edu/chem5080"
    author: Zhiling Zheng
---

# Anchor AI instruction in chemical scenarios and reuse consistent coding patterns to manage novice cognitive load

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course integrates Python instruction directly with chemical examples rather than treating programming as a separate prerequisite, and anchors every topic in a chemical scenario students might encounter in their own research. Code scaffolds support novices: long snippets are broken into smaller chunks with intermediate outputs, and consistent coding templates are reused across notebooks. The article states "This repetition built familiarity and reduced cognitive load when new concepts were introduced so that students could focus on the concept rather than getting lost in new syntax."

## Design Implications

### Context
#### Requirements
- Real chemical examples and experimental datasets as the primary medium for introducing ML concepts; prepopulated working baseline models in code cells
#### Constraints
- 

### Target Learners
- chemistry-major learners with little or no exposure to Python programming or advanced mathematics

### Learning Goals
- see machine learning models as extensions of structure-property reasoning rather than opaque prediction engines

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Anchor in a chemical scenario** (situate): [Anchored Instruction](../elements/anchored-instruction.md). Encounter each new topic inside a chemical scenario from their own research context.
2. **Study a working baseline model** (observe): [Worked Examples](../elements/worked-examples.md). Start from prepopulated, already-working baseline models in code cells rather than writing code from scratch.
3. **Work through chunked code** (scaffold): [Provide guidance](../elements/provide-guidance.md). Process long code snippets in smaller chunks with intermediate outputs shown along the way.
4. **Reuse consistent templates** (practice): no wiki element named. Apply the same coding templates repeatedly across notebooks so syntax becomes familiar.
5. **Focus on new concepts** (extend): no wiki element named. Meet new ML concepts on top of familiar syntax, seeing models as extensions of structure-property reasoning.

## Principles Applied
- [Chunking](../principles/chunking.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Zhiling Zheng. (2025). Developing an AI Course for Synthetic Chemistry Students. https://zhenglab.wustl.edu/chem5080
