---
type: design
id: quantum-picturalism-string-diagram-framework
title: "Quantum Picturalism: string-diagram languages (ZX-calculus) as a mathematically rigorous, visually intuitive framework for quantum theory"
description: Quantum Picturalism (QP) is a framework for studying, teaching and practising quantum theory through diagrammatic languages.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: selma-dundar-coecke-2023
    resource: "https://arxiv.org/abs/2312.03653"
    title: "Selma D¨undar-Coecke, Lia Yeh, Caterina Puca, Sieglinde M.-L. Pfaendler, Muhammad Hamza Waseem, Thomas Cervoni, Aleks Kissinger, Stefano Gogioso, Bob Coecke. (2023). Quantum Picturalism: Learning Quantum Theory in High School. https://arxiv.org/abs/2312.03653"
    author: Selma D¨undar-Coecke, Lia Yeh, Caterina Puca, Sieglinde M.-L. Pfaendler, Muhammad Hamza Waseem, Thomas Cervoni, Aleks Kissinger, Stefano Gogioso, Bob Coecke
---

# Quantum Picturalism: string-diagram languages (ZX-calculus) as a mathematically rigorous, visually intuitive framework for quantum theory

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Quantum Picturalism (QP) is a framework for studying, teaching and practising quantum theory through diagrammatic languages. The article states that "QP effects a paradigm shift in how quantum physics is understood and practiced using visually intuitive but mathematically rigorous diagrams, called string diagrams." Its oldest widely adopted language is the ZX-calculus, whose red and green "spiders" with phase angles and wires form the basic building blocks; calculations proceed by graphical substitution rules that preserve meaning. The article claims the rule set is complete, i.e. "suffices to make the ZX-calculus as expressive as the Hilbert space formalism for qubits", so QP can serve as a self-contained descriptive and computational language without linear-algebra prerequisites.

## Design Implications

### Context
#### Requirements
- Learners need instruction in the diagrammatic substitution rules (fusion, leg chopping, square popping, identity) and the spider/wire/phase vocabulary, delivered via the course episodes and tutorial book.
#### Constraints
- The article notes completeness is stated for qubits and, via cited work, for arbitrary finite dimension; the educational benefit claims are anticipated and not yet empirically demonstrated in this paper.

### Target Learners
- high-school students aged 16 to 19 without prior quantum physics or advanced mathematics background

### Learning Goals
- conceptual understanding of quantum theory and quantum computing
- diagrammatic reasoning and calculation of quantum protocols such as teleportation

### Claims
- Qp Teleportation Proof Reveals Shared Building Blocks [+M]
- [Qp Visual Approach Lowers Technical Barrier](../claims/qp-visual-approach-lowers-technical-barrier.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Learn the diagram language** (instruction): [Provide guidance](../elements/provide-guidance.md). Learners are taught the diagrammatic substitution rules and the spider/wire/phase vocabulary via the course episodes and tutorial book.
2. **Calculate quantum protocols** (application): [Representational Drawing](../elements/representational-drawing.md). Learners use diagrammatic reasoning and graphical substitution to calculate quantum protocols such as teleportation.

## Related Designs
- 

## Examples
-

## Key Sources
- Selma D¨undar-Coecke, Lia Yeh, Caterina Puca, Sieglinde M.-L. Pfaendler, Muhammad Hamza Waseem, Thomas Cervoni, Aleks Kissinger, Stefano Gogioso, Bob Coecke. (2023). Quantum Picturalism: Learning Quantum Theory in High School. https://arxiv.org/abs/2312.03653
