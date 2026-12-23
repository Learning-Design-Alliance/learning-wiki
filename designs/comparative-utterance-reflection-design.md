---
type: design
id: comparative-utterance-reflection-design
title: "Kolb-based comparative-case reflection design: structuring side-by-side comparison to prevent passive AI acceptance"
description: "The utterance-level reflection design operationalizes Kolb's experiential learning cycle: the practice utterance is the concrete experience, and the interface guides reflective observation (examining intention or comp..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: ryan-louie-2026
    resource: "https://arxiv.org/abs/2611.09912"
    title: "Ryan Louie, Ellen Converse, Diyi Yang, Emma Brunskill. (2026). Micro-Randomized Trial of an AI-Simulated Practice Tool for Therapeutic Skills. Proceedings of Machine Learning Research. https://arxiv.org/abs/2611.09912"
    author: Ryan Louie, Ellen Converse, Diyi Yang, Emma Brunskill
---

# Kolb-based comparative-case reflection design: structuring side-by-side comparison to prevent passive AI acceptance

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The utterance-level reflection design operationalizes Kolb's experiential learning cycle: the practice utterance is the concrete experience, and the interface guides reflective observation (examining intention or comparing an AI alternative), abstract conceptualization (patient impact), and active experimentation (a revised response). With AI feedback available it embodies "comparative cases," presenting the student's utterance and the AI alternative side-by-side rather than as recommendations to accept or reject. The design draws on "cognitive forcing functions" to counter AI over-reliance and prompt active integration.

## Design Implications

### Context
#### Requirements
- Reflection prompts must require students to compare their original utterance with the AI alternative and formulate their own revision
- Works best when AI feedback supplies a concrete alternative utterance to compare against
#### Constraints
- The article notes students without AI feedback often did not understand why certain utterances were selected for reflection

### Target Learners
- novice therapists and trainees practicing professional social skills

### Learning Goals
- critical evaluation of AI feedback
- integrative revision of therapeutic responses
- reflection on practice

### Claims
- [Ai Feedback Hybrid Revision Patterns](../claims/ai-feedback-hybrid-revision-patterns.md) [+M]
- [Utterance Reflection Engagement Increase](../claims/utterance-reflection-engagement-increase.md) [+M]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): structuring reflection on each practice utterance as a cycle in which the student's own utterance is committed first, set side-by-side with an AI-generated alternative utterance, critically adjudicated, and revised into the student's own improved response

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Concrete experience** (generate): [Unaided Attempt First](../elements/unaided-attempt-first.md). The student commits their own practice utterance before any AI alternative is shown.
2. **Reflective observation** (compare): [AI Output Critique](../elements/ai-output-critique.md). The student examines their intention and adjudicates between their utterance and the AI alternative presented side-by-side.
3. **Abstract conceptualization** (conceptualize): [Reflection](../elements/reflection.md). The student works out the impact of the utterance on the patient.
4. **Active experimentation** (revise): [Revision](../elements/revision.md). The student formulates their own revised therapeutic response integrating the comparison.

## Principles Applied
- [Experiential Learning](../principles/experiential-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Ryan Louie, Ellen Converse, Diyi Yang, Emma Brunskill. (2026). Micro-Randomized Trial of an AI-Simulated Practice Tool for Therapeutic Skills. Proceedings of Machine Learning Research. https://arxiv.org/abs/2611.09912
