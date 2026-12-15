---
type: design
id: three-tier-rti-model-swedish-context
title: Three-tier Response to Intervention (RtI) framework for identifying and supporting struggling readers
description: The study implemented a full-scale three-tier Response to Intervention framework in a Swedish primary school, in which support intensifies across tiers.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
sources:
  - id: camilla-nilvius-2022
    resource: "https://doi.org/10.1007/s11145-021-10237-3"
    title: "Camilla Nilvius, Idor Svensson. (2022). Efficacy evaluation of a full-scale response to intervention program for enhancing student reading abilities in a Swedish school context. Reading and Writing. https://doi.org/10.1007/s11145-021-10237-3"
    author: Camilla Nilvius, Idor Svensson
---

# Three-tier Response to Intervention (RtI) framework for identifying and supporting struggling readers

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The study implemented a full-scale three-tier Response to Intervention framework in a Swedish primary school, in which support intensifies across tiers. In Tier 1, 'evidence-based classroom instruction is provided to all students, and screening measures are used to monitor student development closely'; students who do not respond receive Tier 2 small-group interventions, then Tier 3 individualized one-to-one instruction.

## Design Implications

### Context
#### Requirements
- Monitoring student development is essential throughout the application of the whole model; movement between tiers is decided from cutoff values (below the 30th percentile in decoding, stanine 3 in reading comprehension).
#### Constraints
- Tier 2 and 3 interventions are delivered in addition to the general curriculum, not as replacements.

### Target Learners
- grade 2 primary school students, including struggling readers

### Learning Goals
- word decoding
- reading comprehension

### Claims
- [Fewer Rti Students Below Cutoff Followup](../claims/fewer-rti-students-below-cutoff-followup.md) [+W]

## Patterns Used
- [Multi-Tier Prevention with Progress Monitoring](../patterns/multi-tier-prevention-with-progress-monitoring.md): running the full tiered prevention sequence — universal screening, evidence-based core instruction, scheduled progress monitoring with cutoff decision rules, and escalation of non-responders to small-group then one-to-one intervention — to identify and support struggling grade 2 readers

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Tier 1 core instruction** (instruct): no wiki element named. Receives evidence-based classroom instruction together with all students.
2. **Progress monitoring** (monitor): [Assess performance](../elements/assess-performance.md). Is tracked with screening measures, with movement between tiers decided from cutoff values.
3. **Tier 2 small-group intervention** (intervene): no wiki element named. Receives small-group interventions in addition to the general curriculum after not responding.
4. **Tier 3 one-to-one instruction** (intensify): no wiki element named. Receives individualized one-to-one instruction if still not responding.

## Related Designs
- [Balanced Evidence Based Reading Program Components](balanced-evidence-based-reading-program-components.md)

## Examples
-

## Key Sources
- Camilla Nilvius, Idor Svensson. (2022). Efficacy evaluation of a full-scale response to intervention program for enhancing student reading abilities in a Swedish school context. Reading and Writing. https://doi.org/10.1007/s11145-021-10237-3
