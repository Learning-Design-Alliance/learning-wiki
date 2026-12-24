---
type: claim
title: Instruction type predicts post-test performance with a large effect size after controls (linear and quantile regression)
description: Instruction type predicts post-test performance with a large effect size after controls (linear and quantile regression)
id: ai-tutor-regression-large-effect-size
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: kestin-2025
    resource: "https://doi.org/10.1038/s41598-025-97652-6"
    title: "Kestin, G., Miller, K., Klales, A., Milbourne, T. & Ponti, G. (2025). AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. Scientific Reports 15:17458. https://doi.org/10.1038/s41598-025-97652-6"
    author: "Kestin, G., Miller, K., Klales, A., Milbourne, T. & Ponti, G."
    q: 3
    i: 2
    kind: causal
    rigour: 2
---

# Instruction type predicts post-test performance with a large effect size after controls (linear and quantile regression)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i2` medium
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Kestin 2025: the intervention came bundled with another change; groups were assigned but students were analysed as independent (read from the study by two models, 2026-10-25)

## Subclaims
`q3 i2` Controlling for prior proficiency, ChatGPT experience, topic, test version and time on task, AI tutoring shows a large effect on post-test scores (0.63 SD; 0.73–1.3 SD by quantile regression). [→ Kestin 2025](#kestin-2025)

## Evidence

### Kestin 2025

Kestin, G., Miller, K., Klales, A., Milbourne, T. & Ponti, G. (2025). AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. Scientific Reports 15:17458. https://doi.org/10.1038/s41598-025-97652-6

`q3 · i2` · `causal · r2`

Linear regression model (Table S1) clustered at the student level in the crossover RCT, controlling for pre-test, midterm, FCI, ChatGPT experience, topic, test version and time on task; the "effect size of 0.63" was deemed an underestimation.

> "While the linear regression suggests an effect size of 0.63, this is an underestimation due to ceiling effect; a quantile regression allows us to provide an estimate of the effect size that avoids ceiling effect in the post-test scores. Such an analysis provides an effect size in the range of 0.73 to 1.3 standard deviations."

## Discussion


## Related Claims
- [The AI-tutoring advantage holds across prior-ability and scientific-attitude subpopulations](ai-tutor-advantage-holds-subpopulations.md) — related
- [Students learn more with a research-based AI tutor than with in-class active learning on identical content (post-test scores)](ai-tutor-beats-active-learning-post-test.md) — possibly the same claim (merge candidate)
- [AI access raises immediate unaided test scores by 7.2 percentage points (0.28 SD) after a timed learning phase](genai-access-raises-immediate-test-scores.md) — related
- [In the Java-based CS1 course at TU Delft, GATs significantly improved immediate post-intervention performance pooled across topics, driven mainly by the While-loop intervention](gats-improve-immediate-performance-tu-delft.md) — related
- [GLAT scores predicted performance on GenAI-supported tasks better than perceived ChatGPT proficiency](glat-predicts-task-performance-better-than-self-report.md) — related
- [Students who sent more and longer in-class chat messages scored higher on module tests in a MAIC course](chat-engagement-predicts-test-scores.md) — related
- [In one RCT, a content-rich prompt-engineered generative AI chat tutor improved performance and engagement in a Harvard physics course](genai-chat-tutor-rct-physics-improved-performance.md) — related
- [Real-time interaction with AI tools significantly predicts academic performance in linear regression](rti-ai-predicts-academic-performance-regression.md) — related
- [Real-time interaction with AI tools significantly predicts learning experience in linear regression](rti-ai-predicts-learning-experience-regression.md) — related
