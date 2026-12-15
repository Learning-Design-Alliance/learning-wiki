---
type: design
id: virtual-tbl-three-phase-zoom-structure
title: "Virtual TBL delivery structure: three phases using Zoom breakout rooms with remotely administered readiness assurance and proctored summative assessments"
description: The article describes a virtual TBL implementation designed to mirror face-to-face TBL in structure, content, and assessments, delivered via Zoom.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: shoair-oa-2024
    resource: "https://doi.org/10.1080/07853890.2024.2349205"
    title: "Shoair OA. (2024). Academic performance among pharmacy students using virtual vs. face-to-face team-based learning. Annals of Medicine 56(1). https://doi.org/10.1080/07853890.2024.2349205"
    author: Shoair OA
---

# Virtual TBL delivery structure: three phases using Zoom breakout rooms with remotely administered readiness assurance and proctored summative assessments

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes a virtual TBL implementation designed to mirror face-to-face TBL in structure, content, and assessments, delivered via Zoom. It is "divided into three phases": pre-class preparation materials (Phase I), remotely administered iRATs and tRATs followed by breakout-room team discussion (Phase II), and team application exercises in breakout rooms with instructor facilitation (Phase III). Summative assessments used remote proctoring platforms. This structure was applied to all three study courses.

## Design Implications

### Context
#### Requirements
- Instructors with TBL experience (the article's instructors had at least four years of TBL experience)
- Teams of 4–6 students kept constant across the semester
- Technology resources: Zoom teleconferencing, ExamSoft or Canvas for testing, and remote proctoring platforms
#### Constraints
- The study's virtual implementation occurred under emergency pandemic circumstances, so generalization to intentionally designed virtual TBL warrants further examination per the authors
- The authors acknowledge possible compromised integrity of iRATs, tRATs, and tAPPs due to student access to prior-year assessments

### Target Learners
- Professional (P1–P3) pharmacy students

### Learning Goals
- Course-content mastery assessed via individual and team readiness assurance tests, team application exercises, and proctored summative exams

### Claims
- [P3 Virtual Tbl Higher All Assessments](../claims/p3-virtual-tbl-higher-all-assessments.md) [+M]
- [P1 Virtual Tbl Higher Irat Trat Lower Tapp](../claims/p1-virtual-tbl-higher-irat-trat-lower-tapp.md) [~M]

## Patterns Used
- [Team Based Learning](../patterns/team-based-learning.md): running TBL's readiness-assurance and team-application phases (iRAT/tRAT with immediate feedback, then team application exercises in constant teams of 4–6) in a virtual setting via Zoom breakout rooms and remotely administered tests

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class preparation** (prepare): [Pre-Seminar Preparation](../elements/pre-seminar-preparation.md). Learners work through the Phase I preparation materials before the session.
2. **iRAT** (assess individually): [Individual Response](../elements/individual-response.md). Each student takes the remotely administered readiness assurance test alone.
3. **tRAT team test** (test as a team): [Immediate Feedback](../elements/immediate-feedback.md). Teams retake the readiness test together in breakout-room discussion with immediate feedback.
4. **Team application exercises** (apply together): [Team-Based Inquiry](../elements/team-based-inquiry.md). Teams work application exercises in breakout rooms while the instructor facilitates.
5. **Proctored summative exam** (certify mastery): [Summative Assessment](../elements/summative-assessment.md). Students sit the summative assessment on a remote proctoring platform.

## Related Designs

- [Three-phase blended learning design: pre-class self-directed materials, in-class TBL, post-class team review](fc-tbl-three-phase-blended-design.md)

## Examples
-

## Key Sources
- Shoair OA. (2024). Academic performance among pharmacy students using virtual vs. face-to-face team-based learning. Annals of Medicine 56(1). https://doi.org/10.1080/07853890.2024.2349205
