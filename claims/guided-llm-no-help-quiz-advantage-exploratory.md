---
type: claim
title: "Undergraduates who used an LLM in a guided, reasoning-first way during statistics practice scored higher than those without an LLM on the last of three no-help quizzes, but not reliably on the first two"
description: "Undergraduates who used an LLM in a guided, reasoning-first way during statistics practice scored higher than those without an LLM on the last of three no-help quizzes, but not reliably on the first two"
id: guided-llm-no-help-quiz-advantage-exploratory
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: mohammad-amanlou-2026
    resource: "https://doi.org/10.48550/arXiv.2606.01375"
    title: "Amanlou, M., Amou-Jafari, Y., Bagheri, F., Boloukazari, F., Liviyan, M., Khodaverdi Nadrabadi, E., Sherafat, S., & Bahrak, B. (2026). Beyond Access: Guided LLM Scaffolding for Independent Learning in Undergraduate Statistics. In Y. Song et al. (Eds.), Proceedings of the 34th International Conference on Computers in Education. Asia-Pacific Society for Computers in Education. https://doi.org/10.48550/arXiv.2606.01375"
    author: "Amanlou, M., Amou-Jafari, Y., Bagheri, F., Boloukazari, F., Liviyan, M., Khodaverdi Nadrabadi, E., Sherafat, S., & Bahrak, B."
    q: 2
    i: 3
    kind: causal
    rigour: 2
---

# Undergraduates who used an LLM in a guided, reasoning-first way during statistics practice scored higher than those without an LLM on the last of three no-help quizzes, but not reliably on the first two

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2` · `i3` large
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i3` On Quiz 4 the guided group scored 23.17 points above the no-LLM group (Hedges' g = 0.95, 95% CI 5.29 to 39.49, p = .022) in an exploratory contrast; the 16.42-point difference from the unrestricted-LLM group was not reliable (g = 0.73, 95% CI -0.42 to 32.84, p = .079). [→ Mohammad Amanlou 2026](#mohammad-amanlou-2026)
`q2 i?` The three-group test for Quiz 4 was significant under Kruskal–Wallis (p = .045) but not under ANOVA (p = .055), and no reliable difference was detected on Quiz 2 (ANOVA p = .501) or Quiz 3 (p = .758). [→ Mohammad Amanlou 2026](#mohammad-amanlou-2026)

## Evidence

### Mohammad Amanlou 2026

Amanlou, M., Amou-Jafari, Y., Bagheri, F., Boloukazari, F., Liviyan, M., Khodaverdi Nadrabadi, E., Sherafat, S., & Bahrak, B. (2026). Beyond Access: Guided LLM Scaffolding for Independent Learning in Undergraduate Statistics. In Y. Song et al. (Eds.), Proceedings of the 34th International Conference on Computers in Education. Asia-Pacific Society for Computers in Education. https://doi.org/10.48550/arXiv.2606.01375

`q2 · i3` · `causal · r2`

In a four-week summer statistics programme at the University of Tehran, 50 undergraduates were placed by stratified manual balancing, not at random, in no-LLM, unrestricted-LLM or guided-LLM practice; 37 were analysed, in groups redefined by how they actually used the LLM (two students moved each way). Guided students got a short orientation and weekly reminders to ask for reasoning and stepwise hints, not answers, and to verify; as assigned, they followed more of the six rules than unrestricted users (3.21 against 2.43, d = 0.81, p = .025). Because the outcome groups were defined by behaviour after the start, the authors call the results associational. The Quiz 4 omnibus tests were ANOVA p = .055 and KW p = .045; Guided-LLM had the highest mean in all three intervention quizzes. Practice time did not differ reliably between groups.

> "Exploratory pairwise contrasts favored Guided-LLM over No-LLM by 23.17 points (95% bootstrap CI [5.29, 39.49], Hedges’ g = 0.95, Welch p = .022) and over Unrestricted-LLM by 16.42 points (95% bootstrap CI [−0.42, 32.84], Hedges’ g = 0.73, Welch p = .079)."

## Discussion

## Learner Variables
- [Statistical Reasoning](../learner-variables/statistical-reasoning.md) — outcome: measured as an outcome of the instruction studied

## Related Claims

- [Persistence and performance costs concentrate among participants who used the AI to obtain direct solutions, while hint-users resemble controls](persistence-costs-concentrated-among-direct-solution-users.md) — the general claim this finding bears on, with the studies behind it
- [No reliable difference was detected in statistics practice scores between undergraduates practising without an LLM, with unrestricted LLM use, or with guided LLM use](assisted-practice-scores-no-guided-advantage.md) — related
- [No reliable difference was detected on a statistics exam two weeks after the course between undergraduates who had practised with guided LLM use, unrestricted LLM use or no LLM](delayed-final-exam-directional-nonconfirmatory.md) — related
- [After the last of four statistics topics, undergraduates who practised without an LLM overrated their understanding, unrestricted LLM users underrated it, and guided LLM users were close to their quiz scores on average](guided-llm-self-assessment-calibration-alignment.md) — related
- [Weeks with LLM-generated multiple-choice retrieval practice produced significantly higher quiz scores than weeks without retrieval practice in college data science courses (r = 0.5860)](llm-generated-retrieval-practice-higher-quiz-accuracy.md) — related
