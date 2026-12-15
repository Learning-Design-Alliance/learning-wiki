---
type: design
id: interferometry-educational-website-four-panes
title: Educational website on laser interferometry with four integrated panes
description: A web-based learning environment for remote teaching of optical measurements using lasers, designed for 4th year undergraduate and 1st year postgraduate students.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: singh-2011
    resource: "http://202.3.77.50/~opticalv/interferometry/"
    title: "Singh, V., Dubey, R., Panigrahi, P.K., and Muralidhar, K. (2011). An Educational Website on Interferometry. Laser Technology Programme, Indian Institute of Technology Kanpur. http://202.3.77.50/~opticalv/interferometry/"
    author: Singh, V., Dubey, R., Panigrahi, P.K., and Muralidhar, K
---

# Educational website on laser interferometry with four integrated panes

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A web-based learning environment for remote teaching of optical measurements using lasers, designed for 4th year undergraduate and 1st year postgraduate students. The site integrates background literature, simulation, data analysis, and remote experiments: 'The website comprises four panes namely a. Background Literature and Introduction to the Subject b. Generation of Optical Images by Numerical Simulation c. Interferometric analysis, Fringe Counting and Fourier Filtering d. Conducting Real Experiments by Mach-Zehnder Interferometer'. It targets learning of interferometry fundamentals and heat-transfer applications through a standard web browser.

## Design Implications

### Context
#### Requirements
- An internet-connected computer with a commercially available web browser
- A physical laboratory hosting the lasers, cameras and interferometer for remote access
#### Constraints
- At the reported stage, optical methods considered are those based on refractive index changes in the material medium
- The authors state remote laboratories are intended for use in a limited way, not as a replacement for hands-on laboratories

### Target Learners
- 4th year undergraduate engineering students
- 1st year postgraduate students

### Learning Goals
- Fundamentals of interferometry and its applications
- Optical measurement techniques in engineering heat transfer and fluid flow

### Claims
- 

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): students ground in background literature on interferometry, practice generating optical images in numerical simulation, then run the real Mach-Zehnder interferometer via remote lab access to verify their simulated results

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Background grounding** (orient): no wiki element named. Learners ground in background literature on interferometry and an introduction to the subject.
2. **Simulated image generation** (practice): [Simulation](../elements/simulation.md). Learners practice generating optical images by numerical simulation.
3. **Interferometric analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Learners carry out interferometric analysis, fringe counting, and Fourier filtering on the images.
4. **Remote real experiment** (verify): [Experimentation](../elements/experimentation.md). Learners run the real Mach-Zehnder interferometer via remote lab access to check their simulated results.

## Related Designs
- Remote Mach Zehnder Interferometer Website Portal
- Openfoam Optical Image Simulation Portal
- Interferometry Image Processing Web Portal

## Examples
-

## Key Sources
- Singh, V., Dubey, R., Panigrahi, P.K., and Muralidhar, K. (2011). An Educational Website on Interferometry. Laser Technology Programme, Indian Institute of Technology Kanpur. http://202.3.77.50/~opticalv/interferometry/
