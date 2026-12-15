---
type: design
id: virtual-mis-course-structure-pattern
title: "Virtual MIS skills course structure: video demonstration, mentored practice, then blinded formal assessment"
description: "Each course session followed a fixed sequence: participants watched a 5-minute video demonstration, completed a 30-minute practice session per participant with either F2F or virtual trainers, then undertook a 30-minut..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: das-bibek-2024
    resource: "https://doi.org/10.1097/JS9.0000000000002053"
    title: "Das Bibek, Ledesma Frances, Naik Ravi, Law Sarah, Soleimani-Nouri Payam, Khan Omar A, Mylonas George, Pai Madhava, Ashrafian Hutan, Spalding Duncan, Fehervari Matyas. (2024). Development and validation of a virtual teaching method for minimally invasive surgery skills: a prospective cohort study. International Journal of Surgery. https://doi.org/10.1097/JS9.0000000000002053"
    author: Das Bibek, Ledesma Frances, Naik Ravi, Law Sarah, Soleimani-Nouri Payam, Khan Omar A, Mylonas George, Pai Madhava, Ashrafian Hutan, Spalding Duncan, Fehervari Matyas
---

# Virtual MIS skills course structure: video demonstration, mentored practice, then blinded formal assessment

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each course session followed a fixed sequence: participants watched a 5-minute video demonstration, completed a 30-minute practice session per participant with either F2F or virtual trainers, then undertook a 30-minute formal assessment recorded on video. The MISTELS peg transfer and SUTT suturing tasks were performed on laparoscopic box trainers, and videos were scored by Consultant Surgeons blinded to the method of teaching.

## Design Implications

### Context
#### Requirements
- Two expert trainers (attending surgeons) per room, fully briefed on the tasks
- Two facilitators per room for task setup and strict timekeeping
- Video recordings of final assessments for blinded scoring
#### Constraints
- Sessions were 1-day courses in a clinical skills unit; facilitators addressed technical problems such as low laptop battery and wireless drops using power chargers and wired ethernet cables

### Target Learners
- Novice learners in minimally invasive surgery

### Learning Goals
- Laparoscopic peg transfer and intracorporeal suturing proficiency

### Claims
- 

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): structures each session as expert video demonstration (See), feedback-rich practice on laparoscopic box trainers with trainers coaching (Practice), and blinded formal assessment scored against fixed MISTELS standards (Prove) for teaching hands-on surgical skills to novices

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Video demonstration** (model): [Demonstration](../elements/demonstration.md). Watch a 5-minute video demonstration of the laparoscopic task before attempting it.
2. **Mentored practice** (practice): [Guided Practice](../elements/guided-practice.md). Complete a 30-minute practice session on laparoscopic box trainers with an F2F or virtual trainer.
3. **Blinded formal assessment** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Undertake a 30-minute formal assessment on box trainers, recorded on video and scored by blinded Consultant Surgeons.

## Related Designs
- 

## Examples
-

## Key Sources
- Das Bibek, Ledesma Frances, Naik Ravi, Law Sarah, Soleimani-Nouri Payam, Khan Omar A, Mylonas George, Pai Madhava, Ashrafian Hutan, Spalding Duncan, Fehervari Matyas. (2024). Development and validation of a virtual teaching method for minimally invasive surgery skills: a prospective cohort study. International Journal of Surgery. https://doi.org/10.1097/JS9.0000000000002053
