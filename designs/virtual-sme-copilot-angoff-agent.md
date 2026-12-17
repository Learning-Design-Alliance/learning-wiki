---
type: design
id: virtual-sme-copilot-angoff-agent
title: "Virtual SME: a Microsoft 365 Copilot AI agent configured with historical Angoff scores and exam blueprints to generate Angoff estimates without item content access"
description: "A custom Microsoft 365 Copilot agent configured as an educator to \"produce Angoff estimates by judging the probability that a minimally competent PA student would answer each item correctly\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: wassef-2027
    resource: "https://doi.org/10.1111/tct.70584"
    title: "Wassef, R., Harty, H., Meehan, D., & Malek, R. (2027). Is Agentic Artificial Intelligence the Future for Standard Settings in Assessment? The Clinical Teacher. https://doi.org/10.1111/tct.70584"
    author: "Wassef, R., Harty, H., Meehan, D., & Malek, R"
---

# Virtual SME: a Microsoft 365 Copilot AI agent configured with historical Angoff scores and exam blueprints to generate Angoff estimates without item content access

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (3 for, 1 against) · 1 study (1 design), `q2` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
A custom Microsoft 365 Copilot agent configured as an educator to "produce Angoff estimates by judging the probability that a minimally competent PA student would answer each item correctly". It was calibrated by uploading historical datasets of Angoff scores and exam blueprints from three past examination cycles (900 items), plus a standardised borderline-student definition. Notably, it generated estimates "without access to item stems or answer options, relying solely on blueprint descriptors".

## Design Implications

### Context
#### Requirements
- Configuration requires historical standard-setting data (Angoff scores and blueprints from previous assessment cycles) and a detailed, domain-specific definition of a borderline student
#### Constraints
- The agent had no access to actual previous exam questions or current item stems and answer options, relying solely on blueprint descriptors
- It was configured using a single institution's data, potentially embedding context-specific characteristics of the local curriculum, assessment strategy and learner population

### Target Learners
- second-year physician associate/assistant students

### Learning Goals
- standard setting for summative applied knowledge assessments

### Claims

- [Ai Mean Cut Score Matches Human Smes](../claims/ai-mean-cut-score-matches-human-smes.md) [+M]
- [Ai Item Level Agreement Angoff Minimal Bias](../claims/ai-item-level-agreement-angoff-minimal-bias.md) [+M]
- [A configured AI agent produces highly consistent Angoff ratings across six repeated runs (Cronbach's α = 0.911, average-measure ICC = 0.963)](../claims/ai-agent-consistent-angoff-ratings-across-runs.md) [+W]
- [A single AI-generated Angoff estimate is not interchangeable with an individual human SME judgement (single-measure ICC = 0.391)](../claims/single-ai-estimate-not-interchangeable-individual-sme.md) [-W]

## Related Designs
- 

## Examples
-

## Key Sources
- Wassef, R., Harty, H., Meehan, D., & Malek, R. (2027). Is Agentic Artificial Intelligence the Future for Standard Settings in Assessment? The Clinical Teacher. https://doi.org/10.1111/tct.70584
