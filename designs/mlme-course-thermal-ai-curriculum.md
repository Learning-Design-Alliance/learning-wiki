---
type: design
id: mlme-course-thermal-ai-curriculum
title: "MLME: an open-access, project-based AI curriculum for thermal engineering totaling 39.1 hours with four core projects and three optional projects"
description: The Machine Learning for Mechanical Engineers (MLME) course at UARK integrates AI into thermal engineering for ME students, distinct from computer-science AI courses by focusing on selection and implementation of AI a...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: changgen-li-2025
    resource: "https://github.com/hanhuark/machine-learning-for-engineers"
    title: "Changgen Li, Han Hu, Christy Dunlap, Nathaniel House, and Jonathan Wai. (2025). Giving Mechanical Engineers Intelligent Tools: A Project-Based AI Education Curriculum in Thermal Engineering. https://github.com/hanhuark/machine-learning-for-engineers"
    author: Changgen Li, Han Hu, Christy Dunlap, Nathaniel House, and Jonathan Wai
---

# MLME: an open-access, project-based AI curriculum for thermal engineering totaling 39.1 hours with four core projects and three optional projects

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The Machine Learning for Mechanical Engineers (MLME) course at UARK integrates AI into thermal engineering for ME students, distinct from computer-science AI courses by focusing on selection and implementation of AI algorithms for thermal problems. The article states the course is "organized into a timeline format ... totaling 39.1 hours, and covers various topics such as linear regression, multilayer perceptron (MLP), convolutional neural networks (CNN), and time series analysis." Four assignment projects cover heat flux prediction (MLP, GPR), pre-/post-CHF image classification (CNN), unsupervised PCA/SVD clustering, and RNN time-series prediction of vapor fraction; three extra projects and student-proposed projects serve as final-exam options. Syllabus, data, and code are released in open-access repositories.

## Design Implications

### Context
#### Requirements
- Preferred entry requirements are one semester of calculus, linear algebra fundamentals, basic probability/statistics, familiarity with MATLAB or Python, and at least one thermal sciences course; high-school level mathematics and physics is the minimal prerequisite because skills are taught within the course
#### Constraints
- 

### Target Learners
- mechanical engineering undergraduate and graduate students

### Learning Goals
- develop, train, and test ML models using Python (TensorFlow) and MATLAB
- apply ML to thermal engineering problems such as boiling monitoring, diagnosis, and prediction
- NACE professional competencies including critical thinking, communication, teamwork, technology, leadership, and professionalism

### Claims
- Worked Examples Reduced Grade Variance Mlme [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Topic instruction** (teach): no wiki element named. Progress through a 39.1-hour timeline covering ML topics from linear regression to time series analysis.
2. **Core projects** (apply): [Application of Knowledge](../elements/application-of-knowledge.md). Complete four assignment projects applying ML methods to thermal engineering problems.
3. **Final-exam project options** (assess): [Summative Assessment](../elements/summative-assessment.md). Close the course by choosing extra or student-proposed projects as final-exam options.

## Related Designs

- [Four coordinated disciplinary tracks (ME, Build, EE, CS+AI) with dependency-gated progression](four-track-dependency-gated-robotics-progression.md)

## Examples
-

## Key Sources
- Changgen Li, Han Hu, Christy Dunlap, Nathaniel House, and Jonathan Wai. (2025). Giving Mechanical Engineers Intelligent Tools: A Project-Based AI Education Curriculum in Thermal Engineering. https://github.com/hanhuark/machine-learning-for-engineers
