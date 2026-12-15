---
type: design
id: lhc-masterclass-data-exercises
title: LHC masterclass data exercises and analysis software for ATLAS, ALICE, and CMS
description: "Detector-specific exercises on real LHC data: ATLAS offered a W-path probing proton structure via the W+/W- ratio and a Z-path building a dilepton mass plot, where \"The W-path exercise uses the MINERVA software\" and t..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-16
sources:
  - id: k-cecire-2011
    resource: "https://quarknet.fnal.gov"
    title: "K. Cecire (2011). Particle Physics Masterclasses. Proceedings of the DPF-2011 Conference, Providence, RI. https://quarknet.fnal.gov"
    author: K. Cecire
---

# LHC masterclass data exercises and analysis software for ATLAS, ALICE, and CMS

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Detector-specific exercises on real LHC data: ATLAS offered a W-path probing proton structure via the W+/W- ratio and a Z-path building a dilepton mass plot, where "The W-path exercise uses the MINERVA software" and the Z-path uses HYPATIA, both based on the Atlantis event viewer; ALICE students searched for strangeness with ROOT-based software, and CMS used iSpy-online.

## Design Implications

### Context
#### Requirements
- Analysis software and data downloaded to local computers prior to the masterclass
#### Constraints
- U. S. Masterclass Institutes with an ATLAS orientation focused on the Z-path

### Target Learners
- high school physics students

### Learning Goals
- analyzing real particle physics data
- building mass plots from event displays

### Claims

- [U.S. masterclass students were generally satisfied in 2011, with some improvement in overall satisfaction over 2010 despite the change from LEP to LHC exercises](../claims/masterclass-student-satisfaction-improved-2010-2011.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Setup** (prepare): no wiki element named. Downloads the analysis software and data to local computers before the masterclass.
2. **Real-data exercise** (analyze): [Data Analysis](../elements/data-analysis.md). Works detector-specific exercises on real LHC data using the assigned software.
3. **Mass plot** (construct): [Creating Visual Representations](../elements/creating-visual-representations.md). Builds a dilepton mass plot from event displays.

## Related Designs

- [CMS Data Analysis School: an immersive workshop devoting 90% of time to hands-on analysis work with real published measurements](cms-data-analysis-school.md)
- [Students filter real collider events by quality criteria to produce clean mass plots](student-event-filtering-mass-plot.md)

## Examples
-

## Key Sources
- K. Cecire (2011). Particle Physics Masterclasses. Proceedings of the DPF-2011 Conference, Providence, RI. https://quarknet.fnal.gov
