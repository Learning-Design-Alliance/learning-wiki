---
type: design
id: interactive-powerpoint-chunked-section-gating
title: Interactive PowerPoint presentations structured as chunked sections with kiosk mode, action buttons, hyperlinks and mandatory section-gating test questions
description: "The module's design pattern chunks each presentation into sections, locks navigation in kiosk mode so mouse clicks and arrow keys cannot advance slides, and uses action buttons and hyperlinks as the learning path."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-01
sources:
  - id: nitin-gaikwad-2014
    resource: "https://doi.org/10.1007/S40037-013-0081-0"
    title: "Nitin Gaikwad, Suresh Tankhiwale. (2014). Interactive E-learning module in pharmacology: a pilot project at a rural medical college in India. https://doi.org/10.1007/S40037-013-0081-0"
    author: Nitin Gaikwad, Suresh Tankhiwale
---

# Interactive PowerPoint presentations structured as chunked sections with kiosk mode, action buttons, hyperlinks and mandatory section-gating test questions

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The module's design pattern chunks each presentation into sections, locks navigation in kiosk mode so mouse clicks and arrow keys cannot advance slides, and uses action buttons and hyperlinks as the learning path. After each section a multiple-choice question slide is inserted so that "the only correct answer to the question will take the student to the next section", preventing students from viewing answers or skipping ahead. Learning points after every few slides act as checkpoint interactions the authors say help manage cognitive load and engage learners in problem-solving.

## Design Implications

### Context
#### Requirements
- Presentations saved in PPSX format so they open in slide show rather than editable view
- Pre-validation of learning objectives and text content by a subject expert and faculty from CHPER
- A website (Google Sites) to host and schedule the presentations
#### Constraints
- No animation or video was included, which students flagged as a negative in the FGD
- Presentations were not compatible with some mobile phones, hindering downloading

### Target Learners
- second-professional-year (II MBBS) undergraduate medical students

### Learning Goals
- endocrine pharmacology knowledge (corticosteroids, thyroid and anti-thyroid drugs, oestrogens, progestins and hormonal contraceptives)

### Claims
- [Elearning Module Pharmacology Cognitive Gain](../claims/elearning-module-pharmacology-cognitive-gain.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter show mode** (lock navigation): no wiki element named. Opens the PPSX presentation in slide show with kiosk mode so mouse clicks and arrow keys cannot advance slides.
2. **Work through a section** (present content): [Hypertext Navigation](../elements/hypertext-navigation.md). Moves through the chunked section slides using action buttons and hyperlinks as the learning path.
3. **Hit learning points** (checkpoint): no wiki element named. Pauses at learning points after every few slides that manage cognitive load and engage learners in problem-solving.
4. **Pass the gate** (assess mastery): [Mastery Progression](../elements/mastery-progression.md). Answers the multiple-choice question after each section, where only the correct answer takes the student to the next section.

## Related Designs
- 

## Examples
-

## Key Sources
- Nitin Gaikwad, Suresh Tankhiwale. (2014). Interactive E-learning module in pharmacology: a pilot project at a rural medical college in India. https://doi.org/10.1007/S40037-013-0081-0
