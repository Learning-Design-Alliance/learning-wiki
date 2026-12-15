---
type: design
id: four-timepoint-sbml-curriculum-structure
title: Longitudinal four-timepoint SBML curriculum structure (baseline, asynchronous readiness, in-person mastery, 60-day follow-up)
description: "The ED SLIT LAMP curriculum was organized as \"four unique time points (Time 0–3) of intervention staggered over six months\": a video-recorded baseline exam (Time 0), an asynchronous learning packet with an independent..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: hamou-samara-ba-2024
    resource: "https://doi.org/10.5811/westjem.18514"
    title: "Hamou Samara BA, Ghiaee Shayan MD MS, Chung Christine MD, Lloyd Maureen MD, Khem Kelly MD, Chi Zhang Xiao MD MS. (2024). Emergency Department Slit Lamp Interdisciplinary Training Via Longitudinal Assessment in Medical Practice. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.18514"
    author: Hamou Samara BA, Ghiaee Shayan MD MS, Chung Christine MD, Lloyd Maureen MD, Khem Kelly MD, Chi Zhang Xiao MD MS
---

# Longitudinal four-timepoint SBML curriculum structure (baseline, asynchronous readiness, in-person mastery, 60-day follow-up)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The ED SLIT LAMP curriculum was organized as "four unique time points (Time 0–3) of intervention staggered over six months": a video-recorded baseline exam (Time 0), an asynchronous learning packet with an independent readiness assessment requiring a minimum 90% score within 30 days (Time 1), an in-person demonstration and rapid cycle deliberate practice session with an ophthalmologist on a standardized patient (Time 2), and a 60-day post-examination survey (Time 3). Assessments were mapped to ACGME EM Milestones Patient Care domain (PC8) levels 1 through 5, and the structure enabled evaluation across all four Kirkpatrick model levels.

## Design Implications

### Context
#### Requirements
- Independent readiness assessment passed at a minimum 90% score before advancing to the in-person phase
- Two-hour scheduling intervals per learner at Time 2 to allow for device preparation, re-attempts, debriefing, and survey completion
#### Constraints
- The study over-budgeted a two-hour template for each learner, which drastically limited the number of participants schedulable for the final in-person exam

### Target Learners
- Board-certified attending emergency physicians

### Learning Goals
- Procedural mastery of the comprehensive slit-lamp exam and downstream teaching of junior learners

### Claims
- [Sbml Slitalmp Checklist Score Increase](../claims/sbml-slitalmp-checklist-score-increase.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): sequencing slit-lamp procedure training as the Learn–See–Practice–Prove arc — asynchronous packet with a 90% readiness gate before hands-on work, expert demonstration by an ophthalmologist, rapid-cycle deliberate practice with feedback on a standardized patient, and milestone-mapped performance assessment to a fixed standard, with the 60-day follow-up touching the maintain phase

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Baseline exam** (baseline measure): [Performance-Based Assessment](../elements/performance-based-assessment.md). Complete a video-recorded baseline slit-lamp exam.
2. **Asynchronous readiness** (readiness gate): [Mastery Progression](../elements/mastery-progression.md). Work through an asynchronous learning packet and pass an independent readiness assessment at a minimum 90% score before advancing.
3. **In-person mastery** (build mastery): [Demonstration](../elements/demonstration.md). Attend an in-person demonstration and rapid cycle deliberate practice session with an ophthalmologist on a standardized patient.
4. **60-day follow-up** (measure retention): no wiki element named. Complete a 60-day post-examination survey.

## Related Designs
- 

## Examples
-

## Key Sources
- Hamou Samara BA, Ghiaee Shayan MD MS, Chung Christine MD, Lloyd Maureen MD, Khem Kelly MD, Chi Zhang Xiao MD MS. (2024). Emergency Department Slit Lamp Interdisciplinary Training Via Longitudinal Assessment in Medical Practice. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.18514
