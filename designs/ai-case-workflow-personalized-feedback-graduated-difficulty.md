---
type: design
id: ai-case-workflow-personalized-feedback-graduated-difficulty
title: Scaffolded AI case workflow with instant personalized feedback and mandatory error review before advancing
description: "A session-level design in which each case follows a standardized interactive workflow: residents submit preliminary judgments, the system \"instantly delivers personalized targeted feedback, including marking correct o..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: wu-shuang-2026
    resource: "https://doi.org/10.1186/s12909-026-09958-2"
    title: "Wu Shuang, Wang Weihao, Wu Jian, Zhou Hong, Gong Xun, Liu Ying, Zhou Yang. (2026). Enhancing ultrasound training for breast cancer diagnosis: a controlled study of AI-assisted learning. BMC Medical Education 26:1758. https://doi.org/10.1186/s12909-026-09958-2"
    author: Wu Shuang, Wang Weihao, Wu Jian, Zhou Hong, Gong Xun, Liu Ying, Zhou Yang
---

# Scaffolded AI case workflow with instant personalized feedback and mandatory error review before advancing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A session-level design in which each case follows a standardized interactive workflow: residents submit preliminary judgments, the system "instantly delivers personalized targeted feedback, including marking correct or incorrect judgments", and residents review their errors before advancing. The authors state the platform "was developed following four core established pedagogical foundations" — scaffolded instruction, deliberate practice, formative assessment and reflective learning.

## Design Implications

### Context
#### Requirements
- A syllabus-aligned case pool whose cases include multimodal ultrasound data, a standardized report and a pathology result
- AI-generated feedback tailored to each resident's specific diagnostic submission
#### Constraints
- Described and evaluated for second-year residents within a standardized breast ultrasound residency curriculum

### Target Learners
- second-year medical ultrasonography residents

### Learning Goals
- accurate lesion classification and benign-malignant differentiation
- learning from diagnostic errors

### Claims
- [Ai Platform Breast Ultrasound Experimental Gain](../claims/ai-platform-breast-ultrasound-experimental-gain.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Work the case** (present case): no wiki element named. Learners work through a syllabus-aligned breast ultrasound case with multimodal data, a standardized report and a pathology result.
2. **Submit preliminary judgment** (elicit judgment): [Submission](../elements/submission.md). Residents submit a preliminary diagnostic judgment for the case.
3. **Receive instant feedback** (correct): [Provide Feedback](../elements/provide-feedback.md). The system instantly delivers personalized targeted feedback, marking each judgment correct or incorrect.
4. **Review errors before advancing** (consolidate): [Review](../elements/review.md). Residents must review their errors before advancing to the next case.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)
- [Reflection](../principles/reflection.md)

## Related Designs
- [Graduated Case Sequence Two Cycle Completion](../strategies/graduated-case-sequence-two-cycle-completion.md)
- Ai Breast Ultrasound Teaching Platform

## Examples
-

## Key Sources
- Wu Shuang, Wang Weihao, Wu Jian, Zhou Hong, Gong Xun, Liu Ying, Zhou Yang. (2026). Enhancing ultrasound training for breast cancer diagnosis: a controlled study of AI-assisted learning. BMC Medical Education 26:1758. https://doi.org/10.1186/s12909-026-09958-2
