---
type: design
id: teacher-supervised-ai-pbl-framework
title: Implement AI-assisted PBL within a teacher-led framework with faculty review of AI-generated content
description: "The article implements DeepSeek-assisted PBL inside a teacher-led structure: instructors reviewed AI-generated materials before class, joined discussions, and corrected misleading outputs in real time."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: gu-zheyao-2026
    resource: "https://doi.org/10.1038/s41598-026-58447-5"
    title: "Gu Zheyao, Xi Ting, Zhang Chunyuan. (2026). DeepSeek-assisted problem-based learning for glaucoma education in an undergraduate ophthalmology clerkship: a randomized educational pilot study. Scientific Reports 16, 24184. https://doi.org/10.1038/s41598-026-58447-5"
    author: Gu Zheyao, Xi Ting, Zhang Chunyuan
---

# Implement AI-assisted PBL within a teacher-led framework with faculty review of AI-generated content

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article implements DeepSeek-assisted PBL inside a teacher-led structure: instructors reviewed AI-generated materials before class, joined discussions, and corrected misleading outputs in real time. Students were required to "critically cross-reference AI-generated information against standard ophthalmology textbooks" rather than treat AI answers as authoritative. The authors argue this mitigates risks from LLM hallucinations in clinically complex fields.

## Design Implications

### Context
#### Requirements
- Instructors review AI-generated materials prior to classroom use
- Students receive training in critically evaluating AI-generated information
#### Constraints
- Medical students' skepticism alone is insufficient to guard against AI-generated misinformation, per the article citing prior work

### Target Learners
- fourth-year undergraduate medical students

### Learning Goals
- clinical reasoning in glaucoma
- critical evaluation of AI-generated medical information

### Claims
- [Deepseek Pbl Satisfaction And Accuracy Concerns](../claims/deepseek-pbl-satisfaction-and-accuracy-concerns.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Faculty pre-class review** (vet): no wiki element named. Instructors review AI-generated materials prior to classroom use.
2. **Critical-evaluation training** (prepare): [Provide guidance](../elements/provide-guidance.md). Students receive training in critically evaluating AI-generated information.
3. **AI-assisted PBL discussion** (inquire): [Problem Scenario](../elements/problem-scenario.md). Fourth-year medical students work through DeepSeek-assisted PBL on glaucoma while instructors join the discussions.
4. **Cross-referencing against textbooks** (verify): [Resource Evaluation](../elements/resource-evaluation.md). Students critically cross-reference AI-generated information against standard ophthalmology textbooks.
5. **Real-time correction** (correct): [Immediate Feedback](../elements/immediate-feedback.md). Instructors correct misleading AI outputs in real time during class.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Gu Zheyao, Xi Ting, Zhang Chunyuan. (2026). DeepSeek-assisted problem-based learning for glaucoma education in an undergraduate ophthalmology clerkship: a randomized educational pilot study. Scientific Reports 16, 24184. https://doi.org/10.1038/s41598-026-58447-5
