---
type: design
id: guide-standard-unit-structure
title: Standardized GUIDE teaching unit with four elements (slides, short video, Colab lab, related papers)
description: "Each GUIDE unit is the smallest teaching-ready element, corresponding to one concrete teaching objective, and follows a uniform structure of four elements: slides presenting the core idea, a short video for self-study..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: weihua-xiao-2026
    resource: "https://arxiv.org/abs/2603.17296"
    title: "Weihua Xiao, Jason Blocklove, Matthew DeLorenzo, Johann Knechtel, Ozgur Sinanoglu, Kanad Basu, Jeyavijayan Rajendran, Siddharth Garg, Ramesh Karri. (2026). GUIDE: GenAI Units In Digital Design Education. https://arxiv.org/abs/2603.17296"
    author: Weihua Xiao, Jason Blocklove, Matthew DeLorenzo, Johann Knechtel, Ozgur Sinanoglu, Kanad Basu, Jeyavijayan Rajendran, Siddharth Garg, Ramesh Karri
---

# Standardized GUIDE teaching unit with four elements (slides, short video, Colab lab, related papers)

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each GUIDE unit is the smallest teaching-ready element, corresponding to one concrete teaching objective, and follows a uniform structure of four elements: slides presenting the core idea, a short video for self-study and review, a runnable Colab lab with an end-to-end workflow, and related papers connecting the unit to research context. The article states "GUIDE uses a uniform unit structure so instructors can teach with low setup cost and students can use it easily." This organization enables consistency for students' learning experience and for instructor reuse and grading.

## Design Implications

### Context
#### Requirements
- Slides should introduce the problem, define inputs/outputs, highlight common pitfalls, and include an example
- The lab includes at least one runnable example so students can execute the main steps and see the expected artifacts
#### Constraints
- If Google Colab is not applicable (e.g., special tools, licensing limits, or heavy compute), the unit should provide a runnable script and clear instructions

### Target Learners
- students with diverse backgrounds across EE/CE/CS majors

### Learning Goals
- one concrete teaching objective per unit in GenAI-driven digital design

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Core-idea slides** (present): [Direct instruction](../elements/direct-instruction.md). Slides introduce the problem, define inputs/outputs, highlight common pitfalls, and include an example.
2. **Short video** (review): no wiki element named. Students use a short video for self-study and review of the unit.
3. **Colab lab** (practice): no wiki element named. Students execute a runnable end-to-end workflow and see the expected artifacts.
4. **Related papers** (connect): no wiki element named. Students read related papers connecting the unit to its research context.

## Related Designs
- 

## Examples
-

## Key Sources
- Weihua Xiao, Jason Blocklove, Matthew DeLorenzo, Johann Knechtel, Ozgur Sinanoglu, Kanad Basu, Jeyavijayan Rajendran, Siddharth Garg, Ramesh Karri. (2026). GUIDE: GenAI Units In Digital Design Education. https://arxiv.org/abs/2603.17296
