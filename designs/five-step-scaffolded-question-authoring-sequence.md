---
type: design
id: five-step-scaffolded-question-authoring-sequence
title: Five-step scaffolded sequence of question answering, evaluation, and solo-then-cooperative authoring
description: This pattern organizes a semester of PeerWise-supported activities so that answering and evaluating existing questions precedes solo authoring, which precedes cooperative authoring with peer feedback.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: hilton-2022
    resource: "https://doi.org/10.1187/cbe.19-11-0249"
    title: "Hilton, C. B., Goldwater, M. B., Hancock, D., Clemson, M., Huang, A., & Denyer, G. (2022). Scalable Science Education via Online Cooperative Questioning. CBE—Life Sciences Education, 21(1). https://doi.org/10.1187/cbe.19-11-0249"
    author: "Hilton, C. B., Goldwater, M. B., Hancock, D., Clemson, M., Huang, A., & Denyer, G"
---

# Five-step scaffolded sequence of question answering, evaluation, and solo-then-cooperative authoring

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
This pattern organizes a semester of PeerWise-supported activities so that answering and evaluating existing questions precedes solo authoring, which precedes cooperative authoring with peer feedback. The exercises "leverage analogical comparison, self-explanation, and confronting misconceptions," and generative prompts ask what would happen if a step were inhibited or activated and invite analogies. Each step was two weeks apart, with questions assigned to randomly distributed learning outcomes covering exam content.

## Design Implications

### Context
#### Requirements
- An online question bank platform (PeerWise) with rating and comment functions
- Instructor-led tutorial on Bloom's taxonomy and reflective questioning
- Learning outcomes allocated across the cohort
#### Constraints
- Steps 3 (solo) and 4 (cooperative) targeted different content domains, confounding their comparison

### Target Learners
- second-year undergraduate biochemistry students in large classes

### Learning Goals
- deep conceptual understanding of molecular biology and metabolism beyond rote recall

### Claims
- [Question Authoring Quality Predicts Mcq Exam](../claims/question-authoring-quality-predicts-mcq-exam.md) [+M]
- [Cooperative Question Authoring Predicts Metabolism Exam](../claims/cooperative-question-authoring-predicts-metabolism-exam.md) [+M]

## Patterns Used
- [Scaffolded Student Question Authoring](../patterns/scaffolded-student-question-authoring.md): organizing the semester-long PeerWise sequence so students first answer and evaluate existing questions, then author their own MCQs solo and then cooperatively with peer feedback and rating

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Reflective questioning tutorial** (prepare): [Provide guidance](../elements/provide-guidance.md). Attend an instructor-led tutorial on Bloom's taxonomy and reflective questioning before working with questions.
2. **Answer existing questions** (practice): [Practice Testing](../elements/practice-testing.md). Answer existing MCQs assigned to randomly distributed learning outcomes covering exam content.
3. **Evaluate existing questions** (critique): [Peer Review](../elements/peer-review.md). Rate and comment on existing questions in the PeerWise bank.
4. **Solo authoring** (generate): [Question Formulation](../elements/question-formulation.md). Author their own MCQs alone, using generative prompts that ask what would happen if a step were inhibited or activated.
5. **Cooperative authoring** (refine): [Peer Review](../elements/peer-review.md). Author MCQs cooperatively, giving and receiving peer feedback and ratings.

## Principles Applied
- [Prompted Self-Explanation](../principles/prompted-self-explanation.md)

## Related Designs
- Peerwise Online Mcq Authoring Platform

## Examples
-

## Key Sources
- Hilton, C. B., Goldwater, M. B., Hancock, D., Clemson, M., Huang, A., & Denyer, G. (2022). Scalable Science Education via Online Cooperative Questioning. CBE—Life Sciences Education, 21(1). https://doi.org/10.1187/cbe.19-11-0249
