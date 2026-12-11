---
type: strategy
id: push-students-toward-90-exercise-threshold
title: Push students to attempt exercises up to the ~90-exercise threshold via reminders or push notifications
description: The authors recommend leveraging the observed grade-exercise relationship by encouraging students to attempt more distinct exercises during formative assessment.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
sources:
  - id: letteri-2025
    resource: "https://doi.org/10.1007/s40593-025-00492-8"
    title: "Letteri, I. & Vittorini, P. (2025). Enhancing Student Feedback in Data Science Education: Harnessing the Power of AI-Generated Approaches. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-025-00492-8"
    author: "Letteri, I. & Vittorini, P"
---

# Push students to attempt exercises up to the ~90-exercise threshold via reminders or push notifications

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The authors recommend leveraging the observed grade-exercise relationship by encouraging students to attempt more distinct exercises during formative assessment. They state the result "suggests pushing students to try exercises, in our case, until approaching this threshold", implementable "both during lectures and/or through the system, e.g., with reminders or push notifications".

## Design Implications

### Context
#### Requirements
- A formative assessment system that logs the number of distinct exercises each student attempts, so progress toward the threshold can be monitored.
#### Constraints
- The threshold is specific to this study's data science course and cohort; the article notes that beyond ~97 exercises the shrinking student groups reduce the observable grade difference.

### Target Learners
- Higher education students in data science courses

### Target Learning Goals
- Statistical analysis and R programming skills practiced through formative assessment exercises

## Claims

- [Students who attempted more than 90 different exercises achieved significantly higher final grades than students who attempted fewer](../claims/attempting-over-90-exercises-higher-grades.md) [+W]
- [Attempting a new exercise on average increases estimated student ability during formative assessment](../claims/attempting-exercise-increases-estimated-ability.md) [+W]

## Related Strategies

- [Grading Stateful exercises: author decisions on parallel paths, review loops, penalties, and gameability, with encouraging continuous feedback](stateful-grading-design-decisions-strategy.md)
- [Semiautomated reminder data flow for large online courses](semiautomated-reminder-data-flow-large-courses.md)

## Examples
-

## Key Sources
- Letteri, I. & Vittorini, P. (2025). Enhancing Student Feedback in Data Science Education: Harnessing the Power of AI-Generated Approaches. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-025-00492-8
