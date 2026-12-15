---
type: design
id: fmri-landing-decision-simulation-task
title: fMRI-compatible simulated instrument landing decision task
description: A simulated Cessna 172p instrument landing task built on a modified version of FlightGear, rendered via projection onto an fMRI head-coil mirror and flown with an fMRI-compatible joystick.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: adamson-maheen-m-2014
    resource: "https://doi.org/10.1371/journal.pone.0112607"
    title: "Adamson Maheen M., Taylor Joy L., Heraldez Daniel, Khorasani Allen, Noda Art, Hernandez Beatriz, Yesavage Jerome A. (2014). Higher Landing Accuracy in Expert Pilots is Associated with Lower Activity in the Caudate Nucleus. PLoS ONE. https://doi.org/10.1371/journal.pone.0112607"
    author: Adamson Maheen M., Taylor Joy L., Heraldez Daniel, Khorasani Allen, Noda Art, Hernandez Beatriz, Yesavage Jerome A
---

# fMRI-compatible simulated instrument landing decision task

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A simulated Cessna 172p instrument landing task built on a modified version of FlightGear, rendered via projection onto an fMRI head-coil mirror and flown with an fMRI-compatible joystick. Pilots flew ILS approaches to SFO runway 1L across six fog-density variations, making a land/do-not-land decision at the 200 ft decision height, with control trials requiring continued descent without a decision. The article states "The landing decision task was a simulation based on Kennedy et al., (2010) with design consultation from IFR & CFII/ATP pilots who worked in the laboratory."

## Design Implications

### Context
#### Requirements
- Pilots with current FAA Medical Certificate Class III or higher and at least 500 total flight hours
- A 15-minute practice session on laptop plus in-scanner practice before data collection
#### Constraints
- Flaps, throttle, and elevator trim were pre-set, so pilots primarily controlled ailerons; the task compressed a real approach to roughly 30-second trials

### Target Learners
- licensed instrument-rated pilots

### Learning Goals
- instrument-approach landing decisions under low-visibility conditions

### Claims
- [Expertise Landing Decision Accuracy](../claims/expertise-landing-decision-accuracy.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Laptop practice** (Familiarize): [Simulation](../elements/simulation.md). Fly the simulated ILS approach task on a laptop before scanning.
2. **In-scanner practice** (Rehearse): [Simulation](../elements/simulation.md). Practice flying the approach with the fMRI-compatible joystick inside the scanner.
3. **Decision trials** (Perform): [Decision-Making](../elements/decision-making.md). Fly ILS approaches across fog variations and make the land/do-not-land call at decision height.

## Related Designs
- 

## Examples
-

## Key Sources
- Adamson Maheen M., Taylor Joy L., Heraldez Daniel, Khorasani Allen, Noda Art, Hernandez Beatriz, Yesavage Jerome A. (2014). Higher Landing Accuracy in Expert Pilots is Associated with Lower Activity in the Caudate Nucleus. PLoS ONE. https://doi.org/10.1371/journal.pone.0112607
