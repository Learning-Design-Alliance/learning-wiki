---
type: design
id: oqtant-two-structured-activities
title: Two structured Jupyter-notebook activities on ultracold atoms and BEC creation designed for upper-division courses
description: The authors developed a sequence of two activities, each taking students two to three hours plus roughly half an hour of preparation, structured as Jupyter notebooks in which students submit runs to Oqtant, analyze re...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: victoria-borish-and-h-j-lewandowski-2025
    resource: "https://arxiv.org/abs/2502.00613"
    title: "Victoria Borish and H. J. Lewandowski. (2025). Affordances and Challenges of Incorporating a Remote, Cloud-accessible Quantum Experiment into Undergraduate Courses. arXiv:2502.00613. https://arxiv.org/abs/2502.00613"
    author: Victoria Borish and H. J. Lewandowski
---

# Two structured Jupyter-notebook activities on ultracold atoms and BEC creation designed for upper-division courses

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The authors developed a sequence of two activities, each taking students two to three hours plus roughly half an hour of preparation, structured as Jupyter notebooks in which students submit runs to Oqtant, analyze returned data, and answer reflection questions. The article reports that "Each of the activities and preparation activities included explicit learning goals, so the students would know what they were expected to learn from the activities." Activity 1 covers absorption imaging and extracting atom number and temperature; Activity 2 covers BEC creation, bimodal fits, critical temperature, and aspect-ratio comparisons.

## Design Implications

### Context
#### Requirements
- Students need basic Python programming knowledge including generating basic plotting commands, using for loops, and slightly adjusting already-written code
#### Constraints
- The activities were designed assuming minimal student prior knowledge of BECs but were somewhat structured due to the complexity of Oqtant

### Target Learners
- upper-division undergraduate physics students in quantum mechanics or beyond-first-year lab courses

### Learning Goals
- analyzing absorption-imaging data
- understanding BEC formation and quantum behavior

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prepare** (Orient): no wiki element named. Complete a short preparation activity that states the explicit learning goals before each notebook activity.
2. **Run the experiment** (Experiment): [Experimentation](../elements/experimentation.md). Submit runs to Oqtant from the Jupyter notebook to produce ultracold-atom data.
3. **Analyze Activity 1 data** (Analyze): [Data Analysis](../elements/data-analysis.md). Analyze returned absorption-imaging data to extract atom number and temperature.
4. **Analyze Activity 2 data** (Analyze): [Data Analysis](../elements/data-analysis.md). Analyze the created condensate via bimodal fits, critical temperature, and aspect-ratio comparisons.
5. **Reflect** (Reflect): no wiki element named. Answer the reflection questions that close out each notebook activity.

## Related Designs
- 

## Examples
-

## Key Sources
- Victoria Borish and H. J. Lewandowski. (2025). Affordances and Challenges of Incorporating a Remote, Cloud-accessible Quantum Experiment into Undergraduate Courses. arXiv:2502.00613. https://arxiv.org/abs/2502.00613
