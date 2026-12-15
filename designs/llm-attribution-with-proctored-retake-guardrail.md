---
type: design
id: llm-attribution-with-proctored-retake-guardrail
title: Allow LLM use with required attribution while increasing the weight of proctored assessments with retakes to guard against over-reliance
description: Rather than banning or unconditionally allowing LLMs, the course permits their use with a required attribution statement on every code file, while grade weight shifts from programming assignments to proctored assessme...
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

# Allow LLM use with required attribution while increasing the weight of proctored assessments with retakes to guard against over-reliance

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Rather than banning or unconditionally allowing LLMs, the course permits their use with a required attribution statement on every code file, while grade weight shifts from programming assignments to proctored assessments with retakes. The authors state this approach "allows the use of LLMs but with assessment design to provide guardrails against over-reliance," so students can still meet learning objectives without assistance. The attribution statement's final sentence makes students responsible for completing work unassisted.

## Design Implications

### Context
#### Requirements
- In-class proctored retakes of each test, with question banks of assignment-aligned questions created over a summer with UTA support
- Office-hours test review with a TA or instructor after the first attempt
#### Constraints
- Assessment alignment with programming assignments is course specific and time-intensive; generating question variations was not reliable without oversight

### Target Learners
- undergraduate CS2 students
- instructors of large introductory programming courses

### Learning Goals
- independent mastery of course learning outcomes
- responsible and documented LLM use
- independent comprehension of assignment skills

### Claims
- [Dura Updates Higher Music Caring Perception](../claims/dura-updates-higher-music-caring-perception.md) [+W]
- [Help Seeking Decline Then Rise Dura Semester](../claims/help-seeking-decline-then-rise-dura-semester.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **LLM-assisted assignments** (produce): [Submission](../elements/submission.md). Complete programming assignments with permitted LLM use, attaching the required attribution statement to every code file.
2. **Proctored test** (assess): [Assess performance](../elements/assess-performance.md). Take the proctored assessment that now carries the increased grade weight.
3. **Office-hours review** (feedback): [Provide Feedback](../elements/provide-feedback.md). Review the first test attempt with a TA or instructor in office hours.
4. **Proctored retake** (reassess): [Reassessment](../elements/reassessment.md). Retake the test in class to demonstrate mastery of the assignment-aligned skills without assistance.

## Related Designs
- 

## Examples
-

## Key Sources
- Margaret Ellis, Nikitha Donekal Chandrashekar, Sehrish Basir Nizamani, Mohammed Farghally, Jake O'Brien, and Naren Ramakrishnan. (2026). Demystify, Use, Reflect, Assess (DURA): An Experience Report on LLM Integration in CS2. arXiv. https://arxiv.org/abs/2606.30908
