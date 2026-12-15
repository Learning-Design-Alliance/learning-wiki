---
type: design
id: microboone-undergraduate-teaching-laboratory-experiment
title: MicroBooNE sterile-neutrino undergraduate teaching laboratory experiment
description: "A third-year undergraduate laboratory project, \"Study of muon-neutrino oscillations at the MicroBooNE experiment\", in which student pairs work two days per week over an eight-week period with a reduced-scale version o..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: waiton-2025
    resource: "https://arxiv.org/abs/2509.18859"
    title: "Waiton, J., Bateman, J., Evans, J. J., Finnerud, O. G., Gramellini, E., Guenette, R., Guzowski, P., Kedziora, A., Söldner-Rembold, S. (2025). A sterile-neutrino search using data from the MicroBooNE liquid-argon time projection chamber performed in an undergraduate teaching laboratory. https://arxiv.org/abs/2509.18859"
    author: Waiton, J., Bateman, J., Evans, J. J., Finnerud, O. G., Gramellini, E., Guenette, R., Guzowski, P., Kedziora, A., Söldner-Rembold, S
---

# MicroBooNE sterile-neutrino undergraduate teaching laboratory experiment

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A third-year undergraduate laboratory project, "Study of muon-neutrino oscillations at the MicroBooNE experiment", in which student pairs work two days per week over an eight-week period with a reduced-scale version of real MicroBooNE data and simulation. Students derive neutrino oscillation theory, build Python event selections and optional machine-learning classifiers, apply oscillation weights and chi-squared hypothesis tests, and visualise results for demonstrators. The article notes "A significant advantage of this student project is its ease of implementation at low cost, requiring only a PC and the capacity to develop and run Python code."

## Design Implications

### Context
#### Requirements
- A reasonable level of Python knowledge, including installing and using packages such as pandas and numpy, plus troubleshooting ability
- 1 GB of storage space and a minimum of 8 GB of memory recommended for running the laboratory comfortably
- Support from laboratory demonstrators; at Manchester five pairs of students were supported by a rotating team of three demonstrators
#### Constraints
- The dataset provided to students is reduced in scale relative to the collaboration's data
- A full treatment of MicroBooNE's systematic uncertainties lies beyond the scope of the exercise; a fixed 15% relative uncertainty is applied as an approximation

### Target Learners
- third-year undergraduate physics students in mandatory laboratory courses (Bachelor's and Master's)

### Learning Goals
- understanding neutrino oscillation theory
- statistical hypothesis testing and confidence levels
- event selection and machine-learning classification
- data visualisation and research-style analysis practices

### Claims
- [Students Achieve 80 Efficiency 85 Purity Sequential Selection](../claims/students-achieve-80-efficiency-85-purity-sequential-selection.md) [+M]
- [Student Ml No Significant Improvement Over Sequential Selection](../claims/student-ml-no-significant-improvement-over-sequential-selection.md) [+M]
- Toy Analysis Limited Sensitivity Lsnd Miniboone [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Derive oscillation theory** (grounding): no wiki element named. Derive the neutrino oscillation theory that the analysis rests on.
2. **Build event selections** (selecting): [Data Analysis](../elements/data-analysis.md). Build Python event selections and optional machine-learning classifiers on the reduced-scale MicroBooNE data.
3. **Test hypotheses** (testing): [Hypothesis Testing](../elements/hypothesis-testing.md). Apply oscillation weights and run chi-squared hypothesis tests against the data.
4. **Visualise results** (presenting): [Creating Visual Representations](../elements/creating-visual-representations.md). Visualise the analysis results and show them to demonstrators.

## Related Designs
- 

## Examples
-

## Key Sources
- Waiton, J., Bateman, J., Evans, J. J., Finnerud, O. G., Gramellini, E., Guenette, R., Guzowski, P., Kedziora, A., Söldner-Rembold, S. (2025). A sterile-neutrino search using data from the MicroBooNE liquid-argon time projection chamber performed in an undergraduate teaching laboratory. https://arxiv.org/abs/2509.18859
