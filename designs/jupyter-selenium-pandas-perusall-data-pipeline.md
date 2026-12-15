---
type: design
id: jupyter-selenium-pandas-perusall-data-pipeline
title: Jupyter-based open data science pipeline (Python Selenium and Pandas) for automating Perusall assessment data processing
description: "To overcome manual report handling that is \"not easily reproducible, is still very tedious and painful, and there is a significant risk of errors,\" the authors built a pipeline using open data science tools led by Jup..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: jozef-hanč-2023
    resource: "https://arxiv.org/abs/2308.07188"
    title: "Jozef Hanč, Martina Hančová, and Dominik Borovský. (2023). Social Reader Perusall – a Highly Effective Tool and Source of Formative Assessment Data. https://arxiv.org/abs/2308.07188"
    author: Jozef Hanč, Martina Hančová, and Dominik Borovský
---

# Jupyter-based open data science pipeline (Python Selenium and Pandas) for automating Perusall assessment data processing

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
To overcome manual report handling that is "not easily reproducible, is still very tedious and painful, and there is a significant risk of errors," the authors built a pipeline using open data science tools led by Jupyter. "Python Selenium can be thought of as a virtual robotic arm that understands Python commands. It can autonomously open Perusall and download the data we need in the xlsx format," after which the Python Pandas library processes the data, yielding results "within milliseconds." Visualizations combine boxplots and swarmplots in blue and orange for comments and questions.

## Design Implications

### Context
#### Requirements
- Python with the Selenium and Pandas libraries and Jupyter notebooks; a Perusall account with access to course data reports
#### Constraints
- The article notes manual downloading and Excel processing of Perusall data is not easily reproducible and error-prone, motivating the automation; the pipeline is illustrated on one course's data (N = 4)

### Target Learners
- instructors and educational researchers processing Perusall course data

### Learning Goals
- formative assessment data analysis
- efficient preparation of face-to-face sessions
- reproducible educational data processing

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Automated data download** (automate retrieval): no wiki element named. Python Selenium acts as a virtual robotic arm that autonomously opens Perusall and downloads the needed course data in xlsx format, replacing manual report handling.
2. **Pandas processing** (process data): [Data Analysis](../elements/data-analysis.md). The Python Pandas library processes the downloaded Perusall data, yielding results within milliseconds instead of tedious, error-prone Excel work.
3. **Visualization** (visualize): [Creating Visual Representations](../elements/creating-visual-representations.md). The processed results are rendered as boxplots and swarmplots in blue and orange distinguishing comments and questions.

## Related Designs
- 

## Examples
-

## Key Sources
- Jozef Hanč, Martina Hančová, and Dominik Borovský. (2023). Social Reader Perusall – a Highly Effective Tool and Source of Formative Assessment Data. https://arxiv.org/abs/2308.07188
