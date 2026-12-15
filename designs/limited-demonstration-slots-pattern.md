---
type: design
id: limited-demonstration-slots-pattern
title: Limiting demonstration attempts as a scarce resource to encourage clustering and discourage brute-force attempts
description: "The course makes demonstration attempts a limited resource: lab sessions have a fixed number of demonstration slots and a cap on achievements per attempt."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: tobias-wrigstad-and-elias-castegren-2019
    resource: "https://arxiv.org/abs/1906.03510"
    title: "Tobias Wrigstad and Elias Castegren. (2019). Mastery Learning-Like Teaching with Achievements. PACM Progr. Lang. https://arxiv.org/abs/1906.03510"
    author: Tobias Wrigstad and Elias Castegren
---

# Limiting demonstration attempts as a scarce resource to encourage clustering and discourage brute-force attempts

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course makes demonstration attempts a limited resource: lab sessions have a fixed number of demonstration slots and a cap on achievements per attempt. The authors state that "Making the demonstration attempts a limited resource increases their value, and discourages 'waste' in the sense of attempting to pass by brute force". The cap encourages clustering achievements into larger, coherent presentations, and students unable to form synthesis are deliberately disadvantaged. Randomly selected re-checks of passed achievements keep knowledge fresh without allowing passes to be lost.

## Design Implications

### Context
#### Requirements
- Enough lab sessions with demonstration slots to schedule attempts; computer support for the request queue
#### Constraints
- Students unable to form synthesis are at a disadvantage by design; re-checks can pile up and block further progress until passed

### Target Learners
- second-year university programming students

### Learning Goals
- synthesis of course concepts
- continuous engagement with course material

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Cluster achievements** (prepare): no wiki element named. Bundles achievements into larger, coherent presentations because demonstration attempts are scarce.
2. **Spend a slot** (schedule): no wiki element named. Uses one of the fixed lab-session demonstration slots, capped on achievements per attempt.
3. **Demonstrate** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Presents clustered achievements to pass them, since brute-force attempts waste the scarce resource.
4. **Re-check** (retain): [Continuous Review](../elements/continuous-review.md). Re-demonstrates randomly selected passed achievements to keep knowledge fresh without losing passes.

## Related Designs
- 

## Examples
-

## Key Sources
- Tobias Wrigstad and Elias Castegren. (2019). Mastery Learning-Like Teaching with Achievements. PACM Progr. Lang. https://arxiv.org/abs/1906.03510
