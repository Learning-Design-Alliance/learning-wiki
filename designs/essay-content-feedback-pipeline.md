---
type: design
id: essay-content-feedback-pipeline
title: Four-component NLP pipeline for essay content scoring and feedback generation
description: A processing pipeline that takes learner-uploaded PDF essays and produces automated content feedback.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-28
sources:
  - id: gombert-2024
    resource: "https://doi.org/10.1007/s40593-023-00387-6"
    title: "Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H. (2024). From the Automated Assessment of Student Essay Content to Highly Informative Feedback: a Case Study. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-023-00387-6"
    author: "Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H"
---

# Four-component NLP pipeline for essay content scoring and feedback generation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A processing pipeline that takes learner-uploaded PDF essays and produces automated content feedback. The article describes "a pipeline composed of four components. These are 1) Preprocessing, 2) Segmentation, 3) Analytic scoring and 4) Feedback generation": text extraction and sentence tokenisation, sentence-level sliding-window classification into learning-tip sections, multilabel prediction of lecture-topic codes per segment against a ground truth table, and rule-triggered feedback texts displayed in a custom Moodle plugin. It was trained on manually labelled essays from a previous cohort and evaluated with a later cohort.

## Design Implications

### Context
#### Requirements
- Manually labelled essays from a previous cohort as training data for both the segmentation and code-prediction steps
- A ground truth table offered by the course instructors mapping correct concept assignments for each learning tip
#### Constraints
- Implemented for one particular task: German-language essays about ten learning tips in an introductory educational psychology lecture

### Target Learners
- German-speaking university teacher students in an introductory educational psychology lecture

### Learning Goals
- Connecting learning tips to lecture concepts such as working memory, metacognition and motivation through argumentative essay writing

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Essay upload** (submit work): [Submission](../elements/submission.md). Uploads a German-language PDF essay on the ten learning tips as input to the pipeline.
2. **Preprocessing** (prepare text): no wiki element named. Extracts the text from the uploaded PDF and tokenises it into sentences.
3. **Segmentation** (classify sections): no wiki element named. Classifies the essay's sentences into learning-tip sections with a sliding-window classifier.
4. **Analytic scoring** (assess content): [Assess performance](../elements/assess-performance.md). Predicts lecture-topic codes for each segment against the instructors' ground truth table.
5. **Feedback generation** (give feedback): [Provide Feedback](../elements/provide-feedback.md). Shows rule-triggered feedback texts on the learner's essay in a custom Moodle plugin.

## Related Designs

- [Learning activity: evaluating ten learning tips from a video in argumentative essays](learning-tips-video-essay-activity.md)

## Examples
-

## Key Sources
- Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H. (2024). From the Automated Assessment of Student Essay Content to Highly Informative Feedback: a Case Study. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-023-00387-6
