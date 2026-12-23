---
type: strategy
id: ivr-lms-scorm-integration-strategy
title: Integrate IVR educational applications into LMSs as reusable SCORM learning objects
description: The article recommends developing IVR educational applications as learning objects so they can be stored in and delivered through LMSs, making IVR use more convenient and viable.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: jaruševičius-2024
    resource: "https://doi.org/10.3390/app14146366"
    title: "Jaruševičius, P.; Paulauskas, L.; Drungilas, V.; Jurgelaitis, M.; Blažauskas, T. (2024). Transforming Interactive Educational Content into Immersive Virtual Reality Learning Objects. Appl. Sci. 14(14), 6366. https://doi.org/10.3390/app14146366"
    author: Jaruševičius, P.; Paulauskas, L.; Drungilas, V.; Jurgelaitis, M.; Blažauskas, T
---

# Integrate IVR educational applications into LMSs as reusable SCORM learning objects

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (3 for, 2 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
The article recommends developing IVR educational applications as learning objects so they can be stored in and delivered through LMSs, making IVR use more convenient and viable. Following LO principles of "discoverability, reusability, and interoperability", the strategy is to export the IVR application to HTML5 (enabling WebXR access from a web browser without installation), archive it with SCORM-specific files (.xsd manifests, an .xml structure file, and a JavaScript API wrapper), and upload it as a SCORM activity in the LMS. This lets educators review automatically recorded student performance, time spent, and mistakes, and allows small reusable IVR applications covering single objectives to supplement different courses.

## Design Implications

### Context
#### Requirements
- An LMS compatible with the chosen packaging standard (SCORM 1.2 used here)
- A game engine capable of exporting IVR applications to HTML5 format
- JavaScript API wrapper functions for communicating with the LMS
#### Constraints
- SCORM suited this research's purposes, though not every LMS supports every kind of standard

### Target Learners
- higher education students
- kinesthetic learners

### Target Learning Goals
- seamless delivery and tracking of IVR learning content through familiar LMS environments

## Claims

- [The single WBLT item favoring the 2D LO was ease of use, while the highest-rated IVR item was that the learning object made learning fun](../claims/ivr-engagement-vs-ease-of-use.md) [+W]
- [The developed IVR learning object outperformed a certified 2D desktop interactive learning object on all WBLT constructs (learning, design, engagement) with statistically significant differences](../claims/ivr-lo-outperforms-2d-lo-wblt.md) [+W]
- [The IVR prototype achieved a high System Usability Scale score of 85.88, superior to over 96 percent of evaluated systems](../claims/ivr-prototype-sus-85-88.md) [+W]
- [The IVR application performed better than average on all IPQ subscales compared to igroup database reference data](../claims/ivr-ipq-above-average-presence.md) [~W]
- [Participants completed the IVR skeleton-assembly task averaging 6 min 57 s, 2.5 uses of supplementary material, and 12.5 mistakes](../claims/ivr-task-performance-metrics.md) [~W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Jaruševičius, P.; Paulauskas, L.; Drungilas, V.; Jurgelaitis, M.; Blažauskas, T. (2024). Transforming Interactive Educational Content into Immersive Virtual Reality Learning Objects. Appl. Sci. 14(14), 6366. https://doi.org/10.3390/app14146366
