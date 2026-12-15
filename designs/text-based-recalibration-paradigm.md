---
type: design
id: text-based-recalibration-paradigm
title: Text-based recalibration paradigm for probing letter-speech sound mappings
description: "An audio-visual perceptual-learning paradigm in which \"aba\"/\"ada\" text is combined with an individually determined ambiguous /a?a/ speech sound during exposure blocks, shifting later auditory-only perception of the am..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: romanovska-2022
    resource: "https://doi.org/10.1038/s41539-021-00118-3"
    title: "Romanovska, L., Janssen, R. & Bonte, M. (2022). Longitudinal changes in cortical responses to letter-speech sound stimuli in 8–11 year-old children. npj Science of Learning 7:2. https://doi.org/10.1038/s41539-021-00118-3"
    author: "Romanovska, L., Janssen, R. & Bonte, M"
---

# Text-based recalibration paradigm for probing letter-speech sound mappings

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
An audio-visual perceptual-learning paradigm in which "aba"/"ada" text is combined with an individually determined ambiguous /a?a/ speech sound during exposure blocks, shifting later auditory-only perception of the ambiguous sound toward the text. In this study children completed four runs with 24 exposure blocks and post-test trials on /a?a/ and its two flanking sounds, inside fMRI across three yearly sessions. The paradigm was "speci ﬁcally designed to investigate reading-induced changes in the left posterior STC" and avoided the working-memory demands of congruency paradigms.

## Design Implications

### Context
#### Requirements
- Individual pre-test to identify each child's most ambiguous sound (response proportion closest to 0.5)
- MR-compatible audio presentation in silent gaps between volume acquisitions
#### Constraints
- Behavioural recalibration did not reach significance in the MRI environment in this age range, likely due to scanner noise or altered visual attentional focus
- The simple two-word text stimuli may not optimally engage the VWFA

### Target Learners
- Children aged 8–11 learning to read in an orthographically transparent language (Dutch)

### Learning Goals
- Short-term perceptual learning of letter-speech sound associations; probing automatisation of audio-visual letter-speech integration

### Claims
- [No Mri Behavioural Recalibration](../claims/no-mri-behavioural-recalibration.md) [+M]
- [Stg Recalibration Strength Interaction](../claims/stg-recalibration-strength-interaction.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Ambiguous-sound calibration** (diagnose): [Assess performance](../elements/assess-performance.md). Individually pre-test each child to identify the /a?a/ token they perceive as most ambiguous.
2. **Audio-visual exposure blocks** (expose): [Drill & Practice](../elements/drill-practice.md). Present repeated trials pairing "aba"/"ada" text with the child's ambiguous speech sound to shift perception.
3. **Auditory-only post-test** (measure): [Summative Assessment](../elements/summative-assessment.md). Test later auditory-only perception of the ambiguous sound and its flanking sounds after exposure.

## Related Designs
- Multimedia Learning

## Examples
-

## Key Sources
- Romanovska, L., Janssen, R. & Bonte, M. (2022). Longitudinal changes in cortical responses to letter-speech sound stimuli in 8–11 year-old children. npj Science of Learning 7:2. https://doi.org/10.1038/s41539-021-00118-3
