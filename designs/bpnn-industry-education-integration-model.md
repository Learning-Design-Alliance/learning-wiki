---
type: design
id: bpnn-industry-education-integration-model
title: BPNN-based industry–education integration model for applied universities
description: "The article proposes a model combining a back propagation neural network with industry–education integration, built from three components: an intelligent course recommendation system, employment guidance services, and..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: ying-qi-wei-feng-2025
    resource: "https://doi.org/10.1038/s41598-025-90030-2"
    title: "Ying Qi & Wei Feng. (2025). The effectiveness evaluation of industry education integration model for applied universities under back propagation neural network. Scientific Reports 15:5597. https://doi.org/10.1038/s41598-025-90030-2"
    author: "Ying Qi & Wei Feng"
---

# BPNN-based industry–education integration model for applied universities

> **Design** · [All designs](index.md)
> **Evidence** · 7 claims (7 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 7 claims rest on one study

## Description
The article proposes a model combining a back propagation neural network with industry–education integration, built from three components: an intelligent course recommendation system, employment guidance services, and a school-enterprise cooperation mechanism. The BPNN "utilizes a dual-path architecture with two hidden layers to handle the complexity of predicting educational outcomes", trained with the Adam optimizer, ReLU hidden activations, and mean squared error loss on multidimensional student data. Data flows bidirectionally between the components so student feedback and enterprise needs continually update the model.

## Design Implications

### Context
#### Requirements
- Multidimensional student data (basic information, academic performance, internship performance, practical activities, career development) preprocessed through data cleaning, feature extraction, and normalization
#### Constraints
- The current model primarily relies on structured data, which the authors state limits performance and prediction accuracy
- The model's generalization ability requires further validation across additional dimensions and diverse application contexts

### Target Learners
- students in applied universities

### Learning Goals
- theoretical academic performance
- practical skills
- innovation ability
- employability and career planning

### Claims
- [Bpnn Integration Academic Performance Gain](../claims/bpnn-integration-academic-performance-gain.md) [+M]
- [Bpnn Integration Practical Ability Gain](../claims/bpnn-integration-practical-ability-gain.md) [+M]
- [Bpnn Integration Innovation Ability Gain](../claims/bpnn-integration-innovation-ability-gain.md) [+M]
- [Bpnn Integration Employment Rate Gain](../claims/bpnn-integration-employment-rate-gain.md) [+M]
- [Bpnn Integration Job Satisfaction Gain](../claims/bpnn-integration-job-satisfaction-gain.md) [+M]
- [Bpnn Integration Career Planning Gain](../claims/bpnn-integration-career-planning-gain.md) [+M]
- [Bpnn Integration User Satisfaction Gain](../claims/bpnn-integration-user-satisfaction-gain.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Ying Qi & Wei Feng. (2025). The effectiveness evaluation of industry education integration model for applied universities under back propagation neural network. Scientific Reports 15:5597. https://doi.org/10.1038/s41598-025-90030-2
