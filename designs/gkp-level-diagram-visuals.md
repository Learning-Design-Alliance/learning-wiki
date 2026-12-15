---
type: design
id: gkp-level-diagram-visuals
title: Level-diagram visuals (Figs. 1–14) as the core instructional component conveying GKP encoding, errors, and decoding
description: The learning material is built on a series of fourteen figures using level diagrams in which a shaded cell marks the active level, green marks the code space, and grey cells mark possible errors yielding the same synd...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: richard-a-wolf-2025
    resource: "https://arxiv.org/abs/2507.06943"
    title: "Richard A. Wolf, Pavithran Iyer. (2025). No physics required! A visual-based introduction to GKP qubits for computer scientists. https://arxiv.org/abs/2507.06943"
    author: Richard A. Wolf, Pavithran Iyer
---

# Level-diagram visuals (Figs. 1–14) as the core instructional component conveying GKP encoding, errors, and decoding

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The learning material is built on a series of fourteen figures using level diagrams in which a shaded cell marks the active level, green marks the code space, and grey cells mark possible errors yielding the same syndrome. The diagrams carry the whole conceptual progression: two-level encodings (Fig. 1–3), padded encodings (Figs. 4–7), syndrome ambiguity (Fig. 8), the uncertainty principle (Fig. 9), 2D grids with X and Z errors (Figs. 10–12), and the continuous-variable generalisation (Figs. 13–14). The authors state the material is "guided by a series of visuals specifically designed to enhance intuitive understanding of the continuous variable (CV) and GKP encoding".

## Design Implications

### Context
#### Requirements
- Facilitators use the diagrams consistently, indicating an active level by a shaded cell and referring to the corresponding state by the shaded cell index
#### Constraints
- The authors note Z errors appearing to affect only |1L⟩ can be difficult for learners, possibly requiring a change of basis beyond the transition diagram

### Target Learners
- CS-background learners new to quantum computing

### Learning Goals
- intuitive understanding of CV and GKP encoding
- visual understanding of X and Z error correction

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Two-level encodings** (introduce): [Visual Imagery](../elements/visual-imagery.md). Learners read level diagrams in which a shaded cell marks the active level and green marks the code space.
2. **Padded encodings** (extend): [Visual Imagery](../elements/visual-imagery.md). Learners study level diagrams of padded encodings built on the two-level base.
3. **Syndrome ambiguity** (expose ambiguity): [Visual Imagery](../elements/visual-imagery.md). Learners see grey cells marking possible errors that yield the same syndrome.
4. **Uncertainty principle** (connect): [Visual Imagery](../elements/visual-imagery.md). Learners link the level-diagram picture to the uncertainty principle.
5. **2D grids with X and Z errors** (show errors): [Visual Imagery](../elements/visual-imagery.md). Learners read 2D grids depicting X and Z errors on the code space.
6. **Continuous-variable generalisation** (generalise): [Visual Imagery](../elements/visual-imagery.md). Learners extend the visual picture to the continuous-variable generalisation of GKP encoding.

## Related Designs
- 

## Examples
-

## Key Sources
- Richard A. Wolf, Pavithran Iyer. (2025). No physics required! A visual-based introduction to GKP qubits for computer scientists. https://arxiv.org/abs/2507.06943
