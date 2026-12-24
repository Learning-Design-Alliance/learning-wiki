---
type: claim
title: "Online participants who had practised fractions with an AI assistant solved fewer unaided test problems than a control group in two randomised experiments by one team, and skipped more in the first; another team's experiment detected no reliable difference in solving"
description: "Online participants who had practised fractions with an AI assistant solved fewer unaided test problems than a control group in two randomised experiments by one team, and skipped more in the first; another team's experiment detected no reliable difference in solving"
id: ai-assistance-impairs-unassisted-fraction-performance-exp1
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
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
  - id: maier-et-al-2026
    resource: "https://doi.org/10.48550/arxiv.2609.20143"
    title: "Maier, S., Schwabe, K., Schneider, M., & Feuerriegel, S. (2026). Designing Against Deskilling: Metacognitive Feedback Reduces Cognitive Offloading to LLM Assistants. arXiv. [https://doi.org/10.48550/arxiv.2609.20143](https://doi.org/10.48550/arxiv.2609.20143)"
    author: "Maier, S., Schwabe, K., Schneider, M., & Feuerriegel, S."
    q: 3
    i: 0
    n: 283 adults in the two groups compared (704 in five groups)
    kind: causal
    rigour: 3
  - id: kumar-et-al-2026
    resource: "https://doi.org/10.48550/arxiv.2604.02677"
    title: "Kumar, H., Mu, J., Vincentius, J., & Anderson, A. (2026). Human Thinking under Plural LLM Assistance: Mathematical Problem Solving and Open-Ended Writing. arXiv. [https://doi.org/10.48550/arxiv.2604.02677](https://doi.org/10.48550/arxiv.2604.02677)"
    author: "Kumar, H., Mu, J., Vincentius, J., & Anderson, A."
    q: 3
    i: "?"
    n: 315 adults in four groups
    kind: causal
    rigour: 2
---

# Online participants who had practised fractions with an AI assistant solved fewer unaided test problems than a control group in two randomised experiments by one team, and skipped more in the first; another team's experiment detected no reliable difference in solving

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies (4 entries) · 3 causal `r2`–`r3` · `q3` · `i0`–`i2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 4 of 4 entries) · not reviewed by a person
> **Design limits** · Grace Liu 2026: the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q3 i2` After AI removal, the AI condition had a lower unassisted solve rate than controls (Cohen's d = -0.45). [→ Grace Liu 2026](#grace-liu-2026)
`q3 i1` The AI condition also skipped more test problems than controls (Cohen's d = 0.27), which the authors read as reduced persistence; the difference was not reliable in their second experiment. [→ Grace Liu 2026 (2)](#grace-liu-2026-2)
`q3 i0` In a preregistered experiment on fraction problems, access to a language model assistant during practice did not reliably lower unaided test scores. [→ Maier et al. 2026](#maier-et-al-2026)
`q3 i?` In an online experiment, an AI tutor that gave hints after the learner's own attempt raised unassisted maths scores over practice with no feedback. [→ Kumar et al. 2026](#kumar-et-al-2026)

## Evidence

### Grace Liu 2026

Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey. (2026). AI Assistance Reduces Persistence and Hurts Independent Performance. Published as a conference paper at COLM 2026. https://arxiv.org/abs/2604.04721 [doi:10.48550/arxiv.2604.04721](https://doi.org/10.48550/arxiv.2604.04721)

`q3 · i2` · `causal · r2`

Randomized controlled experiment (N=354 recruited; 49 excluded, 305 analyzed: 185 AI, 120 control) on Prolific; the AI condition was presented with 12 fraction learning problems with a GPT-5 sidebar assistant available (problems could be skipped), then 3 unassisted test problems. The AI condition's test solve rate was lower, "Cohen's d=− 0.45". More control participants were excluded, which may have inflated this gap. A second experiment by the same team (585 analyzed) screened people with a pretest instead and again found a lower solve rate, by a smaller margin (0.71 against 0.77, p = 0.019, d = −0.20).

> "Participants in the AI condition had a lower solve rate (mean 0.57, s.d. 0.41) than participants in the control condition (mean 0.74, s.d. 0.34; t(303) =− 3.87, P< 0.001; Cohen's d=− 0.45, 95% CI [−0.69, −0.22])."

### Grace Liu 2026 (2)

Grace Liu, Brian Christian, Tsvetomira Dumbalska, Michiel A. Bakker, Rachit Dubey. (2026). AI Assistance Reduces Persistence and Hurts Independent Performance. Published as a conference paper at COLM 2026. https://arxiv.org/abs/2604.04721

`q3 · i1` · `causal · r2`

Same RCT; skipping was a deliberate decision not to engage since there was no penalty for wrong answers. The AI condition's test skip rate was higher, "Cohen's d= 0.27". In a second experiment by the same team (585 analyzed), the skip rates did not differ reliably (0.10 against 0.07, p = 0.239, d = 0.10).

> "Additionally, participants in the AI condition had a higher skip rate (mean 0.20, s.d. 0.36) than participants in the control condition (mean 0.11, s.d. 0.28; t(303) =2.34, P= 0.020; Cohen's d= 0.27, 95% CI [0.04, 0.51])."

### Maier et al. 2026

Maier, S., Schwabe, K., Schneider, M., & Feuerriegel, S. (2026). Designing Against Deskilling: Metacognitive Feedback Reduces Cognitive Offloading to LLM Assistants. arXiv. [https://doi.org/10.48550/arxiv.2609.20143](https://doi.org/10.48550/arxiv.2609.20143)

`q3 · preregistered randomised experiment` · `i0 · negligible difference, odds ratio 0.80, not statistically reliable` · `n=283 adults in the two groups compared (704 in five groups)` · `causal · r3`

Adults in the UK recruited online practised 10 fraction problems and then took six new fraction problems without help. This entry compares the 137 people who could ask a language model assistant for help with the 146 who had none. The assistant gave a full solution only when asked, and everyone saw the correct answer after each practice item. Unaided scores were similar and not reliably different (M = 0.62 with the assistant, 0.65 without; OR = 0.80, 95% CI 0.42 to 1.51, one-sided p = .244). Skipping was not tested as an outcome, and the wide interval does not rule out harm.

> "AI-only participants did not have significantly lower odds of answering a final test item correctly than control participants"

### Kumar et al. 2026

Kumar, H., Mu, J., Vincentius, J., & Anderson, A. (2026). Human Thinking under Plural LLM Assistance: Mathematical Problem Solving and Open-Ended Writing. arXiv. [https://doi.org/10.48550/arxiv.2604.02677](https://doi.org/10.48550/arxiv.2604.02677)

`q3 · randomised online experiment` · `i? · no effect size reported` · `n=315 adults in four groups` · `causal · r2`

315 adults in the United States worked on two mathematics problems of college-entrance level and then solved two matching problems without help after a short break. After answering each practice problem, one group discussed it with an AI tutor that gave hints and feedback and did not supply solutions directly; the control group moved on with no feedback. The tutor group got more test problems right (about 59% against about 42%, χ2(1) = 8.27, p = .004). The planned analysis did not run, so the authors call this test exploratory. The tutor came after the person's own attempt, unlike the assistant in the fraction experiment, and the control had no feedback.

> "the tutor effect was significant (Control vs. Tutor Only"

## Discussion

Two experiments used fraction practice with an optional assistant followed by an unaided test, and they do not agree. The first found lower scores and more skipping after the assistant was removed. The second found a small difference in the same direction that was not reliable. In the second study people saw the correct answer after every practice item, and the assistant gave full solutions only on request, which may have limited the harm; neither study tested this. A third experiment used a tutor that gave hints after the learner's own attempt and found higher unassisted scores. How the assistant is used and what it gives away appear to matter more than access alone.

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
- [University students given RL-timed GenAI access scored higher on an unassisted post-test than students with unrestricted access, but no higher than students with no access](rl-timed-genai-access-beats-always-allow-posttest.md) — related
- [DeepSeek-R1 assistance significantly improved junior anesthesiologists' decision scores versus unassisted juniors across accuracy, comprehensiveness, and safety](deepseek-r1-improved-junior-decision-scores.md) — related
- [Access to an LLM assistant during practice did not significantly lower subsequent unaided test performance](llm-access-no-significant-lower-unaided-performance.md) — a near replication with fraction problems and no reliable drop
- [Greater answer offloading during learning is associated with lower subsequent unaided performance (exploratory)](answer-offloading-associated-lower-unaided-performance-exploratory.md) — asking for more answers went with lower unaided scores in the near replication
- [In a statewide online algebra platform, students with lower pretest math scores skipped more items and whole domains, and harder items were skipped more](vle-item-skipping-nonignorable-missingness.md) — related
