---
type: claim
title: Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior
description: Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior
id: sensor-free-disengagement-detectors-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: kenneth-r-koedinger-2012
    resource: "https://doi.org/10.1609/aimag.v34i3.2484"
    title: "Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper. (2013). New Potentials for Data-Driven Intelligent Tutoring System Development and Optimization. http://learnlab.org/datashop [doi:10.1609/aimag.v34i3.2484](https://doi.org/10.1609/aimag.v34i3.2484)"
    author: Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper
    q: 2
    i: "?"
    kind: review
    rigour: 2
  - id: kenneth-r-koedinger-2012-2
    resource: "http://learnlab.org/datashop"
    title: "Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper. (2013). New Potentials for Data-Driven Intelligent Tutoring System Development and Optimization. http://learnlab.org/datashop"
    author: Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper
    q: 2
    i: 3
    kind: review
    rigour: 2
---

# Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · review `r2` · `q2` · `i3` large
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Gaming-the-system detectors validated on new students and lessons achieved A' / AUC over 0.8 using interaction features such as repeated fast errors on poorly known skills. [→ Kenneth R. Koedinger 2012](#kenneth-r-koedinger-2012)
`q2 i3` The first off-task behavior detector achieved a correlation of 0.55 between predicted and observer-noted frequency of off-task behavior, with cross-validation at the student level. [→ Kenneth R. Koedinger 2012 (2)](#kenneth-r-koedinger-2012-2)

## Evidence

### Kenneth R. Koedinger 2012

Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper. (2013). New Potentials for Data-Driven Intelligent Tutoring System Development and Optimization. http://learnlab.org/datashop [doi:10.1609/aimag.v34i3.2484](https://doi.org/10.1609/aimag.v34i3.2484)

`q2 · i?` · `review · r2`

Detectors of gaming the system (Baker et al. 2004, as reported here) were trained on field-observation or text-replay labels and J48 decision trees, using features like "repeated fast errors on poorly known skills". Validation on new students and lessons found A'/AUC over 0.8; the article prints no standardized effect size for this finding.

> "The automated detectors were validated for effectiveness for new students and tutor lessons on different topics (within the same year-long mathematics curriculum), and were found to be reasonably effective (A’/AUC over 0.8) under these conditions."

### Kenneth R. Koedinger 2012 (2)

Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper. (2013). New Potentials for Data-Driven Intelligent Tutoring System Development and Optimization. http://learnlab.org/datashop

`q2 · i3` · `review · r2`

Off-task behavior detection (Baker 2007, as reported here) relied solely on semantic interface actions and timing data, with cross-validation at the student level. The article prints a correlation of 0.55 (r = 0.55) between predicted and observer-noted off-task frequency, a large printed association.

> "The first detector of this behavior, by Baker (2007), achieved a correlation of 0.55 between each student’s predicted frequency of off-task behavior and the behavior’s frequency as noted by field observers, with cross-validation conducted at the student level."

## Discussion


## Related Claims
- [CCM showed adequate model-data fit for game log data, except for infrequent tasks 7 and 9](ccm-model-data-fit-adequate-except-tasks-7-9.md) — related
- [Machine-learned detectors of science inquiry skill made accurate inferences after a student ran a simulation three times](inquiry-detectors-accurate-after-three-runs.md) — related
- [Automated gaming-the-system detectors built with XGBoost reliably recognize gaming in both problem-solving and self-explanation steps](xgboost-gaming-detectors-decimal-point.md) — a narrower finding that bears on this claim
- [During three of four observed playlist sessions, students were mostly on task and concentrating; off-task behavior was far more frequent in the session where the digital notebook was used for a second day in a row](bromp-observation-mostly-on-task-concentrating.md) — related
- [Student disengagement in adaptive learning platforms is linked to technical problems, boredom with long or irrelevant content, insufficient challenge and feedback, and declining engagement over time](disengagement-factors-adaptive-platforms.md) — related
- [An automated agent responding to detected gaming-the-system reduced gaming by half and improved gaming students' learning](gaming-agent-reduced-gaming-improved-learning.md) — related
- [Carelessness detectors trained on Philippine students generalize to USA students without re-fitting](carelessness-detector-cross-country-generalizability.md) — related
- [Micro-optimization models currently transfer poorly across tasks and contexts, and tight fitting to interface or content creates versioning and transferability issues](micro-optimization-transfer-limitations.md) — related
- [In-game behaviors collected unobtrusively in serious games show promising relationships with candidate ability level in the target professional competency](in-game-behavior-indicates-ability.md) — related
- [Students disengage at a 'skipping threshold', and data logs triangulate self-reported skipping with actual skipping behaviour](vp-skipping-threshold-triangulated.md) — related
- [System interaction logs predict training phrase count (productivity) better than dialogue features in collaborative middle school chatbot development](logs-better-predict-training-phrase-count.md) — related
- [A unified model combining affect, disengaged behaviour, and in-system performance achieves high overall correlation to standardized exam scores](unified-affect-behavior-performance-model-predicts-exam-scores.md) — related
- [The frequency of gaming the system is the only off-task behavior significantly negatively correlated with post-test score in cognitive tutor classrooms (r = -0.38).](gaming-system-frequency-negative-posttest-correlation.md) — related
- [Overall off-task frequency correlated negatively with post-test score (r = -0.33), but the type of off-task behavior mattered more than its quantity.](offtask-quantity-versus-type-learning.md) — related
- [The multi-context educational data mining method finds a much stronger state-behavior relationship (r2 = 0.55) than traditional questionnaire methods (r2 under 0.07)](multi-context-eddm-more-powerful-than-questionnaires.md) — related
- [Lesson-level (state) models predict gaming frequency substantially better than student-level (trait) models across 35 Cognitive Tutor lessons](state-explanations-predict-gaming-better-than-trait.md) — related
- [Gaming behavior is qualitatively similar across lessons, but lesson-specific top features correlate weakly with gaming in the other lesson](cross-lesson-feature-correlation-weak.md) — related
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](gamed-hurt-training-improves-detector.md) — related
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](gaming-detector-transfers-across-cohorts.md) — a narrower finding that bears on this claim
- [Off-task behavior shows the strongest negative correlation with standardized state test scores among all measured detectors in Reasoning Mind](off-task-strong-negative-correlation-staar.md) — related
- [Students using Reasoning Mind were on-task 82% of observed time and in engaged concentration 71% of the time](reasoning-mind-high-engagement-qfo.md) — related
- [The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation](gaming-detector-generalizes-new-students.md) — a narrower finding that bears on this claim
- [Harmful gaming is behaviorally characterized by repeated errors on a specific problem step, rapid actions after errors, and clustered help requests on steps the student likely knows](harmful-gaming-behavioral-signature.md) — related
- [Performance-based gaming is a major off-task behavior issue in intelligent tutoring systems](performance-based-gaming-major-its-issue.md) — related
- [A machine-learned log-file detector identifies each student's prevalence of off-task behavior in Cognitive Tutor mathematics classrooms more accurately than a time-cutoff model.](log-file-offtask-detector-beats-time-cutoff.md) — related
- [The machine-learned off-task detector distinguishes off-task behavior from on-task conversation better than a time-cutoff model, though imperfectly.](offtask-detector-distinguishes-ontask-conversation.md) — related
