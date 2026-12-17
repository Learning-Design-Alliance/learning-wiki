---
type: design
id: twelve-scenario-physiotherapy-osce-hrv-protocol
title: 12-scenario physiotherapy OSCE with HRV monitoring protocol
description: An OSCE composed of 12 scenarios assessing physiotherapy competences (musculoskeletal, respiratory, neuromuscular and obstetrics), delivered in a simulated hospital.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: martínez-pascual-b-2022
    resource: "https://doi.org/10.1186/s12909-022-03903-9"
    title: "Martínez-Pascual B, Ramírez-Adrados A, Fernández-Martínez S, Gonzalez-de-Ramos C, Fernández-Elías VE, Clemente-Suárez VJ. (2022). Autonomic stress response of physiotherapy student in the different scenarios of an objective structured clinical examination. BMC Medical Education. https://doi.org/10.1186/s12909-022-03903-9"
    author: Martínez-Pascual B, Ramírez-Adrados A, Fernández-Martínez S, Gonzalez-de-Ramos C, Fernández-Elías VE, Clemente-Suárez VJ
---

# 12-scenario physiotherapy OSCE with HRV monitoring protocol

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An OSCE composed of 12 scenarios assessing physiotherapy competences (musculoskeletal, respiratory, neuromuscular and obstetrics), delivered in a simulated hospital. Each student had 10 minutes to solve an unknown situation, with scenarios separated by 2 minutes and the same written information given for 2 minutes before each scenario. Students wore a "validated [27] Polar V800 heart rate monitor" and R-R intervals were analysed with Kubios HRV software across time-domain, frequency-domain and nonlinear variables. Scenario order was randomly assigned by alphabetical order of last names.

## Design Implications

### Context
#### Requirements
- A heart rate monitor validated for R-R interval measurement and HRV analysis software
- Simulated hospital setting with standardised written information before each scenario
#### Constraints
- The datasets are not publicly available due to confidentiality agreements approved by the Universidad Europea Ethical Committee

### Target Learners
- final-year physiotherapy bachelor's degree students

### Learning Goals
- clinical reasoning
- physical examination
- patient communication
- emergency response skills such as CPR

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **HR monitor fitting** (instrument): no wiki element named. Wears a validated Polar V800 heart rate monitor so R-R intervals can be recorded across the OSCE.
2. **Pre-scenario briefing** (brief): no wiki element named. Reads the same standardised written information for 2 minutes before each scenario.
3. **Unknown scenario station** (assesses): [Performance-Based Assessment](../elements/performance-based-assessment.md). Solves an unknown physiotherapy situation in the simulated hospital within a 10-minute limit.
4. **Between-scenario interval** (transitions): no wiki element named. Pauses for the 2-minute break that separates one scenario from the next.
5. **Circuit of 12 stations** (cycles): no wiki element named. Repeats the briefing–scenario–break cycle across 12 scenarios covering musculoskeletal, respiratory, neuromuscular and obstetrics competences in randomly assigned order.

## Related Designs

- [Finger-mounted photoplethysmography HRV measurement protocol (iFeelWell sensor, RMSSD) for simulation-based medical education research](ifeelwell-ppg-rmssd-hrv-protocol.md)

## Examples
-

## Key Sources
- Martínez-Pascual B, Ramírez-Adrados A, Fernández-Martínez S, Gonzalez-de-Ramos C, Fernández-Elías VE, Clemente-Suárez VJ. (2022). Autonomic stress response of physiotherapy student in the different scenarios of an objective structured clinical examination. BMC Medical Education. https://doi.org/10.1186/s12909-022-03903-9
