---
type: design
id: poceeg-elearning-module-element
title: Audio-guided point-of-care EEG e-learning module covering normal waveforms, artifacts, and seizure patterns
description: "A novel e-learning module devised by a PEM expert and a neurophysiologist, using \"audio-guided PowerPoint (Microsoft Corp) presentations.\" Its ~60-minute main segment has two objectives: \"providing a systematic framew..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: leopold-simma-2025
    resource: "https://doi.org/10.2196/69395"
    title: "Leopold Simma, Schneeberger Maurice Henri, von Felten Stefanie, Seiler Michelle, Ramantani Georgia, Bölsterli Bigna Katrin. (2025). E-Learning for Pediatric Emergency Department Staff in Point-of-Care Electroencephalogram Interpretation: Prospective Cohort Study. JMIR Medical Education. https://doi.org/10.2196/69395"
    author: Leopold Simma, Schneeberger Maurice Henri, von Felten Stefanie, Seiler Michelle, Ramantani Georgia, Bölsterli Bigna Katrin
---

# Audio-guided point-of-care EEG e-learning module covering normal waveforms, artifacts, and seizure patterns

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A novel e-learning module devised by a PEM expert and a neurophysiologist, using "audio-guided PowerPoint (Microsoft Corp) presentations." Its ~60-minute main segment has two objectives: "providing a systematic framework for assessing cortical activity by familiarizing participants with normal EEG waveforms," and educating on seizure patterns in pocEEGs, aligned with American Clinical Neurophysiology Society 2021 guidelines. A 20-minute technical chapter covers electrode placement, recording, and troubleshooting; content was unlocked via passcode after the pretest.

## Design Implications

### Context
#### Requirements
- Access via passcode after pretest completion; delivered through REDCap survey links at the study site
#### Constraints
- The technical chapter content is not tested; the module was tailored to the local educational context and the test instrument was not formally validated

### Target Learners
- Senior medical staff (PEM attendings and fellows)
- Junior medical staff (residents)
- Registered nurses in a pediatric emergency department

### Learning Goals
- Identify normal cortical activity, artifacts, and seizure patterns in 2-channel point-of-care EEG
- Basic EEG knowledge of montages, the 10-20 system, and signal generation

### Claims
- [Elearning Module Increases Poceeg Total Score Posttest](../claims/elearning-module-increases-poceeg-total-score-posttest.md) [+M]
- [Finishers Outperform Controls Retention Poceeg](../claims/finishers-outperform-controls-retention-poceeg.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pretest gate** (assess readiness): [Assess performance](../elements/assess-performance.md). Learners complete a pretest whose completion unlocks the module content via passcode.
2. **Normal waveforms** (present framework): [Provide guidance](../elements/provide-guidance.md). An audio-guided PowerPoint segment familiarizes participants with normal EEG waveforms within a systematic framework for assessing cortical activity.
3. **Seizure patterns** (teach patterns): [Provide guidance](../elements/provide-guidance.md). The module continues by educating on seizure patterns in pocEEGs aligned with ACNS 2021 guidelines.
4. **Technical chapter** (build procedure): [Procedural Information](../elements/procedural-information.md). A 20-minute chapter walks learners through electrode placement, recording, and troubleshooting.
5. **Posttest** (measure mastery): [Assess performance](../elements/assess-performance.md). Learners complete a posttest on which the module increased pocEEG total scores.

## Related Designs
- 

## Examples
-

## Key Sources
- Leopold Simma, Schneeberger Maurice Henri, von Felten Stefanie, Seiler Michelle, Ramantani Georgia, Bölsterli Bigna Katrin. (2025). E-Learning for Pediatric Emergency Department Staff in Point-of-Care Electroencephalogram Interpretation: Prospective Cohort Study. JMIR Medical Education. https://doi.org/10.2196/69395
