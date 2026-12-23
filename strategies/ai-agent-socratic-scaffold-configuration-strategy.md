---
type: strategy
id: ai-agent-socratic-scaffold-configuration-strategy
title: Configure a course-specific AI learning agent as a Socratic scaffold that withholds direct answers and adjusts support across instructional stages
description: "The article operationalized an AI learning agent built on the Coze platform (Doubao 1.5 Pro 32 K model) that was \"instructed not to provide complete answers immediately\" and instead to identify reasoning gaps, ask pro..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: meng-sheng-2026
    resource: "https://doi.org/10.1186/s12909-026-10504-3"
    title: "Meng Sheng, Yuqing Gong, Weiwu Hu, Yalin Liu. (2026). Integrating generative AI into cognitive apprenticeship–based problem-based learning in biochemistry: a quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-026-10504-3"
    author: Meng Sheng, Yuqing Gong, Weiwu Hu, Yalin Liu
---

# Configure a course-specific AI learning agent as a Socratic scaffold that withholds direct answers and adjusts support across instructional stages

> **Strategy** · [All strategies](index.md)
> **Evidence** · 8 claims (7 for, 1 mixed) · 3 studies (2 design, 1 causal), `q1`–`q2` · 1 of 3 report an effect size · 8 claims rest on one study

## Description
The article operationalized an AI learning agent built on the Coze platform (Doubao 1.5 Pro 32 K model) that was "instructed not to provide complete answers immediately" and instead to identify reasoning gaps, ask progressively focused questions, give graduated hints, and prompt consideration of alternative explanations. Its three configured roles were a "logic gatekeeper," a "persistent patient," and a "laboratory data auditor." AI support was staged across case phases, shifting from information retrieval to Socratic questioning to evaluative prompts, mirroring cognitive-apprenticeship scaffold fading. Students used the agent collaboratively in small groups rather than individually.

## Design Implications

### Context
#### Requirements
- A system prompt designed according to cognitive apprenticeship and Socratic questioning principles, constrained to predefined learning objectives
- Small groups that discuss and jointly formulate responses before entering them into the agent
- An instructor present during AI-supported activities to clarify inaccurate or ambiguous AI feedback
#### Constraints
- Student–AI interaction records were not systematically exported or retained, so prompting patterns and scaffold use could not be analyzed
- The proposed role of AI-supported scaffolding was inferred from design and outcome measures rather than demonstrated through process-level interaction evidence

### Target Learners
- novice undergraduate medical students in foundational biochemistry courses

### Target Learning Goals
- case-based clinical reasoning
- identifying and revising incomplete reasoning pathways
- connecting biochemical mechanisms to clinical decisions

### Affordances
- [Ai Cas Pbl Dual Scaffolding Model](../theories/cognitive-apprenticeship.md)

## Claims

- [AI-CAS-PBL students reported high perceived usefulness and ease of use of the AI agent and positive cognitive apprenticeship experience](../claims/ai-cas-pbl-high-tam-mctq-descriptives.md) [+W]
- [AI-CAS-PBL students scored higher than conventional PBL and LBL students on all four post-intervention clinical reasoning rubric outcomes](../claims/ai-cas-pbl-higher-clinical-reasoning-rubric.md) [+W]
- [AI-CAS-PBL students scored higher on post-test lipid metabolism knowledge and clinical application analysis than conventional PBL and LBL students](../claims/ai-cas-pbl-higher-post-test-knowledge-and-application.md) [+W]
- [AI-CAS-PBL students reported higher self-efficacy and higher critical-thinking disposition than conventional PBL students](../claims/ai-cas-pbl-higher-self-efficacy-critical-thinking.md) [+W]
- [AI-CAS-PBL students reported lower perceived cognitive workload than conventional PBL students](../claims/ai-cas-pbl-lower-cognitive-workload.md) [+W]
- [Withholding direct answers frustrated some pre-service teachers, while an updated tutor with adaptive scaffolding received an overwhelmingly positive reception from approximately 95 in-service teachers](../claims/socratic-tutor-motivation-frustration-reception.md) [~W]
- [A role-engineered Gemini Gem engages students in Socratic dialogue where a standard, non-customized Gemini model provides the complete solution directly](../claims/role-engineered-gem-socratic-vs-standard-gemini.md) [+W]
- [A NotebookLM-based tutor configured with a Training Manual and teacher-curated sources can facilitate Socratic dialogue for conceptual physics problems](../claims/notebooklm-socratic-tutor-facilitates-dialogue.md) [+W]

## Related Strategies

- [Design for productive struggle: default to solution withholding and laddered hints with reflection between levels](design-for-productive-struggle-genai.md)
- [Use a Socratic-type prompting script that asks the AI to provoke reflection rather than deliver ready-made answers](socratic-agent-to-think-with-prompting-strategy.md)
- [Design AI tutoring behaviors that withhold solutions, prompt recall, and ask critical questions](withhold-answers-prompt-recall-ask-questions.md)
- [Prompt-engineering strategy configuring AI as a strict, skeptical Socratic tutor with a four-step interaction algorithm](socratic-tutor-prompt-engineering-strategy.md)

## Examples
-

## Key Sources
- Meng Sheng, Yuqing Gong, Weiwu Hu, Yalin Liu. (2026). Integrating generative AI into cognitive apprenticeship–based problem-based learning in biochemistry: a quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-026-10504-3
