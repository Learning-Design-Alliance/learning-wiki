---
type: design
id: frac-feedback-literacy-script
title: FRAC Feedback Literacy Script (Filter–Reason–Act–Check)
description: "FRAC is a four-step feedback literacy script that guides students' processing of external AI feedback: \"Filter, identifying the type of problem addressed by the feedback; Reason, judging whether the feedback was valid..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: dai-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.1829268"
    title: "Dai (2026). Rethinking AI-assisted writing instruction: feedback literacy scripts, calibration training, and student writing development. Frontiers in Psychology. https://doi.org/10.3389/fpsyg.2026.1829268"
    author: Dai
---

# FRAC Feedback Literacy Script (Filter–Reason–Act–Check)

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
FRAC is a four-step feedback literacy script that guides students' processing of external AI feedback: "Filter, identifying the type of problem addressed by the feedback; Reason, judging whether the feedback was valid and relevant to the current task", then Act (implementing adopted feedback as a specific revision) and Check (reviewing whether the revision achieved the intended result). Training lasted approximately 15 to 25 minutes before T1 with brief reviews before T1 and T2; students recorded decision sheets at T1 and T2 as process data, with return rates exceeding 90% per round.

## Design Implications

### Context
#### Requirements
- Students must process AI feedback systematically through the script and complete decision sheets recording how they handled each feedback item
#### Constraints
- In this study it was implemented with undergraduate English majors using Claude Sonnet 4 feedback during T1 and T2 only

### Target Learners
- undergraduate English majors with basic academic writing skills

### Learning Goals
- critical evaluation and effective uptake of AI-generated writing feedback
- deep revision of argumentative essays

### Claims
- [Frac Combined Highest Writing Quality Gains](../claims/frac-combined-highest-writing-quality-gains.md) [+M]
- [Interventions Raise Effective Adoption Rate](../claims/interventions-raise-effective-adoption-rate.md) [+M]
- [Frac Shifts Revision Toward Deep Levels](../claims/frac-shifts-revision-toward-deep-levels.md) [+M]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): Students commit their own essay drafts, then juxtapose them with external AI feedback and adjudicate it (Filter identifies the problem type, Reason judges validity/relevance) before revising adopted items (Act) and checking the result, repeated across the T1 and T2 feedback rounds with decision sheets

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Script training** (prepare): [Provide guidance](../elements/provide-guidance.md). Learn the four-step FRAC script in a short training session with brief reviews before each feedback round.
2. **Commit draft** (produce): [Submission](../elements/submission.md). Commit their own essay draft for the feedback round.
3. **Receive AI feedback** (expose): [Provide Feedback](../elements/provide-feedback.md). Juxtapose the committed draft with external AI feedback on it.
4. **Filter** (classify): no wiki element named. Identify the type of problem addressed by each feedback item.
5. **Reason** (judge): [Resource Evaluation](../elements/resource-evaluation.md). Judge whether each feedback item was valid and relevant to the current task.
6. **Act** (revise): [Revision](../elements/revision.md). Implement the adopted feedback as a specific revision of the essay.
7. **Check** (verify): [Review](../elements/review.md). Review whether the revision achieved the intended result.
8. **Next feedback round** (iterate): no wiki element named. Run the same script again on new AI feedback at T2, recording handling of each item on decision sheets.

## Related Designs
- 

## Examples
-

## Key Sources
- Dai (2026). Rethinking AI-assisted writing instruction: feedback literacy scripts, calibration training, and student writing development. Frontiers in Psychology. https://doi.org/10.3389/fpsyg.2026.1829268
