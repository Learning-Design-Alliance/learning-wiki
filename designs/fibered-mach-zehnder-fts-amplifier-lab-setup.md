---
type: design
id: fibered-mach-zehnder-fts-amplifier-lab-setup
title: Fibered Mach-Zehnder interferometer laboratory set-up with FTS and optical-amplifier stages
description: A two-part laboratory experiment for third-year Physics students built on a fibered Mach-Zehnder interferometer propagating 1.5 µm light through monomode, polarization-maintaining fibers.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: agláe-kellerer-2016
    resource: "https://arxiv.org/abs/1606.03322"
    title: "Agláe Kellerer, Sidney Wright, Sylvestre Lacour. (2016). Coherence and information in a fiber interferometer. https://arxiv.org/abs/1606.03322"
    author: Agláe Kellerer, Sidney Wright, Sylvestre Lacour
---

# Fibered Mach-Zehnder interferometer laboratory set-up with FTS and optical-amplifier stages

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A two-part laboratory experiment for third-year Physics students built on a fibered Mach-Zehnder interferometer propagating 1.5 µm light through monomode, polarization-maintaining fibers. Students modulate the optical path difference to do Fourier Transform Spectroscopy of a Fabry-Perot laser and a superluminescent diode, then place Erbium Doped Fiber Amplifiers in one and then both arms. The article states the setup "eliminates the need for optical alignment" and that "All components are oﬀ-the-shelf, i.e. from standard optical catalogues."

## Design Implications

### Context
#### Requirements
- Polarization-maintaining fibers so the light field does not fluctuate between non-interfering polarization states
- A fibered polarizer to remove remaining crosstalk between polarizations
- Fibers of varied lengths (1.0–1.3 m) to compensate differing component path lengths
#### Constraints
- Relatively expensive, with a budget of approximately £15,000
- Delay-line amplitude (5 cm total) insufficient to compensate all component path-length differences without custom fibers

### Target Learners
- third-year undergraduate Physics students
- early graduate laboratory students

### Learning Goals
- familiarity with fibered optics and interferometry
- understanding of Fourier Transform spectroscopy
- understanding of optical amplification and stimulated emission

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Interferometric scan** (Explore): [Experimentation](../elements/experimentation.md). Modulate the optical path difference of the fibered Mach-Zehnder interferometer to scan the two light sources.
2. **Fourier analysis** (Analyze): [Data Analysis](../elements/data-analysis.md). Perform Fourier Transform Spectroscopy on the recorded interferograms of the Fabry-Perot laser and superluminescent diode.
3. **Single-arm amplification** (Extend): [Experimentation](../elements/experimentation.md). Place an Erbium Doped Fiber Amplifier in one arm of the interferometer and observe its effect.
4. **Dual-arm amplification** (Extend): [Experimentation](../elements/experimentation.md). Place Erbium Doped Fiber Amplifiers in both arms of the interferometer to study optical amplification and stimulated emission.

## Related Designs
- 

## Examples
-

## Key Sources
- Agláe Kellerer, Sidney Wright, Sylvestre Lacour. (2016). Coherence and information in a fiber interferometer. https://arxiv.org/abs/1606.03322
