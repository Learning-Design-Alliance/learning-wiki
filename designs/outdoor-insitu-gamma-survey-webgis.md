---
type: design
id: outdoor-insitu-gamma-survey-webgis
title: Outdoor in-situ gamma-ray survey with Web-GIS result sharing
description: A 4-hour outdoor activity in which students wear the NaI(Tl) detector in a backpack and perform 180 s acquisitions at sampling points chosen to cover different ground coverage types (asphalt, grass, brick), recording...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: albéri-2019
    resource: "http://www.fe.infn.it/radioactivity/educational"
    title: "Albéri, M.; Baldoncini, M.; Bottardi, C.; Chiarelli, E.; Landsberger, S.; Raptis, K.G.C.; Serafini, A.; Strati, V.; Mantovani, F. (2019). Training Future Engineers to Be Ghostbusters: Hunting for the Spectral Environmental Radioactivity. http://www.fe.infn.it/radioactivity/educational"
    author: Albéri, M.; Baldoncini, M.; Bottardi, C.; Chiarelli, E.; Landsberger, S.; Raptis, K.G.C.; Serafini, A.; Strati, V.; Mantovani, F
---

# Outdoor in-situ gamma-ray survey with Web-GIS result sharing

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A 4-hour outdoor activity in which students wear the NaI(Tl) detector in a backpack and perform 180 s acquisitions at sampling points chosen to cover different ground coverage types (asphalt, grass, brick), recording GPS coordinates, photos and measurement IDs. Results are converted to K, U and Th concentrations via the Window Analysis Method and shared as a kml file on an open access Web-GIS platform, letting students "discuss the results, understand how radioactivity is spatially distributed, and how it relates to the ground coverage type".

## Design Implications

### Context
#### Requirements
- A pre-loaded map of measurement points in Google Maps, the GammaTOUCH app, and adherence to an acquisition procedure of taking notes of all relevant experimental conditions
#### Constraints
- In the outside environment it is impossible to manage all experimental parameters; vegetation, buildings, morphology, soil humidity and weak sources needing longer acquisition times can interfere with the measurement

### Target Learners
- pre-collegiate students in groups of 5–8

### Learning Goals
- designing and performing in-situ γ-ray spectrometry measurements
- critical understanding of unplanned factors in field surveys
- spatial thinking about radioactivity distribution

### Claims
- Ground Coverage Dependent Radionuclide Concentrations [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Survey setup** (orient): no wiki element named. Start from a pre-loaded map of measurement points in Google Maps, using the GammaTOUCH app and adhering to the acquisition procedure.
2. **Field acquisition** (collect data): [Research](../elements/research.md). Wear the NaI(Tl) detector in a backpack and perform 180 s acquisitions at sampling points covering different ground coverage types, recording GPS coordinates, photos and measurement IDs.
3. **Convert to concentrations** (analyze): [Data Analysis](../elements/data-analysis.md). Convert the acquired results to K, U and Th concentrations via the Window Analysis Method.
4. **Share on Web-GIS** (share): [Act](../elements/act.md). Share the results as a kml file on an open access Web-GIS platform.
5. **Discuss spatial patterns** (discuss): [Class Discussion](../elements/class-discussion.md). Discuss the shared results to understand how radioactivity is spatially distributed and how it relates to the ground coverage type.

## Related Designs
- 

## Examples
-

## Key Sources
- Albéri, M.; Baldoncini, M.; Bottardi, C.; Chiarelli, E.; Landsberger, S.; Raptis, K.G.C.; Serafini, A.; Strati, V.; Mantovani, F. (2019). Training Future Engineers to Be Ghostbusters: Hunting for the Spectral Environmental Radioactivity. http://www.fe.infn.it/radioactivity/educational
