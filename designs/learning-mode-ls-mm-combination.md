---
type: design
id: learning-mode-ls-mm-combination
title: Learning mode as a combination of learning style and multimedia preference
description: "The article defines learning mode as \"a combination of learning style and multimedia preference that is used in the adaptive e-learning system\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-02
sources:
  - id: herman-dwi-surjono-2015
    resource: "https://www.tojet.net/"
    title: "Herman Dwi Surjono. (2015). The Effects of Multimedia and Learning Style on Student Achievement in Online Electronics Course. TOJET: The Turkish Online Journal of Educational Technology, 14(1). https://www.tojet.net/"
    author: Herman Dwi Surjono
---

# Learning mode as a combination of learning style and multimedia preference

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article defines learning mode as "a combination of learning style and multimedia preference that is used in the adaptive e-learning system". It is measured by online questionnaires yielding an ls dimension (sequential versus global) and an mm dimension (multimedia versus non-multimedia), each scored from -11 to +11 with six preference-interpretation levels. Depending on questionnaire scores, the system presents material in one of four learning modes: Global-Multimedia, Global-nonMultimedia, Sequential-Multimedia, or Sequential-nonMultimedia.

## Design Implications

### Context
#### Requirements
- Students must complete questionnaires on learning-style tendency and multimedia preference when first accessing the adaptive course
#### Constraints
- The adaptivity mechanism deciding a student's learning mode is described as very simple

### Target Learners
- first-year second-semester undergraduate electronics students

### Learning Goals
- analogue electronics course content

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Initial questionnaires** (diagnose): [Audience Analysis](../elements/audience-analysis.md). Complete questionnaires on learning-style tendency and multimedia preference when first accessing the adaptive course.
2. **Preference scoring** (score): no wiki element named. Score responses on the ls and mm dimensions from -11 to +11 across six preference-interpretation levels.
3. **Mode-matched presentation** (adapt): [Adaptive Learning](../elements/adaptive-learning.md). Present course material in one of four learning modes matching the learner's questionnaire profile.

## Related Designs
- 

## Examples
-

## Key Sources
- Herman Dwi Surjono. (2015). The Effects of Multimedia and Learning Style on Student Achievement in Online Electronics Course. TOJET: The Turkish Online Journal of Educational Technology, 14(1). https://www.tojet.net/
