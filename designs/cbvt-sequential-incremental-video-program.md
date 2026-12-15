---
type: design
id: cbvt-sequential-incremental-video-program
title: A 12-video sequential, gated-release computer-based video training program with a homemade practice board for self-directed surgical skills
description: "The artifact is a curriculum of 12 stepwise tutorial videos averaging 8 minutes (range 3–15 min) teaching knot tying and suturing \"introduced in discrete, incremental steps\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: kumins-norman-h-2021
    resource: "https://doi.org/10.1016/j.amjsurg.2020.08.011"
    title: "Kumins Norman H., Qin Vivian L., Driscoll Erin C., Morrow Katherine L., Kashyap Vikram S., Ning Anne Y., Tucker Nicholas J., King Alexander H., Quereshy Humzah A., Dash Siddhartha, Grobaty Lauren, Zhou George. (2021). Computer-based video training is effective in teaching basic surgical skills to novices without faculty involvement using a self-directed, sequential and incremental program. American Journal of Surgery. https://doi.org/10.1016/j.amjsurg.2020.08.011"
    author: Kumins Norman H., Qin Vivian L., Driscoll Erin C., Morrow Katherine L., Kashyap Vikram S., Ning Anne Y., Tucker Nicholas J., King Alexander H., Quereshy Humzah A., Dash Siddhartha, Grobaty Lauren, Zhou George
---

# A 12-video sequential, gated-release computer-based video training program with a homemade practice board for self-directed surgical skills

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The artifact is a curriculum of 12 stepwise tutorial videos averaging 8 minutes (range 3–15 min) teaching knot tying and suturing "introduced in discrete, incremental steps". Videos pair didactics on instruments, suture, and needles with demonstrations, best-practice tips, and common mistakes. Videos were released two at a time every two weeks, and students had to "submit practice material before access to the next set of videos was provided". The course was run as a semester-long preclinical elective with an internal online platform and ungraded practice submissions.

## Design Implications

### Context
#### Requirements
- Students need a homemade practice board, provided sutures and ligatures, and purchased forceps and needle driver
#### Constraints
- Practice samples were not graded
- Implementation to date was limited to one school's preclinical elective

### Target Learners
- preclinical medical students

### Learning Goals
- basic knot-tying skills
- basic suturing skills
- familiarity with surgical instruments and sutures

### Claims
- [Cbvt Improves Pqs Grs Speed Six Skills](../claims/cbvt-improves-pqs-grs-speed-six-skills.md) [+M]
- [Cbvt High Usage And Course Satisfaction](../claims/cbvt-high-usage-and-course-satisfaction.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): sequencing knot-tying and suturing instruction through its Learn–See–Practice phases—didactics on instruments and technique, expert video demonstration with tips and common mistakes, then self-directed rehearsal on a homemade practice board—with gated release requiring practice submissions before advancing, adapted to an ungraded preclinical elective where supervised real-world performance is deferred

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch tutorial didactics** (instruct): [Procedural Information](../elements/procedural-information.md). Watch stepwise tutorial videos teaching knot tying and suturing introduced in discrete, incremental steps.
2. **Study demonstrations** (model): [Demonstration](../elements/demonstration.md). Observe demonstrations paired with best-practice tips and common mistakes for each skill.
3. **Practice on the board** (practice): [Practice](../elements/practice.md). Apply knot-tying and suturing skills self-directed on a homemade practice board with provided materials.
4. **Submit to unlock** (gate): [Submission](../elements/submission.md). Submit ungraded practice material as the checkpoint that releases the next set of videos.

## Related Designs
- 

## Examples
-

## Key Sources
- Kumins Norman H., Qin Vivian L., Driscoll Erin C., Morrow Katherine L., Kashyap Vikram S., Ning Anne Y., Tucker Nicholas J., King Alexander H., Quereshy Humzah A., Dash Siddhartha, Grobaty Lauren, Zhou George. (2021). Computer-based video training is effective in teaching basic surgical skills to novices without faculty involvement using a self-directed, sequential and incremental program. American Journal of Surgery. https://doi.org/10.1016/j.amjsurg.2020.08.011
