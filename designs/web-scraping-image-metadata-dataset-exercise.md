---
type: design
id: web-scraping-image-metadata-dataset-exercise
title: "Dataset development exercise: web scraping for digital images and image metadata"
description: "An exploratory assignment in which student groups scrape at least 100 digital images on an assigned theme (an artist's name, color palette, or genre) using tools such as BeautifulSoup, Scrapy, or ParseHub, gather meta..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: ladwig-2025
    resource: "https://doi.org/10.62273/PCXH9792"
    title: "Ladwig, C., Schwieger, D., Mitra, R. (2025). Countering the “Plagiarism Slot Machine”: Protecting Creators and Businesses from AI Copyright Infringement. Information Systems Education Journal, v23, n5 pp 53-61. https://doi.org/10.62273/PCXH9792"
    author: Ladwig, C., Schwieger, D., Mitra, R
---

# Dataset development exercise: web scraping for digital images and image metadata

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An exploratory assignment in which student groups scrape at least 100 digital images on an assigned theme (an artist's name, color palette, or genre) using tools such as BeautifulSoup, Scrapy, or ParseHub, gather metadata including source URL, image resolution, file size, and licensing information, and deliver a dataset in CSV or JSON format plus a 3-5 page report and commented Python scripts or Jupyter Notebooks. The article states it "was not intended as a worksheet exercise but rather was created as an exploratory assignment for students to research and determine the best choices". It was created for a junior level computer science data analytics or machine learning course.

## Design Implications

### Context
#### Requirements
- A working web scraping script, a dataset of at least 100 digital images with metadata, and a report detailing the scraping process, data collection, and issue resolution
#### Constraints
- The exercise requires multiple phases, iterations, and development experience; the article notes the process of developing a data set generator for an AI tool is a significant undertaking

### Target Learners
- junior-level computer science students in data analytics or machine learning courses

### Learning Goals
- understanding web scraping methods and their limitations and benefits
- examining image metadata for copyright and ownership issues

### Claims
- [Dataset Exercise Scrape Metadata Fake Photo Ai](../claims/dataset-exercise-scrape-metadata-fake-photo-ai.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Explore and choose tools** (explore): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Student groups research scraping approaches and determine their own best tool choices for the assigned theme.
2. **Scrape images** (collect): no wiki element named. Groups scrape at least 100 digital images on an assigned theme using tools such as BeautifulSoup, Scrapy, or ParseHub.
3. **Gather metadata** (document): no wiki element named. Students gather source URL, resolution, file size, and licensing metadata, examining copyright and ownership issues.
4. **Assemble dataset** (organize): no wiki element named. Groups organize the scraped images and metadata into a dataset delivered in CSV or JSON format.
5. **Report and document code** (report): [Performance-Based Assessment](../elements/performance-based-assessment.md). Students write a 3-5 page report detailing the scraping process, data collection, and issue resolution, with commented Python scripts or Jupyter Notebooks.

## Related Designs
- 

## Examples
-

## Key Sources
- Ladwig, C., Schwieger, D., Mitra, R. (2025). Countering the “Plagiarism Slot Machine”: Protecting Creators and Businesses from AI Copyright Infringement. Information Systems Education Journal, v23, n5 pp 53-61. https://doi.org/10.62273/PCXH9792
