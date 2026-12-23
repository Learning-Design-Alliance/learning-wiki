---
type: design
id: ivr-lo-transformation-process
title: Transformation process for adapting existing study courses to include IVR learning objects
description: The article defines a step-by-step transformation process that adapts existing learning material into IVR learning objects integrated with an LMS.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: jaruševičius-2024
    resource: "https://doi.org/10.3390/app14146366"
    title: "Jaruševičius, P.; Paulauskas, L.; Drungilas, V.; Jurgelaitis, M.; Blažauskas, T. (2024). Transforming Interactive Educational Content into Immersive Virtual Reality Learning Objects. Appl. Sci. 14(14), 6366. https://doi.org/10.3390/app14146366"
    author: Jaruševičius, P.; Paulauskas, L.; Drungilas, V.; Jurgelaitis, M.; Blažauskas, T
---

# Transformation process for adapting existing study courses to include IVR learning objects

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article defines a step-by-step transformation process that adapts existing learning material into IVR learning objects integrated with an LMS. It begins by identifying learning goals with a focus on interactive technology, revising the syllabus to include tasks benefiting from interactivity, then developing the IVR application (3D environment modelling, interactive object logic, integration), adding usage tracking via API calls to the LMS, and finally wrapping the solution into an LMS-supported package. The authors state the process "starts by identifying learning goals with a focus on the interactive technology" and ends with wrapping the developed IVR solution for web-based delivery. It was demonstrated by transforming an anatomy task into a Godot-built WebXR application deployed in Moodle via SCORM 1.2.

## Design Implications

### Context
#### Requirements
- Teacher-prepared requirements denoting required activities, 3D environments, and interactive objects, detailed enough for 3D artists and IVR developers to take over development
#### Constraints
- Commonly requires transformation to web-based environments with support for information transfer to third-party resources
- Not every LMS supports every content standard; SCORM, H5P, and IMS packages are options

### Target Learners
- higher education students

### Learning Goals
- kinesthetic learning of spatial anatomical structures
- transformation of existing interactive learning material into immersive VR

### Claims
- 

## Related Designs
- 

## Examples
-

## Key Sources
- Jaruševičius, P.; Paulauskas, L.; Drungilas, V.; Jurgelaitis, M.; Blažauskas, T. (2024). Transforming Interactive Educational Content into Immersive Virtual Reality Learning Objects. Appl. Sci. 14(14), 6366. https://doi.org/10.3390/app14146366
