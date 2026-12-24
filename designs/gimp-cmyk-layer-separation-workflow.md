---
type: design
id: gimp-cmyk-layer-separation-workflow
title: GIMP-based CMYK layer-separation workflow using image decomposition, layer inversion, and gradient mapping
description: "A software workflow for producing CMYK print layers from any image using GIMP, described as \"widely available and free\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: david-marasco-2023
    resource: "https://www.gimp.org/"
    title: "David Marasco, Foothill College. (2023). Getting the picture - Subtractive color mixing with an inkjet printer. https://www.gimp.org/"
    author: David Marasco, Foothill College
---

# GIMP-based CMYK layer-separation workflow using image decomposition, layer inversion, and gradient mapping

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A software workflow for producing CMYK print layers from any image using GIMP, described as "widely available and free". The user decomposes an RGB image into four CMYK channels, inverts each layer because GIMP assumes additive colors while the print scheme is subtractive, converts layers back to color via gradient maps with foreground colors such as "00FFFF" for cyan, and prints each layer on a transparency. The article uses this workflow to prepare transparencies for the color-mixing demonstration.

## Design Implications

### Context
#### Requirements
- GIMP image manipulation software, imaging software capabilities, an inkjet printer, and transparencies
#### Constraints
- GIMP by default works in the additive RGB color space, so layer values must be inverted and the document converted back to RGB mode

### Target Learners
- physics students learning color mixing

### Learning Goals
- understanding subtractive color mixing with cyan, magenta, and yellow primaries

### Claims
- Cmyk Transparency Stacking Produces Color Photo [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- David Marasco, Foothill College. (2023). Getting the picture - Subtractive color mixing with an inkjet printer. https://www.gimp.org/
