---
type: strategy
id: prompt-engineering-simulating-knowledge-deficient-students
title: Prompt LLMs to simulate knowledge-deficient students by providing example MCQs, role-playing a predicting teacher, and leaving some rules unknown
description: "The article distills takeaways from its prompt engineering process for simulating students with knowledge deficiencies: \"Providing example MCQs and answers improves performance\", asking the model to role-play as an in..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: xinyi-lu-and-xu-wang-2024
    resource: "https://doi.org/10.1145/3657604.3662031"
    title: "Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031"
    author: Xinyi Lu and Xu Wang
---

# Prompt LLMs to simulate knowledge-deficient students by providing example MCQs, role-playing a predicting teacher, and leaving some rules unknown

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (6 for) · 1 study (1 design), `q2` · 1 of 1 report an effect size · 6 claims rest on one study

## Description
The article distills takeaways from its prompt engineering process for simulating students with knowledge deficiencies: "Providing example MCQs and answers improves performance", asking the model to role-play as an instructor who predicts the student's answer aligns outputs better with the profile than direct answering, and specifying some unknown rules without explicit prompting introduces uncertainty. The confusion prompt takes two rules as arguments with two example questions showing mistakes in both directions.

## Design Implications

### Context
#### Requirements
- Instructor-provided example questions and answers per mastered rule and per confusion pair.
- Framing the task as a teacher predicting a student's answer rather than the LLM answering directly.
#### Constraints
- Prompting the generative students to answer 20 questions all at once did not work well: token limits produced shallower reasoning, and a previous question's response could override the profile.

### Target Learners
- Instructors and learning-at-scale practitioners evaluating question items
- College students learning heuristic evaluation

### Target Learning Goals
- Simulating believable student responses for rapid prototyping and iteration of multiple-choice questions

## Claims

- [Generative students' response dataset shows internal consistency comparable to real students' (Cronbach's Alpha 0.6176 vs 0.559)](../claims/generative-students-dataset-internal-consistency.md) [+W]
- [Generative students using a focused confusion prompt have a higher likelihood of answering questions on confused rules correctly](../claims/generative-students-focused-confusion-prompt.md) [+W]
- [Generative and real students show overlapping hard and easy questions and considerable overlap in frequently picked wrong options](../claims/generative-students-hard-question-overlap.md) [+W]
- [Generative students answer MCQs correctly when the correct answer is a mastered rule and have a high likelihood of errors when it is a confused rule](../claims/generative-students-profile-aligned-mcq-answers.md) [+W]
- [Generative students' per-question scores correlate highly with real students' (Pearson's r=0.72), while random students' scores do not (r=-0.16)](../claims/generative-students-real-response-correlation.md) [+W]
- [Questions revised using generative students' signals received significantly higher scores in a classroom experiment](../claims/generative-students-revised-question-score-increase.md) [+W]

## Related Strategies

- [Frame the LLM as an instructor predicting a student's response rather than as the learner itself](frame-llm-as-instructor-predicting-student-response.md)
- [Design GPT feedback prompts with few-shot examples covering each response category and documented student preconceptions as context](few-shot-prompt-with-preconceptions-for-feedback-generation.md)
- [Craft educational LLM prompts using iterative refinement, role-playing, and constraints with suitable context](three-pillar-educational-prompting-strategy.md)
- [Development strategies targeting AI virtual patient limitations: expert-reviewed content, iterative prompt engineering, behavioral rules, few-shot prompting, and conversational memory](ai-virtual-patient-mitigation-strategies.md)

## Examples
-

## Key Sources
- Xinyi Lu and Xu Wang. (2024). Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation. Proceedings of the Eleventh ACM Conference on Learning @ Scale (L@S '24). https://doi.org/10.1145/3657604.3662031
