---
type: design
id: kibana-2d-dashboard-comparison-condition
title: Kibana 2D dashboard as the on-screen comparison condition
description: "Kibana serves as the traditional 2D comparison condition: \"a computer with a web browser displaying a K IBANA dashboard that includes var ious panels for visualizing repository metrics\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: dario-di-dario-2024
    resource: "https://arxiv.org/abs/2412.16061"
    title: "Dario Di Dario, Stefano Lambiase, Fabio Palomba, Carmine Gravino. (2024). On the Impact of 3D Visualization of Repository Metrics in Software Engineering Education. arXiv. https://arxiv.org/abs/2412.16061"
    author: Dario Di Dario, Stefano Lambiase, Fabio Palomba, Carmine Gravino
---

# Kibana 2D dashboard as the on-screen comparison condition

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Kibana serves as the traditional 2D comparison condition: "a computer with a web browser displaying a K IBANA dashboard that includes var ious panels for visualizing repository metrics". In the planned experiment it shows the same CHAOSS and OpenShift repository metrics as the VR condition, at the same five aggregation levels, so that accuracy, efficiency, learning outcome, and experience can be compared across modalities.

## Design Implications

### Context
#### Requirements
- A standard computer with web browser; familiarity with Kibana is treated as a confounding variable assessed by self-report
#### Constraints
- 

### Target Learners
- university software engineering students

### Learning Goals
- software process comprehension and repository-metric analysis tasks

### Claims

- [Prior study: VR metric visualization yielded accuracy comparable to 2D dashboards with an edge on intricate tasks (as reported by the article, citing Moreno-Lumbreras et al.)](../claims/prior-vr-comparable-accuracy-intricate-task-advantage.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Dashboard orientation** (present metrics): no wiki element named. View panels visualizing CHAOSS and OpenShift repository metrics on a standard computer with a web browser.
2. **Metric analysis** (practice analysis): [Data Analysis](../elements/data-analysis.md). Carry out software process comprehension and repository-metric analysis across the same five aggregation levels as the VR condition.
3. **Performance measurement** (assess outcomes): [Assess performance](../elements/assess-performance.md). Complete tasks so accuracy, efficiency, learning outcome, and experience can be measured against the VR condition.

## Related Designs
- 

## Examples
-

## Key Sources
- Dario Di Dario, Stefano Lambiase, Fabio Palomba, Carmine Gravino. (2024). On the Impact of 3D Visualization of Repository Metrics in Software Engineering Education. arXiv. https://arxiv.org/abs/2412.16061
