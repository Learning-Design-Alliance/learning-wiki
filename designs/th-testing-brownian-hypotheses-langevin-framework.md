---
type: design
id: th-testing-brownian-hypotheses-langevin-framework
title: Testing Brownian-motion hypotheses through the Langevin framework, from Brownian motion to inertial confined dynamics
description: "The article organizes stochastic-trajectory analysis around Langevin dynamics and its limiting regimes: the overdamped Brownian regime, where \"inertia is negligible compared to friction\" and the random force is Gaussi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: brigante-2023
    resource: "https://arxiv.org/abs/2312.01208"
    title: "Brigante, A. M., Révora, C., Volonnino, G. F., Perez, M. D., Pasquini, G., and Capeluto, M. G. (2023). Experimentation on stochastic trajectories: from Brownian motion to inertial confined dynamics. American Journal of Physics (accepted). https://arxiv.org/abs/2312.01208"
    author: Brigante, A. M., Révora, C., Volonnino, G. F., Perez, M. D., Pasquini, G., and Capeluto, M. G
---

# Testing Brownian-motion hypotheses through the Langevin framework, from Brownian motion to inertial confined dynamics

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article organizes stochastic-trajectory analysis around Langevin dynamics and its limiting regimes: the overdamped Brownian regime, where "inertia is negligible compared to friction" and the random force is Gaussian and uncorrelated, and an inertial confined regime modeled by adding a harmonic restoring force to the Langevin equation. The experiment is deliberately designed so that "students will be prompted to test each hypothesis against their findings", moving from ideal Brownian motion to inertial confined dynamics through data analysis.

## Design Implications

### Context
#### Requirements
- Students at this level are expected to have a solid foundation in mechanics and thermodynamics, along with some basic concepts of statistics.
#### Constraints
- The harmonic potential is not a very good representation of the real confinement potential in the large time scale; higher terms in the potential approximation should be included.
- Due to limitations imposed by temporal and spatial sampling, experimental PSD results cannot be fitted directly by the model expression.

### Target Learners
- advanced undergraduate physics students

### Learning Goals
- understanding Langevin dynamics and Brownian motion
- acquiring statistical methods applicable where stochastic processes emerge
- conceptualizing out-of-equilibrium phenomena through experimentation

### Claims
- Cl Subdiffusive Variance Beyond Two Seconds [+M]
- Cl Reynolds Number 25 Inertia Non Negligible [+M]
- Cl Psd Overdamped Agreement Corner Frequencies [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Langevin framing** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). Organize stochastic-trajectory analysis around Langevin dynamics and its limiting regimes.
2. **Overdamped Brownian regime** (test): [Hypothesis Testing](../elements/hypothesis-testing.md). Test each ideal-Brownian-motion hypothesis against their trajectory findings.
3. **Trajectory data analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Carry the movement between regimes through analysis of the stochastic-trajectory data.
4. **Inertial confined regime** (extend): [Model Revision](../elements/model-revision.md). Extend the Langevin model with a harmonic restoring force to capture confinement.

## Related Designs
- 

## Examples
-

## Key Sources
- Brigante, A. M., Révora, C., Volonnino, G. F., Perez, M. D., Pasquini, G., and Capeluto, M. G. (2023). Experimentation on stochastic trajectories: from Brownian motion to inertial confined dynamics. American Journal of Physics (accepted). https://arxiv.org/abs/2312.01208
