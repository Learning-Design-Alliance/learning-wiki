---
type: design
id: csp-cbl-two-phase-teaching-session
title: Two-phase CSP-CBL teaching session combining pre-class chatbot patient inquiry with group synthesis and reporting
description: "A two-hour, two-phase case-based session: one week before class the case and question sets are distributed for independent preparation; students then query the CSP in a teaching phase and discuss findings in a synthes..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: yang-jiang-2024
    resource: "https://doi.org/10.1186/s12909-024-06530-8"
    title: "Yang Jiang, Xinghua Fu, Jing Wang, Qinling Liu, Xinyu Wang, Peijie Liu, Runchen Fu, Jiangpiao Shi and Yibo Wu. (2024). Enhancing medical education with chatbots: a randomized controlled trial on standardized patients for colorectal cancer. BMC Medical Education. https://doi.org/10.1186/s12909-024-06530-8"
    author: Yang Jiang, Xinghua Fu, Jing Wang, Qinling Liu, Xinyu Wang, Peijie Liu, Runchen Fu, Jiangpiao Shi and Yibo Wu
---

# Two-phase CSP-CBL teaching session combining pre-class chatbot patient inquiry with group synthesis and reporting

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A two-hour, two-phase case-based session: one week before class the case and question sets are distributed for independent preparation; students then query the CSP in a teaching phase and discuss findings in a synthesis and reporting phase with instructor summary. The article reports that "Through interaction with the CSP, students gathered medical histories, formulated diagnostic hypotheses, and constructed treatment plans."

## Design Implications

### Context
#### Requirements
- Case studies and associated questions disseminated one week prior to the classroom discussion
- An online test system integrated within the teaching software so instructors can review student responses through the backend interface
#### Constraints
- Evaluated in a two-hour session on a single colorectal cancer case

### Target Learners
- fourth-year undergraduate clinical medicine students

### Learning Goals
- medical history gathering
- diagnostic hypothesis formulation
- treatment plan construction

### Claims
- [Csp Cbl Higher Basic Knowledge Scores](../claims/csp-cbl-higher-basic-knowledge-scores.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class preparation** (prepare): [Pre-Class Preparation](../elements/pre-class-preparation.md). Learners receive the case and question sets one week before class and work through them independently.
2. **CSP patient inquiry** (inquire): [Simulation](../elements/simulation.md). Students query the chatbot standardized patient to gather medical histories, formulate diagnostic hypotheses, and construct treatment plans.
3. **Synthesis and reporting** (synthesize): [Peer Discussion](../elements/peer-discussion.md). Groups discuss their findings and report them, with the instructor closing the phase with a summary.

## Related Designs

- [AI-assisted PBL-CBL combined teaching model integrating pre-class preparation, in-class simulation, and post-class consolidation phases](ai-assisted-pbl-cbl-combined-teaching-model.md)

## Examples
-

## Key Sources
- Yang Jiang, Xinghua Fu, Jing Wang, Qinling Liu, Xinyu Wang, Peijie Liu, Runchen Fu, Jiangpiao Shi and Yibo Wu. (2024). Enhancing medical education with chatbots: a randomized controlled trial on standardized patients for colorectal cancer. BMC Medical Education. https://doi.org/10.1186/s12909-024-06530-8
