---
type: design
id: three-question-postlab-quiz-instrument
title: Three-question two-part post-lab quiz instrument for circuit understanding
description: "The assessment instrument used after each of the five lab activities: each quiz \"consisted of three two-part \"check all that apply\" questions\", with the second part asking for \"an explanation of why the ﬁrst part's an..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: evan-halstead-2016
    resource: "https://arxiv.org/abs/1606.08487"
    title: "Evan Halstead. (2016). Effects of Reducing Scaffolding in an Undergraduate Electronics Lab. arXiv:1606.08487. https://arxiv.org/abs/1606.08487"
    author: Evan Halstead
---

# Three-question two-part post-lab quiz instrument for circuit understanding

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
The assessment instrument used after each of the five lab activities: each quiz "consisted of three two-part "check all that apply" questions", with the second part asking for "an explanation of why the ﬁrst part's answer was chosen" to differentiate correct guesses from correct reasoning. The three questions targeted circuit recall, procedural recall, and an altered procedure in which students determined the function of a slightly different circuit.

## Design Implications

### Context
#### Requirements
- All quizzes followed the same general template so that cross-quiz results could be compared reliably
#### Constraints
- 

### Target Learners
- undergraduate physics majors and minors in an electronics course

### Learning Goals
- recall of circuit details
- recall of procedures or operations such as equations or Boolean operations
- determining the function of a slightly altered circuit

### Claims

- [Performance on the altered-procedure quiz question dropped significantly for both treatment groups when results from all five quizzes were averaged](../claims/ap-question-dropoff-both-groups.md) [+M]
- [Both the experimental and control groups improved on the series-circuit drawing question, with the control group reaching 100.00%](../claims/series-circuit-drawing-improvement-both-groups.md) [+M]
- [High school students using the Every Circuit virtual module scored higher on the post-quiz than the paper-based control group after starting with nearly identical pre-quiz scores](../claims/every-circuit-post-quiz-outperformed-control.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Post-lab quiz** (assess): [Quizzes](../elements/quizzes.md). Completes the same three-question quiz after each of the five lab activities.
2. **Check-all-that-apply answers** (retrieve): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Selects answers to questions targeting circuit recall and procedural recall.
3. **Explain the choice** (justify): [Constructed-Response Assessment Items](../elements/constructed-response-assessment-items.md). Explains why the first part's answer was chosen so correct guesses can be differentiated from correct reasoning.
4. **Altered circuit question** (apply): no wiki element named. Determines the function of a slightly different circuit.

## Related Designs
- 

## Examples
-

## Key Sources
- Evan Halstead. (2016). Effects of Reducing Scaffolding in an Undergraduate Electronics Lab. arXiv:1606.08487. https://arxiv.org/abs/1606.08487
