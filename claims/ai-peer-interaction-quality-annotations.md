---
type: claim
title: "Expert annotation found nearly 20% of AI interactions contained a definitively incorrect statement, yet 86% of students accepted the AI explanation"
description: "Expert annotation found nearly 20% of AI interactions contained a definitively incorrect statement, yet 86% of students accepted the AI explanation"
id: ai-peer-interaction-quality-annotations
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-24
recheck_by: 2028
sources:
  - id: weijers-2025
    resource: "https://doi.org/10.48550/arXiv.2504.00408"
    title: "Weijers, R., Wu, D., Betts, H., Jacod, T., Guan, L. Y., Sujaya, V., Dev, K., Goel, T., Delooze, W., Rabbany, R., Wu, Y., Godbout, J.-F., & Pelrine, K. (2025). From Intuition to Understanding: Using AI Peers to Overcome Physics Misconceptions. [doi:10.48550/arXiv.2504.00408](https://doi.org/10.48550/arXiv.2504.00408)"
    author: "Weijers, R., Wu, D., Betts, H., Jacod, T., Guan, L. Y., Sujaya, V., Dev, K., Goel, T., Delooze, W., Rabbany, R., Wu, Y., Godbout, J.-F., & Pelrine, K."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Expert annotation found nearly 20% of AI interactions contained a definitively incorrect statement, yet 86% of students accepted the AI explanation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly
> **Design limits** · Weijers 2025: no comparison group (read from the study by two models, 2026-11-21)

## Subclaims
`q2 i?` Six physics graduate students grading all 822 treatment interactions found the AI made inaccurate or misleading statements in a substantial share of interactions, while most students accepted its explanations. [→ Weijers 2025](#weijers-2025)

## Evidence

### Weijers 2025

Weijers, R., Wu, D., Betts, H., Jacod, T., Guan, L. Y., Sujaya, V., Dev, K., Goel, T., Delooze, W., Rabbany, R., Wu, Y., Godbout, J.-F., & Pelrine, K. (2025). From Intuition to Understanding: Using AI Peers to Overcome Physics Misconceptions. [doi:10.48550/arXiv.2504.00408](https://doi.org/10.48550/arXiv.2504.00408)

`q2 · i?` · `causal · r2`

Human annotation of 822 interactions (2,395 dialogue turns) by six physics graduate students against 6 criteria: 55% of interactions explained the key concept clearly, 11% explained it inaccurately; 36% contained at least one ambiguous or misleading statement; 86% of students accepted the explanation. "Nearly 20% of interactions contain at least one definitively incorrect statement".

> "Nearly 20% of interactions contain at least one definitively incorrect statement. Furthermore, we also analyzed whether the AI made ambiguous or misleading statements"

## Studies bearing on this claim

<!-- synthesis:start -->
*Do learners notice when the AI helping them is wrong?* This table gathers the studies behind this claim and the 8 narrower claims that bear on it: **12 distinct studies** (6 causal, 3 review, 1 design, 1 qualitative, 1 theoretical), `q1`–`q3`, 2 of 12 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Weijers 2025](https://doi.org/10.48550/arxiv.2504.00408) | q2 · causal · r2 | i? | this claim |
| [Lars Krupp 2024](https://doi.org/10.3233/faia240195) | q1 · causal · r1 | i? | [Physics students rated as correct 57% of the ChatGPT answers that experts judged incorrect](chatgpt-answer-overtrust-fpr-57-percent.md) (supports) |
| [Holger Maus 2026](https://doi.org/10.1142/s2661339526500125) | q2 · design · r2 | i? | [Despite ECD grounding, about 20% of the LLM-generated feedback contained minor to substant](llm-feedback-20-percent-errors.md) (supports) |
| [Wei J and Shang Y 2026](https://doi.org/10.3389/fpsyg.2026.1965371) | q2 · review · r2 | i? | [Checking can coexist with unresolved errors: 7 of 15 students failed a task containing pla](checking-coexists-with-unresolved-error-zhang.md) (supports) |
| [Zhao J 2026](https://doi.org/10.3389/feduc.2026.1907589) | q2 · review · r3 | i? | [Warning labels alone did not improve performance or reduce reliance on GenAI advice, and s](genai-warning-labels-insufficient-reliance.md) (supports) |
| [Taylor A. W. R. 2026](https://doi.org/10.1111/tct.70360) | q2 · qualitative · r3 | i? | [Students rarely cross-check ChatGPT outputs, and use it most on topics where they have lea](students-rarely-cross-check-chatgpt-errors.md) (supports) |
| [Malikova Z 2026](https://doi.org/10.3389/feduc.2026.1964629) | q2 · review · r3 | i3 | [Students did not consistently detect scientific errors in ChatGPT responses, and students ](prior-knowledge-supports-critical-ai-evaluation.md) (qualifies) |
| [Lovett 2026](https://doi.org/10.1177/15344843261470602) | q3 · theoretical · r3 | i? | [Surface validation can function while substantive validation fails: most participants dete](surface-validation-works-substantive-validation-fails.md) (qualifies) |
| [Ren S 2026](https://doi.org/10.3389/fpsyg.2026.1926110) | q3 · causal · r2 | i? | [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (qualifies) |
| [Tao et al. 2026](https://doi.org/10.48550/arxiv.2609.23936) | q3 · causal · r2 | i? | [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (qualifies) |
| [Buçinca et al. 2021](https://doi.org/10.1145/3449287) | q3 · causal · r2 | i1 · small effect, d = 0.36 | [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (qualifies) |
| [Vejandla et al. 2025](https://doi.org/10.1038/s41598-025-30506-3) | q3 · causal · r2 | i? | [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [Generative AI-generated hints can be as effective as human-generated hints for mathematics performance, but ensuring accuracy requires validation procedures that discard a substantial share of generated hints](genai-hints-effective-but-require-validation.md) — the general claim this finding bears on, with the studies behind it
- [GPT-4 grading feedback sounds plausible but frequently contains incorrect or misleading statements](gpt4-feedback-plausible-but-misleading.md) — related
- [General-purpose LLMs show accuracy and reliability limits, including hallucinations and task-specific accuracy below perfect, making them risky as expert advice sources](llm-accuracy-hallucination-coaching-risk.md) — a broader claim this one bears on
- [Students discussing their errors with an AI peer answered about 68-71% of matched post-test questions correctly whether the AI had explained the key concept clearly or inaccurately](post-test-performance-independent-of-ai-explanation-quality.md) — related
- [GPT-4 tends to assume feedback is correct when it sounds convincing but incorrectly identifies the student error or provides an invalid suggestion, and has a high false positive rate on the diagnostic label.](gpt4-feedback-evaluation-shortcomings.md) — related
- [The author judges 26 of GPT-4's free-response explanations entirely correct at the expert level, while GPT-3.5's wrong-answer explanations erred randomly or self-inconsistently](gpt4-free-responses-expert-level.md) — related
- [ChatGPT 3.5's corrections of the learner's summary were wrong or misleading, picking up only some of the issues a human expert found](chatgpt-35-corrections-wrong-or-misleading.md) — related
