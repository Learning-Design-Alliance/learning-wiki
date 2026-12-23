---
type: strategy
id: expert-review-before-ai-question-deployment
title: Deploy AI-generated questions only for formative self-assessment with structured expert review before use
description: The article recommends that AI-generated assessment questions undergo structured expert review covering content alignment, distractor quality, cognitive-level appropriateness, feedback quality, and technical clarity b...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
sources:
  - id: kiyan-tsunami-carlos-2026
    resource: "https://doi.org/10.2196/86309"
    title: "Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo. (2026). Feasibility and Acceptability of AI-Generated Formative Assessments for Patient Immunomonitoring Training: Mixed Methods Implementation Study. JMIR Formative Research. https://doi.org/10.2196/86309"
    author: Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo
---

# Deploy AI-generated questions only for formative self-assessment with structured expert review before use

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (6 for) · 2 studies (1 review, 1 design), `q2` · 0 of 2 report an effect size · 6 claims rest on one study

## Description
The article recommends that AI-generated assessment questions undergo structured expert review covering content alignment, distractor quality, cognitive-level appropriateness, feedback quality, and technical clarity before deployment, and that they be restricted to low-stakes formative use. The article states that AI-specific risks "reinforce the essential role of structured expert review before deployment, and in this study all AI-generated questions were used exclusively for formative self-assessment, with none deployed for summative evaluation."

## Design Implications

### Context
#### Requirements
- Independent SME review plus a final adjudicating reviewer
- Predefined item-writing standards embedded in the generation prompt
- Tracking of accept/edit/delete decisions per item
#### Constraints
- Expert review remains an essential and nontrivial component that reduces but does not eliminate workflow time savings
- Review was unblinded and conducted by team members, which the article notes could introduce confirmation bias

### Target Learners
- health professional educators adopting AI assessment generation

### Target Learning Goals
- safe integration of AI-generated formative assessments into course design

## Claims

- [AI-assisted question generation with expert review saved 84.4% of development time relative to lecturers' retrospective manual estimates](../claims/ai-assessment-generation-84-percent-time-savings.md) [+W]
- [Claude 3.5 Sonnet–generated formative questions achieved an 86.3% expert acceptance rate in a specialized immunomonitoring course](../claims/ai-generated-questions-86-percent-expert-acceptance.md) [+W]
- [In a two-model pilot, subject-matter experts judged Claude 3.5 Sonnet's question formulation superior to GPT-4o's](../claims/claude-preferred-over-gpt4o-pilot.md) [+W]
- [Medium-difficulty AI-generated questions showed the highest expert acceptance rate, with easy items accepted least often](../claims/medium-difficulty-questions-highest-acceptance-rate.md) [+W]
- [Students rated AI-generated formative questions positively, with helpfulness and knowledge-gap identification both rated 4.1/5](../claims/positive-student-perceptions-ai-formative-questions.md) [+W]
- [AI-generated assessment items frequently need faculty correction, supporting AI as a draft generator within quality assurance](../claims/genai-assessment-items-draft-generator-quality-assurance.md) [+W]

## Related Strategies

- [Use independent expert physician review as a governance safeguard before deploying LLM-generated questions to learners](expert-physician-review-governance.md)
- [Apply human quality-check supervision before deploying LLM-generated hint content in tutoring systems](human-quality-checks-for-llm-hints.md)
- [Use an iteratively crafted system prompt requiring one correct answer, three plausible distractors, no giveaway clues, parallel options, and mixed cognitive levels](llm-mcq-generation-prompt-template.md)
- [Have educators review, refine, and validate ChatGPT-generated SBMCQs before use in assessment](faculty-review-refine-validate-chatgpt-sbmcqs.md)
- [Use detailed, structured prompts specifying question type, case details, distractors, explanation, source, and difficulty level](structured-nine-component-mcq-prompt.md)
- [Start AI-based MCQ generation from a test blueprint specifying topic and cognitive domain](blueprint-first-ai-mcq-generation.md)
- [Use an AI-human collaborative workflow in which LLMs draft MCQs and human experts review, revise, and approve items before examination use](ai-human-collaborative-mcq-workflow.md)
- [Apply error mitigation such as self-consistency before deploying LLM-generated help, and frame unmitigated LLM feedback as an imperfect source](mitigate-llm-hint-errors-before-deployment.md)
- [Use embeddings for exploratory organization and human-in-the-loop review of student solutions, with external validation before any grading use](embeddings-exploratory-human-in-the-loop-review.md)
- [Use LLMs with detailed, structured prompts as assistive drafting tools for high-acuity low-occurrence (HALO) simulation scenarios, with iterative expert feedback](llm-assistive-drafting-halo-scenarios.md)
- [Before wider adoption of AI-generated viva questions: lecturer review of every question, expert validation, and a randomized comparison](adopt-ai-viva-questions-with-review-validation-rct.md)

## Examples
-

## Key Sources
- Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo. (2026). Feasibility and Acceptability of AI-Generated Formative Assessments for Patient Immunomonitoring Training: Mixed Methods Implementation Study. JMIR Formative Research. https://doi.org/10.2196/86309
