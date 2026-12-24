---
type: claim
title: In a randomized experiment on fraction problems, participants who used an AI assistant solved fewer unassisted test problems and skipped more than control participants
description: In a randomized experiment on fraction problems, participants who used an AI assistant solved fewer unassisted test problems and skipped more than control participants
id: ai-assistance-impairs-unassisted-fraction-performance-exp1
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-23
sources:
  - id: grace-liu-2026
    resource: "https://doi.org/10.48550/arxiv.2604.04721"
    title: "Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey. (2026). AI Assistance Reduces Persistence and Hurts Independent Performance. Published as a conference paper at COLM 2026. https://arxiv.org/abs/2604.04721 [doi:10.48550/arxiv.2604.04721](https://doi.org/10.48550/arxiv.2604.04721)"
    author: Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey
    q: 3
    i: 2
    kind: causal
    rigour: 2
  - id: grace-liu-2026-2
    resource: "https://arxiv.org/abs/2604.04721"
    title: "Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey. (2026). AI Assistance Reduces Persistence and Hurts Independent Performance. Published as a conference paper at COLM 2026. https://arxiv.org/abs/2604.04721"
    author: Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey
    q: 3
    i: 1
    kind: causal
    rigour: 2
---

# In a randomized experiment on fraction problems, participants who used an AI assistant solved fewer unassisted test problems and skipped more than control participants

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i1`–`i2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-23 (automated, 2 of 2 entries) · not reviewed by a person
> **Design limits** · Grace Liu 2026: the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q3 i2` After AI removal, the AI condition had a lower unassisted solve rate than controls (Cohen's d = -0.45). [→ Grace Liu 2026](#grace-liu-2026)
`q3 i1` The AI condition also skipped more test problems than controls (Cohen's d = 0.27), indicating reduced persistence. [→ Grace Liu 2026 (2)](#grace-liu-2026-2)

## Evidence

### Grace Liu 2026

Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey. (2026). AI Assistance Reduces Persistence and Hurts Independent Performance. Published as a conference paper at COLM 2026. https://arxiv.org/abs/2604.04721 [doi:10.48550/arxiv.2604.04721](https://doi.org/10.48550/arxiv.2604.04721)

`q3 · i2` · `causal · r2`

Randomized controlled experiment (N=354 recruited; 49 excluded, 305 analyzed: 185 AI, 120 control) on Prolific; the AI condition was presented with 12 fraction learning problems with a GPT-5 sidebar assistant available (problems could be skipped), then 3 unassisted test problems. The AI condition's test solve rate was lower, "Cohen's d=− 0.45".

> "Participants in the AI condition had a lower solve rate (mean 0.57, s.d. 0.41) than participants in the control condition (mean 0.74, s.d. 0.34; t(303) =− 3.87, P< 0.001; Cohen's d=− 0.45, 95% CI [−0.69, −0.22])."

### Grace Liu 2026 (2)

Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey. (2026). AI Assistance Reduces Persistence and Hurts Independent Performance. Published as a conference paper at COLM 2026. https://arxiv.org/abs/2604.04721

`q3 · i1` · `causal · r2`

Same RCT; skipping was a deliberate decision not to engage since there was no penalty for wrong answers. The AI condition's test skip rate was higher, "Cohen's d= 0.27".

> "Additionally, participants in the AI condition had a higher skip rate (mean 0.20, s.d. 0.36) than participants in the control condition (mean 0.11, s.d. 0.28; t(303) =2.34, P= 0.020; Cohen's d= 0.27, 95% CI [0.04, 0.51])."

## Discussion

## Related Claims

- [How genAI is used, not who uses it, predicts whether independent performance declines or improves](persistence-costs-concentrated-among-direct-solution-users.md) — the general claim this finding bears on, with the studies behind it
- [Experiment 2 replicates the unassisted-performance impairment with a pretest-based exclusion, but the aggregate skip-rate difference does not reach significance](ai-assistance-impairs-performance-replication-exp2.md) — related
- [AI assistance impairs unassisted performance and persistence in reading comprehension, replicating the fraction-task effects in a second domain](ai-assistance-impairs-reading-comprehension-exp3.md) — a narrower finding that bears on this claim
- [AI assistance reduces persistence: persistence costs concentrate among learners who used AI for direct solutions, not hints](ai-assistance-persistence-costs-direct-solutions.md) — a broader claim this one bears on
- [AI access raises immediate unaided test scores by 7.2 percentage points (0.28 SD) after a timed learning phase](genai-access-raises-immediate-test-scores.md) — reports the opposite
- [Unrestricted GPT-4 access in high-school mathematics raised assisted practice performance but left students worse off after withdrawal](gpt4-access-harms-learning-after-withdrawal.md) — related
- [In math problem solving, unassisted post-task test accuracy was highest after a tutor-plus-peers LLM arrangement, significantly above no agents and peers alone but not significantly above a tutor alone](tutor-plus-peers-strongest-unassisted-math-accuracy.md) — related
- [Effective intervention timing in AI-based instruction does not always mean immediate response; the interval between student difficulty and teacher intervention can allow independent problem solving](intervention-timing-delayed-response-independent-solving.md) — related
- [High-school students given GPT-4 access solved more problems in the moment but performed worse than controls once the tool was removed (review attribution)](gpt4-access-worse-after-removal-math.md) — related
- [In math problem solving, a tutor LLM alone significantly improved unassisted test accuracy over no-agent control, while peer-like error agents alone did not reach significance](tutor-alone-significant-peers-alone-not-math.md) — related
- [In a within-subjects study (N=24), learners using DBox achieved significantly higher correctness scores on unassisted test problems than learners using freely chosen baseline tools](dbox-higher-test-correctness-than-baseline.md) — reports the opposite
- [RL-timed GenAI access yields higher objective post-test scores than unrestricted access in higher education students](rl-timed-genai-access-beats-always-allow-posttest.md) — related
- [DeepSeek-R1 assistance significantly improved junior anesthesiologists' decision scores versus unassisted juniors across accuracy, comprehensiveness, and safety](deepseek-r1-improved-junior-decision-scores.md) — related
