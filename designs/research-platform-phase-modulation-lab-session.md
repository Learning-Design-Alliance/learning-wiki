---
type: design
id: research-platform-phase-modulation-lab-session
title: Research-platform-based lab session on phase modulation and Fourier analysis with progressive experimental stages
description: "A half-day (3-hour) lab session, run 2012–2016 with about forty students, staged in three steps of increasing complexity: spectral analysis of a continuous wave, spectral analysis of phase-modulated light in RF and op..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: k-hammani-2018
    resource: "https://www.google.com/search?q=%22Applications+of+sinusoidal+phase+modulation+in+temporal+optics%22"
    title: "K Hammani, J. Fatome, and C Finot. (2018). Applications of sinusoidal phase modulation in temporal optics to highlight some properties of the Fourier transform. https://www.google.com/search?q=%22Applications+of+sinusoidal+phase+modulation+in+temporal+optics%22"
    author: K Hammani, J. Fatome, and C Finot
---

# Research-platform-based lab session on phase modulation and Fourier analysis with progressive experimental stages

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A half-day (3-hour) lab session, run 2012–2016 with about forty students, staged in three steps of increasing complexity: spectral analysis of a continuous wave, spectral analysis of phase-modulated light in RF and optical domains, and modification of spectral properties via fiber and shapers. It deliberately avoids an exclusively numerical approach, letting students "manipulate on state-of-the-art equipments of a genuine research platform" to directly monitor consequences of temporal phase modulation. The design targets known student difficulties with phase-modulated signals and corrects misconceptions about optical versus electrical spectra.

## Design Implications

### Context
#### Requirements
- Access to a research platform with high-end lightwave characterization equipment (estimated acquisition budget of approximately 500 k€)
- An 8-hour lecture beforehand detailing temporal, spectral and spatial properties of light
- A detailed advance handout with technical data sheets of all devices
- Permanent presence of a teacher or researcher during the session
#### Constraints
- Equipment cost makes cooperation with a research platform the only way to make these instruments available to master students
- All optical elements are connectorized so no alignment is needed; polarization-maintaining elements ensure stability

### Target Learners
- second-year Master's students in Physics, Lasers and Materials

### Learning Goals
- understanding joint temporal and spectral (Fourier) analysis of signals
- distinguishing optical from electrical (RF) spectra
- understanding temporal phase modulation and its spectral signatures

### Claims
- Phase Modulation Rf Optical Spectrum Asymmetry [+M]
- Bessel Sideband Amplitudes Vpi Measurement [+M]
- Fiber Dispersion Phase Modulation Pulse Train [+M]
- Offset Bandpass Filtering Pulse Train Dissipative [+M]
- Osa Resolution Linewidth Measurement Limits [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Preparatory lecture** (prepare): [Conceptual Overviews](../elements/conceptual-overviews.md). Attend an 8-hour lecture detailing temporal, spectral and spatial properties of light before the lab.
2. **Advance handout** (familiarize): [Assigned Readings](../elements/assigned-readings.md). Study a detailed advance handout with technical data sheets of all devices.
3. **Continuous-wave spectral analysis** (explore): no wiki element named. Analyze the spectrum of a continuous wave as the simplest first stage, with a teacher or researcher permanently present.
4. **Phase-modulated light analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Analyze spectra of phase-modulated light in RF and optical domains to distinguish optical from electrical spectra.
5. **Spectral modification** (experiment): [Experimentation](../elements/experimentation.md). Modify spectral properties via fiber and shapers and directly monitor the consequences on the research platform.

## Related Designs
- [Practice With Simulated People](../patterns/practice-with-simulated-people.md)

## Examples
-

## Key Sources
- K Hammani, J. Fatome, and C Finot. (2018). Applications of sinusoidal phase modulation in temporal optics to highlight some properties of the Fourier transform. https://www.google.com/search?q=%22Applications+of+sinusoidal+phase+modulation+in+temporal+optics%22
