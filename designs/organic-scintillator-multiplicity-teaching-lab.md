---
type: design
id: organic-scintillator-multiplicity-teaching-lab
title: Advanced teaching laboratory on organic-scintillator multiplicity counting for nuclear nonproliferation assay
description: "An advanced instructional laboratory in which students \"learn the fundamentals of a current International Atomic Energy Agency (IAEA) nondestructive assay technique.\" Students set up and calibrate an eight-detector tr..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: flynn-b-darby-2023
    resource: "https://arxiv.org/abs/2308.06282"
    title: "Flynn B. Darby, Michael Y. Hua, Oskari V. Pakari, Shaun D. Clarke, and Sara A. Pozzi. (2023). Multiplicity counting using organic scintillators to distinguish neutron sources: An advanced teaching laboratory. https://arxiv.org/abs/2308.06282"
    author: Flynn B. Darby, Michael Y. Hua, Oskari V. Pakari, Shaun D. Clarke, and Sara A. Pozzi
---

# Advanced teaching laboratory on organic-scintillator multiplicity counting for nuclear nonproliferation assay

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An advanced instructional laboratory in which students "learn the fundamentals of a current International Atomic Energy Agency (IAEA) nondestructive assay technique." Students set up and calibrate an eight-detector trans-stilbene well counter with CAEN electronics and CoMPASS software, perform pulse-shape discrimination and light-output calibration with a 137Cs source, and apply signal-triggered timing gates to build combined neutron and photon multiplicity distributions for three sealed sources. The lab is "designed for nuclear engineering and physics students interested in organic scintillators, neutron sources, and nonproliferation radiation measurement techniques."

## Design Implications

### Context
#### Requirements
- Access to sealed neutron sources (252Cf, PuBe, AmLi) and a 137Cs calibration source in a licensed source room
- Eight trans-stilbene detectors with PMTs, a CAEN DT5730S digitizer, high-voltage units, and CoMPASS acquisition software
#### Constraints
- Cross talk is acknowledged but "additional simulations outside the scope of this paper are required to fully account for cross talk in organic scintillator systems"
- Measurement times depend on source strength; the weakest source required a 30-minute acquisition

### Target Learners
- nuclear engineering and physics students in an advanced instructional laboratory

### Learning Goals
- operating a complex organic scintillator well counter
- pulse-shape discrimination
- neutron multiplicity counting for nondestructive assay

### Claims
- Mixed Multiplicity Counting Distinguishes Alpha N From Fission [+M]
- Amli Distinguished From Cf252 Light Output Spectra [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Instrument setup** (prepare): no wiki element named. Set up and calibrate the eight-detector trans-stilbene well counter with CAEN electronics and CoMPASS software.
2. **Source calibration** (calibrate): no wiki element named. Perform pulse-shape discrimination and light-output calibration using the 137Cs source.
3. **Gated acquisition** (measure): no wiki element named. Apply signal-triggered timing gates to acquire combined neutron and photon multiplicity data from the three sealed sources.
4. **Multiplicity analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Build and inspect combined neutron and photon multiplicity distributions for the measured sources.
5. **Source discrimination** (conclude): no wiki element named. Use the measured multiplicity and light-output signatures to distinguish the sealed source types.

## Related Designs
- 

## Examples
-

## Key Sources
- Flynn B. Darby, Michael Y. Hua, Oskari V. Pakari, Shaun D. Clarke, and Sara A. Pozzi. (2023). Multiplicity counting using organic scintillators to distinguish neutron sources: An advanced teaching laboratory. https://arxiv.org/abs/2308.06282
