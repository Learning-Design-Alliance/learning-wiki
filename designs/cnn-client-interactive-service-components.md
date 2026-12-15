---
type: design
id: cnn-client-interactive-service-components
title: Interactive service scaffolding learners from guessing game to processing their own datasets
description: "The CNN client's interactive service combines a guessing game on gamma/hadron separation, an instruction for defining gamma-events from telescope images, prepared datasets ready for downloading, an application for pro..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: y-kazarina-2020
    resource: "https://arxiv.org/abs/2009.10920"
    title: "Y. Kazarina, V. Khristyuk, A. Kruykov, E. Postnikov, V. Samoliga, A. Shigarov, V. Tokareva, and D. Zhurov. (2020). Educational and Outreach Resource for Astroparticle Physics. https://arxiv.org/abs/2009.10920"
    author: Y. Kazarina, V. Khristyuk, A. Kruykov, E. Postnikov, V. Samoliga, A. Shigarov, V. Tokareva, and D. Zhurov
---

# Interactive service scaffolding learners from guessing game to processing their own datasets

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The CNN client's interactive service combines a guessing game on gamma/hadron separation, an instruction for defining gamma-events from telescope images, prepared datasets ready for downloading, an application for processing a user's own dataset, and tools — a data-visualization script and a script "for converting data ﬁles to HDF5 format" with instructions. The component set moves learners from intuitive game-based discrimination toward working with real analysis tools and datasets.

## Design Implications

### Context
#### Requirements
- Prepared datasets ready for downloading, plus visualization and HDF5-conversion scripts each supplied with instructions
#### Constraints
- 

### Target Learners
- students learning gamma-ray astronomy data analysis

### Learning Goals
- gamma/hadron separation skills
- processing and converting telescope event datasets

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Guessing game** (Intuitive discrimination): [Prediction](../elements/prediction.md). Plays a guessing game on gamma/hadron separation to build intuitive discrimination before formal instruction.
2. **Instruction** (Define gamma-events): [Provide guidance](../elements/provide-guidance.md). Follows an instruction for defining gamma-events from telescope images.
3. **Get datasets** (Provide materials): no wiki element named. Downloads prepared datasets to work with.
4. **Process own data** (Apply analysis): [Data Analysis](../elements/data-analysis.md). Uses an application to process the learner's own dataset.
5. **Use tools** (Visualize and convert): [Data Analysis](../elements/data-analysis.md). Uses a data-visualization script and an HDF5-conversion script, each with instructions.

## Related Designs
- Astroparticle Cnn Client Gamma Hadron Prototype

## Examples
-

## Key Sources
- Y. Kazarina, V. Khristyuk, A. Kruykov, E. Postnikov, V. Samoliga, A. Shigarov, V. Tokareva, and D. Zhurov. (2020). Educational and Outreach Resource for Astroparticle Physics. https://arxiv.org/abs/2009.10920
