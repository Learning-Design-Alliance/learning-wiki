---
type: design
id: discovery-project-software-toolkit-workbook
title: Free and low-cost astronomy software toolkit plus printed student workbook supporting the discovery workflow
description: "The pilot used a chain of mostly free tools: Stellarium for basic concepts such as co-ordinate systems and magnitudes, Astrometrica for asteroid detection, Maxim DL and MuniWin for image analysis and light curves, the..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: katy-chubb-2017
    resource: "https://arxiv.org/abs/1707.07337"
    title: "Katy Chubb, Rosie Hood, Thomas Wilson, Jonathan Holdship, and Sarah Hutton. (2017). Discovering New Variable Stars at Key Stage 3. https://arxiv.org/abs/1707.07337"
    author: Katy Chubb, Rosie Hood, Thomas Wilson, Jonathan Holdship, and Sarah Hutton
---

# Free and low-cost astronomy software toolkit plus printed student workbook supporting the discovery workflow

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The pilot used a chain of mostly free tools: Stellarium for basic concepts such as co-ordinate systems and magnitudes, Astrometrica for asteroid detection, Maxim DL and MuniWin for image analysis and light curves, the VSX and Catalina Sky Survey databases for checking prior discoveries, and WinEffect for detailed light curve analysis. A printed Young Astronomers Student Workbook, adapted from the Russian version, let students record progress and contained "short exercises and practical computational instructions". Photometric data reduction was completed by the astronomers before sessions.

## Design Implications

### Context
#### Requirements
- Collaboration with school IT departments to ensure software was correctly installed; a projector was helpful but not necessarily a requirement
#### Constraints
- Maxim DL is only free for a trial period of 30 days; software sometimes failed, on which occasions workbook exercises were a good alternative

### Target Learners
- Key Stage 3 pupils in after-school astronomy clubs

### Learning Goals
- Astronomical data analysis
- variable star detection
- co-ordinate systems and magnitudes

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Basic concepts** (build foundations): [Digital Tools](../elements/digital-tools.md). Explore co-ordinate systems and magnitudes in the Stellarium planetarium software.
2. **Asteroid detection** (spot candidates): [Digital Tools](../elements/digital-tools.md). Detect asteroids from images using Astrometrica.
3. **Image analysis** (analyse data): [Data Analysis](../elements/data-analysis.md). Reduce images and produce light curves with Maxim DL and MuniWin.
4. **Checking prior discoveries** (verify novelty): [Digital Tools](../elements/digital-tools.md). Check candidate objects against the VSX and Catalina Sky Survey databases.
5. **Detailed light curve analysis** (characterise variables): [Data Analysis](../elements/data-analysis.md). Carry out detailed light curve analysis of variable stars in WinEffect.
6. **Workbook recording and exercises** (record progress): [Drill & Practice](../elements/drill-practice.md). Record progress and work through the printed workbook's short exercises alongside the tool chain, including when software fails.

## Related Designs
- 

## Examples
-

## Key Sources
- Katy Chubb, Rosie Hood, Thomas Wilson, Jonathan Holdship, and Sarah Hutton. (2017). Discovering New Variable Stars at Key Stage 3. https://arxiv.org/abs/1707.07337
