---
type: strategy
id: per-lesson-detector-with-incentive-aligned-intervention
title: "Deploy gaming detectors per lesson alongside interventions that make appropriate tutor use in the student's interest"
description: The article proposes that rather than requiring a single generalizable detector, practitioners can train a detector for each tutor lesson where gaming matters, and pair detection with an intervention that persuades st...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
sources:
  - id: ryan-shaun-baker-2004
    resource: "https://doi.org/10.1007/11527886_28"
    title: "Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll. (2004). Detecting When Students Game The System, Across Tutor Subjects and Classroom Cohorts. https://doi.org/10.1007/11527886_28"
    author: Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll
---

# Deploy gaming detectors per lesson alongside interventions that make appropriate tutor use in the student's interest

> **Strategy** · [All strategies](index.md)
> **Evidence** · 7 claims (6 for, 1 mixed) · 4 studies (2 associational, 1 review, 1 theoretical), `q1`–`q3` · 1 of 4 report an effect size · 7 claims rest on one study

## Description
The article proposes that rather than requiring a single generalizable detector, practitioners can train a detector for each tutor lesson where gaming matters, and pair detection with an intervention that persuades students to change how they use the tutor. As the authors state, "we would only need to detect gaming in a few lessons during the course of a curr iculum, and could train a detector for each of those lessons." This approach would not afford rapidly extending the detector to new curricula but may still be effective in improving student learning.

## Design Implications

### Context
#### Requirements
- A gaming detector is only useful if combined with an intervention that persuades students to change how they use the tutor
#### Constraints
- This approach would not afford rapidly extending the detector to new curricula

### Target Learners
- middle-school mathematics students using cognitive tutors

### Target Learning Goals
- reducing gaming-the-system behavior so students engage with material rather than exploiting system regularities

## Claims

- [Gaming behavior is qualitatively similar across lessons, but lesson-specific top features correlate weakly with gaming in the other lesson](../claims/cross-lesson-feature-correlation-weak.md) [+M]
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](../claims/gamed-hurt-training-improves-detector.md) [+M]
- [The gaming detector does not transfer across tutor lessons without re-training](../claims/gaming-detector-fails-across-lessons.md) [+M]
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](../claims/gaming-detector-transfers-across-cohorts.md) [+M]
- [Generalizable detectors of students' affective states in DLPs remain an unsolved problem](../claims/no-generalizable-affective-detectors.md) [+W]
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](../claims/sensor-free-disengagement-detectors-accuracy.md) [+M]
- [The gaming detector transfers to tutor lessons it was not trained on with only mild, non-statistically significant degradation](../claims/detector-transfers-to-untrained-lessons.md) [~W]

## Related Patterns
- [AI Tutoring](../patterns/ai-tutoring.md): carries out Early tutored practice

## Related Strategies

- [Use shallow-learning detectors to route students to conceptual-grounding remediation and real-time metacognitive feedback](shallow-detector-remediation-strategy.md)
- [Adapt tutor responses to detected learner affect: leading hints for frustration, engaging hooks for boredom, and timed intervention for confusion](affect-sensitive-autotutor-responses.md)

## Examples
-

## Key Sources
- Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll. (2004). Detecting When Students Game The System, Across Tutor Subjects and Classroom Cohorts. https://doi.org/10.1007/11527886_28
