---
type: design
id: eye-tracking-test-system-algorithm-description-tools
title: Eye-tracking-based test system for measuring cognitive load during programming with algorithm description tools
description: "The author developed an eye-tracking system combining a GazePoint GP3 eye tracker with the open-source OGAMA software package, in which test subjects implement randomly selected algorithms in C# in Visual Studio from..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: jozsef-katona-2022
    resource: "https://doi.org/10.3390/s22030912"
    title: "Jozsef Katona. (2022). Measuring Cognition Load Using Eye-Tracking Parameters Based on Algorithm Description Tools. Sensors 22(3), 912. https://doi.org/10.3390/s22030912"
    author: Jozsef Katona
---

# Eye-tracking-based test system for measuring cognitive load during programming with algorithm description tools

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The author developed an eye-tracking system combining a GazePoint GP3 eye tracker with the open-source OGAMA software package, in which test subjects implement randomly selected algorithms in C# in Visual Studio from a flowchart or Nassi–Shneiderman diagram. Two areas of interest were marked: the algorithm description (AOI1) and the source-code editing interface (AOI2), and the system records "fixation duration mean, number of fixations and average of pupil diameter" as cognitive-load indicators. The author states that with this system "the gaze path of the test subjects can be observed, recorded and evaluated".

## Design Implications

### Context
#### Requirements
- Eye-tracker hardware placed about 65 cm from the subject's eye; uniform natural illumination without sudden light changes; OGAMA fixation detection using a dispersion-type algorithm
#### Constraints
- The study applied it to two algorithm description tools (FCh and N-S) and three previously learned algorithms (Decision, Intersection, Union) in C#; the author notes additional tools remain for future research

### Target Learners
- university students learning programming

### Learning Goals
- measuring cognitive load during algorithm interpretation and implementation

### Claims
- 

## Related Designs
- 

## Examples
-

## Key Sources
- Jozsef Katona. (2022). Measuring Cognition Load Using Eye-Tracking Parameters Based on Algorithm Description Tools. Sensors 22(3), 912. https://doi.org/10.3390/s22030912
