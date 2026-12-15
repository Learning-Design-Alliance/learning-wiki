---
type: design
id: train-technologists-as-weak-label-annotators
title: Train technologists (rather than crowdsourcing untrained workers) to generate labeled body-imaging datasets for AI, positioning their output as weak labels for radiologist refinement or weakly supervised learning
description: The article argues that expert labeling is ideal but costly and not scalable, while crowdsourcing suits only tasks with well-defined geometry.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: suman-garima-2020
    resource: "https://doi.org/10.1007/s00261-020-02741-x"
    title: "Suman Garima, Panda Ananya, Korfiatis Panagiotis, Edwards Marie E., Garg Sushil, Blezek Daniel J., Chari Suresh T., Goenka Ajit H. (2020). Development of a volumetric pancreas segmentation CT dataset for AI applications through trained technologists: a study during the COVID 19 containment phase. Abdominal Radiology. https://doi.org/10.1007/s00261-020-02741-x"
    author: Suman Garima, Panda Ananya, Korfiatis Panagiotis, Edwards Marie E., Garg Sushil, Blezek Daniel J., Chari Suresh T., Goenka Ajit H
---

# Train technologists (rather than crowdsourcing untrained workers) to generate labeled body-imaging datasets for AI, positioning their output as weak labels for radiologist refinement or weakly supervised learning

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article argues that expert labeling is ideal but costly and not scalable, while crowdsourcing suits only tasks with well-defined geometry. It recommends instead that trained technologists "could increase the efficiency of image annotation projects by creating weak labels, which could be used for weakly supervised learning or could subsequently be improvised upon by radiologists", keeping data within institutional security firewalls and yielding a redeployable trained workforce.

## Design Implications

### Context
#### Requirements
- Investment in upfront training of technologists (curriculum, sessions, software workflow instructions)
- Cloud-based image annotation platforms with an intuitive interface, validated curriculums, and structured training modules, per the authors' closing recommendation
#### Constraints
- Technologists' labels may not be reasonable surrogates for radiologist segmentations; the article positions them as weak labels
- A manual approach to pancreas segmentation is cumbersome, inaccurate, and not scalable

### Target Learners
- Radiology technologists being upskilled for data-annotation roles

### Learning Goals
- Acquisition of fine organ-segmentation skill on cross-sectional imaging
- Sustained accurate performance on annotation tasks during clinical downtime

### Claims
- [Technologist Initial Training 62 Percent Accurate Segmentation](../claims/technologist-initial-training-62-percent-accurate-segmentation.md) [+M]
- [Supplementary Training No Significant Metric Change](../claims/supplementary-training-no-significant-metric-change.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Initial training** (Prepare): [Provide guidance](../elements/provide-guidance.md). Put technologists through upfront training with a curriculum, sessions, and software workflow instructions for annotation.
2. **Segmentation practice** (Practice): no wiki element named. Practice fine organ-segmentation on cross-sectional imaging, reaching about 62 percent accurate segmentation after initial training.
3. **Sustained annotation** (Perform): no wiki element named. Produce weak labels on annotation tasks during clinical downtime as the trained workforce's ongoing output.
4. **Supplementary training** (Extend): no wiki element named. Receive additional training sessions, which produced no significant change in segmentation metrics.
5. **Label refinement** (Refine): no wiki element named. Have technologists' weak labels improvised upon by radiologists or used for weakly supervised learning.

## Related Designs
- 

## Examples
-

## Key Sources
- Suman Garima, Panda Ananya, Korfiatis Panagiotis, Edwards Marie E., Garg Sushil, Blezek Daniel J., Chari Suresh T., Goenka Ajit H. (2020). Development of a volumetric pancreas segmentation CT dataset for AI applications through trained technologists: a study during the COVID 19 containment phase. Abdominal Radiology. https://doi.org/10.1007/s00261-020-02741-x
