---
type: design
id: hybrid-ai-expert-feedback-framework
title: "Hybrid dual-feedback framework: AI feedback as an auxiliary tool combined with expert judgment for formative assessment of psychomotor clinical skills"
description: The article proposes a hybrid educational model in which AI-generated feedback is combined with expert feedback rather than replacing expert judgment.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: alpay-suha-2025
    resource: "https://doi.org/10.1186/s12909-025-08358-2"
    title: "Alpay Suha, Darafarin Yasemen, Dagdelen Burcu, Al-Shammari Sana Mahroos Mkhailef, Buyukbayram Isil Kaya. (2025). Comparison of ChatGPT-4o and expert evaluation in endodontic education: a cross-sectional pilot study. BMC Medical Education. https://doi.org/10.1186/s12909-025-08358-2"
    author: Alpay Suha, Darafarin Yasemen, Dagdelen Burcu, Al-Shammari Sana Mahroos Mkhailef, Buyukbayram Isil Kaya
---

# Hybrid dual-feedback framework: AI feedback as an auxiliary tool combined with expert judgment for formative assessment of psychomotor clinical skills

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The article proposes a hybrid educational model in which AI-generated feedback is combined with expert feedback rather than replacing expert judgment. The authors state that "AI should serve as an auxiliary tool rather than an independent assessor" and that a "dual-feedback approach leverages the scalability and standardization of AI with the contextual richness and adaptability of expert input". Human-in-the-loop frameworks, where AI outputs are reviewed or modified by educators, and explainability mechanisms are identified as ways to improve reliability and learner trust.

## Design Implications

### Context
#### Requirements
- Human-in-the-loop review or modification of AI outputs by educators
- Calibration with expert-annotated datasets and incorporation of case variability to improve AI alignment
#### Constraints
- Current text-based LLMs cannot process radiographic data directly, limiting image-dependent parameters such as taper formation and void detection
- AI-generated assessments should be interpreted with caution in radiographically intensive specialties until multimodal models are validated

### Target Learners
- undergraduate dental students in preclinical and clinical endodontic training

### Learning Goals
- root canal shaping skills
- radiographic interpretation
- formative feedback on psychomotor clinical procedures

### Claims
- [Majority Prefer Combined Ai Expert Feedback](../claims/majority-prefer-combined-ai-expert-feedback.md) [+M]
- [Ai Expert Icc Poor Moderate Endodontic](../claims/ai-expert-icc-poor-moderate-endodontic.md) [~M]
- [Students Rate Expert Feedback Higher Not Significant](../claims/students-rate-expert-feedback-higher-not-significant.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Perform procedure** (perform): [Performance-Based Assessment](../elements/performance-based-assessment.md). Learner performs a psychomotor endodontic procedure such as root canal shaping that will be assessed.
2. **AI assessment** (assess): [Assess performance](../elements/assess-performance.md). AI generates an auxiliary automated assessment of the performed procedure.
3. **Expert review** (moderate): no wiki element named. Educators review or modify the AI outputs and contribute expert judgment before feedback reaches the learner.
4. **Dual feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Learner receives combined AI and expert feedback on the procedure.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs

- [AI-human collaborative closed-loop teaching model combining virtual-case practice, formative feedback, process data and mentor debriefing](ai-human-collaborative-closed-loop-teaching-model.md)

## Examples
-

## Key Sources
- Alpay Suha, Darafarin Yasemen, Dagdelen Burcu, Al-Shammari Sana Mahroos Mkhailef, Buyukbayram Isil Kaya. (2025). Comparison of ChatGPT-4o and expert evaluation in endodontic education: a cross-sectional pilot study. BMC Medical Education. https://doi.org/10.1186/s12909-025-08358-2
