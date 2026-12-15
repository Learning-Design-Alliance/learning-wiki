---
type: design
id: k12-ai-example-modules-weather-genomics-supreme-court
title: "Example AI project modules: weather forecasting, gene-function prediction, and Supreme Court case clustering"
description: The article describes three developed modules.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: nathan-wang-2022
    resource: "http://dx.doi.org/10.21300/23.1.2023.2"
    title: "Nathan Wang, Paul Tonko, Nikil Ragav, Michael Chungyoun, and Jonathan Plucker. (2022). A Perspective on K-12 AI Education. Technology and Innovation, Vol. 22. http://dx.doi.org/10.21300/23.1.2023.2"
    author: Nathan Wang, Paul Tonko, Nikil Ragav, Michael Chungyoun, and Jonathan Plucker
---

# Example AI project modules: weather forecasting, gene-function prediction, and Supreme Court case clustering

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes three developed modules. A math or environmental science module lets students build a weather forecast model using National Weather Service data (precipitation, wind speed, humidity, UV index), choose variables and algorithms for their prediction target, and optionally host a webapp in HTML and Python. A biology module trains an AI on genomic data to predict gene function from base pair sequence, applying the central dogma, amino acid interactions, and protein structure. A humanities module has students read Supreme Court cases and analyze an AI algorithm clustering the cases by topic against historical events.

## Design Implications

### Context
#### Requirements
- Access to relevant datasets and, for the weather module, optional web hosting; humanities modules use pre-built models rather than model building
#### Constraints
- Humanities modules shift focus from building AI algorithms to exploring results of pre-built models

### Target Learners
- high school students in math, environmental science, biology, and humanities classes

### Learning Goals
- weather and climate topics
- genomics and the central dogma
- historical analysis of Supreme Court cases
- AI fundamentals

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Real data** (grounding): no wiki element named. Start a forecast model from real National Weather Service data on precipitation, wind speed, humidity, and UV index.
2. **Modeling choices** (deciding): [Decision-Making](../elements/decision-making.md). Choose the variables and algorithms that fit their prediction target.
3. **Build or train the model** (constructing): [Application of Knowledge](../elements/application-of-knowledge.md). Build the forecast model or train an AI on genomic data to predict gene function, applying science content like the central dogma.
4. **Analyze the results** (interpreting): [Case-Based Learning](../elements/case-based-learning.md). Read Supreme Court cases and analyze how the AI clusters them by topic against historical events.
5. **Host the webapp** (sharing): no wiki element named. Optionally publish the finished forecast model as a webapp in HTML and Python.

## Related Designs
- 

## Examples
-

## Key Sources
- Nathan Wang, Paul Tonko, Nikil Ragav, Michael Chungyoun, and Jonathan Plucker. (2022). A Perspective on K-12 AI Education. Technology and Innovation, Vol. 22. http://dx.doi.org/10.21300/23.1.2023.2
