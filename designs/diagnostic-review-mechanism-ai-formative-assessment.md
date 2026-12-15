---
type: design
id: diagnostic-review-mechanism-ai-formative-assessment
title: "The diagnostic-review mechanism: AI issue-level diagnosis passing through student interpretation, revision, teacher review, and reflection"
description: The article proposes a classroom sequence in which AI diagnostic feedback becomes formative only through downstream activity.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: yao-x-c-and-fan-l-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.1905455"
    title: "Yao X-C and Fan L (2026) From automated scoring to learning diagnosis: a mechanism study of AI-supported formative assessment in English writing. Front. Psychol. 17:1905455. https://doi.org/10.3389/fpsyg.2026.1905455"
    author: Yao X-C and Fan L
---

# The diagnostic-review mechanism: AI issue-level diagnosis passing through student interpretation, revision, teacher review, and reflection

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q2` · 1 of 2 report an effect size · 1 claim rests on one study

## Description
The article proposes a classroom sequence in which AI diagnostic feedback becomes formative only through downstream activity. "The classroom sequence was task submission, AI diagnosis, student interpretation, independent revision, structured teacher review, reassessment, and reﬂection." The framework integrates formative assessment, feedback literacy, self-regulated learning, and teacher-feedback research, ordered by how diagnostic information moves through interpretation, revision, reassessment, and reflection. Teacher review comprises "conﬁrmation, correction, supplementation, and re-explanation of AI feedback", connecting automated evidence with situated writing judgment and making review workload observable.

## Design Implications

### Context
#### Requirements
- Issue-level AI diagnosis that separates problem diagnosis from revision suggestions and does not rewrite the composition
- Structured student interpretation before revision (restating problems, explaining effects, identifying uncertainties, specifying a revision plan)
- Structured teacher review after revision, followed by reassessment and reflection
#### Constraints
- Evidence comes from two intact classes taught by one instructor, leaving class selection and instructor effects in the observed group contrast
- Student time-on-task was not recorded, and the contrast may include additional interpretation, reflection, and revision time
- Cycle order coincided with task type, and no delayed post-test was administered

### Target Learners
- University EFL students in English writing courses

### Learning Goals
- L2 writing quality and revision skill
- Feedback literacy and self-assessment accuracy
- Self-regulated revision behavior

### Claims
- [Comprehension Strongest Link Revision Quality](../claims/comprehension-strongest-link-revision-quality.md) [+M]
- [Teacher Review Workload Higher Diagnostic Review](../claims/teacher-review-workload-higher-diagnostic-review.md) [+M]

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): constraining the AI to issue-level diagnosis that never rewrites the work, having students commit their own writing before any AI output, and requiring both student interpretation and structured teacher review (confirm, correct, supplement, re-explain) of the AI feedback before reassessment proceeds

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Task submission** (commit work): [Submission](../elements/submission.md). Students commit their own writing before any AI output is generated.
2. **AI diagnosis** (diagnose issues): [Feedback](../elements/feedback.md). AI produces issue-level diagnosis that separates problem diagnosis from revision suggestions without rewriting the composition.
3. **Student interpretation** (interpret feedback): no wiki element named. Students restate problems, explain effects, identify uncertainties, and specify a revision plan before revising.
4. **Independent revision** (revise writing): [Revision](../elements/revision.md). Students independently revise their compositions based on their interpretation of the AI diagnosis.
5. **Structured teacher review** (verify feedback): [Provide Feedback](../elements/provide-feedback.md). The teacher confirms, corrects, supplements, and re-explains the AI feedback after revision.
6. **Reassessment** (re-evaluate work): [Reassessment](../elements/reassessment.md). Students' revised writing is reassessed after the structured teacher review.
7. **Reflection** (reflect on learning): [Reflection](../elements/reflection.md). Students reflect on the diagnostic-review cycle after reassessment.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Yao X-C and Fan L (2026) From automated scoring to learning diagnosis: a mechanism study of AI-supported formative assessment in English writing. Front. Psychol. 17:1905455. https://doi.org/10.3389/fpsyg.2026.1905455
