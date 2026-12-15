---
type: design
id: double-surgeon-technique-three-step-system
title: "The Double-Surgeon Technique: a three-step graduated delegation system for training the patient-side surgeon in robotic gastrectomy"
description: The DST is a surgical educational system in which both a console-side surgeon and a patient-side surgeon work actively during robotic gastrectomy, with the patient-side surgeon progressively taking on tasks.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: kakiuchi-yoshihiko-2024
    resource: "https://doi.org/10.1007/s00423-024-03593-5"
    title: "Kakiuchi Yoshihiko, Kuroda Shinji, Yoshida Yusuke, Kanaya Nobuhiko, Kashima Hajime, Kikuchi Satoru, Kagawa Shunsuke, Fujiwara Toshiyoshi. (2024). An effective surgical educational system in the era of robotic surgery: “Double-Surgeon Technique” in robotic gastrectomy for minimally invasive surgery. Langenbeck's Archives of Surgery. https://doi.org/10.1007/s00423-024-03593-5"
    author: Kakiuchi Yoshihiko, Kuroda Shinji, Yoshida Yusuke, Kanaya Nobuhiko, Kashima Hajime, Kikuchi Satoru, Kagawa Shunsuke, Fujiwara Toshiyoshi
---

# The Double-Surgeon Technique: a three-step graduated delegation system for training the patient-side surgeon in robotic gastrectomy

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The DST is a surgical educational system in which both a console-side surgeon and a patient-side surgeon work actively during robotic gastrectomy, with the patient-side surgeon progressively taking on tasks. Its "primary concept underlying the DST is to educate assistants as future surgeons". Training proceeds in steps: first vascular clipping and stapling, then handling an energy device, then active field development combining both, culminating in suprapancreatic lymph node dissection. The article presents it as an educational approach that uses robotic surgery opportunities to build laparoscopic skill.

## Design Implications

### Context
#### Requirements
- A console-side surgeon who guides the trainee, develops tissue deployment initially, and can take over delicate tasks
- Trainees who begin with the simplest reliably performable techniques before advancing to energy-device dissection and active intervention
#### Constraints
- The technique is currently uncommon in Japan
- Unreliable clipping of blood vessels may lead to bleeding during the first step

### Target Learners
- surgical trainees (assistant surgeons) in gastrectomy

### Learning Goals
- endoscopic surgical techniques for laparoscopic and robotic gastrectomy, including lymph node dissection

### Claims
- [Dst Learning Curve Descends After Plateau](../claims/dst-learning-curve-descends-after-plateau.md) [+M]
- [Dsts1 Significant Surgical Time Reduction P3](../claims/dsts1-significant-surgical-time-reduction-p3.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Guided start** (guide): [Provide guidance](../elements/provide-guidance.md). The console-side surgeon guides the trainee, develops tissue deployment initially, and stands ready to take over delicate tasks.
2. **Clipping and stapling** (practice): [Part-task practice](../elements/part-task-practice.md). The trainee begins with the simplest reliably performable techniques, vascular clipping and stapling.
3. **Energy-device handling** (advance): [Guided Practice](../elements/guided-practice.md). The trainee advances to handling an energy device for dissection while the console-side surgeon remains available to take over.
4. **Active field development** (integrate): [Practice](../elements/practice.md). The trainee actively develops the field, combining clipping, stapling, and energy-device skills.
5. **Lymph node dissection** (culminate): no wiki element named. The trainee's graduated delegation culminates in performing suprapancreatic lymph node dissection.

## Related Designs
- 

## Examples
-

## Key Sources
- Kakiuchi Yoshihiko, Kuroda Shinji, Yoshida Yusuke, Kanaya Nobuhiko, Kashima Hajime, Kikuchi Satoru, Kagawa Shunsuke, Fujiwara Toshiyoshi. (2024). An effective surgical educational system in the era of robotic surgery: “Double-Surgeon Technique” in robotic gastrectomy for minimally invasive surgery. Langenbeck's Archives of Surgery. https://doi.org/10.1007/s00423-024-03593-5
