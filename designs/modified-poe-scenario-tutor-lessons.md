---
type: design
id: modified-poe-scenario-tutor-lessons
title: Modified predict-observe-explain (POE) instructional design for scenario-based tutor lessons
description: The lessons follow a sequence in which tutors see a scenario, predict the best approach, explain their rationale, observe the research-recommended approach during an instruction phase, and complete a common posttest u...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: danielle-r-thomas-2025
    resource: "https://doi.org/10.1145/3706468.3706530"
    title: "Danielle R. Thomas, Conrad Borchers, Sanjit Kakarla, Jionghao Lin, Shambhavi Bhushan, Boyuan Guo, Erin Gatz, and Kenneth R. Koedinger. 2025. Does Multiple Choice Have a Future in the Age of Generative AI? A Posttest-only RCT. In LAK25: The 15th International Learning Analytics and Knowledge Conference (LAK 2025), March 03–07, 2025, Dublin, Ireland. ACM, New York, NY, USA. https://doi.org/10.1145/3706468.3706530"
    author: Danielle R. Thomas, Conrad Borchers, Sanjit Kakarla, Jionghao Lin, Shambhavi Bhushan, Boyuan Guo, Erin Gatz, and Kenneth R. Koedinger
---

# Modified predict-observe-explain (POE) instructional design for scenario-based tutor lessons

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q3` · 0 of 2 report an effect size · 1 claim rests on one study

## Description
The lessons follow a sequence in which tutors see a scenario, predict the best approach, explain their rationale, observe the research-recommended approach during an instruction phase, and complete a common posttest using both MCQs and open responses. The article states "This instructional design is considered a modified predict-observe-explain (POE) approach and is theoretically related to Gibbs' Reflective Cycle", a cyclical model structuring learning by doing. The three learning-by-doing conditions (MCQ only, open response only, or both) are embedded in the prediction phase of this design.

## Design Implications

### Context
#### Requirements
- Lessons must present a scenario prompting prediction of the best approach, followed by an explanation of rationale, an instruction phase showing the research-recommended approach, and a common posttest
#### Constraints
- The design was implemented in six scenario-based advocacy lessons for training paraprofessional tutors, with Flesch-Kincaid readability spanning grades 6-9

### Target Learners
- undergraduate paraprofessional tutors supporting middle-school students

### Learning Goals
- advocacy skills including addressing microaggressions, unconscious assumptions, cultural competence, implicit bias, opportunity gaps, and helping students manage inequity

### Claims
- [No Condition Main Effect Mcq Vs Open Response Posttest](../claims/no-condition-main-effect-mcq-vs-open-response-posttest.md) [+M]
- [Mcq Only Faster Completion Time](../claims/mcq-only-faster-completion-time.md) [+M]

## Patterns Used
- [Predict–Observe–Explain (POE) Cycle](../patterns/predict-observe-explain-cycle.md): structuring each scenario-based tutor lesson as a predict–observe–explain sequence, where tutors commit to a prediction about the best approach for a scenario, observe the research-recommended approach during the instruction phase, and explain/reconcile their rationale against it

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scenario** (anchor): [Problem Scenario](../elements/problem-scenario.md). Tutors see a scenario prompting prediction of the best approach.
2. **Predict** (commit): [Prediction](../elements/prediction.md). Tutors predict the best approach, with the MCQ-only, open-response-only, or both conditions embedded in this phase.
3. **Explain rationale** (justify): [Justification & Argumentation](../elements/justification-argumentation.md). Tutors explain their rationale for the approach they predicted.
4. **Instruction phase** (demonstrate): [Demonstration](../elements/demonstration.md). Tutors observe the research-recommended approach during the instruction phase.
5. **Posttest** (assess): [Summative Assessment](../elements/summative-assessment.md). Tutors complete a common posttest using both MCQs and open responses.

## Related Designs

- [Modified predict-observe-explain cycle for scenario-based tutor lessons with pretest/posttest transfer scenarios](modified-poe-scenario-tutor-lesson.md)
- [Predict-observe-explain worksheet-guided video analysis lesson](poe-video-analysis-lab-lesson-pattern.md)

## Examples
-

## Key Sources
- Danielle R. Thomas, Conrad Borchers, Sanjit Kakarla, Jionghao Lin, Shambhavi Bhushan, Boyuan Guo, Erin Gatz, and Kenneth R. Koedinger. 2025. Does Multiple Choice Have a Future in the Age of Generative AI? A Posttest-only RCT. In LAK25: The 15th International Learning Analytics and Knowledge Conference (LAK 2025), March 03–07, 2025, Dublin, Ireland. ACM, New York, NY, USA. https://doi.org/10.1145/3706468.3706530
