---
type: design
id: spreadsheet-cell-referencing-tutor
title: Spreadsheet cell-referencing tutor built in two versions differing only in their model of desired performance.
description: An intelligent tutoring system for spreadsheet cell referencing, built in an expert-model version and an intelligent-novice version.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: mathan-2005
    resource: "https://doi.org/10.1207/s15326985ep4004_7"
    title: "Mathan, S. A., & Koedinger, K. R. (2005). Fostering the Intelligent Novice: Learning From Errors With Metacognitive Tutoring. Educational Psychologist, 40(4), 257–265. https://doi.org/10.1207/s15326985ep4004_7"
    author: "Mathan, S. A., & Koedinger, K. R"
---

# Spreadsheet cell-referencing tutor built in two versions differing only in their model of desired performance.

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An intelligent tutoring system for spreadsheet cell referencing, built in an expert-model version and an intelligent-novice version. The article reports that 'The theoretical analysis presented earlier informed the design of two versions of an intelligent tutoring system for teaching students cell referencing skills—one based on an expert model, the other on a model of an intelligent novice.' Both versions were implemented using model tracing and immediate feedback and were evaluated in two experiments.

## Design Implications

### Context
#### Requirements
- Implementation with model tracing so student performance can be assessed action by action against the underlying cognitive model
#### Constraints
- The tutorial domain is limited to spreadsheet cell-referencing concepts, specifically appropriate use of absolute and relative references

### Target Learners
- adult spreadsheet novices with general computer experience

### Learning Goals
- master cell-referencing concepts

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Traced task performance** (assess): [Assess performance](../elements/assess-performance.md). Works cell-referencing tasks while the tutor assesses each action against the underlying cognitive model.
2. **Immediate feedback** (correct): [Immediate Feedback](../elements/immediate-feedback.md). Receives feedback right after each action so it can shape the next step of the task.

## Related Designs
- 

## Examples
-

## Key Sources
- Mathan, S. A., & Koedinger, K. R. (2005). Fostering the Intelligent Novice: Learning From Errors With Metacognitive Tutoring. Educational Psychologist, 40(4), 257–265. https://doi.org/10.1207/s15326985ep4004_7
