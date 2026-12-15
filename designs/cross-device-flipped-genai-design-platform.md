---
type: design
id: cross-device-flipped-genai-design-platform
title: Cross-device learning platform with Course, Gallery, and GenAI modules for flipped studio preparation
description: A responsive website developed to support pre-class learning, studio readiness, and early-stage visual ideation in an undergraduate knit yarn design course, accessible on desktop and mobile devices.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: hong-qu-2026
    resource: "https://arxiv.org/abs/2609.18505"
    title: "Hong Qu, Zichao Ling, Yadie Yang. (2026). Integrating Flipped Learning and Generative AI for Practice-Based Design Education: Evidence from a Knit Yarn Design Course. https://arxiv.org/abs/2609.18505"
    author: Hong Qu, Zichao Ling, Yadie Yang
---

# Cross-device learning platform with Course, Gallery, and GenAI modules for flipped studio preparation

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A responsive website developed to support pre-class learning, studio readiness, and early-stage visual ideation in an undergraduate knit yarn design course, accessible on desktop and mobile devices. It comprised "a Course module, a Gallery module, and a GenAI module". The Course module delivered eight micro-videos of approximately five minutes with embedded formative readiness checks unlocked after a viewing threshold; the Gallery provided exemplars organized by yarn type across thirteen lab-producible categories plus a Color Thief palette tool; the GenAI module offered parameter-guided prompt scaffolding with optional reference images. The platform also logged learning traces including video watch time, readiness-check records, gallery visits, and image generation frequency.

## Design Implications

### Context
#### Requirements
- Readiness checks unlocked only after the corresponding video segment reached a predefined viewing threshold
#### Constraints
- The gallery excluded the historical control cohort's assessed artifacts to preserve comparison validity

### Target Learners
- third-year undergraduate knit yarn design students

### Learning Goals
- foundational knowledge of yarn production, machine operation, and yarn selection; early-stage design ideation

### Claims

- [Interviews indicated flipped learning supported studio readiness while the GenAI module served as a supplementary tool for early-stage visual ideation](../claims/interviews-flipped-readiness-genai-supplementary.md) [+W]
- [Students rated the flipped-learning component highest and the GenAI module lower, with GenAI rated stronger for ideation than for time saving or direct output use](../claims/genai-rated-for-ideation-not-time-saving.md) [+W]

## Patterns Used
- [Interactive Video Lecture](../patterns/interactive-video-lecture.md): delivering pre-class foundational content (yarn production, machine operation, yarn selection) in the Course module as ~5-minute micro-videos with embedded formative readiness checks that prepare students for the studio session

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class micro-videos** (build foundations): no wiki element named. Watch eight five-minute micro-videos covering yarn production, machine operation, and yarn selection before class.
2. **Readiness checks** (check readiness): [Formative Assessment](../elements/formative-assessment.md). Complete embedded formative readiness checks that unlock only after the video reaches a viewing threshold.
3. **Gallery exemplars** (study exemplars): [Provide guidance](../elements/provide-guidance.md). Browse exemplars organized by yarn type across thirteen lab-producible categories.
4. **Color Thief palettes** (explore palettes): no wiki element named. Explore color palettes with the Color Thief tool.
5. **GenAI ideation** (scaffold ideation): [Creating Visual Representations](../elements/creating-visual-representations.md). Generate early-stage visual ideas through parameter-guided prompts with optional reference images.

## Principles Applied
- [Flipped Learning](../principles/flipped-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Hong Qu, Zichao Ling, Yadie Yang. (2026). Integrating Flipped Learning and Generative AI for Practice-Based Design Education: Evidence from a Knit Yarn Design Course. https://arxiv.org/abs/2609.18505
