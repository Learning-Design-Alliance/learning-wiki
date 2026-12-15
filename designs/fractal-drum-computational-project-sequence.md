---
type: design
id: fractal-drum-computational-project-sequence
title: Fractal drum project as a structured computational modeling exercise sequence
description: "The project is organized as a sequence of computational tasks: constructing the fractal boundary, discretizing the domain so all corners fall on the lattice, classifying lattice points, assembling the sparse coefficie..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: veronica-p-simonsen-2023
    resource: "https://arxiv.org/abs/2309.13613"
    title: "Veronica P. Simonsen, Nathan Hale, and Ingve Simonsen. (2023). Eigenmodes of fractal drums: A numerical student experiment. https://arxiv.org/abs/2309.13613"
    author: Veronica P. Simonsen, Nathan Hale, and Ingve Simonsen
---

# Fractal drum project as a structured computational modeling exercise sequence

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The project is organized as a sequence of computational tasks: constructing the fractal boundary, discretizing the domain so all corners fall on the lattice, classifying lattice points, assembling the sparse coefficient matrix, solving the eigensystem, and mapping eigenvectors back onto the lattice for visualization. The article states "The numerical experiment allows students to construct a fractal drum, calculate its eigenmodes, and visualize the vibrational modes. The students can change boundary conditions, vary certain dimensions, and observe the results." This gives students agency to explore variations after the core pipeline is built.

## Design Implications

### Context
#### Requirements
- Students must master mapping an unorganized portion of a matrix of unknowns into a vector and defining the associated sparse coefficient matrix
- Every portion of the code must be optimized to yield a solution within a realistic time span because the coefficient matrix is very large
#### Constraints
- The assignment is designed for integration into a computational physics class; the article does not claim transfer to other course formats

### Target Learners
- undergraduate physics students in introductory or upper-level courses

### Learning Goals
- eigenvalue problems larger than typically encountered in studies
- numerical modeling of physical systems
- visualization of computed modes

### Claims
- Square Koch Fractal Drum Numerical Experiment [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Construct fractal boundary** (build geometry): no wiki element named. Students construct the fractal drum boundary that defines the domain.
2. **Discretize the domain** (lattice setup): no wiki element named. Students discretize the domain so all corners fall on the lattice.
3. **Classify lattice points** (classify points): no wiki element named. Students classify the lattice points of the discretized domain.
4. **Assemble coefficient matrix** (assemble matrix): no wiki element named. Students assemble the sparse coefficient matrix, optimized to run within a realistic time span.
5. **Solve the eigensystem** (solve eigensystem): no wiki element named. Students solve the eigensystem to calculate the drum's eigenmodes.
6. **Visualize vibrational modes** (visualize modes): no wiki element named. Students map eigenvectors back onto the lattice to visualize the vibrational modes.
7. **Explore variations** (explore variations): [Experimentation](../elements/experimentation.md). Students change boundary conditions, vary certain dimensions, and observe the results.

## Related Designs
- 

## Examples
-

## Key Sources
- Veronica P. Simonsen, Nathan Hale, and Ingve Simonsen. (2023). Eigenmodes of fractal drums: A numerical student experiment. https://arxiv.org/abs/2309.13613
