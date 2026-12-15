---
type: design
id: three-step-video-module-pattern
title: "Three-step online module pattern: animated theory videos, interactive video practice, gamified assessment"
description: "The online module addressed each of its five communication domains through a repeated three-step structure: the article states \"Each domain was addressed though a three-step process\" — theory acquisition via animated..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: gross-sebastian-2025
    resource: "https://doi.org/10.1186/s12909-025-06938-w"
    title: "Gross Sebastian, Wunderlich Kurt, Arpagaus Armon, Becker Christoph, Gössi Flavio, Bissmann Benjamin, Zumbrunn Samuel K., Wilde Michael, Hunziker Sabina. (2025). Effectiveness of blended learning to improve medical students’ communication skills: a randomized, controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-06938-w"
    author: Gross Sebastian, Wunderlich Kurt, Arpagaus Armon, Becker Christoph, Gössi Flavio, Bissmann Benjamin, Zumbrunn Samuel K., Wilde Michael, Hunziker Sabina
---

# Three-step online module pattern: animated theory videos, interactive video practice, gamified assessment

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The online module addressed each of its five communication domains through a repeated three-step structure: the article states "Each domain was addressed though a three-step process" — theory acquisition via animated cartoon-style explanatory videos created with Canva, practice through video-based training with interactive videoclips of acted-out doctor-patient conversations whose course could be influenced by mouse click, and a gamified knowledge assessment with a multiple-choice quiz, a video annotation exercise, and a real-time leaderboard intended to foster motivation and friendly competition.

## Design Implications

### Context
#### Requirements
- Animated explanatory videos, interactive videoclips, and gamified tasks delivered via the OpenOlat platform
- A completion gating feature to ensure students fully watch the videos
#### Constraints
- Instructions to the video annotation task were reported by students as somewhat unclear, which the authors state might bias quantitative results

### Target Learners
- Second-year medical students

### Learning Goals
- Understanding and application of patient-centered communication techniques (WEMS, NURSE) and communication structure

### Claims
- [Blended Learning Raises Communication Knowledge Rct](../claims/blended-learning-raises-communication-knowledge-rct.md) [+M]
- [Blended Domain Gains Structure Null](../claims/blended-domain-gains-structure-null.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Theory videos** (present theory): [Conceptual Overviews](../elements/conceptual-overviews.md). Learners acquire each communication domain's theory by watching animated cartoon-style explanatory videos.
2. **Interactive video practice** (practice): [Practice](../elements/practice.md). Learners practice each domain through video-based training, clicking to influence the course of acted-out doctor-patient conversations.
3. **Gamified assessment** (assess): [Assess performance](../elements/assess-performance.md). Learners complete a gamified knowledge assessment with a multiple-choice quiz, a video annotation exercise, and a real-time leaderboard.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs

- [Interactive video-based online learning module on medical communication (OpenOlat web-based training)](openolat-video-communication-module.md)
- [Flexible hypertext-based online course design with hierarchical navigation and multiple representations](flexible-hypertext-course-design-pattern.md)
- [Three-theory design framework for the VFT module: constructivism, information processing, and Mayer's Cognitive Theory of Multimedia Learning](vft-module-three-theory-design-framework.md)

## Examples
-

## Key Sources
- Gross Sebastian, Wunderlich Kurt, Arpagaus Armon, Becker Christoph, Gössi Flavio, Bissmann Benjamin, Zumbrunn Samuel K., Wilde Michael, Hunziker Sabina. (2025). Effectiveness of blended learning to improve medical students’ communication skills: a randomized, controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-06938-w
