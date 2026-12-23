---
type: design
id: multiguideline-cap-knowledge-graph-platform
title: Multi-guideline CAP knowledge graph implemented in Neo4j with three domains and quarterly updates
description: A knowledge graph built from four CAP guidelines (2019 IDSA/ATS, 2023 Chinese geriatric consensus, European severe CAP, 2024 emergency department), with entities and relationships extracted by a Bi-LSTM-CRF model and...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: fangpeng-liu-2026
    resource: "https://doi.org/10.1186/s12909-026-09028-7"
    title: "Fangpeng Liu, Zhijuan Xiong, Pengxiang Gao, Ming Lu and Ping Li. (2026). Enhancing CAP Education with a multi-guideline knowledge graph: a mixed-methods study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09028-7"
    author: Fangpeng Liu, Zhijuan Xiong, Pengxiang Gao, Ming Lu and Ping Li
---

# Multi-guideline CAP knowledge graph implemented in Neo4j with three domains and quarterly updates

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A knowledge graph built from four CAP guidelines (2019 IDSA/ATS, 2023 Chinese geriatric consensus, European severe CAP, 2024 emergency department), with entities and relationships extracted by a Bi-LSTM-CRF model and expert-reviewed by two senior clinicians. Implemented in Neo4j under RDF/OWL standards across "microbiology, clinical evaluation, and therapeutic decision-making" domains, including CURB-65 and PSI scoring and treatment de-escalation. Students query semantic links, explore pathways, and run case-based simulations.

## Design Implications

### Context
#### Requirements
- Entities and relationships extracted from the four source guidelines require expert clinician review with consensus resolution before graph deployment
#### Constraints
- Designed for quarterly updates with new guideline data; detailed construction rules and schemas are in supplementary methods rather than the main text

### Target Learners
- fourth-year medical undergraduates in respiratory medicine

### Learning Goals
- integrated CAP diagnostic and therapeutic reasoning
- guideline comparison and application
- antibiotic selection and scoring tool use

### Claims
- [Kg Cap Higher Theoretical Scores](../claims/kg-cap-higher-theoretical-scores.md) [+M]
- [Kg Cap Clinical Skills Performance](../claims/kg-cap-clinical-skills-performance.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Query semantic links** (retrieve): no wiki element named. Query semantic links across the graph's microbiology, clinical evaluation, and therapeutic decision-making domains.
2. **Explore pathways** (explore): no wiki element named. Explore diagnostic and therapeutic pathways in the four-guideline CAP graph, including CURB-65 and PSI scoring and treatment de-escalation.
3. **Run case-based simulations** (apply): [Application of Knowledge](../elements/application-of-knowledge.md). Run case-based simulations applying guideline comparison, antibiotic selection and scoring tool use.

## Related Designs
- 

## Examples
-

## Key Sources
- Fangpeng Liu, Zhijuan Xiong, Pengxiang Gao, Ming Lu and Ping Li. (2026). Enhancing CAP Education with a multi-guideline knowledge graph: a mixed-methods study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09028-7
