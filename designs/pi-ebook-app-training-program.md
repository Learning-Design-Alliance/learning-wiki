---
type: design
id: pi-ebook-app-training-program
title: Interactive pressure-injury E-book app training program
description: "A smartphone E-book app built with SimMAGIC software on the 2014 pressure-ulcer prevention and treatment guidelines, integrating \"pictures, audio, videos, film, and animations\" plus notes, bookmarks, and preset questi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: chuang-shu-ting-2022
    resource: "https://doi.org/10.3390/ijerph192315826"
    title: "Chuang Shu-Ting, Liao Pei-Lin, Lo Shu-Fen, Chang Ya-Ting, Hsu Hsiang-Tzu. (2022). Effectiveness of an E-Book App on the Knowledge, Attitudes and Confidence of Nurses to Prevent and Care for Pressure Injury. International Journal of Environmental Research and Public Health. https://doi.org/10.3390/ijerph192315826"
    author: Chuang Shu-Ting, Liao Pei-Lin, Lo Shu-Fen, Chang Ya-Ting, Hsu Hsiang-Tzu
---

# Interactive pressure-injury E-book app training program

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A smartphone E-book app built with SimMAGIC software on the 2014 pressure-ulcer prevention and treatment guidelines, integrating "pictures, audio, videos, film, and animations" plus notes, bookmarks, and preset question prompts. It comprises three sections covering PI definition, etiology and staging; risk assessment, prevention, dressing, nutrition, repositioning and wound care; and interactive learning feedback with self-learning practice in every session. Sessions took 10–15 minutes on average, and participants could read content anytime, anywhere alongside lecture teaching.

## Design Implications

### Context
#### Requirements
- Participants need an iOS or Android smartphone and instruction on downloading and using the app
#### Constraints
- Evaluated in a single Taiwanese teaching hospital with nurses caring for PI patients

### Target Learners
- registered nurses in in-service education

### Learning Goals
- pressure injury prevention and care knowledge, attitudes, and confidence

### Claims
- [Ebook App Greater Pi Knowledge Gains](../claims/ebook-app-greater-pi-knowledge-gains.md) [+M]
- [Ebook App Greater Pi Attitude Gains](../claims/ebook-app-greater-pi-attitude-gains.md) [+M]
- [Ebook App Greater Pi Confidence Gains](../claims/ebook-app-greater-pi-confidence-gains.md) [+M]

## Patterns Used
- [Interactive Video Lecture](../patterns/interactive-video-lecture.md): delivering the pressure-injury guideline content as learner-paced multimedia e-book sections that pause for preset question prompts, give interactive feedback, and end in self-learning practice per session

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Study e-book section** (present content): no wiki element named. Reads the pressure-injury guideline content as learner-paced multimedia e-book sections.
2. **Preset question prompts** (pose questions): [Structured Questioning](../elements/structured-questioning.md). Pauses each section at preset question prompts that the learner answers.
3. **Interactive feedback** (give feedback): [Provide Feedback](../elements/provide-feedback.md). Receives interactive learning feedback on their answers in every session.
4. **Self-learning practice** (practice): [Practice](../elements/practice.md). Ends each session with self-learning practice on the guideline content.

## Related Designs
- 

## Examples
-

## Key Sources
- Chuang Shu-Ting, Liao Pei-Lin, Lo Shu-Fen, Chang Ya-Ting, Hsu Hsiang-Tzu. (2022). Effectiveness of an E-Book App on the Knowledge, Attitudes and Confidence of Nurses to Prevent and Care for Pressure Injury. International Journal of Environmental Research and Public Health. https://doi.org/10.3390/ijerph192315826
