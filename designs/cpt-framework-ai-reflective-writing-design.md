---
type: design
id: cpt-framework-ai-reflective-writing-design
title: Cognitive Process Theory of writing as a design framework for AI-supported reflective writing
description: The Cognitive Process Theory of writing (CPT) conceptualizes writing as an interplay of planning, translation, and reviewing, and the article uses it as the organizing framework for where AI support should be placed i...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: seyed-parsa-neshaei-2026
    resource: "https://arxiv.org/abs/2603.28596"
    title: "Seyed Parsa Neshaei, Richard Lee Davis, and Tanja Käser. (2026). Moving Beyond Review: Applying Language Models to Planning and Translation in Reflection. arXiv preprint. https://arxiv.org/abs/2603.28596"
    author: Seyed Parsa Neshaei, Richard Lee Davis, and Tanja Käser
---

# Cognitive Process Theory of writing as a design framework for AI-supported reflective writing

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The Cognitive Process Theory of writing (CPT) conceptualizes writing as an interplay of planning, translation, and reviewing, and the article uses it as the organizing framework for where AI support should be placed in reflective writing. Pensée explicitly maps each CPT phase to concrete user interactions: the CA for planning, the sidebar and extracted key concepts for translation, and the writing feedback page for reviewing. The authors argue this shifts AI support from generic feedback on finished texts toward supporting the end-to-end cognitive processes that precede writing.

## Design Implications

### Context
#### Requirements
- Support must target the cognitive demands of each phase: idea generation and organization in planning, converting planned ideas into coherent text in translation, and evaluating structure and depth in reviewing
#### Constraints
- Effects observed during tool use did not transfer robustly to unsupported delayed writing, so the framework's support is scaffold-dependent in this implementation

### Target Learners
- vocational education students
- novice reflective writers

### Learning Goals
- reflection depth
- metacognition
- reflective text structure

### Claims
- [Cpt Scaffolding Improves Reflection Depth During Tool Use](../claims/cpt-scaffolding-improves-reflection-depth-during-tool-use.md) [+M]
- [Limited Transfer Delayed Post Test Reflection](../claims/limited-transfer-delayed-post-test-reflection.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Planning** (Generate and organize ideas): [Eliciting Student Thinking](../elements/eliciting-student-thinking.md). Uses the CA to support idea generation and organization before writing.
2. **Translation** (Turn ideas into text): [Writing Prompts](../elements/writing-prompts.md). Uses the sidebar and extracted key concepts to help convert planned ideas into coherent reflective text.
3. **Reviewing** (Evaluate the written text): [Provide Feedback](../elements/provide-feedback.md). Uses the writing feedback page to evaluate structure and depth of the reflective text.

## Principles Applied
- [Process-based Writing](../principles/process-based-writing.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Seyed Parsa Neshaei, Richard Lee Davis, and Tanja Käser. (2026). Moving Beyond Review: Applying Language Models to Planning and Translation in Reflection. arXiv preprint. https://arxiv.org/abs/2603.28596
