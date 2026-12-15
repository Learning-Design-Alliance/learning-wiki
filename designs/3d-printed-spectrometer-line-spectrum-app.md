---
type: design
id: 3d-printed-spectrometer-line-spectrum-app
title: 3-D printed spectrometer with line spectrum app for measuring light wavelengths
description: A 3-D printed spectrometer, modified from an open source public lab design, attaches to a smartphone camera to record sharp line spectra.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: leong-2019
    resource: "https://www.um.es/fem/EjsWiki/"
    title: "Leong, T. K., Wee, L. K., García-Clemente, F. J., & Esquembre, F. (2019). Promoting the Joy of Learning by Turning a Smartphone into Scientific Equipment. GIREP-ICPE-EPEC-MPTL conference, Budapest. https://www.um.es/fem/EjsWiki/"
    author: "Leong, T. K., Wee, L. K., García-Clemente, F. J., & Esquembre, F"
---

# 3-D printed spectrometer with line spectrum app for measuring light wavelengths

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A 3-D printed spectrometer, modified from an open source public lab design, attaches to a smartphone camera to record sharp line spectra. The companion app displays intensity against position and, after calibration against fluorescent light using NIST reference values of 611.6 and 546.5 nm, can measure wavelengths of various light sources and identify Helium, Neon, Mercury and Hydrogen.

## Design Implications

### Context
#### Requirements
- camera calibration against fluorescent light using NIST reference values; a 1000 lines diffraction grating sheet attached to the spectrometer window
#### Constraints
- the app only contains the database of these 4 gases and any other gas may be wrongly identified as one of the 4 gases; some older phones have difficulty detecting the light sources and increasing slit width compromises the resolution of the line

### Target Learners
- Grades 11 and 12 physics students

### Learning Goals
- line spectra of gas lamps
- wavelength measurement
- diffraction

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Attach spectrometer** (set up): no wiki element named. Attach the 3-D printed spectrometer and its diffraction grating sheet to a smartphone camera.
2. **Calibrate camera** (calibrate): no wiki element named. Calibrate the camera against fluorescent light using the NIST reference values.
3. **Record spectrum** (capture): no wiki element named. Record a light source's sharp line spectrum and view intensity against position in the app.
4. **Measure and identify** (analyze): [Data Analysis](../elements/data-analysis.md). Measure wavelengths of various light sources and identify Helium, Neon, Mercury and Hydrogen.

## Related Designs
- 

## Examples
-

## Key Sources
- Leong, T. K., Wee, L. K., García-Clemente, F. J., & Esquembre, F. (2019). Promoting the Joy of Learning by Turning a Smartphone into Scientific Equipment. GIREP-ICPE-EPEC-MPTL conference, Budapest. https://www.um.es/fem/EjsWiki/. [doi:10.48550/arxiv.1911.06655](https://doi.org/10.48550/arxiv.1911.06655)
