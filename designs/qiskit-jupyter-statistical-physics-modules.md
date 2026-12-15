---
type: design
id: qiskit-jupyter-statistical-physics-modules
title: Qiskit/Jupyter notebook modules for the quantum random walk and the Ising model
description: Two classroom-ready modules implemented in Qiskit within Jupyter notebooks, released as a GitHub repository, covering a quantum random walk (Hadamard coin, shift operator, binary position register, ancilla register fo...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: zihan-li-2025
    resource: "https://arxiv.org/abs/2511.03696"
    title: "Zihan Li, Dan A. Mazilu, Irina Mazilu. (2025). Introducing Quantum Computing into Statistical Physics: Random Walks and the Ising Model with Qiskit. https://arxiv.org/abs/2511.03696"
    author: Zihan Li, Dan A. Mazilu, Irina Mazilu
---

# Qiskit/Jupyter notebook modules for the quantum random walk and the Ising model

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Two classroom-ready modules implemented in Qiskit within Jupyter notebooks, released as a GitHub repository, covering a quantum random walk (Hadamard coin, shift operator, binary position register, ancilla register for conditional updates) and a quantum-circuit Ising model (1D and layered 2D). The notebooks are described as "essential pedagogical tools for instructors and students alike, and are not merely supplementary appendices". Students run circuits on the Aer simulator, collect outcome statistics, and compare classical and quantum histograms.

## Design Implications

### Context
#### Requirements
- Students need basic knowledge of quantum mechanics and Python programming
#### Constraints
- Full finite-temperature Metropolis dynamics are not implemented; the quantum Ising activity is a zero-temperature spin-flip protocol

### Target Learners
- undergraduate physics students

### Learning Goals
- understanding superposition, interference, and statistical distributions
- hands-on experience with quantum circuits, simulation, and analysis

### Claims
- Quantum Walk Ballistic Double Peaked Distribution [+M]
- Quantum Circuit Zero Temperature Ising Metropolis Like [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Quantum random walk module** (build circuits): no wiki element named. Works through the walk notebook covering the Hadamard coin, shift operator, and position/ancilla registers.
2. **Ising model module** (build circuits): no wiki element named. Works through the quantum-circuit Ising notebook with its zero-temperature spin-flip protocol in 1D and layered 2D.
3. **Simulate** (run): [Simulation](../elements/simulation.md). Executes the built circuits on the Aer simulator.
4. **Collect statistics** (gather data): [Data Analysis](../elements/data-analysis.md). Gathers outcome statistics from the simulated circuit runs.
5. **Compare histograms** (compare): [Comparing Cases](../elements/comparing-cases.md). Compares the classical and quantum outcome histograms to see interference effects.

## Related Designs
- 

## Examples
-

## Key Sources
- Zihan Li, Dan A. Mazilu, Irina Mazilu. (2025). Introducing Quantum Computing into Statistical Physics: Random Walks and the Ising Model with Qiskit. https://arxiv.org/abs/2511.03696
