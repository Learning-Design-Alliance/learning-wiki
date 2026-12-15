---
type: design
id: before-after-simulation-stress-measurement-protocol
title: Before-after simulation stress measurement protocol combining STAI-Y, NASA-TLX, and five-point salivary cortisol sampling
description: "A measurement protocol for stress in simulation-based training: STAI-Y administered before (T0) and after (T1) sessions, NASA-TLX at the end to assess mental workload, and five saliva samples collected \"upon the arriv..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: barbadoro-pamela-2023
    resource: "https://doi.org/10.1186/s12909-023-04101-x"
    title: "Barbadoro Pamela, Brunzini Agnese, Dolcini Jacopo, Formenti Luca, Luciani Aurora, Messi Daniele, Papetti Alessandra, Ponzio Elisa, Germani Michele, Starlab Working Collaborative Group, Adrario Erica. (2023). Stress responses in high-fidelity simulation and standard simulation training among medical students. BMC Medical Education. https://doi.org/10.1186/s12909-023-04101-x"
    author: Barbadoro Pamela, Brunzini Agnese, Dolcini Jacopo, Formenti Luca, Luciani Aurora, Messi Daniele, Papetti Alessandra, Ponzio Elisa, Germani Michele, Starlab Working Collaborative Group, Adrario Erica
---

# Before-after simulation stress measurement protocol combining STAI-Y, NASA-TLX, and five-point salivary cortisol sampling

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A measurement protocol for stress in simulation-based training: STAI-Y administered before (T0) and after (T1) sessions, NASA-TLX at the end to assess mental workload, and five saliva samples collected "upon the arrival of the student, 10 min before starting the simulation, and then at 10, 20, and 30 min after the training". Cortisol was assayed in duplicate by enzyme immunoassay and summarized as AUCg, treated as related to total hormonal output, plus a fold-increase ratio. Exclusion criteria (smokers, obese, chronic disease, relevant medication, recent major stress) controlled biological confounds.

## Design Implications

### Context
#### Requirements
- Participants refrained from eating, drinking, smoking, and brushing for at least 30 min before sample collection; samples were centrifuged and stored at -20 °C before duplicate assay
#### Constraints
- Only 77 of 148 subjects (52.02%) correctly collected all salivary samples; AUCg extrapolates between cortisol peaks, so an error margin must be taken into consideration

### Target Learners
- medical students

### Learning Goals
- assessing psychological and biological stress responses during simulation-based clinical training

### Claims
- [Cortisol Fold Increase Higher Hf Than Ps](../claims/cortisol-fold-increase-higher-hf-than-ps.md) [+M]
- [Cortisol Aucg Related To Stai Y Both Groups](../claims/cortisol-aucg-related-to-stai-y-both-groups.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Baseline measures** (measure baseline): no wiki element named. Arrive, give the first saliva samples, and complete the STAI-Y before the session.
2. **Simulation training** (experience): [Simulation](../elements/simulation.md). Take part in the simulation-based clinical training session under measurement.
3. **Post-training sampling** (track recovery): no wiki element named. Provide the remaining saliva samples in the thirty minutes after the training.
4. **Post-session measures** (measure outcome): no wiki element named. Repeat the STAI-Y after the session and complete the NASA-TLX at the end.

## Related Designs
- 

## Examples
-

## Key Sources
- Barbadoro Pamela, Brunzini Agnese, Dolcini Jacopo, Formenti Luca, Luciani Aurora, Messi Daniele, Papetti Alessandra, Ponzio Elisa, Germani Michele, Starlab Working Collaborative Group, Adrario Erica. (2023). Stress responses in high-fidelity simulation and standard simulation training among medical students. BMC Medical Education. https://doi.org/10.1186/s12909-023-04101-x
