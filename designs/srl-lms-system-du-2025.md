---
type: design
id: srl-lms-system-du-2025
title: "SRL-LMS: a learning management system with a separate SRL training section (goal map tree, spider chart, strategy practices)"
description: "A learning management system built for the online component of a blended college mathematics course, comprising \"two primary sections: a course section and an SRL section\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: jiahui-du-2025
    resource: "https://doi.org/10.3390/bs15081041"
    title: "Jiahui Du, Lejia Liu, and Shikui Zhao. (2025). Empowering Students in Online Learning Environments Through a Self-Regulated Learning–Enhanced Learning Management System. Behav. Sci. 15(8), 1041. https://doi.org/10.3390/bs15081041"
    author: Jiahui Du, Lejia Liu, and Shikui Zhao
---

# SRL-LMS: a learning management system with a separate SRL training section (goal map tree, spider chart, strategy practices)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A learning management system built for the online component of a blended college mathematics course, comprising "two primary sections: a course section and an SRL section". The SRL section, available only to the experimental group, used a SMART-based goal map tree for weekly goal setting and reflection, and a real-time spider chart that scored "six SRL strategies, each represented as a dimension" and generated tailored recommendations.

## Design Implications

### Context
#### Requirements
- Weekly goal setting is required: "students were required to create learning goals prior to the start of the session"
#### Constraints
- The SRL section "was presented as a separate component and was not integrated with the course’s learning materials"

### Target Learners
- college undergraduates in blended learning courses

### Learning Goals
- self-regulated learning strategies (cognitive, metacognitive, resource management)

### Claims
- [Srl Lms Raises Self Reported Srl](../claims/srl-lms-raises-self-reported-srl.md) [+M]
- [Srl Lms No Final Exam Difference](../claims/srl-lms-no-final-exam-difference.md) [~M]

## Patterns Used
- [Self-Regulated Learning](../patterns/self-regulated-learning.md): its separate SRL section runs the plan–monitor–act cycle weekly: required SMART goal setting before each session, reflection, and a spider chart that reads the learner's strategy use and issues tailored next actions

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set weekly SMART goals** (plan): [SMARTER Goals](../elements/smarter-goals.md). Create learning goals in the SMART-based goal map tree before each session.
2. **Track strategy use** (monitor): [Self-Assessment](../elements/self-assessment.md). See the real-time spider chart score their use of six SRL strategies.
3. **Get tailored next actions** (act): [Provide Feedback](../elements/provide-feedback.md). Receive tailored recommendations generated from the spider chart scores.
4. **Reflect for the week** (reflect): [Individual Reflection](../elements/individual-reflection.md). Reflect weekly in the goal map tree on their goals and strategy use.

## Principles Applied
- [Self-Regulated Learning](../principles/self-regulated-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Jiahui Du, Lejia Liu, and Shikui Zhao. (2025). Empowering Students in Online Learning Environments Through a Self-Regulated Learning–Enhanced Learning Management System. Behav. Sci. 15(8), 1041. https://doi.org/10.3390/bs15081041
