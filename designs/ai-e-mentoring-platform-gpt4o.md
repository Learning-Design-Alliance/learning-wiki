---
type: design
id: ai-e-mentoring-platform-gpt4o
title: AI-supported e-mentoring platform with closed-loop SRL support, fixed GPT-4o configuration, and safety governance
description: "The intervention platform used a conversational AI mentor as the primary interface, integrating task generation, reminder scheduling, and review logging into \"a closed-loop learning support system.\" The AI mentor was..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: zhao-y-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.1805629"
    title: "Zhao Y (2026) Unlocking potential in underachieving learners: self-regulation development through AI-supported e-mentoring among socioeconomically disadvantaged students. Front. Psychol. 17:1805629. https://doi.org/10.3389/fpsyg.2026.1805629"
    author: Zhao Y
---

# AI-supported e-mentoring platform with closed-loop SRL support, fixed GPT-4o configuration, and safety governance

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q3` · 0 of 2 report an effect size

## Description
The intervention platform used a conversational AI mentor as the primary interface, integrating task generation, reminder scheduling, and review logging into "a closed-loop learning support system." The AI mentor was implemented via OpenAI GPT-4o in text-only mode with fixed configuration (temperature 0.3, top_p 1.0, 350-token maximum outputs), no browsing or external tools, and version-controlled prompts (v1.0–v1.2). Dialogic interactions were organized into fixed modules for goal clarification, strategy planning, method selection, and reflective review, with core interaction content retained as traceable learning logs.

## Design Implications

### Context
#### Requirements
- Human supervisors appointed by the school or research team to review alerts, verify urgency, and initiate referral pathways
- A documented prompt framework with role specification, task decomposition, response constraints, and safety boundaries
#### Constraints
- The platform prohibited medical advice, mental health diagnosis, psychotherapy substitutes, crisis counseling, and direct homework answers
- Model configuration fixed throughout the trial with no substantive prompt changes after enrollment

### Target Learners
- Socioeconomically disadvantaged underachieving adolescents in secondary school

### Learning Goals
- Self-regulated learning development including goal setting, planning, monitoring, strategy use, and reflection

### Claims
- [Ai E Mentoring Srl Gains](../claims/ai-e-mentoring-srl-gains.md) [+M]
- [Behavioral Srl Marker Gains](../claims/behavioral-srl-marker-gains.md) [+M]

## Related Designs
- Three Tier Srl Mentoring Cycle Theory

## Examples
-

## Key Sources
- Zhao Y (2026) Unlocking potential in underachieving learners: self-regulation development through AI-supported e-mentoring among socioeconomically disadvantaged students. Front. Psychol. 17:1805629. https://doi.org/10.3389/fpsyg.2026.1805629
