---
type: design
id: mechanism-based-technical-troubleshooting
title: Mechanism-based technical troubleshooting as target competence
description: "The article defines mechanism-based technical troubleshooting as the intended competence: learners \"observe device outputs, recognize abnormal waveforms or alarm patterns, relate these observations to possible technic..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: inan-onur-akyüz-ali-2026
    resource: "https://doi.org/10.1186/s12909-026-09952-8"
    title: "İnan Onur; Akyüz Ali. (2026). Simulation- and AI-supported technical troubleshooting training for biomedical device technology students in intensive care equipment education. BMC Medical Education. https://doi.org/10.1186/s12909-026-09952-8"
    author: İnan Onur; Akyüz Ali
---

# Mechanism-based technical troubleshooting as target competence

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article defines mechanism-based technical troubleshooting as the intended competence: learners "observe device outputs, recognize abnormal waveforms or alarm patterns, relate these observations to possible technical or physical mechanisms, and decide which verification step would be appropriate." It contrasts this with output-oriented reasoning that stops at alarms or abnormal values, and structures all scenarios around an observation–hypothesis–verification–interpretation sequence.

## Design Implications

### Context
#### Requirements
- Learners need prior theoretical instruction on device operating principles and a safe, repeatable environment for fault practice
#### Constraints
- The simulator is limited to interpreting simulated device behavior and does not replace workplace-based learning

### Target Learners
- biomedical device technology students
- future biomedical technical staff

### Learning Goals
- structured technical reasoning
- relating device outputs to underlying mechanisms
- selecting verification steps

### Claims

- [Pilot students began shifting from output-oriented toward mechanism-based explanations](../claims/pilot-shift-toward-mechanism-based-explanations.md) [+W]
- [Ventilator waveform patterns distinguish resistive from elastic load faults](../claims/ventilator-waveform-resistive-elastic-distinction.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prior theory** (Build foundations): no wiki element named. Learners first receive theoretical instruction on device operating principles before fault practice.
2. **Observation** (Read the device): [Simulation](../elements/simulation.md). Learners observe simulated device outputs, recognizing abnormal waveforms or alarm patterns.
3. **Hypothesis** (Explain mechanisms): no wiki element named. Learners relate their observations to possible technical or physical mechanisms.
4. **Verification** (Test the hypothesis): no wiki element named. Learners decide which verification step would be appropriate and carry it out.
5. **Interpretation** (Draw conclusions): no wiki element named. Learners interpret the verification results to settle on a mechanism-based explanation.

## Related Designs

- [Scenario-based fault analysis across four device modules with 18 fault patterns](icu-simulator-fault-scenario-set.md)

## Examples
-

## Key Sources
- İnan Onur; Akyüz Ali. (2026). Simulation- and AI-supported technical troubleshooting training for biomedical device technology students in intensive care equipment education. BMC Medical Education. https://doi.org/10.1186/s12909-026-09952-8
