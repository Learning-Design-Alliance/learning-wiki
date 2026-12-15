---
type: design
id: web-adaptive-expert-tutor-architecture
title: Adaptive web-based intelligent tutoring architecture combining learner modelling with an expert-system tutor
description: "The article proposes an integration of adaptive web-based e-learning with expert systems: \"This system is an integration of adaptive web-based E-learning with expert systems as well.\" The tutor first determines the le..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: hossein-movafegh-ghadirli-and-maryam-rastgarpour-2012
    title: Hossein Movafegh Ghadirli and Maryam Rastgarpour. (2012). A Web-based Adaptive and Intelligent Tutor by Expert Systems.
    author: Hossein Movafegh Ghadirli and Maryam Rastgarpour
---

# Adaptive web-based intelligent tutoring architecture combining learner modelling with an expert-system tutor

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes an integration of adaptive web-based e-learning with expert systems: "This system is an integration of adaptive web-based E-learning with expert systems as well." The tutor first determines the learner's learning style and characteristics by a questionnaire and builds a learner model, then an expert-system simulator plans a pre-test, calculates the score, trains the concept if the required score is met, and evaluates with a post-test. The learner model is updated progressively as characteristics change with learner progress.

## Design Implications

### Context
#### Requirements
- A questionnaire to determine learning style and learner characteristics
- A knowledge base of educational concepts and an expert simulator to plan and score tests
#### Constraints
- Presented as a proposed design; the article reports no empirical evaluation of learning outcomes

### Target Learners
- learners in intelligent schools using web-based e-learning

### Learning Goals
- adaptive delivery of course concepts matched to learner style and level

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Learner profiling** (Profile): no wiki element named. Determines the learner's learning style and characteristics by a questionnaire and builds a learner model.
2. **Pre-test** (Pre-assess): [Assess performance](../elements/assess-performance.md). An expert-system simulator plans a pre-test and calculates the score.
3. **Concept training** (Train): [Adaptive Learning](../elements/adaptive-learning.md). Trains the concept once the required pre-test score is met.
4. **Post-test** (Evaluate): [Summative Assessment](../elements/summative-assessment.md). Evaluates the learner with a post-test after training.
5. **Model update** (Update model): no wiki element named. Updates the learner model progressively as characteristics change with learner progress.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Hossein Movafegh Ghadirli and Maryam Rastgarpour. (2012). A Web-based Adaptive and Intelligent Tutor by Expert Systems.
