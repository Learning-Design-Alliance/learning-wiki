---
type: design
id: three-part-cp-class-meeting
title: "Three-part class meeting: compact exposition, think-pair-share analysis, paired whole-problem solving"
description: "Each weekly meeting follows a recurring functional sequence: a compact conceptual exposition naming the paradigm and its applicability conditions, interactive think-pair-share problem analysis, and paired whole-proble..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: ethan-dickey-2026
    resource: "https://arxiv.org/abs/2609.26139"
    title: "Ethan Dickey. (2026). Removing the Competition from Introductory Competitive Programming: A Backward-Designed, Mastery-Oriented Curriculum Sequence. arXiv. https://arxiv.org/abs/2609.26139"
    author: Ethan Dickey
---

# Three-part class meeting: compact exposition, think-pair-share analysis, paired whole-problem solving

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each weekly meeting follows a recurring functional sequence: a compact conceptual exposition naming the paradigm and its applicability conditions, interactive think-pair-share problem analysis, and paired whole-problem solving with instructor circulation. The article prints the timing shape: "roughly 15–20 minutes introduce the week's conceptual structure; most remaining time is devoted to interactive analysis of problems; and approximately 25 minutes near the end of the second meeting are used for paired problem solving." The parts map to increasing ICAP engagement levels.

## Design Implications

### Context
#### Requirements
- The share phase must require more than naming an algorithm: students must point to structural clues, state the brute-force baseline, and defend improvements against peer and instructor questions.
#### Constraints
- Exact timings are adjustable; the article treats the functional sequence, not the specific minute counts, as the important feature.

### Target Learners
- undergraduate competitive programming students in large-enrollment introductory courses

### Learning Goals
- problem classification and paradigm recognition
- articulating solution reasoning
- collaborative algorithmic problem solving

### Claims
- 

## Patterns Used
- [Think-Pair-Share](../patterns/think-pair-share.md): running the weekly meeting's interactive problem-analysis segment as think-pair-share, with protected individual think time and partner exchange before students defend structural analysis against peer and instructor questions

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Conceptual exposition** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). Opens each weekly meeting with a compact exposition naming the week's paradigm and its applicability conditions.
2. **Individual think time** (prepare): [Individual Response](../elements/individual-response.md). Gives each student protected individual think time on the week's problem before any exchange.
3. **Pair exchange** (refine): [Peer Discussion](../elements/peer-discussion.md). Has partners exchange their problem analyses before defending them publicly.
4. **Share and defend** (defend): [Whole-Class Sharing](../elements/whole-class-sharing.md). Requires students to point to structural clues, state the brute-force baseline, and defend improvements against peer and instructor questions.
5. **Paired problem solving** (apply): [Collaborative Problem-Solving](../elements/collaborative-problem-solving.md). Has pairs solve whole problems near the end of the meeting while the instructor circulates.

## Related Designs

- [Lecture-Tutorial implementation pattern: targeted interactive lecture with TPS checks, followed by collaborative in-class worksheet work and a whole-class debrief](lecture-tutorial-implementation-sequence.md)
- [Office-hours-experience lecture model: collaborative quantitative problem solving followed by Think-Pair-Share sequences whose answer choices model incorrect mathematical expressions](office-hours-experience-tps-quantitative-problem-solving-model.md)

## Examples
-

## Key Sources
- Ethan Dickey. (2026). Removing the Competition from Introductory Competitive Programming: A Backward-Designed, Mastery-Oriented Curriculum Sequence. arXiv. https://arxiv.org/abs/2609.26139
