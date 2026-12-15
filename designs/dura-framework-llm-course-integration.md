---
type: design
id: dura-framework-llm-course-integration
title: "DURA (Demystify-Use-Reflect-Assess): a lightweight framework for incorporating LLMs into courses"
description: "DURA is the article's four-component framework for updating courses to incorporate AI/LLMs: Demystify how LLMs work and how they affect learning; Use LLMs with guidance and attribution; Reflect on LLM use and problem-..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: margaret-ellis-2026
    resource: "https://arxiv.org/abs/2606.30908"
    title: "Margaret Ellis, Nikitha Donekal Chandrashekar, Sehrish Basir Nizamani, Mohammed Farghally, Jake O'Brien, and Naren Ramakrishnan. (2026). Demystify, Use, Reflect, Assess (DURA): An Experience Report on LLM Integration in CS2. arXiv. https://arxiv.org/abs/2606.30908"
    author: "Margaret Ellis, Nikitha Donekal Chandrashekar, Sehrish Basir Nizamani, Mohammed Farghally, Jake O'Brien, and Naren Ramakrishnan"
---

# DURA (Demystify-Use-Reflect-Assess): a lightweight framework for incorporating LLMs into courses

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
DURA is the article's four-component framework for updating courses to incorporate AI/LLMs: Demystify how LLMs work and how they affect learning; Use LLMs with guidance and attribution; Reflect on LLM use and problem-solving; and Assess programming assignment skills through proctored assessments with retakes. The authors call it "our lightweight framework for incorporating LLMs into courses" and apply it in a large flipped CS2 course of 442 students. They state its components "deliberately support the learning process, as well as the need for reliable evidence of student learning," with demystification as the foundational component.

## Design Implications

### Context
#### Requirements
- The assess component is course specific and time-intensive, requiring question banks to support retakes, which the authors note was not reliable to generate without oversight
- Supporting test review and retakes requires support by the instructional team
#### Constraints
- The authors position the changes as manageable initial steps before overhauling labs and projects, and cannot attribute outcomes causally due to lack of a control group

### Target Learners
- undergraduate CS2 (data structures) students
- instructors adapting CS courses for LLM use

### Learning Goals
- meeting course learning outcomes without LLM assistance
- effective and ethical LLM use
- metacognition and self-regulation around LLM use

### Claims
- [Dura Updates Higher Music Caring Perception](../claims/dura-updates-higher-music-caring-perception.md) [+W]
- [Help Seeking Decline Then Rise Dura Semester](../claims/help-seeking-decline-then-rise-dura-semester.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Demystify** (Foundational orientation): [Conceptual Overviews](../elements/conceptual-overviews.md). Build learners' understanding of how LLMs work and how they affect learning before use.
2. **Use** (Guided practice): [Provide guidance](../elements/provide-guidance.md). Have learners use LLMs in coursework under explicit rules for how to use them and credit them.
3. **Reflect** (Metacognitive review): no wiki element named. Have learners examine their own LLM use and how it shaped their problem-solving.
4. **Assess** (Verify mastery): [Summative Assessment](../elements/summative-assessment.md). Verify programming skills without LLM assistance via proctored assessments, with retakes supported by question banks.

## Related Designs
- 

## Examples
-

## Key Sources
- Margaret Ellis, Nikitha Donekal Chandrashekar, Sehrish Basir Nizamani, Mohammed Farghally, Jake O'Brien, and Naren Ramakrishnan. (2026). Demystify, Use, Reflect, Assess (DURA): An Experience Report on LLM Integration in CS2. arXiv. https://arxiv.org/abs/2606.30908
