---
type: design
id: swbl-environment-ontoexcel-pedagogical-agent
title: SWBL environment with OntoExcel ontology, pedagogical agent and learning object repository
description: The SWBL environment is a Semantic Web based learning system built around an ontology called OntoExcel developed in Protégé, a pedagogical agent, and a learning object repository.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-01
sources:
  - id: karalar-2016
    resource: "https://doi.org/10.11114/jets.v4i8.1676"
    title: "Karalar, H., & Korucu, A. T. (2016). Effects of Semantic Web Based Learning on Pre-service Teachers' ICT Learning Achievement and Satisfaction. Journal of Education and Training Studies, 4(8). https://doi.org/10.11114/jets.v4i8.1676"
    author: "Karalar, H., & Korucu, A. T"
---

# SWBL environment with OntoExcel ontology, pedagogical agent and learning object repository

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The SWBL environment is a Semantic Web based learning system built around an ontology called OntoExcel developed in Protégé, a pedagogical agent, and a learning object repository. The agent reads the OntoExcel.OWL and LO.RDF files, answers queries through SPARQL, and lists prerequisite and posterior objectives with related learning objects. In the study it covered 5 spreadsheet topics with 74 learning objects created through PowerPoint videos with voice-over and PDF documents.

## Design Implications

### Context
#### Requirements
- Internet access for learners to reach the content
- learning objects and objectives defined in the ontology so the agent can list prerequisites
#### Constraints
- the article notes a dislike theme of necessity for Internet access, with one student unable to benefit due to no connection in the dormitory

### Target Learners
- pre-service teachers in an ICT course

### Learning Goals
- ICT spreadsheets objectives such as listing process priorities, writing and copying formulas

### Claims
- [Swbl Higher Ict Achievement Than Traditional Teaching](../claims/swbl-higher-ict-achievement-than-traditional-teaching.md) [+M]
- [Swbl High Satisfaction Pre Service Teachers](../claims/swbl-high-satisfaction-pre-service-teachers.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Query the agent** (orient): [Provide guidance](../elements/provide-guidance.md). Queries the pedagogical agent and receives prerequisite and posterior objectives with related learning objects.
2. **Study the learning objects** (learn): no wiki element named. Reaches the content over the Internet and works through the spreadsheet topics' voice-over videos and PDF documents.

## Related Designs
- 

## Examples
-

## Key Sources
- Karalar, H., & Korucu, A. T. (2016). Effects of Semantic Web Based Learning on Pre-service Teachers' ICT Learning Achievement and Satisfaction. Journal of Education and Training Studies, 4(8). https://doi.org/10.11114/jets.v4i8.1676
