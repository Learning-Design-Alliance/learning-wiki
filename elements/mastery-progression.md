---
type: element
id: mastery-progression
title: Mastery Progression
description: Learners cannot advance until they demonstrate mastery of foundational content.
canonical: true
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-29
---

# Mastery Progression

> **Element** · [All elements](index.md)
> **Evidence** · 4 claims (4 for) · 14 studies (5 review, 4 causal, 3 quant-synthesis, 1 associational, 1 theoretical), `q1`–`q4` · 3 of 14 report an effect size · 2 claims rest on one study

## Description
Mastery progression is a structural rule for sequencing learning: advancement to new content is gated on demonstrated competence with foundational content. Rather than moving a whole cohort forward on a fixed schedule, the system (or instructor) requires evidence — an assessment, performance task, or criterion-referenced check — that the learner has met a defined standard before unlocking the next unit. It converts time-in-seat from the constant and achievement from the variable into the reverse.

## Design Implications

Mastery gating strengthens retention and skill acquisition by ensuring learners build new material on solid foundations rather than accumulating gaps [Mastery learning approaches produce moderate positive gains over conventional grouping.](../claims/expertise-reversal-effect.md) [+M]. Its effectiveness depends on the quality of the gate: assessments must actually discriminate mastery from familiarity, and feedback at the gate must tell learners *what to fix*, not just that they failed [Feedback most effective when directed at the task and process levels.](../claims/feedback-most-effective-at-task-and-process-levels.md) [+S]. Well-designed mastery systems also pair gating with corrective cycles — reteaching, alternative explanations, or [Practice](practice.md) variation — so that failure to advance is productive rather than punitive.

### Context
#### Requirements
- Criterion-referenced assessments with clear mastery thresholds (e.g., 80–90% accuracy or a rubric-defined performance standard)
- Multiple parallel assessment forms to prevent memorizing a single test
- Corrective pathways: reteach materials, alternative [Practice](practice.md), or targeted [Feedback](feedback.md) for learners who do not clear the gate
- Granular content decomposition — units small enough that "not yet mastered" identifies a specific gap, not a vague deficit

#### Constraints
- Time costs are real: slower learners need substantially more time, and fixed-schedule institutions (semesters, cohort courses) resist the pacing flexibility mastery requires [-M]
- Poorly calibrated gates cause either trivial advancement (low thresholds reward guessing) or frustration loops (repeated failure without corrective support produces disengagement, not persistence) [~M]
- For complex, integrative skills, gating on isolated sub-skills can fragment learning and lose the connections that expertise requires [~M]
- Advanced learners held to uniform gates may experience redundancy and disengagement; guidance should fade as expertise grows [Guidance becomes less effective as learner expertise increases.](../claims/expertise-reversal-effect.md) [~M]

### Target Learners
- K–12 students building cumulative foundations (mathematics, reading, language learning), where gaps compound quickly
- Higher-education and corporate learners in procedural or technical domains with clear performance criteria
- Less suited to open-ended, creative, or discussion-based goals where "mastery" is not cleanly assessable

### Target Learning Goals
- Long-term retention: ensuring foundational knowledge is durable before it is built upon
- Procedural skill acquisition: sequencing practice so prerequisite sub-skills are automatic before complex tasks
- Cumulative schema formation: each new concept integrates with verified prior knowledge

### Affordances
- [Behaviorism](../theories/behaviorism.md) — mastery gating enacts reinforcement contingencies: advancement itself is the reinforcer, delivered contingent on a specified performance criterion
- [Deliberate Practice](../principles/deliberate-practice.md) — the corrective cycle after a failed gate is deliberate practice by design: targeted work on a diagnosed weakness with feedback, repeated until the criterion is met
- [Adaptive Learning](../principles/adaptive-learning.md) — mastery rules are the core logic of adaptive systems; the gate determines what content the algorithm serves next
- [Assessment for Learning](../principles/assessment-for-learning.md) — gates function as frequent formative checkpoints that diagnose gaps rather than merely rank learners
- [Cognitive Load Management](../principles/cognitive-load-management.md) — by verifying automaticity of prerequisites, gating frees working memory for new material instead of forcing learners to juggle half-learned foundations with novel content

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Dropout rates at age 17 remained at prepolicy levels for the first two cohorts through the promotion gate, then declined to 25 percent with the fourth cohort](../claims/chicago-gate-dropout-rates-flat-then-declined.md) [+W]
- [Sixth graders promoted in 1997 without meeting the test cutoff fared poorly at the eighth-grade gate, while Summer Bridge passers did relatively well](../claims/waived-students-poor-outcomes-second-gate.md) [+W]

## Related Elements
- [Mastery Learning](mastery-learning.md) — the parent model; mastery progression is its sequencing mechanism
- [Competency-Based Learning](competency-based-learning.md) — the broader framework in which advancement is tied to demonstrated competencies rather than credit hours
- [Spaced Repetition](spaced-repetition.md) — complements gating by maintaining mastered content after advancement, preventing decay of the foundation
- [Adaptive Mastery Learning](adaptive-mastery-learning.md) — algorithmic implementation of the gate in digital platforms
- [Practice](practice.md) — the corrective activity that fills gaps identified at the gate
- [Fading](fading.md) — support should diminish as gates are cleared, not persist uniformly

## Patterns That Use This Element
- [Game-Based Mastery Learning](../patterns/game-based-mastery-learning.md) — level unlocks as the gating mechanism
- [Competency-Based Learning](../patterns/competency-based-learning.md) — progression on demonstrated competence as the organizing structure
- [Adaptive Learning](../principles/adaptive-learning.md) — mastery thresholds drive the branching logic of adaptive platforms

## Examples

**[Khan Academy Mastery System](https://www.khanacademy.org)** — Skills are gated into levels (attempted → familiar → proficient → mastered); unit "mastery challenges" mix spaced review of previously mastered skills with new content, combining gating with [Spaced Repetition](spaced-repetition.md).

**[Duolingo](https://www.duolingo.com)** — Lessons unlock sequentially; crowns and checkpoint reviews gate advancement on demonstrated skill, with spaced review of mastered material.

**[Bloom's "Learning for Mastery"](https://doi.org/10.1207/s15326985ep2603&4_2)** — The original classroom implementation: unit-by-unit formative assessment with corrective instruction and parallel summative forms before advancing.

**[Teach to One](https://teachtoone.org)** — A K–12 math program that sequences each student's daily learning based on demonstrated mastery of prerequisite skills.
- [Increase the use of feedback and correctives through mastery learning procedures](../strategies/formative-tests-with-corrective-feedback.md)
- [Verify Prerequisite Knowledge Before Audiovisual Presentations](../strategies/prerequisite-checks-before-audiovisual-presentations.md)
- [Require repeated benchmark performance with spaced repetition to ensure reliable skill acquisition](../strategies/repeated-benchmark-performance-spaced-repetition.md)
- [Sequence the quizzes so prerequisite mastery gates access to later course work](../strategies/quiz-sequencing-mastery-gating-strategy.md)
- [Stage-gated practice: time each operation stage separately, give per-stage feedback, reinforce weak stages, and only then advance to the next stage](../strategies/segmented-stage-gating-feedback-reinforcement.md)

## Key Sources
- Bloom, B. S. (1968). Learning for mastery. *Evaluation Comment, 1*(2). UCLA Center for the Study of Evaluation.
- Kulik, C.-L. C., Kulik, J. A., & Bangert-Drowns, R. L. (1990). Effectiveness of mastery learning programs: A meta-analysis. *Review of Educational Research, 60*(2), 265-299. [doi:10.3102/00346543060002265](https://doi.org/10.3102/00346543060002265)
- Guskey, T. R. (2010). Lessons of mastery learning. *Educational Leadership, 68*(2), 52–57.
- Hattie, J., & Timperley, H. (2007). The power of feedback. *Review of Educational Research, 77*(1), 81–112. [doi:10.3102/003465430298487](https://doi.org/10.3102/003465430298487)