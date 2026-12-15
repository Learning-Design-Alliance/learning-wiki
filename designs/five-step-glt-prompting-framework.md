---
type: design
id: five-step-glt-prompting-framework
title: Five-step prompting framework (Clarify, Organize, Integrate, Differentiate, Correct) operationalizing Generative Learning Theory in AI-supported review
description: "The article introduces a five-step interaction framework that translates Generative Learning Theory's selecting, organizing, and integrating processes into observable student–AI interaction behaviors during review."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: xiaoyu-hou-2026
    title: "Xiaoyu Hou, Bo Xiao, Hexu Liu and Shane Mueller. (2026). The Role of Instructional Guidance in Generative AI-Assisted Learning: Empirical Evidence from Construction Engineering Education."
    author: Xiaoyu Hou, Bo Xiao, Hexu Liu and Shane Mueller
---

# Five-step prompting framework (Clarify, Organize, Integrate, Differentiate, Correct) operationalizing Generative Learning Theory in AI-supported review

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article introduces a five-step interaction framework that translates Generative Learning Theory's selecting, organizing, and integrating processes into observable student–AI interaction behaviors during review. "The framework guides students through a structured sequence consisting of Clarify, Organize, Integrate, Differentiate, and Correct." Each step has an instructional purpose and example prompt (e.g., asking for the 2–3 most important key points, a real-world example, a commonly confused concept, and the most important misconception). The sequence structures AI use as guided cognitive activity rather than open-ended querying.

## Design Implications

### Context
#### Requirements
- A course-aligned generative AI platform with which learners can pose the structured prompts for each topic before proceeding to another
#### Constraints
- The structured sequence may not accommodate all individual learning preferences, and the study tested only this single prompting strategy without comparison to alternative designs

### Target Learners
- undergraduate construction engineering students without prior construction management coursework

### Learning Goals
- conceptual understanding, organization, and integration of course content during self-directed review

### Claims
- [Structured Prompting Improves Open Ended Ai Learning](../claims/structured-prompting-improves-open-ended-ai-learning.md) [+M]
- [Prompted Ai Raises Overall Post Test Score](../claims/prompted-ai-raises-overall-post-test-score.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Clarify** (Identify key points): [Conceptual Overviews](../elements/conceptual-overviews.md). Asks the AI for the 2–3 most important key points of the topic being reviewed.
2. **Organize** (Structure the material): no wiki element named. Has learners organize the clarified key points into a coherent structure as the second step of the sequence.
3. **Integrate** (Connect to real contexts): [Enhance retention and transfer](../elements/enhance-retention-and-transfer.md). Prompts for a real-world example that ties the course content to contexts beyond the material.
4. **Differentiate** (Distinguish confused concepts): no wiki element named. Asks about a commonly confused concept so learners can separate it from the target concept.
5. **Correct** (Fix misconceptions): [Addressing Student Misconceptions](../elements/addressing-student-misconceptions.md). Asks for the most important misconception so learners can correct flawed understanding during review.

## Related Designs
- 

## Examples
-

## Key Sources
- Xiaoyu Hou, Bo Xiao, Hexu Liu and Shane Mueller. (2026). The Role of Instructional Guidance in Generative AI-Assisted Learning: Empirical Evidence from Construction Engineering Education.
