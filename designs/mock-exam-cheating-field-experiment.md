---
type: design
id: mock-exam-cheating-field-experiment
title: Computer-assisted mock exam field experiment inducing pre-knowledge and test collusion
description: A 20-question multiple-choice mock exam in an introductory psychology lecture, administered 1 week before the final exam, in which cheating was experimentally induced so cheaters were known beforehand.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-04
sources:
  - id: ranger-j-2020
    resource: "https://doi.org/10.3389/fpsyg.2020.568825"
    title: "Ranger J, Schmidt N and Wolgast A (2020) The Detection of Cheating on E-Exams in Higher Education—The Performance of Several Old and Some New Indicators. Front. Psychol. 11:568825. https://doi.org/10.3389/fpsyg.2020.568825"
    author: Ranger J, Schmidt N and Wolgast A
---

# Computer-assisted mock exam field experiment inducing pre-knowledge and test collusion

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 1 claim rests on one study

## Description
A 20-question multiple-choice mock exam in an introductory psychology lecture, administered 1 week before the final exam, in which cheating was experimentally induced so cheaters were known beforehand. Examinees had "no ﬁxed question order and no time limit" and could revisit questions, mimicking paper-and-pencil control; responses, response times, revisions and question sequence were logged. Across two cohorts the combined sample was 733 students (667 regular respondents, 66 induced cheaters in four groups: TT1, TT2, PN1, PN2), enabling evaluation of 18 indicators with known ground truth.

## Design Implications

### Context
#### Requirements
- Cheaters must be known beforehand to estimate true detection rates; the experiment recruited participants via accompanying studies to induce the two cheating forms
#### Constraints
- The exam was low stakes and proctored, and the induced collusion at Time 2 used a note with a peer's real (partly incorrect) responses, making it a milder manipulation

### Target Learners
- education undergraduate students in an introductory psychology lecture

### Learning Goals
- valid individual performance assessment in curricular e-exams

### Claims
- [Classification Tree Detects Cheaters Accuracy 095](../claims/classification-tree-detects-cheaters-accuracy-095.md) [+M]
- [Classification Tree Identifies Cheating Form 093](../claims/classification-tree-identifies-cheating-form-093.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Induce cheating forms** (Manipulation): no wiki element named. Recruit participants via accompanying studies to induce pre-knowledge and test collusion so cheaters are known beforehand.
2. **Mock exam** (Practice): [Practice Testing](../elements/practice-testing.md). Take a 20-question multiple-choice mock exam with no fixed question order and no time limit, one week before the final.
3. **Behavior logging** (Capture): [Assessment Mechanic](../elements/assessment-mechanic.md). Record each examinee's responses, response times, revisions and question sequence during the e-exam.
4. **Final exam** (Assessment): no wiki element named. Sit the curricular final exam one week after the mock exam.
5. **Cheater detection** (Classification): no wiki element named. Evaluate 18 indicators against known ground truth to detect cheaters and identify the cheating form.

## Related Designs
- 

## Examples
-

## Key Sources
- Ranger J, Schmidt N and Wolgast A (2020) The Detection of Cheating on E-Exams in Higher Education—The Performance of Several Old and Some New Indicators. Front. Psychol. 11:568825. https://doi.org/10.3389/fpsyg.2020.568825
