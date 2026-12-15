---
type: design
id: ir-camera-co2-balloon-experiments
title: Air-versus-CO2 balloon infrared-camera experiments isolating gas absorption and emission
description: A pair of infrared-camera experiments with latex balloons, one filled with air and one with pure CO2, observed first cooler (in an ice bath) and then warmer than ambient temperature, so that emitted and absorbed radia...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: maron-valentin-2023
    resource: "https://www.edf.fr/groupe-edf/observatoire-international-climat-et-opinions-publiques/telechargements"
    title: "Maron Valentin, Dufresne Jean-Louis, Pélissier Lionel, Rabier Alain, Cochepin Medhi. (2023). Comprendre l'origine du réchauffement climatique : Comment construire le lien entre émissions de CO2 et température moyenne de la Terre ? https://www.edf.fr/groupe-edf/observatoire-international-climat-et-opinions-publiques/telechargements"
    author: Maron Valentin, Dufresne Jean-Louis, Pélissier Lionel, Rabier Alain, Cochepin Medhi
---

# Air-versus-CO2 balloon infrared-camera experiments isolating gas absorption and emission

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A pair of infrared-camera experiments with latex balloons, one filled with air and one with pure CO2, observed first cooler (in an ice bath) and then warmer than ambient temperature, so that emitted and absorbed radiation do not compensate. The article stresses that the comparison with the air balloon at the same temperature « permet de dissocier l'influence du CO2 de celle de la membrane du ballon », which can both reflect and absorb part of the infrared radiation, and that CO2 is as transparent as air in visible light.

## Design Implications

### Context
#### Requirements
- An infrared camera whose sensitivity range overlaps the CO2 absorption spectrum; the experiments were run with a camera lent by a physics laboratory.
#### Constraints
- Not possible with the most common school infrared cameras, whose spectral range (8–15 μm) is chosen so gas presence does not affect building-temperature readings; gas-detecting infrared cameras cost of the order of 50 000 €.

### Target Learners
- Lycée students (non-specialists)

### Learning Goals
- Mettre en évidence l'émission et l'absorption du rayonnement infrarouge par le CO2

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Two-balloon setup** (set up): [Experimentation](../elements/experimentation.md). Fill one latex balloon with air and one with pure CO2 for infrared-camera observation.
2. **Cold-stage viewing** (observe): [Experimentation](../elements/experimentation.md). Watch both balloons first below ambient temperature in an ice bath.
3. **Warm-stage viewing** (observe): [Experimentation](../elements/experimentation.md). Watch the balloons again above ambient temperature so emission and absorption show separately.
4. **Air-control comparison** (isolate): [Comparing Cases](../elements/comparing-cases.md). Compare the CO2 balloon with the air balloon at the same temperature to separate the gas effect from the membrane's.

## Related Designs
- [Ir Camera Co2 Radiative Balance Sequence](ir-camera-co2-radiative-balance-sequence.md)

## Examples
-

## Key Sources
- Maron Valentin, Dufresne Jean-Louis, Pélissier Lionel, Rabier Alain, Cochepin Medhi. (2023). Comprendre l'origine du réchauffement climatique : Comment construire le lien entre émissions de CO2 et température moyenne de la Terre ? https://www.edf.fr/groupe-edf/observatoire-international-climat-et-opinions-publiques/telechargements
