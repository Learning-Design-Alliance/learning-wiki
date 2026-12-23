---
type: design
id: vr360-map-scene-exploration-worksheets-pattern
title: Map-based scene exploration with guided worksheets as a VR360 lesson pattern
description: The VR360 system organizes a lesson as an interactive map of geographically ordered observation points; selecting a location immerses the learner in that scene, and learners navigate clockwise or counterclockwise foll...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: wernhuar-tarng-2026
    resource: "https://doi.org/10.33225/jbse/26.25.382"
    title: "Wernhuar Tarng, Yi-Run Chen. (2026). Development of a Virtual Reality System to Promote Indigenous Cultural Heritage and Environmental Education. Journal of Baltic Science Education, Vol. 25, No. 2. https://doi.org/10.33225/jbse/26.25.382"
    author: Wernhuar Tarng, Yi-Run Chen
---

# Map-based scene exploration with guided worksheets as a VR360 lesson pattern

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The VR360 system organizes a lesson as an interactive map of geographically ordered observation points; selecting a location immerses the learner in that scene, and learners navigate clockwise or counterclockwise following the actual geographic orientation of Orchid Island. Learners can return to the main interface at any point, a design the article says "enhances their understanding of spatial relationships across the island and supports the development of geographic knowledge and spatial awareness". Guided exploration tasks completed with worksheets reinforce content retention during the 40-minute exploration stage.

## Design Implications

### Context
#### Requirements
- An interactive map interface linking the virtual scenes, gaze-triggered question-mark hotspots for knowledge points, and worksheet tasks aligned with the scenes.
#### Constraints
- Virtual scenes had to be segmented by size so large scenes (e.g. the flying fish scene at Dongching Bay) became standalone modules to minimize loading time.

### Target Learners
- Elementary students in grades three to six

### Learning Goals
- Cultural heritage understanding
- Ecological and environmental knowledge
- Geographic knowledge and spatial awareness

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Map orientation** (orients): [Hypertext Navigation](../elements/hypertext-navigation.md). Begin at the interactive map of geographically ordered observation points that links the virtual scenes.
2. **Scene immersion** (immerses): no wiki element named. Select a location on the map to enter that scene in VR360.
3. **Hotspot exploration** (reveals knowledge): no wiki element named. Gaze at question-mark hotspots in the scene to encounter its knowledge points.
4. **Guided worksheets** (reinforces): [Provide guidance](../elements/provide-guidance.md). Complete worksheet tasks aligned with the scenes during the 40-minute exploration stage.
5. **Geographic navigation** (advances): [Hypertext Navigation](../elements/hypertext-navigation.md). Move on to the next observation point clockwise or counterclockwise following the island's real orientation.
6. **Return to map** (recenters): [Hypertext Navigation](../elements/hypertext-navigation.md). Go back to the main interface at any point during exploration.

## Related Designs
- 

## Examples
-

## Key Sources
- Wernhuar Tarng, Yi-Run Chen. (2026). Development of a Virtual Reality System to Promote Indigenous Cultural Heritage and Environmental Education. Journal of Baltic Science Education, Vol. 25, No. 2. https://doi.org/10.33225/jbse/26.25.382
