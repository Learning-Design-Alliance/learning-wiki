---
type: design
id: water-balloon-physics-image-task
title: Water Balloon Physics Image Require-GenAI task
description: "A second Require-GenAI task in which GenAI has a dual role: \"it is simultaneously the source of the artifact being analyzed and the tool students use to correct it.\" Students receive a GenAI-generated image of a child..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: gao-2026
    title: "Gao, Y., Chen, Z., Li, M., & Zhai, X. (2026). Generative AI as a Design Variable: An Evidence-Centered Framework for Principled Governance in STEM Assessment."
    author: "Gao, Y., Chen, Z., Li, M., & Zhai, X"
---

# Water Balloon Physics Image Require-GenAI task

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A second Require-GenAI task in which GenAI has a dual role: "it is simultaneously the source of the artifact being analyzed and the tool students use to correct it." Students receive a GenAI-generated image of a child swinging a water balloon in horizontal circles, identify physically impossible elements, use GenAI to generate a more accurate image, and ask GenAI to construct a correct free body diagram. A three-way error classification (what GenAI identified, what the student identified independently, what the student believes GenAI misidentified) makes independent judgment directly observable and separable from AI contribution.

## Design Implications

### Context
#### Requirements
- The accuracy-ceiling criterion: GenAI consistently missed at least one expert-anchored error in the image and FBD, as confirmed by the expert answer key
#### Constraints
- A student who cannot independently identify errors beyond what GenAI flags produces an artifact that fails the distinguishability condition

### Target Learners
- Undergraduate introductory physics students

### Learning Goals
- Independent identification of Newtonian mechanics violations and physics-grounded critique of AI-generated diagrams

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Receive AI image** (present artifact): [Erroneous Examples](../elements/erroneous-examples.md). Receive a GenAI-generated image of a child swinging a water balloon in horizontal circles.
2. **Independent error identification** (diagnose): [Erroneous Examples](../elements/erroneous-examples.md). Identify the physically impossible elements in the image without GenAI's help.
3. **Regenerate accurate image** (correct): [Model Revision](../elements/model-revision.md). Use GenAI to generate a more accurate image based on the errors found.
4. **Correct free body diagram** (construct): [Creating Visual Representations](../elements/creating-visual-representations.md). Ask GenAI to construct a correct free body diagram of the circular swing.
5. **Three-way error classification** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Classify what GenAI identified, what the student identified independently, and what the student believes GenAI misidentified.

## Related Designs
- [Remora Free Body Diagram Task](remora-free-body-diagram-task.md)

## Examples
-

## Key Sources
- Gao, Y., Chen, Z., Li, M., & Zhai, X. (2026). Generative AI as a Design Variable: An Evidence-Centered Framework for Principled Governance in STEM Assessment. [doi:10.48550/arxiv.2605.24837](https://doi.org/10.48550/arxiv.2605.24837)
