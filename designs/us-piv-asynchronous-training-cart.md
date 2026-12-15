---
type: design
id: us-piv-asynchronous-training-cart
title: Self-contained asynchronous ultrasound-guided PIV training cart
description: A self-contained learning cart deployed in each ICU that let nurses learn ultrasound-guided PIV placement independently.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: schott-ck-2024
    resource: "https://doi.org/10.1177/11297298221129675"
    title: "Schott CK, Devore JA, Kelly MYB, Mayr FB. (2024). Asynchronous training for ultrasound-guided peripheral IV placement among critical care nurses. The Journal of Vascular Access. https://doi.org/10.1177/11297298221129675"
    author: Schott CK, Devore JA, Kelly MYB, Mayr FB
---

# Self-contained asynchronous ultrasound-guided PIV training cart

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A self-contained learning cart deployed in each ICU that let nurses learn ultrasound-guided PIV placement independently. It combined a laptop holding a recorded 17 min 23 s didactic video, Reacts software recording practice on a CAE Blue Phantom simulation limb with paired webcam and ultrasound feeds, an Epiphan video capturer, and an ultrasound device. Recorded performances were reviewed asynchronously by a subject matter expert, who gave in-person formative feedback and judged competence via a global rating assessment covering probe selection, vessel identification, probe orientation, image optimization, and needle-tip tracking.

## Design Implications

### Context
#### Requirements
- Requires readily available ultrasound machines in the unit for initial learning and subsequent clinical application
- Requires subject matter expert review of recorded performances to determine competence
#### Constraints
- Evaluated in ICUs with available ultrasound machines; generalizability to non-ICU settings and other facilities not yet tested

### Target Learners
- critical care nurses in surgical and medical ICUs

### Learning Goals
- ultrasound-guided peripheral IV placement

### Claims
- [Asynchronous Cart Training Feasible Us Piv Nurses](../claims/asynchronous-cart-training-feasible-us-piv-nurses.md) [+M]
- [Us Guided Piv Higher Success Than Anatomy](../claims/us-guided-piv-higher-success-than-anatomy.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): Sequencing nurses through didactic video pre-learning, recorded simulator practice with expert feedback, competence judged against a global-rating standard, then real PIV placement in the unit

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch didactic video** (instruct): no wiki element named. The nurse independently watches the recorded 17 min 23 s didactic video on the cart's laptop.
2. **Practice on simulator** (practice): [Simulation](../elements/simulation.md). The nurse practices ultrasound-guided PIV placement on the CAE Blue Phantom simulation limb.
3. **Recorded performance review** (submit): no wiki element named. The nurse's recorded practice is reviewed asynchronously by a subject matter expert.
4. **Formative feedback** (give feedback): [Provide Feedback](../elements/provide-feedback.md). The nurse receives in-person formative feedback from the subject matter expert.
5. **Competence judgment** (judge competence): [Assess performance](../elements/assess-performance.md). The nurse is judged competent via a global rating assessment of probe selection, vessel identification, probe orientation, image optimization, and needle-tip tracking.

## Related Designs

- [Endoscope-equipped simulator with simultaneous endoscopic and ultrasound recording](endoscope-simulator-recording-system-in-plane.md)

## Examples
-

## Key Sources
- Schott CK, Devore JA, Kelly MYB, Mayr FB. (2024). Asynchronous training for ultrasound-guided peripheral IV placement among critical care nurses. The Journal of Vascular Access. https://doi.org/10.1177/11297298221129675
