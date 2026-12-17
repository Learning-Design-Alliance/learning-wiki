---
type: strategy
id: pedagogy-benchmark-guided-model-selection-strategy
title: Use pedagogical knowledge benchmarks to guide model selection and fine-tuning for educational AI, with ethical guardrails and human-in-the-loop deployment
description: "The authors recommend that EdTech product developers use their leaderboards as \"a practical guide for model selection, enabling them to make informed decisions that balance pedagogical performance with the inference c..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
sources:
  - id: lelièvre-2025
    resource: "https://arxiv.org/abs/2506.18710"
    title: "Lelièvre, M., Waldock, A., Liu, M., Valdes Aspillaga, N., Mackintosh, A., Ogando Portela, M. J., Lee, J., Atherton, P., Ince, R. A. A., & Garrod, O. G. B. (2025). Benchmarking the Pedagogical Knowledge of Large Language Models. https://arxiv.org/abs/2506.18710"
    author: "Lelièvre, M., Waldock, A., Liu, M., Valdes Aspillaga, N., Mackintosh, A., Ogando Portela, M. J., Lee, J., Atherton, P., Ince, R. A. A., & Garrod, O. G. B"
---

# Use pedagogical knowledge benchmarks to guide model selection and fine-tuning for educational AI, with ethical guardrails and human-in-the-loop deployment

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
The authors recommend that EdTech product developers use their leaderboards as "a practical guide for model selection, enabling them to make informed decisions that balance pedagogical performance with the inference cost and latency constraints of their specific tools", and that model developers use the benchmarks to guide fine-tuning of pedagogical practice. They further call for research into responsible deployment, including "clearethicalguardrails", user training protocols, and human-in-the-loop systems that augment rather than replace teacher professionalism.

## Design Implications

### Context
#### Requirements
- Access to the benchmark leaderboards and inference cost data for candidate models; awareness of the application's cost, performance and deployment constraints
#### Constraints
- The benchmarks assess pedagogical knowledge only and cannot measure practical dimensions of teaching such as classroom management or the ability to inspire learners; MCQ formats do not evaluate generative or interactive capabilities

### Target Learners
- education technology product developers
- large language model developers
- policy makers deploying AI in education

### Target Learning Goals
- selecting and improving LLMs for pedagogically sound educational applications

## Related Strategies

- [Convene cross-functional generative AI task forces to guide ethical adoption decisions and procurement](cross-functional-generative-ai-task-force.md)
- [Build educational AI with pedagogical guardrails such as withholding direct solutions and embedded reflection steps](pedagogical-guardrails-educational-ai.md)
- [Center co-design with teachers and students throughout AI tool R&D, using human-in-the-loop workflows as a primary risk mitigation](co-design-human-in-the-loop-ai-edtech-strategy.md)
- [Evaluate and mitigate sentiment bias across sensitive attributes before deploying LLM forum support](evaluate-mitigate-llm-sentiment-bias-before-deployment.md)
- [Benchmark AI assistants on specialized educational tasks before classroom deployment](benchmark-ai-assistants-before-classroom-deployment.md)
- [Deploy fine-tuned compact local 8B LLMs as free classroom and home story generators with adult human oversight and safety filtering](local-compact-llm-story-generation-with-oversight.md)
- [Deploy quantized adapted small models offline with a teacher in the loop rather than as autonomous graders](teacher-in-the-loop-offline-small-model-deployment.md)
- [Match LLM deployment role in language education to the model's assessed proficiency level](match-llm-role-to-assessed-proficiency.md)
- [Use domain-specific fine-tuning of open-source diffusion models to build trustworthy generative AI tools for specialized technical domains](domain-specific-fine-tuning-for-trustworthy-generative-ai.md)
- [Prioritize teacher-centered AI implementations that enhance rather than replace human expertise](teacher-centered-ai-implementation-priority.md)
- [Map identified procedural-training gaps to targeted simulation design features, including timed scenarios, embedded consent tasks, ethical scenarios, modular practice, feedback loops, and milestone-based benchmarks](simulation-design-features-mapped-to-cvc-training-gaps.md)
- [Shift institutional professional development toward Pedagogical AI Orchestration and require human validation filters for AI feedback](pedagogical-ai-orchestration-training-and-guardrails.md)
- [Benchmark studies should report exact model identifiers, inference settings, and whether fallback routing is enabled](report-model-identifiers-and-fallback-routing.md)

## Examples
-

## Key Sources
- Lelièvre, M., Waldock, A., Liu, M., Valdes Aspillaga, N., Mackintosh, A., Ogando Portela, M. J., Lee, J., Atherton, P., Ince, R. A. A., & Garrod, O. G. B. (2025). Benchmarking the Pedagogical Knowledge of Large Language Models. https://arxiv.org/abs/2506.18710
