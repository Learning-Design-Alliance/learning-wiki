---
type: design
id: fractions-example-tracing-tutors-three-representations
title: Fractions example-tracing tutors with three graphical representations
description: A set of example-tracing tutors for fractions learning created with the Cognitive Tutor Authoring Tools (CTAT), covering fraction identification, fractions as division, equivalent fractions, ordering fractions, and fr...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-26
sources:
  - id: rau-2010
    resource: "https://doi.org/10.1007/978-3-642-13388-6_46"
    title: "Rau, M. A., Aleven, V., & Rummel, N. (2010). Blocked versus Interleaved Practice with Multiple Representations in an Intelligent Tutoring System for Fractions. In Proceedings of the 10th International Conference on Intelligent Tutoring Systems (ITS 2010). https://doi.org/10.1007/978-3-642-13388-6_46"
    author: "Rau, M. A., Aleven, V., & Rummel, N"
---

# Fractions example-tracing tutors with three graphical representations

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 2 studies (1 causal, 1 review), `q2`–`q3` · 1 of 2 report an effect size · 2 claims rest on one study

## Description
A set of example-tracing tutors for fractions learning created with the Cognitive Tutor Authoring Tools (CTAT), covering fraction identification, fractions as division, equivalent fractions, ordering fractions, and fraction addition. The tutors used three graphical representations — pie charts (part-whole), numberlines (measurement), and sets (ratio) — presented one at a time. Students manipulated graphical representations before solving symbolically, received error feedback and three-level hints, and were prompted to self-explain by selecting answers from a drop-down menu.

## Design Implications

### Context
#### Requirements
- Students never worked with the set representation first, as it is the representation students are least familiar with
#### Constraints
- One graphical representation was presented at a time; problems involving multiple graphical representations simultaneously were not included in this study

### Target Learners
- 5th- and 6th-grade students

### Learning Goals
- Fraction identification, fractions as division, equivalent fractions, ordering fractions, fraction addition

### Claims

- [Interleaving multiple graphical representations of fractions gave a qualified advantage over blocked practice, mainly on delayed conceptual transfer and for low-prior-knowledge students](../claims/interleaved-representations-better-learning.md) [~W]
- [CTAT-built example-tracing tutors have been shown to be effective in helping students learn in real educational settings, often with large pre/post effect sizes.](../claims/example-tracing-tutors-effective-real-settings-large-effect-sizes.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Trace tutor examples** (study examples): no wiki element named. Work through example-tracing tutors covering fraction identification through fraction addition.
2. **Manipulate a representation** (concretize): [Concrete Modeling](../elements/concrete-modeling.md). Manipulate one graphical representation — pie chart, numberline, or set — before solving symbolically.
3. **Solve symbolically** (practice): [Guided Practice](../elements/guided-practice.md). Solve the fraction problem symbolically after working with the graphic.
4. **Get feedback and hints** (correct): [Provide Feedback](../elements/provide-feedback.md). Receive error feedback and three-level hints on their steps.
5. **Self-explain** (explain): no wiki element named. Select a self-explanation answer from a drop-down menu.

## Principles Applied
- [Prompted Self-Explanation](../principles/prompted-self-explanation.md)
- [Interleaving](../principles/interleaving.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Rau, M. A., Aleven, V., & Rummel, N. (2010). Blocked versus Interleaved Practice with Multiple Representations in an Intelligent Tutoring System for Fractions. In Proceedings of the 10th International Conference on Intelligent Tutoring Systems (ITS 2010). https://doi.org/10.1007/978-3-642-13388-6_45
