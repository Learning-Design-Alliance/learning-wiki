---
type: design
id: fstt-force-sensing-table-smt-training
title: Force-Sensing Table Technology (FSTT®) laboratory for teaching and assessing SMT force–time characteristics
description: The FSTT® is a force-sensing table used with a human analogue mannikin to teach and assess spinal manipulative therapy.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: nim-c-2025
    resource: "https://doi.org/10.1186/s12998-025-00577-0"
    title: "Nim C, Smith N, Starmer D, Wang S, Choi G, Alayed A, AlShareef J, Gnjatic A, Sloan K, Wong K, Funabashi M. (2025). Chiropractic students’ characteristics influencing confidence and competence in modulating spinal manipulation force–time characteristics of specific target forces: a secondary analysis of a cross-sectional study. Chiropractic & Manual Therapies. https://doi.org/10.1186/s12998-025-00577-0"
    author: Nim C, Smith N, Starmer D, Wang S, Choi G, Alayed A, AlShareef J, Gnjatic A, Sloan K, Wong K, Funabashi M
---

# Force-Sensing Table Technology (FSTT®) laboratory for teaching and assessing SMT force–time characteristics

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The FSTT® is a force-sensing table used with a human analogue mannikin to teach and assess spinal manipulative therapy. The article states "The force-sensing devices provide students with quantifiable measures of their SMT performance by giving visual feedback on the biomechanical aspects of their SMT", including preload forces, peak forces and time to peak force, and that the devices reduce students' variability when delivering SMT. Outcomes were automatically analysed by standardized algorithms, and the FSTT® has demonstrated excellent reliability in measuring SMT force–time characteristics.

## Design Implications

### Context
#### Requirements
- Access to the FSTT® laboratory; in this study students averaged 58 hours of lab attendance over the prior academic year
#### Constraints
- The article notes students are typically accustomed to real-time visual feedback during training, which is not readily available in real-world practice

### Target Learners
- Chiropractic students learning spinal manipulative therapy

### Learning Goals
- Accurate modulation of SMT preload, peak thrust force and time to peak force

### Claims
- [Fstt Practice Time Confidence Not Competence](../claims/fstt-practice-time-confidence-not-competence.md) [~M]

## Patterns Used
- [Real-Time Data Representation](../patterns/real-time-data-representation.md): During SMT practice on the FSTT® mannikin, the table captures force–time data live and displays it as quantified measures (preload, peak force, time to peak force), giving students real-time visual feedback that links their thrust technique to its biomechanical formalism and lets them check performance against the trace

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Practice SMT on the mannikin** (practice): [Practice](../elements/practice.md). Deliver spinal manipulative therapy thrusts on the FSTT® human analogue mannikin during lab practice.
2. **See live force data** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receive real-time visual feedback as quantified measures of preload, peak force and time to peak force.
3. **Check against the trace** (self-check): [Self-Assessment](../elements/self-assessment.md). Check their thrust technique's biomechanics against the displayed force–time trace.
4. **Automated force–time assessment** (assessment): [Performance-Based Assessment](../elements/performance-based-assessment.md). Have SMT force–time outcomes automatically analysed by standardized algorithms to measure performance.

## Related Designs
- 

## Examples
-

## Key Sources
- Nim C, Smith N, Starmer D, Wang S, Choi G, Alayed A, AlShareef J, Gnjatic A, Sloan K, Wong K, Funabashi M. (2025). Chiropractic students’ characteristics influencing confidence and competence in modulating spinal manipulation force–time characteristics of specific target forces: a secondary analysis of a cross-sectional study. Chiropractic & Manual Therapies. https://doi.org/10.1186/s12998-025-00577-0
