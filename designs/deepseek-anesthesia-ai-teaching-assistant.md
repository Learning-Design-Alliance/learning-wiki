---
type: design
id: deepseek-anesthesia-ai-teaching-assistant
title: DeepSeek-based AI teaching assistant with anesthesiology knowledge graph, personalized plans, and real-time performance analysis
description: An AI teaching assistant built on the Shanghai Jiao Tong University online learning platform using the DeepSeek large language model.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: fan-hao-2025
    resource: "https://doi.org/10.1186/s12909-025-08494-9"
    title: "Fan Hao, Du Wenqin, Yan Jia, Jiang Hong. (2025). Application of DeepSeek-based AI teaching assistant in teaching anesthesiology theories. BMC Medical Education. https://doi.org/10.1186/s12909-025-08494-9"
    author: Fan Hao, Du Wenqin, Yan Jia, Jiang Hong
---

# DeepSeek-based AI teaching assistant with anesthesiology knowledge graph, personalized plans, and real-time performance analysis

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
An AI teaching assistant built on the Shanghai Jiao Tong University online learning platform using the DeepSeek large language model. The developers uploaded course materials and lesson plans, created a Q&A database and test bank, and "A knowledge graph covering the core system of anesthesia and critical care emergency medicine was constructed, covering 1,215 high-frequency knowledge points". It provides 24/7 online support, targeted practice questions, personalized study plans, real-time performance reports for students, and flags class-wide knowledge gaps to teachers.

## Design Implications

### Context
#### Requirements
- Integration with an online teaching platform hosting a customized localized knowledge base so responses draw on course content rather than generic public knowledge
#### Constraints
- The system, as built, lacked spaced-repetition and active-recall modules for long-term retention

### Target Learners
- Fourth-year clinical medicine undergraduates
- Non-anesthesiology resident physicians

### Learning Goals
- Foundational anesthesiology theories

### Claims
- [Deepseek Assistant Higher Immediate Anesthesia Theory Scores](../claims/deepseek-assistant-higher-immediate-anesthesia-theory-scores.md) [+M]
- [Deepseek Assistant Satisfaction Engagement Higher Interest Not](../claims/deepseek-assistant-satisfaction-engagement-higher-interest-not.md) [+M]
- [Deepseek Assistant No Retention Advantage One Month](../claims/deepseek-assistant-no-retention-advantage-one-month.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Personalized study plan** (plan): no wiki element named. Follows a personalized study plan for foundational anesthesiology knowledge.
2. **24/7 Q&A support** (support): [Provide guidance](../elements/provide-guidance.md). Asks questions anytime and gets answers that draw on course content rather than generic public knowledge.
3. **Targeted practice** (practice): [Practice Testing](../elements/practice-testing.md). Answers targeted practice questions drawn from the course test bank.
4. **Real-time performance report** (monitor): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Checks real-time performance reports while class-wide knowledge gaps are flagged to the teacher.

## Principles Applied
- [Personalization](../principles/personalization.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Fan Hao, Du Wenqin, Yan Jia, Jiang Hong. (2025). Application of DeepSeek-based AI teaching assistant in teaching anesthesiology theories. BMC Medical Education. https://doi.org/10.1186/s12909-025-08494-9
