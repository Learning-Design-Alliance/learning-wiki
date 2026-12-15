---
type: design
id: course-integrated-hackathon-series-pattern
title: Course-integrated series of online hackathon events aligned to course content aspects, supported by lecture, feedback, and team management plan interventions
description: This pattern integrates a series of online educational hackathon events at strategic points throughout a course rather than as a one-off event at the end.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: abasi-amefon-o-affia-2022
    resource: "https://arxiv.org/abs/2202.06018"
    title: "Abasi-amefon O. Affia, Alexander Nolte, and Raimundas Matulevičius. (2022). Integrating Hackathons into an Online Cybersecurity Course. arXiv preprint. https://arxiv.org/abs/2202.06018"
    author: Abasi-amefon O. Affia, Alexander Nolte, and Raimundas Matulevičius
---

# Course-integrated series of online hackathon events aligned to course content aspects, supported by lecture, feedback, and team management plan interventions

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
This pattern integrates a series of online educational hackathon events at strategic points throughout a course rather than as a one-off event at the end. Each hackathon covers one aspect of the course content — in this case "asset-related concepts, risk-related concepts, risk-treatment related concepts" — with tasks building on prior events' analyses of real-world use-cases. Three interventions support the events: video lectures and live streams before each event, online feedback sessions and written feedback on submitted write-ups, and a team management plan document for task assignment and deadlines. Hackathon outputs such as the cumulative security analysis report can count toward the course grade.

## Design Implications

### Context
#### Requirements
- Hackathon tasks must be crafted with the course curriculum and lecture paths in mind
- Teams of three or four members select a use-case; prepared use-case information should reflect real-world software systems
#### Constraints
- Findings cannot be generalized beyond the specific course since another study on a different course and with different use-cases might yield different results
- Sample selection for analysis may include bias

### Target Learners
- university students in an online cybersecurity course

### Learning Goals
- applying theoretical security concepts (asset, risk, and risk treatment analysis) to real-world software systems
- teamwork and collaboration in online settings

### Claims
- [Hackathon Interventions Perceived Learning Teamwork](../claims/hackathon-interventions-perceived-learning-teamwork.md) [+M]

## Patterns Used
- [Time-Bounded Collaborative Project Sprint (Hackathon Format)](../patterns/time-bounded-collaborative-project-sprint.md): Each course-integrated event runs the hackathon format's phases — a shared security-analysis challenge brief, teams of three or four with a team-management plan, pre-event video lectures and live streams for skill leveling, intensive collaborative work on real-world use-cases, and submitted write-ups with public feedback — adapted to an online cybersecurity course setting

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-event lecture** (prepare): no wiki element named. Watch video lectures and live streams covering the content aspect before each hackathon event.
2. **Team setup** (organize): [Collaborative Learning](../elements/collaborative-learning.md). Form teams of three or four, select a real-world use-case, and assign tasks and deadlines through a team management plan.
3. **Hackathon analysis** (apply): [Case-Based Learning](../elements/case-based-learning.md). Analyze the selected real-world use-case using the event's security concepts, with tasks building on prior events' analyses.
4. **Write-up submission** (submit): [Submission](../elements/submission.md). Submit the team's hackathon write-up for review at the event checkpoint.
5. **Feedback sessions** (refine): [Provide Feedback](../elements/provide-feedback.md). Receive online feedback sessions and written feedback on the submitted write-up.
6. **Cumulative grading** (assess): [Summative Assessment](../elements/summative-assessment.md). Contribute hackathon outputs such as the cumulative security analysis report to the course grade.

## Related Designs
- 

## Examples
-

## Key Sources
- Abasi-amefon O. Affia, Alexander Nolte, and Raimundas Matulevičius. (2022). Integrating Hackathons into an Online Cybersecurity Course. arXiv preprint. https://arxiv.org/abs/2202.06018
