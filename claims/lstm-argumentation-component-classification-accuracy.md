---
type: claim
title: "An LSTM argumentation mining model trained on 200 student pitches classifies argumentative components with 54.12% accuracy, outperforming a benchmarked BERT model"
description: "An LSTM argumentation mining model trained on 200 student pitches classifies argumentative components with 54.12% accuracy, outperforming a benchmarked BERT model"
id: lstm-argumentation-component-classification-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: weak
newest_evidence: 2022
recheck_by: 2025
sources:
  - id: thiemo-wambsganss-2022
    resource: "https://doi.org/10.1016/j.compedu.2022.104644"
    title: "Thiemo Wambsganss, Andreas Janson, Jan Marco Leimeister. (2022). Enhancing argumentative writing with automated feedback and social comparison nudging. Computers & Education. https://doi.org/10.1016/j.compedu.2022.104644"
    author: Thiemo Wambsganss, Andreas Janson, Jan Marco Leimeister
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# An LSTM argumentation mining model trained on 200 student pitches classifies argumentative components with 54.12% accuracy, outperforming a benchmarked BERT model

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The LSTM model achieved 54.12% accuracy, 55.90% precision, and 54.12% recall on the test data, while the benchmarked BERT model reached 47.50% accuracy. [→ Thiemo Wambsganss 2022](#thiemo-wambsganss-2022)

## Evidence

### Thiemo Wambsganss 2022

Thiemo Wambsganss, Andreas Janson, Jan Marco Leimeister. (2022). Enhancing argumentative writing with automated feedback and social comparison nudging. Computers & Education. https://doi.org/10.1016/j.compedu.2022.104644

`q2 · i?` · `causal · r2`

Model training on a corpus of 200 student-written business model pitches with an 80:20 stratified split; sentences classified as claim, premise, or non-argumentative. The BERT model obtained "an accuracy of 47.50%", which the authors call rather unsatisfactory; the authors note the algorithm's accuracy leaves room for improvement.

> "For component classification, we obtained an accuracy of 54.12%, precision of 55.90%, and a recall of 54.12% on the test data. We benchmarked our approach against a BERT model"

## Discussion
Problems in the article itself, found on checking this page against it: The text and Table 2 disagree on which p value belongs to which contrast, and the printed d values (0.5, 0.77) are lower than the printed means and SDs give (about 0.65 and 1.0). The article also once credits the 54% accuracy to BERT rather than the LSTM.

## Related Claims
- [Fine-tuned BERT outperforms FFNN and LSTM deep learning architectures for classifying segments of written reflections, with weighted F1 average of .82](bert-outperforms-ffnn-lstm-reflective-writing-classification.md) — reports the opposite
- [On one educational reading dataset, a Text CNN classified texts more accurately than BERT, LSTM, GRU, SVM and Naive Bayes models](text-cnn-vs-bert-lstm-reading-text-classification-accuracy.md) — related
