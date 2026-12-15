---
type: design
id: vrs-iv-injection-training-system
title: VRS for IV injection training system with scenario-based cases, attention alarms, and stepped debriefing
description: A web-accessible virtual reality simulation developed by NEWBASE Inc.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
sources:
  - id: ji-sun-lee-2022
    resource: "https://doi.org/10.3390/ijerph19095439"
    title: "Ji Sun Lee. (2022). Implementation and Evaluation of a Virtual Reality Simulation: Intravenous Injection Training System. Int. J. Environ. Res. Public Health, 19(9), 5439. https://doi.org/10.3390/ijerph19095439"
    author: Ji Sun Lee
---

# VRS for IV injection training system with scenario-based cases, attention alarms, and stepped debriefing

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A web-accessible virtual reality simulation developed by NEWBASE Inc. following the Intervention Mapping Protocol, in which students "make decisions and practice their nursing skills in virtual-reality spaces based on actual nursing cases". Ten scenarios selected from twenty developed cases cover IV catheter insertion, catheter management, and drug injection including infusion dose and rate control. Training runs on the Kolb learning cycle, with an attention alarm at judgment points and an evaluation system supporting debriefing in steps of situation description, analysis, and application.

## Design Implications

### Context
#### Requirements
- Access to electronic devices such as smartphones, tablets, or computers to reach the web-based program
- A target score of 60 points set so all learners achieve program outcomes of intermediate or higher levels
#### Constraints
- As all procedures are performed using icons and function keys displayed in the program, it can feel out of touch with reality, and applying it to the real world can be difficult

### Target Learners
- senior nursing students who have completed fundamental nursing practicum

### Learning Goals
- IV injection knowledge
- clinical practice competency in IV catheter insertion, fluid connection, and infusion control

### Claims
- [Vrs Iv Injection Higher Knowledge](../claims/vrs-iv-injection-higher-knowledge.md) [+M]
- [Vrs Iv Injection Higher Clinical Competency](../claims/vrs-iv-injection-higher-clinical-competency.md) [+M]
- [Vrs Iv Injection No Confidence Difference](../claims/vrs-iv-injection-no-confidence-difference.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter nursing case** (Situate): [Scenario-Based Learning](../elements/scenario-based-learning.md). Learners enter one of ten scenarios drawn from actual nursing cases covering IV catheter insertion, catheter management, and drug injection.
2. **Practice in VR** (Practice): [Simulation](../elements/simulation.md). Learners perform IV injection procedures and make decisions inside the web-accessible virtual-reality spaces.
3. **Judgment-point alarm** (Focus): [Attention](../elements/attention.md). An alarm fires at decision points during the scenario to direct the learner's attention to critical judgments.
4. **Scored evaluation** (Assess): [Assess performance](../elements/assess-performance.md). The program scores learner performance against a target of 60 points so outcomes reach intermediate or higher levels.
5. **Stepped debriefing** (Debrief): [Provide Feedback](../elements/provide-feedback.md). The evaluation system supports debriefing that moves through situation description, analysis, and application.

## Principles Applied
- [Simulations & Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md)
- [Debriefing](../principles/debriefing.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Ji Sun Lee. (2022). Implementation and Evaluation of a Virtual Reality Simulation: Intravenous Injection Training System. Int. J. Environ. Res. Public Health, 19(9), 5439. https://doi.org/10.3390/ijerph19095439
