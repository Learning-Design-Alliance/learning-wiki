---
type: design
id: vr-thinking-path-bedside-assignment-blended-model
title: Blended training model combining VR simulation, thinking-path tracking map method, and bedside assignments
description: "The article's blended training model combines three components: VR simulations of oral cancer treatments, a clinical staging-specific thinking-path tracking map method in which nurses draw decision paths on printed tr..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: huang-chia-chang-2021
    resource: "https://doi.org/10.3352/jeehp.2021.18.10"
    title: "Huang Chia-Chang, Huang Shiau-Shian, Yang Ying-Ying, Kao Shou-Yen. (2021). Effects of a simulation-based blended training model on nurses’ treatment decision-related knowledge about oral cancer in Taiwan: a pilot survey. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2021.18.10"
    author: Huang Chia-Chang, Huang Shiau-Shian, Yang Ying-Ying, Kao Shou-Yen
---

# Blended training model combining VR simulation, thinking-path tracking map method, and bedside assignments

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (6 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
The article's blended training model combines three components: VR simulations of oral cancer treatments, a clinical staging-specific thinking-path tracking map method in which nurses draw decision paths on printed treatment algorithms, and bedside assignments providing pre-treatment education to patients. The article states the model combined "VR simulations combined with bedside assignments" and the "thinking-path tracking map method," and reports it significantly increased nurses' familiarity, confidence, and skills.

## Design Implications

### Context
#### Requirements
- All-in-one VR educational materials
- Preceptor evaluation of bedside assignments
- Printed treatment algorithm for the thinking-path map test
#### Constraints
- Evaluated only in a small pilot study in a single oral cancer ward

### Target Learners
- Primary nurses in an oral cancer ward

### Learning Goals
- Treatment decision-related knowledge
- Confidence and skills in pre-treatment patient education

### Claims

- [Vr Blended Training Increased Nurse Confidence Bedside Education Skills](../claims/vr-blended-training-increased-nurse-confidence-bedside-education-skills.md) [+M]
- [Knowledge Scores Increased Across Successive Bedside Assignments](../claims/knowledge-scores-increased-across-successive-bedside-assignments.md) [+M]
- [Blended VR-based training significantly increased nurses' familiarity with treatment decision-related knowledge in an oral cancer ward](../claims/vr-blended-training-increased-nurse-familiarity-treatment-knowledge.md) [+W]
- [Baseline survey revealed deficiencies in nurses' familiarity and confidence regarding treatment decision knowledge](../claims/baseline-deficiencies-nurse-treatment-decision-knowledge.md) [+W]
- [Post-training scores showed increased familiarity and confidence and decreased anxiety regarding treatment decision-making knowledge](../claims/post-training-familiarity-confidence-up-anxiety-down.md) [+W]
- [After training, 85%–92% of nurses self-reported agreeing or strongly agreeing that the VR materials achieved their purpose and that they would recommend them](../claims/nurses-positive-responses-vr-materials-85-92-percent.md) [+W]

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): Sequencing nurses from studying treatment knowledge in the all-in-one VR materials, through practicing decisions in VR simulations and thinking-path map exercises, to performing real pre-treatment patient education in bedside assignments evaluated by preceptors

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **VR materials study** (study): no wiki element named. Nurses study oral cancer treatment knowledge in the all-in-one VR educational materials.
2. **VR decision practice** (practice): [Simulation](../elements/simulation.md). Nurses practice treatment decisions in VR simulations of oral cancer treatments.
3. **Thinking-path map** (map): [Representational Drawing](../elements/representational-drawing.md). Nurses draw decision paths on printed treatment algorithms using the thinking-path tracking map method.
4. **Bedside assignment** (perform): [Performance-Based Assessment](../elements/performance-based-assessment.md). Nurses perform real pre-treatment patient education in bedside assignments that preceptors evaluate.

## Related Designs

- [All-in-one VR educational materials covering oral cancer treatments (surgery, radiotherapy, chemotherapy, molecular-targeted therapy, immunotherapy, tracheostomy care)](all-in-one-vr-oral-cancer-treatment-materials.md)

## Examples
-

## Key Sources
- Huang Chia-Chang, Huang Shiau-Shian, Yang Ying-Ying, Kao Shou-Yen. (2021). Effects of a simulation-based blended training model on nurses’ treatment decision-related knowledge about oral cancer in Taiwan: a pilot survey. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2021.18.10
