---
type: design
id: conversation-navigator-virtual-encounter-pattern
title: Four-section sequential virtual patient encounter with nonlinear learner-directed history taking via a conversation navigator
description: "The VOC structures each virtual clinical encounter into four sequential sections: \"medical history taking, clinical examination, laboratory investigations, and patient management formulation\", performed sequentially w..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-13
sources:
  - id: t-succar-2013
    resource: "https://doi.org/10.1038/eye.2013.143"
    title: "T Succar, G Zebington, F Billson, K Byth, S Barrie, P McCluskey, J Grigg. (2013). The impact of the Virtual Ophthalmology Clinic on medical students' learning: a randomised controlled trial. Eye. https://doi.org/10.1038/eye.2013.143"
    author: T Succar, G Zebington, F Billson, K Byth, S Barrie, P McCluskey, J Grigg
---

# Four-section sequential virtual patient encounter with nonlinear learner-directed history taking via a conversation navigator

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The VOC structures each virtual clinical encounter into four sequential sections: "medical history taking, clinical examination, laboratory investigations, and patient management formulation", performed sequentially with the option to go back but not forward until a section is completed. The Conversation Navigator is "an interactive tool used for simulating history taking" through button icons representing lines of enquiry, including concepts of time, pain, and ocular symptoms and review of systemic health; some icons contain submenus probing deeper (e.g. the pain icon covers location, radiation, intensity, type, and aggravation/relief factors). Students must summarise history findings and propose differential diagnoses before progressing, and the article stresses that "it allows nonlinear student (practitioner)-directed control over the interview process".

## Design Implications

### Context
#### Requirements
- Students summarise history findings and propose differential diagnoses before moving to the examination section
- Findings are recorded in an electronic medical record and submitted to an online tutor for feedback
#### Constraints
- 

### Target Learners
- medical students learning clinical reasoning

### Learning Goals
- history taking
- differential diagnosis formulation
- linking ocular history to site of pathology and examination choices

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **History taking via Conversation Navigator** (directed enquiry): [Hypertext Navigation](../elements/hypertext-navigation.md). Choose lines of enquiry through button icons and submenus in any order.
2. **Summary and differential diagnosis checkpoint** (gates progress): [Assess performance](../elements/assess-performance.md). Summarise history findings and propose differential diagnoses before the history section is complete.
3. **Clinical examination** (examines patient): no wiki element named. Complete the examination section, with the option to go back but not forward until it is completed.
4. **Laboratory investigations** (investigates): no wiki element named. Work through the laboratory investigations section of the sequential encounter.
5. **Patient management formulation** (decides management): [Decision-Making](../elements/decision-making.md). Formulate patient management as the final section of the encounter.
6. **Record and submit for tutor feedback** (provides feedback): [Provide Feedback](../elements/provide-feedback.md). Record findings in an electronic medical record and submit them to an online tutor.

## Related Designs
- Virtual Ophthalmology Clinic Voc

## Examples
-

## Key Sources
- T Succar, G Zebington, F Billson, K Byth, S Barrie, P McCluskey, J Grigg. (2013). The impact of the Virtual Ophthalmology Clinic on medical students' learning: a randomised controlled trial. Eye. https://doi.org/10.1038/eye.2013.143
