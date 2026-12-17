---
type: strategy
id: llm-utilization-guidelines-permitted-prohibited-uses
title: Structured LLM utilization guidelines with permitted and prohibited uses and logged supervision
description: A supervision protocol governing resident–LLM interaction during case analysis.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
sources:
  - id: wang-pengru-2026
    resource: "https://doi.org/10.1186/s12909-026-09650-5"
    title: "Wang Pengru, Li He, Tu Dingyuan, Qu Huilong, Chang Mengli, Zhang Qiying, Xu Gan, Li Bo, Wang Yingtian, Xu Wei. (2026). Teacher–student–machine interaction autonomous learning: a structured LLM-integrated framework for developing independent clinical reasoning in residency training. BMC Medical Education. https://doi.org/10.1186/s12909-026-09650-5"
    author: Wang Pengru, Li He, Tu Dingyuan, Qu Huilong, Chang Mengli, Zhang Qiying, Xu Gan, Li Bo, Wang Yingtian, Xu Wei
---

# Structured LLM utilization guidelines with permitted and prohibited uses and logged supervision

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (6 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
A supervision protocol governing resident–LLM interaction during case analysis. "Permitted uses included clarification of medical concepts, verification of anatomical relationships, and exploration of diagnostic logic", while requesting specific diagnoses, generating differential diagnosis lists, ranking diagnoses without prior resident reasoning, and soliciting treatment recommendations were prohibited. Residents documented queries, responses, and annotations on whether LLM information was accepted, modified, or rejected, informing individualized faculty feedback.

## Design Implications

### Context
#### Requirements
- Documentation of model queries, responses, and integration annotations reviewed by faculty
- Direct observation during synchronous instruction complemented by interaction-log review during asynchronous learning
#### Constraints
- Diagnostic requests, differential list generation, ranking without prior resident reasoning, and treatment recommendations are explicitly prohibited uses

### Target Learners
- orthopedic surgery residents using LLMs in case-based learning

### Target Learning Goals
- disciplined, critical engagement with AI-generated information
- preservation of resident-led diagnostic reasoning

### Affordances
- [Tsm Al Framework Supervised Llm Autonomous Learning](../designs/tsm-al-framework-supervised-llm-autonomous-learning.md)

## Claims

- [Appropriate LLM use scores of TSM-AL residents increased progressively over the 16-week intervention](../claims/appropriate-llm-use-scores-increase-progressively.md) [+W]
- [Between-group differences in diagnostic pathway completeness emerged only after 12 weeks of structured LLM-integrated training](../claims/diagnostic-pathway-completeness-diverges-late-training.md) [+W]
- [EPA level and global faculty rating distributions differed significantly in favor of TSM-AL residents in the unassisted final examination](../claims/epa-faculty-ratings-differ-unassisted-final.md) [+W]
- [Expert-aligned diagnostic accuracy favored TSM-AL residents on core problem identification and differential diagnosis matching, but not on primary diagnosis or initial investigation selection](../claims/expert-alignment-advantage-core-problem-differential.md) [+W]
- [TSM-AL residents scored significantly higher on the standardized patient examination despite equivalent baseline performance](../claims/standardized-patient-scores-higher-tsm-al.md) [+W]
- [TSM-AL residents achieved significantly higher clinical reasoning scores than traditionally taught residents on the final examination without LLM access](../claims/tsm-al-higher-unassisted-reasoning-scores.md) [+W]

## Related Strategies

- [Move beyond permit-or-restrict GenAI policies toward policies that clarify appropriate use, support equitable access, and extend rather than replace independent reasoning](genai-policy-clarify-access-extend-reasoning.md)
- [Institutional governance should establish practical conditions supporting AI literacy, learner agency, and critical evaluation rather than relying on prohibition and detection](governance-beyond-prohibition-detection.md)
- [Three-question clinical governance cycle for deployed AI tools](three-question-ai-clinical-governance-strategy.md)

## Examples
-

## Key Sources
- Wang Pengru, Li He, Tu Dingyuan, Qu Huilong, Chang Mengli, Zhang Qiying, Xu Gan, Li Bo, Wang Yingtian, Xu Wei. (2026). Teacher–student–machine interaction autonomous learning: a structured LLM-integrated framework for developing independent clinical reasoning in residency training. BMC Medical Education. https://doi.org/10.1186/s12909-026-09650-5
