---
type: design
id: led-threshold-photon-energy-relation
title: "Photon-energy account of LED threshold voltage: hν = qeU* + A with an approximately constant band-gap offset A"
description: "The EPO8 method rests on relating the smallest voltage U* at which an LED emits visible light to the photon energy of its emitted light."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: mishonov-2021
    resource: "https://arxiv.org/abs/2106.01337"
    title: "Mishonov, T. M., Petkov, A. P., Andreoni, M., Petkov, E. G., Varonov, A. M., Dimitrova, I. M., Velkoska, L., & Popeski-Dimovski, R. (2021). Determination of Planck constant by LED. arXiv. https://arxiv.org/abs/2106.01337"
    author: "Mishonov, T. M., Petkov, A. P., Andreoni, M., Petkov, E. G., Varonov, A. M., Dimitrova, I. M., Velkoska, L., & Popeski-Dimovski, R"
---

# Photon-energy account of LED threshold voltage: hν = qeU* + A with an approximately constant band-gap offset A

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The EPO8 method rests on relating the smallest voltage U* at which an LED emits visible light to the photon energy of its emitted light. The problem states: "Those energies are related to photon energies by the equation hν =qeU∗ +A." Plotting qeU* against the diffraction-measured frequency ν for LEDs of different colors and performing a linear regression yields the Planck constant as the slope. The framework assumes: "the parameter A is weakly dependent of the chemical compound of the LED semiconductor therefore is almost constant."

## Design Implications

### Context
#### Requirements
- Wavelengths of all LEDs must be measured independently by diffraction so frequencies ν = c/λ are known before the linear regression.
#### Constraints
- The estimation relies on the approximation that A is nearly constant across different LED semiconductor compounds; the paper asks university students to evaluate whether inaccuracies in ΔU* and Δθ or this constant-A approximation give the larger uncertainty.

### Target Learners
- high school students
- university students

### Learning Goals
- determining the Planck constant
- understanding photon energy and semiconductor light emission

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Diffraction measurement** (collect data): [Experimentation](../elements/experimentation.md). Measure each LED's wavelength independently by diffraction to obtain its frequency before any regression.
2. **Threshold voltage** (measure): [Experimentation](../elements/experimentation.md). Find the smallest voltage U* at which each LED emits visible light.
3. **Plot and regress** (analyze data): [Data Analysis](../elements/data-analysis.md). Plot qeU* against the measured frequency ν and run a linear regression whose slope is the Planck constant.
4. **Uncertainty evaluation** (evaluate): no wiki element named. Judge whether measurement inaccuracies or the constant-A approximation contribute the larger uncertainty.

## Related Designs
- 

## Examples
-

## Key Sources
- Mishonov, T. M., Petkov, A. P., Andreoni, M., Petkov, E. G., Varonov, A. M., Dimitrova, I. M., Velkoska, L., & Popeski-Dimovski, R. (2021). Determination of Planck constant by LED. arXiv. https://arxiv.org/abs/2106.01337
