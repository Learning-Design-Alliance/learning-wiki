---
type: design
id: hinotori-system-a-lap-mini-infant-simulation-element
title: hinotori™ Surgical Robot System with A-Lap Mini assessment in a simulated infant abdomen
description: "The hinotori™ Surgical Robot System (Medicaroid Inc., Kobe, Japan) comprises \"a master console and three robotic arms equipped with a 10-mm, 30° videoscope and two 8-mm ports\", with eight-axis arms and a docking-free..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: iwabuchi-serena-2025
    resource: "https://doi.org/10.1007/s00383-025-06212-6"
    title: "Iwabuchi Serena, Okata Yuichi, Kameoka Yasuyuki, Miyauchi Harunori, Yoshimura Shohei, Komyo Yuki, Kajihara Keisuke, Nakai Yumiko, Bitoh Yuko. (2025). Initial adaptation and surgical performance of the hinotori™ robotic system among pediatric surgeons with minimal robotic exposure. Pediatric Surgery International. https://doi.org/10.1007/s00383-025-06212-6"
    author: Iwabuchi Serena, Okata Yuichi, Kameoka Yasuyuki, Miyauchi Harunori, Yoshimura Shohei, Komyo Yuki, Kajihara Keisuke, Nakai Yumiko, Bitoh Yuko
---

# hinotori™ Surgical Robot System with A-Lap Mini assessment in a simulated infant abdomen

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The hinotori™ Surgical Robot System (Medicaroid Inc., Kobe, Japan) comprises "a master console and three robotic arms equipped with a 10-mm, 30° videoscope and two 8-mm ports", with eight-axis arms and a docking-free architecture enabling compact port placement. In this study it was evaluated against conventional 5-mm laparoscopic instruments in a 1,400-mL transparent acrylic training box (Endowork Pro II) simulating the abdominal cavity of a 6-month-old infant, with suturing accuracy automatically quantified by the A-Lap Mini computer-assisted device across five scored components (maximum total 25).

## Design Implications

### Context
#### Requirements
- Requires the compact operative space configuration with two 8-mm ports and a 10-mm 30° videoscope as configured in the study
#### Constraints
- The simulation box cannot fully replicate the dynamic anatomy and tissue properties of actual pediatric abdominal cavities, particularly in neonates
- No comparison with other robotic systems such as da Vinci®, Versius®, or Senhance™ was included

### Target Learners
- Board-certified pediatric surgeons with minimal or no prior robotic experience

### Learning Goals
- Laparoscopic and robotic suturing and peg-transfer skills in confined pediatric-like operative spaces

### Claims
- [Hinotori Robotic Suturing Precision Infant Model](../claims/hinotori-robotic-suturing-precision-infant-model.md) [+M]
- [Hinotori Fewer Internal Collisions](../claims/hinotori-fewer-internal-collisions.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Simulated infant-abdomen practice** (practice): [Simulation](../elements/simulation.md). Perform robotic and conventional laparoscopic suturing and peg-transfer tasks in a training box simulating a 6-month-old infant's abdominal cavity.
2. **A-Lap Mini scoring** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Have suturing accuracy automatically quantified by the A-Lap Mini device across five scored components.

## Related Designs
- 

## Examples
-

## Key Sources
- Iwabuchi Serena, Okata Yuichi, Kameoka Yasuyuki, Miyauchi Harunori, Yoshimura Shohei, Komyo Yuki, Kajihara Keisuke, Nakai Yumiko, Bitoh Yuko. (2025). Initial adaptation and surgical performance of the hinotori™ robotic system among pediatric surgeons with minimal robotic exposure. Pediatric Surgery International. https://doi.org/10.1007/s00383-025-06212-6
