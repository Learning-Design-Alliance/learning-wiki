---
type: design
id: six-module-bloom-classified-lab-sequence
title: Six laboratory modules totalling 32 units and 64 contact hours, classified by cognitive demand via the revised Bloom taxonomy
description: "The tiers are realised as six modules (M1 data engineering through M6 deployment and clinical simulation) totalling \"32 units and 64 contact hours in total\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: dongjing-shan-2026
    title: "Dongjing Shan, Yamei Luo, Jin Li, Yong Luo. (2026). From Research Frontier to Laboratory Bench: Design of a Four-Tier Experimental Teaching System for Multimodal Medical Image Intelligent Diagnosis."
    author: Dongjing Shan, Yamei Luo, Jin Li, Yong Luo
---

# Six laboratory modules totalling 32 units and 64 contact hours, classified by cognitive demand via the revised Bloom taxonomy

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 mixed) · 3 studies (1 causal, 1 qualitative, 1 design), `q2` · 0 of 3 report an effect size · 4 claims rest on one study

## Description
The tiers are realised as six modules (M1 data engineering through M6 deployment and clinical simulation) totalling "32 units and 64 contact hours in total". Units are classified by cognitive demand using "the revised Bloom taxonomy": foundation units target apply level, design units analyse and evaluate, and translation units create. Every unit follows a common documentation format with clinical rationale, failure modes and ethical notes, and is accompanied by a reference implementation students may read but must not submit.

## Design Implications

### Context
#### Requirements
- Every unit documented in a common format (objective, theoretical background, clinical rationale, procedure, expected observations, failure modes, extension questions and ethical notes)
#### Constraints
- The reference implementation may be read by students but must not be submitted

### Target Learners
- undergraduate intelligent medical engineering students
- biomedical engineering students

### Learning Goals
- apply-level foundation skills in multimodal data engineering
- analyse- and evaluate-level fusion design
- create-level deployment translation

### Claims

- [Module learning outcomes align well with summative assessment action verbs at lower Bloom tiers (100%, 82%, 70%, 78%) but poorly for Evaluate (68%) and especially Create (17%)](../claims/pharmacology-lo-summative-alignment-evaluate-create-gap.md) [~W]
- [Most learning outcomes in Miami University's cybersecurity curriculum sit at the low Bloom's Taxonomy levels of Remember, Understand, and Apply](../claims/cybersec-curriculum-los-low-bloom-distribution.md) [~W]
- [Student-authored PeerWise questions spanned all six revised-Bloom cognitive levels, with Clinical Pharmacology questions skewed toward lower levels](../claims/peerwise-question-cognitive-level-distribution.md) [~W]
- [Pharmacology assessment action verbs are weighted towards the Understand tier of Bloom's revised taxonomy, a pattern unchanged across programmes and years of study](../claims/pharmacology-assessment-verbs-weighted-understand-tier.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Unit documentation** (orient): no wiki element named. Work through each unit's common format of clinical rationale, failure modes and ethical notes.
2. **Reference implementation** (study model): no wiki element named. Read the accompanying reference implementation for each unit without submitting it.
3. **Foundation units** (apply): no wiki element named. Build apply-level foundation skills in multimodal data engineering.
4. **Design units** (analyse/evaluate): no wiki element named. Design multimodal fusion at the analyse and evaluate tiers.
5. **Translation units** (create): [Simulation](../elements/simulation.md). Create deployment translations, culminating in M6's clinical simulation.

## Related Designs

- [Six-module Bloom's taxonomy sequence with Mastery Learning formative-assessment retakes at an 80% threshold](bloom-mastery-pcp-module-design.md)

## Examples
-

## Key Sources
- Dongjing Shan, Yamei Luo, Jin Li, Yong Luo. (2026). From Research Frontier to Laboratory Bench: Design of a Four-Tier Experimental Teaching System for Multimodal Medical Image Intelligent Diagnosis.
