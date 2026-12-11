---
type: design
id: essay-content-feedback-pipeline-architecture
title: A four-component pipeline architecture for automated essay-content assessment with feedback generation
description: "A general architecture coupling automated essay-content assessment with feedback generation as a pipeline in which \"1) Preprocessing, 2) Segmentation, 3) Analytic scoring and 4) Feedback generation\" run in sequence."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: gombert-2024
    resource: "https://doi.org/10.1007/s40593-023-00387-6"
    title: "Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H. (2024). From the Automated Assessment of Student Essay Content to Highly Informative Feedback: a Case Study. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-023-00387-6"
    author: "Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H"
---

# A four-component pipeline architecture for automated essay-content assessment with feedback generation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A general architecture coupling automated essay-content assessment with feedback generation as a pipeline in which "1) Preprocessing, 2) Segmentation, 3) Analytic scoring and 4) Feedback generation" run in sequence. Uploaded PDF essays are sentence-tokenised, segmented into sections per learning tip, and scored per content area against an instructor ground truth table; predicted scores then trigger feedback rules displayed in a custom Moodle plugin. The article reports that both pipeline steps, especially the transformer-based models, demonstrated high performance.

## Design Implications

### Context
#### Requirements
- Trained models for segmentation and code prediction (GBERT-based, T5-based, or bag-of-words baselines) plus a ground truth table of correct concept assignments offered by the course instructors
#### Constraints
- Implemented and evaluated for German-language essays from one educational psychology lecture task

### Target Learners
- University students in large lecture courses submitting text-based assignments

### Learning Goals
- Receiving content-specific formative feedback on essay content

### Claims
- German Essay Corpus High Interrater Agreement [+M]
- Somajo Gender Sensitive German Tokenisation [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H. (2024). From the Automated Assessment of Student Essay Content to Highly Informative Feedback: a Case Study. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-023-00387-6
