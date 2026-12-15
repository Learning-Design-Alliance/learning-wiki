---
type: design
id: hbb-two-level-trainer-cascade-pattern
title: Two-level master-trainer cascade with small-group hands-on simulation training
description: "The article's training design pairs experienced central and country master trainers to train facility-level master trainers in a four-day hands-on course, who then deliver three-day facility courses to birth attendants."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: bang-akash-patel-archana-bellad-roopa-gisore-peter-goudar-shivaprasad-s-esamai-fabian-liechty-edward-a-meleth-sreelatha-goco-norman-niermeyer-susan-keenan-william-kamath-rayne-beena-d-little-george-a-clarke-susan-b-flanagan-victoria-a-bucher-sherri-jain-manish-mujawar-nilofer-jain-vinita-rukunga-janet-mahantshetti-niranjana-dhaded-sangappa-bhandankar-manisha-mcclure-elizabeth-m-carlo-waldemar-a-wright-linda-l-hibberd-patricia-l-2016
    resource: "https://doi.org/10.1186/s12884-016-1141-3"
    title: "Bang Akash; Patel Archana; Bellad Roopa; Gisore Peter; Goudar Shivaprasad S.; Esamai Fabian; Liechty Edward A.; Meleth Sreelatha; Goco Norman; Niermeyer Susan; Keenan William; Kamath-Rayne Beena D.; Little George A.; Clarke Susan B.; Flanagan Victoria A.; Bucher Sherri; Jain Manish; Mujawar Nilofer; Jain Vinita; Rukunga Janet; Mahantshetti Niranjana; Dhaded Sangappa; Bhandankar Manisha; McClure Elizabeth M.; Carlo Waldemar A.; Wright Linda L.; Hibberd Patricia L. (2016). Helping Babies Breathe (HBB) training: What happens to knowledge and skills over time?. BMC Pregnancy and Childbirth. https://doi.org/10.1186/s12884-016-1141-3"
    author: Bang Akash; Patel Archana; Bellad Roopa; Gisore Peter; Goudar Shivaprasad S.; Esamai Fabian; Liechty Edward A.; Meleth Sreelatha; Goco Norman; Niermeyer Susan; Keenan William; Kamath-Rayne Beena D.; Little George A.; Clarke Susan B.; Flanagan Victoria A.; Bucher Sherri; Jain Manish; Mujawar Nilofer; Jain Vinita; Rukunga Janet; Mahantshetti Niranjana; Dhaded Sangappa; Bhandankar Manisha; McClure Elizabeth M.; Carlo Waldemar A.; Wright Linda L.; Hibberd Patricia L
---

# Two-level master-trainer cascade with small-group hands-on simulation training

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article's training design pairs experienced central and country master trainers to train facility-level master trainers in a four-day hands-on course, who then deliver three-day facility courses to birth attendants. It used "A maximum ratio of 6 trainees:1 trainer", "Maximal opportunities to practice in trainee groups of 6", and "Before and after formal testing of knowledge and skills". The goal was to train at least one master trainer per facility to minimize the training cascade and roll out training in all facilities simultaneously, with roving monitors observing and providing feedback.

## Design Implications

### Context
#### Requirements
- At least one trained facility-level master trainer per facility
- Neonatal simulators and teaching materials (Learner Workbook, Facilitator Flip Chart, Action Plan poster) for each training group of six
#### Constraints
- Refresher training was restricted to active birth attendants who regularly attended deliveries, based on delivery logs

### Target Learners
- Facility birth attendants in resource-limited settings
- New facility-level master trainers

### Learning Goals
- Neonatal resuscitation skills and knowledge
- Training-delivery skills for master trainers

### Claims
- [Hbb Initial Training Improves Knowledge](../claims/hbb-initial-training-improves-knowledge.md) [+M]
- [Hbb Initial Training Raises Bmv Skills](../claims/hbb-initial-training-raises-bmv-skills.md) [+M]

## Patterns Used
- [Train-the-Trainer Cascade](../patterns/train-the-trainer-cascade.md): first training facility-level master trainers in a four-day hands-on course, who then deliver the same standardized three-day program to birth attendants across facilities, with roving monitors providing feedback to protect fidelity

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-test** (baseline check): [Assess performance](../elements/assess-performance.md). Formally tests each trainee's knowledge and skills before the course begins.
2. **Master-trainer course** (train trainers): [Small-Group Instruction](../elements/small-group-instruction.md). Pairs experienced central and country master trainers to train facility-level master trainers in a four-day hands-on course.
3. **Simulation practice** (hands-on practice): [Simulation](../elements/simulation.md). Gives trainees maximal opportunities to practice neonatal resuscitation on simulators in groups of six.
4. **Post-test** (verify mastery): [Summative Assessment](../elements/summative-assessment.md). Formally re-tests knowledge and skills after the course ends.
5. **Facility cascade** (scale out): [Small-Group Instruction](../elements/small-group-instruction.md). Has the new facility-level master trainers deliver the same standardized three-day program to birth attendants across facilities.
6. **Monitored rollout** (protect fidelity): [Provide Feedback](../elements/provide-feedback.md). Sends roving monitors to observe facility courses and give trainers feedback.

## Related Designs
- 

## Examples
-

## Key Sources
- Bang Akash; Patel Archana; Bellad Roopa; Gisore Peter; Goudar Shivaprasad S.; Esamai Fabian; Liechty Edward A.; Meleth Sreelatha; Goco Norman; Niermeyer Susan; Keenan William; Kamath-Rayne Beena D.; Little George A.; Clarke Susan B.; Flanagan Victoria A.; Bucher Sherri; Jain Manish; Mujawar Nilofer; Jain Vinita; Rukunga Janet; Mahantshetti Niranjana; Dhaded Sangappa; Bhandankar Manisha; McClure Elizabeth M.; Carlo Waldemar A.; Wright Linda L.; Hibberd Patricia L. (2016). Helping Babies Breathe (HBB) training: What happens to knowledge and skills over time?. BMC Pregnancy and Childbirth. https://doi.org/10.1186/s12884-016-1141-3
