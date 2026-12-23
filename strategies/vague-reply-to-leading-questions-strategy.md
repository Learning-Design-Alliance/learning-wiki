---
type: strategy
id: vague-reply-to-leading-questions-strategy
title: Have the child avatar respond vaguely to leading questions as implicit negative feedback
description: Within the dialogue model, when the trainee asks a leading question, the virtual child gives an unproductive answer with a certain probability, so the trainee experiences that closed or leading questioning fails to el...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: hassan-2023
    resource: "https://doi.org/10.1038/s41598-023-47368-2"
    title: "Hassan, S.Z., Shafiee Sabet, S., Riegler, M.A., Baugerud, G.A., Ko, H., Salehi, P., Røed, R.K., Johnson, M., Halvorsen, P. (2023). Enhancing investigative interview training using a child avatar system: a comparative study of interactive environments. Scientific Reports. https://doi.org/10.1038/s41598-023-47368-2"
    author: Hassan, S.Z., Shafiee Sabet, S., Riegler, M.A., Baugerud, G.A., Ko, H., Salehi, P., Røed, R.K., Johnson, M., Halvorsen, P
---

# Have the child avatar respond vaguely to leading questions as implicit negative feedback

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Within the dialogue model, when the trainee asks a leading question, the virtual child gives an unproductive answer with a certain probability, so the trainee experiences that closed or leading questioning fails to elicit information. "This is designed to reinforce the need of asking open-ended questions and communicate negative feedback to the user", embedding best-practice questioning guidance into the simulation itself rather than delivering it as explicit instruction.

## Design Implications

### Context
#### Requirements
- A dialogue model with intent recognition capable of detecting leading questions
- A story/rule module that can probabilistically select vague or unproductive replies
#### Constraints
- The article does not report a separate evaluation of this mechanism's effect on trainee questioning behavior

### Target Learners
- police and CPS personnel in investigative interview training

### Target Learning Goals
- asking open-ended questions
- avoiding leading and suggestive questions

## Claims

- [CPS professionals ask a higher proportion of open-ended questions than non-professionals, and interview quality does not differ across training environments](../claims/cps-professionals-higher-open-ended-questions.md) [+W]
- [A question classification model achieves 87% balanced accuracy distinguishing open-ended from closed-ended interview questions, surpassing the prior 72% state of the art](../claims/question-classification-87-balanced-accuracy.md) [+W]

## Related Strategies

- [Integrate LLM-driven avatars and multimodal feedback to enable dynamic, context-dependent sales dialogue practice](llm-avatars-future-vr-sales-training.md)
- [Structure chatbot teacher-training activities as find a right and a wrong answer, guide improvement with questions, then reflect](chatgpt-socratic-activity-three-task-structure.md)

## Examples
-

## Key Sources
- Hassan, S.Z., Shafiee Sabet, S., Riegler, M.A., Baugerud, G.A., Ko, H., Salehi, P., Røed, R.K., Johnson, M., Halvorsen, P. (2023). Enhancing investigative interview training using a child avatar system: a comparative study of interactive environments. Scientific Reports. https://doi.org/10.1038/s41598-023-47368-2
