---
type: design
id: without-with-entanglement-correlation-symbol-contrast
title: Two-phase without/with-entanglement runs contrasted by a cross-correlation symbol analysis that makes entanglement operationally detectable
description: A lesson-level design that runs two sequential measurement sets — particles not entangled, then entangled at the source — and has the audience compare cross-correlation symbols assigned to joint outcomes.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: maría-josé-carreño-2018
    resource: "http://fherreralab.com/resources"
    title: "María José Carreño, Jonathan Sepúlveda, Silvia Tecpan, Carla Hernández, Felipe Herrera. (2018). An Instrument-Free Demonstration of Quantum Key Distribution for High-School Students. http://fherreralab.com/resources"
    author: María José Carreño, Jonathan Sepúlveda, Silvia Tecpan, Carla Hernández, Felipe Herrera
---

# Two-phase without/with-entanglement runs contrasted by a cross-correlation symbol analysis that makes entanglement operationally detectable

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A lesson-level design that runs two sequential measurement sets — particles not entangled, then entangled at the source — and has the audience compare cross-correlation symbols assigned to joint outcomes. "By construction of the demonstration, the correlation analysis of the experiment with entanglement gives the same symbol (triangle) for all experimental runs," whereas without entanglement both correlation symbols can occur, so a uniform symbol column operationally signals entanglement.

## Design Implications

### Context
#### Requirements
- "Each experimental run is then repeated at least five times" in each set
- Volunteers A and B are blindfolded and "the Instructor also asks the audience beforehand to remain silent during the experimental run."
#### Constraints
- If after five repetitions the without-entanglement table matches the expected entanglement pattern, instructors "carry out further repetitions of the experiment without entanglement, until the corresponding data table has at least one row with the same color (spin projection) for Alice and Bob."

### Target Learners
- 9th-grade Chilean high-school students
- high-school students in other contexts

### Learning Goals
- distinguishing entangled from non-entangled particle pairs via correlation analysis
- understanding the role of statistics in Bell tests

### Claims
- 

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): having blindfolded volunteers enact Alice and Bob generating joint measurement outcomes under without/with-entanglement rules, then tabulating the runs and comparing cross-correlation symbols so the uniform symbol column operationally maps onto entanglement

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Blindfold setup** (prepare): no wiki element named. Blindfold volunteers A and B and silence the audience so joint outcomes are the only evidence available.
2. **Without-entanglement runs** (measure): [Experimentation](../elements/experimentation.md). Run the non-entangled measurement set at least five times, recording each joint outcome in a data table.
3. **Extend until contrast is guaranteed** (verify): [Experimentation](../elements/experimentation.md). If the without-entanglement table mimics the entanglement pattern, keep running until at least one row shows the same color for Alice and Bob.
4. **With-entanglement runs** (measure): [Experimentation](../elements/experimentation.md). Run the second measurement set with particles entangled at the source, again repeated at least five times.
5. **Correlation symbol analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Assign cross-correlation symbols to the joint outcomes in each table and inspect the resulting symbol columns.
6. **Contrast the two tables** (compare): [Comparing Cases](../elements/comparing-cases.md). Set the mixed-symbol without-entanglement column beside the all-triangle with-entanglement column to see what differs.
7. **Operational conclusion** (conclude): no wiki element named. Read a uniform symbol column as the observable signature that distinguishes the entangled source from the non-entangled one.

## Related Designs
- 

## Examples
-

## Key Sources
- María José Carreño, Jonathan Sepúlveda, Silvia Tecpan, Carla Hernández, Felipe Herrera. (2018). An Instrument-Free Demonstration of Quantum Key Distribution for High-School Students. http://fherreralab.com/resources
