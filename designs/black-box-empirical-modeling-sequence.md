---
type: design
id: black-box-empirical-modeling-sequence
title: "Black-box data-driven modeling sequence: construct, test, then interpret an empirical model before theory is introduced"
description: This lesson-level pattern postpones the thermodynamic description while students construct an empirical model from their own data.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: kazumasa-kushida-2026
    title: "Kazumasa Kushida, Tomohiro Oda, and Koji Yamaguchi. (2026). Data-driven modeling in the introductory physics laboratory: Scaling analysis and data collapse in the specific heat of water experiment."
    author: Kazumasa Kushida, Tomohiro Oda, and Koji Yamaguchi
---

# Black-box data-driven modeling sequence: construct, test, then interpret an empirical model before theory is introduced

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
This lesson-level pattern postpones the thermodynamic description while students construct an empirical model from their own data. Students treat the system as a black box, infer relationships among heating time, power, water mass, and temperature rise, and rescale until the data collapse; only after the model is constructed and tested is theory introduced. The article states that "This black -box framing should not be interpreted as unguided discovery" — students receive structured guidance on apparatus, data recording, condition selection, and analysis, with instructor-mediated discussion supporting interpretation. The sequence supports three successive tasks: empirical model construction, thermodynamic interpretation, and separation of component contributions.

## Design Implications

### Context
#### Requirements
- Structured experimental and analytical guidance outlining the sequence of measurements, graphing, and rescaling
- Instructor-mediated questioning responsive to students' evolving interpretations
- Additional experimental conditions not used in model construction for a predictive test
#### Constraints
- The article notes the approach was implemented with water masses from 170 to 240 g and heater powers from 9 to 25 W, limited by immersion requirements
- No controlled assessment of student learning outcomes was provided

### Target Learners
- undergraduate students in an introductory physics laboratory course, working in groups of two or three

### Learning Goals
- constructing and evaluating empirical models from experimental data
- identifying relevant variables and judging the domain of validity of relationships
- connecting empirical models to thermodynamic theory

### Claims
- Data Collapse Specific Heat Water [+M]
- Predictive Test Empirical Model [+M]
- Gamma Combined Water Calorimeter Response [+M]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): running the construct–test–revise modeling arc in an empirical, black-box setting: students build a model from their own data, use it to predict outcomes for new experimental conditions, and compare predictions against measurements until the data collapse, with theory introduced only after the model is validated

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Black-box model construction** (construct model): [Guided Discovery](../elements/guided-discovery.md). Students treat the apparatus as a black box and infer relationships among heating time, power, water mass, and temperature rise from their own data, with structured guidance.
2. **Rescale to data collapse** (transform data): [Data Analysis](../elements/data-analysis.md). Students rescale their variables and graphs until the data collapse onto a common relationship.
3. **Predictive test** (test model): [Hypothesis Testing](../elements/hypothesis-testing.md). Students confront additional experimental conditions not used in model construction as a predictive test of their empirical model.
4. **Thermodynamic interpretation** (introduce theory): no wiki element named. Thermodynamic theory is introduced only after the model is built and tested, with instructor-mediated discussion supporting interpretation.
5. **Separating component contributions** (refine model): no wiki element named. Students decompose their empirical model to separate the component contributions.

## Related Designs
- 

## Examples
-

## Key Sources
- Kazumasa Kushida, Tomohiro Oda, and Koji Yamaguchi. (2026). Data-driven modeling in the introductory physics laboratory: Scaling analysis and data collapse in the specific heat of water experiment.
