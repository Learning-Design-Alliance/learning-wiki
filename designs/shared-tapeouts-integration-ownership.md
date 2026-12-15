---
type: design
id: shared-tapeouts-integration-ownership
title: Shared tapeouts need a dedicated integration and tapeout coordination role with centralized ownership
description: "The article's project-organization lesson states that shared tapeouts need explicit integration ownership beyond subsystem contributors: maintaining the top-level design and repository, tracking verification and depen..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: luca-pezzarossa-2026
    resource: "https://arxiv.org/abs/2609.26970v1"
    title: "Luca Pezzarossa, Martin Schoeberl, Matti Käyrä, Nooshin Nosrati, Matthias Bo Stuart, Timo D. Hämäläinen, Jean-Max Dutertre, and Michael Pehl. (2026). Bringing Chip Tapeout Into University Education. arXiv preprint. https://arxiv.org/abs/2609.26970v1"
    author: Luca Pezzarossa, Martin Schoeberl, Matti Käyrä, Nooshin Nosrati, Matthias Bo Stuart, Timo D. Hämäläinen, Jean-Max Dutertre, and Michael Pehl
---

# Shared tapeouts need a dedicated integration and tapeout coordination role with centralized ownership

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article's project-organization lesson states that shared tapeouts need explicit integration ownership beyond subsystem contributors: maintaining the top-level design and repository, tracking verification and dependencies, managing the design freeze, and coordinating the MPW submission demand centralized ownership. The experience highlighted "a dedicated integration and tapeout coordination role", which the article states closely resembles system-level integration in industrial SoC projects and which it found best assigned to an experienced doctoral researcher, postdoctoral researcher, or staff member.

## Design Implications

### Context
#### Requirements
- Centralized ownership of the top-level design and repository, verification and dependency tracking, design-freeze management, and MPW submission coordination is required in addition to subsystem contributors.
#### Constraints
- 

### Target Learners
- doctoral and postdoctoral researchers and staff coordinating multi-group student tapeouts

### Learning Goals
- coordinating distributed student subsystem development toward a shared fabricated chip

### Claims
- [Dtu Intro Chip Design Student Tapeout](../claims/dtu-intro-chip-design-student-tapeout.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Coordination role** (own): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Take on a dedicated integration and tapeout coordination role holding centralized ownership beyond subsystem contributors.
2. **Top-level integration** (maintain): no wiki element named. Maintain the top-level design and the shared repository that the distributed subsystem groups build on.
3. **Verification and freeze** (track): no wiki element named. Track verification and dependencies across groups, then manage the design freeze.
4. **MPW submission** (submit): no wiki element named. Coordinate the multi-project-wafer submission that realizes the shared fabricated chip.

## Related Designs
- 

## Examples
-

## Key Sources
- Luca Pezzarossa, Martin Schoeberl, Matti Käyrä, Nooshin Nosrati, Matthias Bo Stuart, Timo D. Hämäläinen, Jean-Max Dutertre, and Michael Pehl. (2026). Bringing Chip Tapeout Into University Education. arXiv preprint. https://arxiv.org/abs/2609.26970v1
