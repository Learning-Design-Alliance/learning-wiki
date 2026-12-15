---
type: design
id: diode-laser-spectroscopy-658nm-teaching-lab
title: Diode laser spectroscopy teaching-lab experiment with student-assembled grating spectrometer
description: A teaching-lab experiment in which students assemble the grating and lens of a grating spectrometer viewing a 658 nm Thorlabs HL6501MG diode laser, with the laser, beamsplitter, slit, prism, and camera pre-aligned on...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: kenneth-g-libbrecht-2025
    resource: "https://en.wikipedia.org/wiki/Laser_construction"
    title: "Kenneth G. Libbrecht. (2025). Notes from the Physics Teaching Lab: Diode Laser Spectroscopy at 658 nm. https://en.wikipedia.org/wiki/Laser_construction"
    author: Kenneth G. Libbrecht
---

# Diode laser spectroscopy teaching-lab experiment with student-assembled grating spectrometer

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A teaching-lab experiment in which students assemble the grating and lens of a grating spectrometer viewing a 658 nm Thorlabs HL6501MG diode laser, with the laser, beamsplitter, slit, prism, and camera pre-aligned on a 12-inch breadboard. The article states that "By using a low-power visible laser, this experiment is suitable for use in an open lab environment, where students assemble the spectrometer optics themselves as part of the project." A camera sends a live spectrum to a large monitor, giving a real-time view used for mode observation, temperature and current studies, and ECDL tuning. Appendix 1 lists all parts with 2025 prices.

## Design Implications

### Context
#### Requirements
- The left-side optical elements (laser, beamsplitter, slit, prism, camera) are pre-aligned with Torx-head bolts students cannot adjust, leaving grating and lens alignment to students; a handout walks students through the alignment procedure in detail because many enter with no previous optics experience.
#### Constraints
- Bare diode lasers have undesirable properties as stated: relatively low output power, ill-determined wavelength, difficult tuning, and poor beam quality; the threshold current varies substantially with temperature and from device to device, so Figure 14 cannot accurately predict power versus current for all devices.

### Target Learners
- Undergraduate physics students in a teaching lab, many entering with no previous optics experience

### Learning Goals
- Laser physics and optical resonators
- Grating spectroscopy and wavelength resolution
- Optical imaging and scientific image analysis
- Semiconductor physics and LED-to-laser transition
- Optical feedback for laser stabilization

### Claims
- Diode Laser Threshold 44Ma Linear Above [+M]
- Cavity Mode Spacing 53Ghz Index 3 6 [+M]
- Temperature Mode Hopping Coefficients [+M]
- Current Wavelength Shift 5 3Nm Per Amp [+M]
- Ecdl Feedback Single Mode Linewidth [+M]
- Dominant Mode 98 Percent Power Saturation [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Assemble the spectrometer** (build): [Guided Practice](../elements/guided-practice.md). Assemble the grating and lens optics themselves in an open lab, following a detailed handout since many have no prior optics experience.
2. **Watch the live spectrum** (observe): [Immediate Feedback](../elements/immediate-feedback.md). Read the camera's live spectrum on a large monitor, which responds in real time to alignment and tuning actions.
3. **Run laser studies** (experiment): [Experimentation](../elements/experimentation.md). Use the real-time view for mode observation, temperature and current studies, and ECDL tuning.

## Related Designs
- 

## Examples
-

## Key Sources
- Kenneth G. Libbrecht. (2025). Notes from the Physics Teaching Lab: Diode Laser Spectroscopy at 658 nm. https://en.wikipedia.org/wiki/Laser_construction
