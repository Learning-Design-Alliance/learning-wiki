---
type: design
id: ai-augmented-pocket-labs
title: "AI-Augmented Pocket Labs: smartphone mini-labs combined with MLLM analysis"
description: "The article describes an approach in which smartphones serve as portable measurement platforms — integrated sensors such as accelerometers, microphones and cameras turn them into portable \"Mini-Labs\" — and multimodal..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: jochen-kuhn-2025
    title: "Jochen Kuhn, David J. Rakestraw, Stefan Küchemann & Patrik Vogt. (2025). AI-Supported Mini-Labs: Combining Smartphone-Based Experiments and Multimodal AI."
    author: "Jochen Kuhn, David J. Rakestraw, Stefan Küchemann & Patrik Vogt"
---

# AI-Augmented Pocket Labs: smartphone mini-labs combined with MLLM analysis

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes an approach in which smartphones serve as portable measurement platforms — integrated sensors such as accelerometers, microphones and cameras turn them into portable "Mini-Labs" — and multimodal large language models act as co-investigators that analyze the recorded data. With such AI-Augmented Pocket Labs, learners "can individually explain phenomena scientifically, create and evaluate designs for scientific investigations, and critically interpret scientific data and evidence", competencies the authors map to the PISA 2025 Science Framework. Three example investigations across different sensors and data modalities illustrate the concept.

## Design Implications

### Context
#### Requirements
- A smartphone with integrated sensors and an MLLM such as ChatGPT-4o capable of processing images, audio and video; data must be recorded and provided to the model in a usable format
#### Constraints
- Everyday phenomena can be complex and the necessary analytical methods are often not available in school curricula, which is the limitation the MLLM support is meant to overcome

### Target Learners
- secondary school students at levels 1 and 2 in physics classes

### Learning Goals
- scientific inquiry competencies: explaining phenomena, designing investigations, critically interpreting data and evidence

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pocket-lab measurement** (record): [Experimentation](../elements/experimentation.md). Learners investigate everyday phenomena by recording data with smartphone sensors used as portable Mini-Labs.
2. **Data hand-off** (provide): no wiki element named. Learners provide the recorded sensor data to the MLLM in a usable format.
3. **MLLM co-analysis** (analyze): [Data Analysis](../elements/data-analysis.md). The multimodal large language model acts as a co-investigator that analyzes the recorded data.
4. **Critical interpretation** (interpret): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Learners critically interpret the analyzed data and evidence to explain phenomena scientifically.

## Related Designs
- 

## Examples
-

## Key Sources
- Jochen Kuhn, David J. Rakestraw, Stefan Küchemann & Patrik Vogt. (2025). AI-Supported Mini-Labs: Combining Smartphone-Based Experiments and Multimodal AI.
