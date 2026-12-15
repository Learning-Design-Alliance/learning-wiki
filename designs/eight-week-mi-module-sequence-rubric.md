---
type: design
id: eight-week-mi-module-sequence-rubric
title: Eight-week MI module sequence with assignments and compact assessment rubric
description: "The paper provides reusable curriculum artifacts: an eight-week module sequence aligned to the materials discovery workflow, three assignments (descriptor benchmarking, leakage and dataset-shift diagnosis, uncertainty..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: dongming-mei-2026
    resource: "https://arxiv.org/abs/2605.09624"
    title: "Dongming Mei, Katherine Moore, and Ben Sayler. (2026). Preparing Students for AI-Powered Materials Discovery: A Workflow-Aligned Framework for AI Literacy, Equity, and Scientific Judgment. https://arxiv.org/abs/2605.09624"
    author: Dongming Mei, Katherine Moore, and Ben Sayler
---

# Eight-week MI module sequence with assignments and compact assessment rubric

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The paper provides reusable curriculum artifacts: an eight-week module sequence aligned to the materials discovery workflow, three assignments (descriptor benchmarking, leakage and dataset-shift diagnosis, uncertainty-aware active learning), and a compact 0-2 scale rubric. The rubric translates 'workflow-aligned AI literacy for materials discovery' into observable performance indicators across seven competencies from data provenance to ethics and equity awareness.

## Design Implications

### Context
#### Requirements
- Deployable within existing materials science curricula as an upper-division elective module, graduate mini-course, workshop, bootcamp sequence, or cross-institution short course
#### Constraints
- Adaptable to local constraints such as credit hours, computing access, student preparation, and available datasets; assignments use public datasets such as Materials Project-derived datasets or OQMD subsets

### Target Learners
- upper-division undergraduates
- graduate students
- workshop and bootcamp participants

### Learning Goals
- documenting data provenance
- justifying representations
- evaluating model validity
- interpreting uncertainty
- connecting AI outputs to scientific judgment

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Descriptor benchmarking** (benchmark representations): no wiki element named. Complete the first assignment, benchmarking descriptors to justify material representations.
2. **Leakage and dataset-shift diagnosis** (diagnose data validity): [Data Analysis](../elements/data-analysis.md). Work the second assignment, diagnosing leakage and dataset shift in public materials datasets.
3. **Uncertainty-aware active learning** (apply uncertainty): [Decision-Making](../elements/decision-making.md). Carry out the third assignment, using uncertainty to guide active learning choices.
4. **Rubric-based assessment** (assess competencies): no wiki element named. Have performance scored on the compact 0-2 rubric across seven competencies.

## Principles Applied
- [Competency-Based Assessment](../principles/competency-based-assessment.md)

## Related Designs

- [Pair-based, discovery-oriented LLM analysis activity following an eight-week disciplinary module](pair-based-discovery-llm-analysis-activity.md)
- [Short online cross-disciplinary mini-course of themed modeling assignments for building systems thinking](cross-disciplinary-online-modeling-assignment-sequence.md)
- [SPICE curriculum formative assessments: Rules Task, Debugging Task, and Engineering Task with cross-domain rubrics](spice-formative-assessments-rules-debugging-engineering.md)

## Examples
-

## Key Sources
- Dongming Mei, Katherine Moore, and Ben Sayler. (2026). Preparing Students for AI-Powered Materials Discovery: A Workflow-Aligned Framework for AI Literacy, Equity, and Scientific Judgment. https://arxiv.org/abs/2605.09624
