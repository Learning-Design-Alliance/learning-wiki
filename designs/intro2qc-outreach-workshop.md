---
type: design
id: intro2qc-outreach-workshop
title: Intro2QC single-session outreach workshop for high school STEM students
description: "Intro2QC is a single-session outreach workshop for high school STEM students in Grades 9-12, comprising \"three (3) parts with a total time of 80 to 90 minutes\": an analogy-based introduction to computational hardness,..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: jaimie-a-greasley-and-thomas-e-baker-2026
    resource: "https://arxiv.org/abs/2607.27519"
    title: "Jaimie A. Greasley and Thomas E. Baker (2026). Intro2QC: An Approachable Introduction to Quantum Computing for STEM Education in High Schools. arXiv. https://arxiv.org/abs/2607.27519"
    author: Jaimie A. Greasley and Thomas E. Baker
---

# Intro2QC single-session outreach workshop for high school STEM students

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Intro2QC is a single-session outreach workshop for high school STEM students in Grades 9-12, comprising "three (3) parts with a total time of 80 to 90 minutes": an analogy-based introduction to computational hardness, quantum concepts via demos and discussion, and an online Qiskit programming tutorial. It was "delivered to approximately 160 students in multiple school groups from Grades 9-12 in British Columbia Canada" during the International Year of Quantum Science and Technology.

## Design Implications

### Context
#### Requirements
- Access to a central projector, screen or another central display for the first two segments
- Students need access to contemporary computing devices and the internet for the programming portion
#### Constraints
- No hard pre-requisites for students, though familiarity with terms like bits and binary code is assumed for grades 9-12; basic programming skills beneficial but not asked for
- The workshop may be also be shortened to a 50-minute session, condensing the first two segments into a 20-minute introduction

### Target Learners
- high school STEM students in Grades 9-12

### Learning Goals
- rouse curiosity in quantum science and quantum computing
- introduce a conceptual basis for quantum physics including superposition, interference and entanglement
- apply quantum ideas in a practical programming tutorial

### Claims

- [Intro2Qc Positive Informal Feedback](../claims/intro2qc-positive-informal-feedback.md) [+W]
- [In the Intro2QC programming tutorial, students implementing Hadamard gates on each qubit of an N-qubit circuit observe measurement outputs forming a fairly uniform distribution of all 2N classical bitstrings](../claims/hadamard-uniform-bitstring-distribution.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Analogy introduction** (motivates): [Gain attention](../elements/gain-attention.md). Introduces computational hardness through an everyday analogy to rouse curiosity before quantum content.
2. **Quantum concepts** (teaches concepts): [Demonstration](../elements/demonstration.md). Builds a conceptual basis in superposition, interference and entanglement through demos and discussion.
3. **Qiskit tutorial** (applies): [Guided Practice](../elements/guided-practice.md). Has students apply the quantum ideas hands-on in an online Qiskit programming tutorial.

## Related Designs

- [Motivation-first three-part workshop sequence: everyday analogy, quantum concepts via demos, then programming](motivation-first-three-part-workshop-sequence.md)

## Examples
-

## Key Sources
- Jaimie A. Greasley and Thomas E. Baker (2026). Intro2QC: An Approachable Introduction to Quantum Computing for STEM Education in High Schools. arXiv. https://arxiv.org/abs/2607.27519
