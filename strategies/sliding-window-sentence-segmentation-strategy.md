---
type: strategy
id: sliding-window-sentence-segmentation-strategy
title: Use a sentence-level sliding-window classifier to segment multi-topic essays by learning tip before content scoring
description: "An implementable segmentation recipe for multi-topic essays: a sentence-in-context classifier determines, for each sentence, which learning tip it addresses, using \"a sentence-level sliding window classifier for seman..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-11
sources:
  - id: gombert-2024
    resource: "https://doi.org/10.1007/s40593-023-00387-6"
    title: "Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H. (2024). From the Automated Assessment of Student Essay Content to Highly Informative Feedback: a Case Study. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-023-00387-6"
    author: "Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H"
---

# Use a sentence-level sliding-window classifier to segment multi-topic essays by learning tip before content scoring

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
An implementable segmentation recipe for multi-topic essays: a sentence-in-context classifier determines, for each sentence, which learning tip it addresses, using "a sentence-level sliding window classifier for semantic segmentation so that models can access contextual information from neighbouring sentences during classification". Sentences mapped to the same tip are then joined chronologically into text segments that feed downstream code prediction.

## Design Implications

### Context
#### Requirements
- Sentence-tokenised essays and a classifier fine-tuned on manually coded sentence-to-tip data
#### Constraints
- Many students did not follow the advice to write one paragraph per tip, so simple paragraph splitting cannot substitute for segmentation

### Target Learners
- German-speaking university students writing multi-topic argumentative essays

### Target Learning Goals
- Segmenting essays by sub-topic so each segment can be scored separately

## Related Strategies
- 

## Examples
-

## Key Sources
- Gombert, S., Fink, A., Giorgashvili, T., Jivet, I., Di Mitri, D., Yau, J., Frey, A., & Drachsler, H. (2024). From the Automated Assessment of Student Essay Content to Highly Informative Feedback: a Case Study. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-023-00387-6
