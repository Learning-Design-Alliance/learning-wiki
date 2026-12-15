---
type: design
id: pitds-flipped-classroom-model
title: P-I-T-D-S extended flipped classroom model
description: The P-I-T-D-S model is a five-step extended flipped classroom framework for dental preclinical education built around a virtual simulation system.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: ba-ruikai-2026
    resource: "https://doi.org/10.1186/s12909-025-08525-5"
    title: "Ba Ruikai, Feng Xinran, Yuan Lixian, Tong Juan, Ban Jinghao, Wu Meiling, Han Bing, Xu Xinyue, Qiu Xinyu, Guo Hao, Xuan Kun. (2026). A novel extended flipped classroom model helps dental undergraduates grow into dentists. BMC Medical Education. https://doi.org/10.1186/s12909-025-08525-5"
    author: Ba Ruikai, Feng Xinran, Yuan Lixian, Tong Juan, Ban Jinghao, Wu Meiling, Han Bing, Xu Xinyue, Qiu Xinyu, Guo Hao, Xuan Kun
---

# P-I-T-D-S extended flipped classroom model

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The P-I-T-D-S model is a five-step extended flipped classroom framework for dental preclinical education built around a virtual simulation system. Each letter is an implementing step: 'P' represents patient and practice (case-based teaching with the simulation system); 'I' information and inspiration (pre-class self-learning tasks using textbooks, MOOCs, PubMed, AI); 'T' test and teach (pre-class tests with targeted teaching); 'D' discussion and debate (group case design, presentations, and debate of design schemes); 'S' summary and search (summarizing core content and extended reading on research progress). Its core concept is active learning.

## Design Implications

### Context
#### Requirements
- Requires a virtual simulation training system (OSCRS/Unidraw) plus information technology resources for pre-class self-learning
- Requires teachers to assign pre-class tasks, conduct pre-class tests, organize group discussion and debate, and lead summary sessions
#### Constraints
- The article states the model was verified only with sophomore dental undergraduates in one course at one institution; the authors propose extending it to clinical medical education in the future

### Target Learners
- Second-year dental undergraduates in preclinical bridging courses

### Learning Goals
- Applying theoretical knowledge to clinical diagnosis and treatment
- Clinical reasoning, history taking, and treatment-plan formulation
- Teamwork, communication, and self-directed learning skills

### Claims
- [Pitds Flipped Higher Scores Than Lecture](../claims/pitds-flipped-higher-scores-than-lecture.md) [+M]
- [Pitds Flipped Higher Satisfaction](../claims/pitds-flipped-higher-satisfaction.md) [+M]

## Patterns Used
- [Just-in-Time Teaching Feedback Loop](../patterns/just-in-time-teaching-feedback-loop.md): its I and T steps run the loop: students complete pre-class self-learning tasks and tests, and the instructor uses the test results to target in-class teaching at the difficulties they reveal

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Patient and practice** (anchor): [Case-Based Learning](../elements/case-based-learning.md). Runs case-based teaching with the virtual simulation system.
2. **Information and inspiration** (prepare): [Flipped Classroom](../elements/flipped-classroom.md). Completes pre-class self-learning tasks using textbooks, MOOCs, PubMed, and AI.
3. **Test and teach** (target teaching): [Formative Assessment](../elements/formative-assessment.md). Takes pre-class tests whose results let the instructor target teaching at the difficulties they reveal.
4. **Discussion and debate** (collaborative application): [Peer Discussion](../elements/peer-discussion.md). Designs cases in groups, presents them, and debates design schemes.
5. **Summary and search** (consolidate, extend): no wiki element named. Summarizes core content and reads further on research progress.

## Principles Applied
- [Active Learning](../principles/active-learning.md)

## Related Designs

- [O-PIRTATD/S: an extended flipped-classroom model adding transfer and discussion stages](o-pirtatd-s-extended-flipped-classroom-model.md)

## Examples
-

## Key Sources
- Ba Ruikai, Feng Xinran, Yuan Lixian, Tong Juan, Ban Jinghao, Wu Meiling, Han Bing, Xu Xinyue, Qiu Xinyu, Guo Hao, Xuan Kun. (2026). A novel extended flipped classroom model helps dental undergraduates grow into dentists. BMC Medical Education. https://doi.org/10.1186/s12909-025-08525-5
