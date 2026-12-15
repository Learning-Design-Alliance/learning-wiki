---
type: design
id: diy-smartphone-spectrometer-web-platform
title: DIY smartphone diffractive spectrometer with free web platform for instant calibrated spectral analysis
description: A low-cost diffractive spectrometer with a diffraction grating in a 3D printed holder, attached over a smartphone camera with a rubber band.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: aarushi-khandelwal-2021
    resource: "https://iwant2study.org/lookangejss/04waves_13electromagneticspectrum/ejss_model_spectrumanalyzer_2019_v2220191024lite/spectrumanalyzer_2019_v2220191024lite_Simulation.xhtml"
    title: "Aarushi Khandelwal, Tze Kwang Leong, Yarong Yang, Loo Kang Wee, Félix J. García Clemente, T Venkatesan, and Hariom Jani (2021). Modern Physics demonstrations with DIY Smartphone Spectrometers. https://iwant2study.org/lookangejss/04waves_13electromagneticspectrum/ejss_model_spectrumanalyzer_2019_v2220191024lite/spectrumanalyzer_2019_v2220191024lite_Simulation.xhtml"
    author: Aarushi Khandelwal, Tze Kwang Leong, Yarong Yang, Loo Kang Wee, Félix J. García Clemente, T Venkatesan, and Hariom Jani
---

# DIY smartphone diffractive spectrometer with free web platform for instant calibrated spectral analysis

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A low-cost diffractive spectrometer with a diffraction grating in a 3D printed holder, attached over a smartphone camera with a rubber band. It 'must be paired with an android phone or a laptop that can access the website' to convert first-order diffracted light into calibrated line spectra, and is calibrated with a fluorescent light source.

## Design Implications

### Context
#### Requirements
- An android phone or laptop with browser access to the free spectral-analysis website
- Wavelength calibration with a fluorescent light source before use; afterwards 'the relative positioning of the phone and spectrometer should not be changed, or else the setup will need to be re-calibrated'
#### Constraints
- Limited wavelength resolution prevents distinguishing very close peaks; calibration errors cause minor shifts in peak positions; sensor saturation flattens very strong peaks; the processing environment changes spectral backgrounds
- The article states such DIY spectrometers 'should be used as qualitative rather than quantitative pedagogical tools'

### Target Learners
- high school students (deployed across Junior Colleges in Singapore)

### Learning Goals
- wave optics and diffraction gratings
- quantization of electronic energy levels (Bohr model)
- broadband vs discrete emission spectra
- Heisenberg's energy-time uncertainty principle
- spectroscopy in everyday life

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Calibrate** (prepare): no wiki element named. Wavelength-calibrate the spectrometer against a fluorescent light source before any use, then keep the phone-spectrometer positioning fixed.
2. **Capture spectra** (measure): no wiki element named. Record a light source's first-order diffracted light through the grating held over the smartphone camera.
3. **Analyze spectra** (analyze): [Data Analysis](../elements/data-analysis.md). The free website instantly converts the captured light into calibrated line spectra for qualitative inspection of peaks.

## Related Designs
- Peoe Scaffolded Spectrometry Demonstration Series

## Examples
-

## Key Sources
- Aarushi Khandelwal, Tze Kwang Leong, Yarong Yang, Loo Kang Wee, Félix J. García Clemente, T Venkatesan, and Hariom Jani (2021). Modern Physics demonstrations with DIY Smartphone Spectrometers. https://iwant2study.org/lookangejss/04waves_13electromagneticspectrum/ejss_model_spectrumanalyzer_2019_v2220191024lite/spectrumanalyzer_2019_v2220191024lite_Simulation.xhtml
