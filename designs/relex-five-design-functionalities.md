---
type: design
id: relex-five-design-functionalities
title: "Five-function personalized example feedback pattern: on-demand analysis, similar better example, colored highlighting, dismissible suggestions, reflection space"
description: "RELEX operationalizes personalized example-based feedback through five interface functionalities: F1 an Analyze button requesting feedback and new examples on demand; F2 a better, similar recipe retrieved per learner;..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: mejia-domenzain-2025
    resource: "https://doi.org/10.1007/s40593-024-00405-1"
    title: "Mejia-Domenzain, P., Frej, J., Neshaei, S. P., Mouchel, L., Nazaretsky, T., Wambsganss, T., Bosselut, A., & Käser, T. (2025). Enhancing Procedural Writing Through Personalized Example Retrieval: A Case Study on Cooking Recipes. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-024-00405-1"
    author: "Mejia-Domenzain, P., Frej, J., Neshaei, S. P., Mouchel, L., Nazaretsky, T., Wambsganss, T., Bosselut, A., & Käser, T"
---

# Five-function personalized example feedback pattern: on-demand analysis, similar better example, colored highlighting, dismissible suggestions, reflection space

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
RELEX operationalizes personalized example-based feedback through five interface functionalities: F1 an Analyze button requesting feedback and new examples on demand; F2 a better, similar recipe retrieved per learner; F3 colored highlighting of missing structure, clarity, and specificity aspects; F4 short, deletable explanation tips on highlighted elements; and F5 a Reflection Space prompting self-explanation and comparison. "The five design functionalities of RELEX (see Table 1) are based on design requirements derived from user interviews as well as from literature."

## Design Implications

### Context
#### Requirements
- Each functionality must trace to at least one user requirement (U1-U5 from ten user interviews) or literature requirement (L1-L5 from example-based learning design principles)
#### Constraints
- Explanations should be short and minimalist and should not tell learners things they already know, per the cited design principles

### Target Learners
- Learners writing procedural texts, including culinary students and study participants aged 18-30

### Learning Goals
- Improving structure, clarity, and specificity of procedural texts through active example processing

### Claims
- 

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): Learners first write their own procedural text, then on demand juxtapose it with a retrieved better, similar example (F2) and use the highlighting and Reflection Space (F3, F5) to compare, self-explain, and revise their writing

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Write procedural text** (produce draft): no wiki element named. Writes a procedural text, such as a recipe, that the system will analyze.
2. **Analyze on demand** (request feedback): [Provide Feedback](../elements/provide-feedback.md). Clicks an Analyze button to request feedback and new examples on demand.
3. **Better similar example** (present model): [Provide guidance](../elements/provide-guidance.md). Receives a better, similar recipe retrieved per learner to compare with their own text.
4. **Highlighted gaps with tips** (point out gaps): [Provide Feedback](../elements/provide-feedback.md). Sees colored highlighting of missing structure, clarity, and specificity aspects with short, deletable explanation tips.
5. **Reflection Space** (prompt reflection): [Reflection](../elements/reflection.md). Works in a Reflection Space prompting self-explanation and comparison.

## Related Designs
- Relex Personalized Example System

## Examples
-

## Key Sources
- Mejia-Domenzain, P., Frej, J., Neshaei, S. P., Mouchel, L., Nazaretsky, T., Wambsganss, T., Bosselut, A., & Käser, T. (2025). Enhancing Procedural Writing Through Personalized Example Retrieval: A Case Study on Cooking Recipes. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-024-00405-1
