---
type: design
id: limb-phase-topic-navigation-structure
title: "Limb type, then three consecutive rehabilitation phases, then nine focus topics: the navigation structure of RehAmpTT"
description: "The module uses a hierarchical navigation pattern: the user first chooses upper or lower extremity, then selects one of three consecutive, colour-coded treatment phases (postoperative, interim, maintenance), and then..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: egen-c-2025
    resource: "https://doi.org/10.1007/s00113-025-01543-4"
    title: "Egen C, Gutenbrunner C, Ernst J, Sturm C, Schiller J. (2025). Innovative e-learning tool for amputees in Ukraine and GermanyDigital assistance for self-help in interdisciplinary rehabilitative care. Unfallchirurgie. https://doi.org/10.1007/s00113-025-01543-4"
    author: Egen C, Gutenbrunner C, Ernst J, Sturm C, Schiller J
---

# Limb type, then three consecutive rehabilitation phases, then nine focus topics: the navigation structure of RehAmpTT

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The module uses a hierarchical navigation pattern: the user first chooses upper or lower extremity, then selects one of three consecutive, colour-coded treatment phases (postoperative, interim, maintenance), and then reaches topic-level content. The article states "It distinguishes between rehabilitation after arm or leg amputation, after which three consecutive rehabilitation phases (postacute, intermediate and maintenance phases) can be selected." Nine focus topics, marked by intuitively understandable pictograms, follow phase selection.

## Design Implications

### Context
#### Requirements
- Colour coding and intuitively understandable icons to distinguish phases and topics
#### Constraints
- Some content is identical across two or all three phases (e.g. pain and aids topics), so the total scope exceeds the printed page count

### Target Learners
- medical professionals
- amputees
- relatives

### Learning Goals
- locating phase-appropriate rehabilitation information
- understanding the temporal course of rehabilitation care

### Claims

- [RehAmpTT was fully developed and implemented within 10 months, comprising 78 web pages and about 85 pages of text](../claims/rehamptt-developed-10-months-78-pages.md) [+W]
- [No evaluation of use, comprehensibility or effectiveness of RehAmpTT has been conducted in the main target group](../claims/rehamptt-no-evaluation-conducted.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Choose limb type** (orient): [Hypertext Navigation](../elements/hypertext-navigation.md). The user first chooses rehabilitation content for the upper or lower extremity.
2. **Select treatment phase** (sequence): [Hypertext Navigation](../elements/hypertext-navigation.md). The user selects one of the three consecutive, colour-coded treatment phases.
3. **Browse focus topics** (deliver): [Hypertext Navigation](../elements/hypertext-navigation.md). The user reaches topic-level content on the nine focus topics marked by pictograms.

## Related Designs

- [Flexible hypertext-based online course design with hierarchical navigation and multiple representations](flexible-hypertext-course-design-pattern.md)

## Examples
-

## Key Sources
- Egen C, Gutenbrunner C, Ernst J, Sturm C, Schiller J. (2025). Innovative e-learning tool for amputees in Ukraine and GermanyDigital assistance for self-help in interdisciplinary rehabilitative care. Unfallchirurgie. https://doi.org/10.1007/s00113-025-01543-4
