---
type: strategy
id: classification-tree-cheating-detection-strategy
title: Combine multiple process-data indicators in a classification tree to detect cheating on e-exams
description: The article recommends using data-mining techniques, specifically a classification tree, to combine several cheating indicators jointly.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
sources:
  - id: ranger-j-2020
    resource: "https://doi.org/10.3389/fpsyg.2020.568825"
    title: "Ranger J, Schmidt N and Wolgast A (2020) The Detection of Cheating on E-Exams in Higher Education—The Performance of Several Old and Some New Indicators. Front. Psychol. 11:568825. https://doi.org/10.3389/fpsyg.2020.568825"
    author: Ranger J, Schmidt N and Wolgast A
---

# Combine multiple process-data indicators in a classification tree to detect cheating on e-exams

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 1 claim rests on one study

## Description
The article recommends using data-mining techniques, specifically a classification tree, to combine several cheating indicators jointly. A tree "generates an easi ly communicated rule for the detection of cheaters", provides cut-points, and combines indicators in a non-compensatory way. In the field experiment, a pruned tree on process-data indicators (revisions, response times) detected cheaters with 0.95 accuracy and identified the specific cheating form with 0.93 accuracy, with the N2 revision indicator most important in both trees.

## Design Implications

### Context
#### Requirements
- Log-file process data (response times, revision counts) must be recorded by the testing system; cases should be weighted to reflect realistic cheating base rates; response-based and similarity indicators were excluded to avoid rules that fail on easier exams
#### Constraints
- Sensitivity was low (0.42) despite high specificity (0.99); other irregular test-taking such as occasional rapid guessing or pausing may be misclassified as cheating

### Target Learners
- university examinees in computer-assisted curricular e-exams

### Target Learning Goals
- detecting illegitimate performance inflation in higher education assessment

## Claims

- [A classification tree combining process-data indicators detects cheaters with 0.95 accuracy but low sensitivity (0.42) and high specificity (0.99)](../claims/classification-tree-detects-cheaters-accuracy-095.md) [+M]
- [A classification tree identifies the specific form of cheating with 0.93 accuracy, separating general form before specific variants](../claims/classification-tree-identifies-cheating-form-093.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Ranger J, Schmidt N and Wolgast A (2020) The Detection of Cheating on E-Exams in Higher Education—The Performance of Several Old and Some New Indicators. Front. Psychol. 11:568825. https://doi.org/10.3389/fpsyg.2020.568825
