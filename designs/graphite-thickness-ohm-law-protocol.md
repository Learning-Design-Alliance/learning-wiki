---
type: design
id: graphite-thickness-ohm-law-protocol
title: Five-stage low-cost experimental protocol for measuring nanometer-scale graphite layer thickness
description: "The article describes a five-stage experimental activity: \"determinação da resistividade do grafite 6B; deposição de camada de grafite sobre papel vegetal; medição da largura média da camada de grafite; determinação d..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: paulo-henrique-eleuterio-falsetti-2025
    title: "Paulo Henrique Eleuterio Falsetti, André Coelho da Silva, Leonardo Geraldino da Silva, Douglas Mendes da Silva Del Duque, Murilo Antonio Menegati, Bruno Fernando Gianelli, Vagner Romito de Mendonça, Idelma Aparecida Alves Terra. (2025). ESTIMATION OF NANOMETER-THICKNESS LAYER OF 6B GRAPHITE: AN EXPERIMENTAL ACTIVITY TO STUDY OHM'S LAW IN HIGHER EDUCATION."
    author: Paulo Henrique Eleuterio Falsetti, André Coelho da Silva, Leonardo Geraldino da Silva, Douglas Mendes da Silva Del Duque, Murilo Antonio Menegati, Bruno Fernando Gianelli, Vagner Romito de Mendonça, Idelma Aparecida Alves Terra
---

# Five-stage low-cost experimental protocol for measuring nanometer-scale graphite layer thickness

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes a five-stage experimental activity: "determinação da resistividade do grafite 6B; deposição de camada de grafite sobre papel vegetal; medição da largura média da camada de grafite; determinação da espessura da camada de grafite depositada; e medição da espessura média da camada de grafite usando o SPM". It uses a 6B pencil, tracing paper, bench multimeters, a power supply, a digital caliper, ImageJ for width measurement from cellphone photos, least-squares linear fits, and optionally an SPM for validation. Fifty deposition strokes and 50 width measurements per 2-cm segment support the statistical treatment.

## Design Implications

### Context
#### Requirements
- A 6B graphite pencil, tracing paper, multimeters, a power supply and basic measurement tooling; 50 deposition strokes in a single direction; width measurements referenced to a caliper scale in ImageJ
#### Constraints
- The thickness value is an approximation, since "a camada de grafite não é perfeitamente lisa nem possui seção transversal retangular"; SPM validation requires access to a partner institution's microscope

### Target Learners
- Higher Education students in Electricity courses
- High School students (with adaptations)

### Learning Goals
- Understanding Ohm's Law
- Applying resistivity and geometric relations to a real measurement
- Experimental data analysis and uncertainty propagation

### Claims
- Ohm Law Graphite Thickness Agrees With Spm [+S]
- 6B Pencil Graphite Resistivity Higher Than Pure [+S]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Determine graphite resistivity** (characterize material): [Experimentation](../elements/experimentation.md). Learners determine the resistivity of 6B graphite using multimeters, a power supply and least-squares linear fits.
2. **Deposit graphite layer** (prepare sample): no wiki element named. Learners deposit a graphite layer on tracing paper with 50 strokes made in a single direction.
3. **Measure layer width** (collect measurements): no wiki element named. Learners measure the average width of the graphite layer in ImageJ from cellphone photos referenced to a caliper scale.
4. **Derive layer thickness** (compute thickness): [Data Analysis](../elements/data-analysis.md). Learners determine the thickness of the deposited graphite layer by applying resistivity and geometric relations to their measurements.
5. **Validate with SPM** (validate result): no wiki element named. Learners measure the average thickness of the graphite layer using an SPM to check the calculated value.

## Related Designs
- 

## Examples
-

## Key Sources
- Paulo Henrique Eleuterio Falsetti, André Coelho da Silva, Leonardo Geraldino da Silva, Douglas Mendes da Silva Del Duque, Murilo Antonio Menegati, Bruno Fernando Gianelli, Vagner Romito de Mendonça, Idelma Aparecida Alves Terra. (2025). ESTIMATION OF NANOMETER-THICKNESS LAYER OF 6B GRAPHITE: AN EXPERIMENTAL ACTIVITY TO STUDY OHM'S LAW IN HIGHER EDUCATION.
