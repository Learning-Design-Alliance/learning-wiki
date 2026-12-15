---
type: design
id: multi-audience-layered-module-pattern
title: "Multi-audience interactive module pattern: layered explanatory text plus parameter-adjustable simulation"
description: "The student modules share a reusable design: an interactive simulation whose physical parameters users can adjust, accompanied by explanatory text layered for different audiences."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
sources:
  - id: nathan-e-sanders-2013
    resource: "https://arxiv.org/abs/1308.1908"
    title: "Nathan E. Sanders, Chris Faesi, Alyssa A. Goodman. (2013). A New Approach to Developing Interactive Software Modules through Graduate Education. https://arxiv.org/abs/1308.1908"
    author: Nathan E. Sanders, Chris Faesi, Alyssa A. Goodman
---

# Multi-audience interactive module pattern: layered explanatory text plus parameter-adjustable simulation

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The student modules share a reusable design: an interactive simulation whose physical parameters users can adjust, accompanied by explanatory text layered for different audiences. In the Ting module, "two versions of the detailed explanatory text ... are available for diﬀerent audiences, 1) the general public and 2) undergraduate and graduate students in astronomy." This supports inquiry-based exploration by individuals, group classroom discussion, and use by researchers, with hyperlinks to more advanced material for higher-level learners.

## Design Implications

### Context
#### Requirements
- Written explanatory material must accompany the module, serving as an instruction manual and a pedagogical exercise for the student author.
#### Constraints
- Material too specialized for the intended audience should be separated into a distinct web page or an alternate narration track.

### Target Learners
- general public
- upper-level undergraduates
- graduate students

### Target Goals
- astrophysics concepts such as the Lyman Alpha forest, interstellar medium, molecular clouds, and shocks

### Claims

- [The multimedia learning module advantage over the textbook persists on a retention test administered two weeks after the lessons](../claims/mlm-retention-advantage-two-weeks.md) [+M]

## Related Patterns
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Adjust the simulation** (Explore): [Simulation](../elements/simulation.md). Learners manipulate an interactive simulation's physical parameters to investigate astrophysics concepts.
2. **Read layered explanatory text** (Understand): [Multimedia Learning](../elements/multimedia-learning.md). Learners read explanatory text written for their audience level alongside the simulation.
3. **Discuss in class** (Reflect): [Class Discussion](../elements/class-discussion.md). Learners take part in group classroom discussion of the module's content.
4. **Follow advanced hyperlinks** (Extend): [Hypertext Navigation](../elements/hypertext-navigation.md). Higher-level learners follow hyperlinks to more advanced material at their own pace.

## Examples
-

## Key Sources
- Nathan E. Sanders, Chris Faesi, Alyssa A. Goodman. (2013). A New Approach to Developing Interactive Software Modules through Graduate Education. https://arxiv.org/abs/1308.1908
