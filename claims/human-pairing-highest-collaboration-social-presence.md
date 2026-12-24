---
type: claim
title: Human–human pair programming fostered the highest perceptions of collaboration and social presence, surpassing both AI-assisted and individual conditions
description: Human–human pair programming fostered the highest perceptions of collaboration and social presence, surpassing both AI-assisted and individual conditions
id: human-pairing-highest-collaboration-social-presence
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: fan-2025
    resource: "https://doi.org/10.1186/s40594-025-00537-3"
    title: "Fan, G., Liu, D., Zhang, R., & Pan, L. (2025). The impact of AI-assisted pair programming on student motivation, programming anxiety, collaborative learning, and programming performance: a comparative study with traditional pair programming and individual approaches. International Journal of STEM Education. https://doi.org/10.1186/s40594-025-00537-3"
    author: "Fan, G., Liu, D., Zhang, R., & Pan, L."
    q: 3
    i: 2
    kind: causal
    rigour: 2
  - id: daryanto-et-al-2026
    resource: "https://doi.org/10.1145/3772318.3791773"
    title: "Daryanto, T., Ding, X., Ping, K., Wilhelm, L. T., Chen, Y., Brown, C., & Rho, E. H. (2026). Human-Human-AI Triadic Programming: Uncovering the Role of AI Agent and the Value of Human Partner in Collaborative Learning. *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems*, 1-21. [https://doi.org/10.1145/3772318.3791773](https://doi.org/10.1145/3772318.3791773)"
    author: "Daryanto, T., Ding, X., Ping, K., Wilhelm, L. T., Chen, Y., Brown, C., & Rho, E. H."
    q: 3
    i: "?"
    n: 20 computer science students in 10 pairs
    kind: causal
    rigour: 2
---

# Human–human pair programming fostered the highest perceptions of collaboration and social presence, surpassing both AI-assisted and individual conditions

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3` · `i2` medium · n=20 computer science students in 10 pairs
> **Currency** · newest study 2026 · 1 of 2 entries checked against their sources (automated) · not reviewed by a person

## Subclaims
`q3 i2` Human–human pairs scored significantly higher than both AI-assisted groups on collaborative learning (η2p = 0.234) and higher than all other groups on social presence (η2p = 0.198). [→ Fan 2025](#fan-2025)
`q3 i?` In a small experiment, programmers working with a human partner and an AI helper reported more collaborative learning and social presence than when working with the AI alone. [→ Daryanto et al. 2026](#daryanto-et-al-2026)

## Evidence

### Fan 2025

Fan, G., Liu, D., Zhang, R., & Pan, L. (2025). The impact of AI-assisted pair programming on student motivation, programming anxiety, collaborative learning, and programming performance: a comparative study with traditional pair programming and individual approaches. International Journal of STEM Education. https://doi.org/10.1186/s40594-025-00537-3

`q3 · i2` · `causal · r2`

MANOVA on CLS and SPQ at T3 in the 234-student quasi-experiment showed a significant multivariate effect, Wilks' λ = 0.742, F(6, 458) = 12.376, p < 0.001, η2p = 0.139; univariate CLS effect η2p = 0.234 and SPQ effect η2p = 0.198, with the Human–Human Pair group "scored significantly higher than both AI-Assisted groups".

> "Post hoc comparisons using the Tukey HSD test revealed that for CLS, the Human–Human Pair group scored significantly higher than both AI-Assisted groups (pGPT-3.5 = 0.031, pClaude 3 = 0.047), which in turn scored significantly higher than the Individual group (all ps < 0.001)."

### Daryanto et al. 2026

Daryanto, T., Ding, X., Ping, K., Wilhelm, L. T., Chen, Y., Brown, C., & Rho, E. H. (2026). Human-Human-AI Triadic Programming: Uncovering the Role of AI Agent and the Value of Human Partner in Collaborative Learning. *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems*, 1-21. [https://doi.org/10.1145/3772318.3791773](https://doi.org/10.1145/3772318.3791773)

`q3 · within-subjects experiment, order counterbalanced` · `i? · no effect size reported` · `n=20 computer science students in 10 pairs` · `causal · r2`

20 computer science students, in pairs who already knew each other, solved programming problems in three ways: two people sharing one AI helper, two people each with their own AI helper, and one person alone with an AI helper. Order was counterbalanced, and after each task they filled in the same two questionnaires as the original study. Ratings of collaborative learning (F(2, 37) = 7.31, p < .01) and social presence (F(2, 37) = 9.45, p < .001) were higher in both conditions with a human partner than with AI alone. Every condition included AI and there was no group of two people without it, so the study shows the value of adding a person, not that human pairs without AI rate highest.

> "participants in both HHAI conditions reported significantly higher social presence"

## Discussion

A second, much smaller experiment used the same questionnaires and also found that people felt more collaboration and social presence with a human partner than with AI alone. Its human pairs always had an AI helper, so it does not test the ranking of human pairs without AI. It suggests that the human partner matters, and that adding AI to a pair need not remove the benefit. Both studies rely on self-ratings straight after the work, and neither shows that a stronger sense of presence led to more learning.

## Related Claims
- [AI-assisted pair programming significantly increased undergraduate intrinsic motivation compared to individual programming, with outcomes comparable to human–human pair programming](ai-assisted-pair-programming-increases-intrinsic-motivation.md) — related
- [AI-assisted pair programming groups outperformed both individual and human–human pair groups on programming performance](ai-assisted-pair-programming-outperforms-on-performance.md) — related
- [Perceived usefulness of the AI assistant significantly and partially mediated the relationship between AI-assisted programming and collaborative outcomes and performance](perceived-usefulness-mediation-ai-programming-outcomes.md) — related
- [AI-assisted pair programming significantly reduced programming anxiety compared to individual programming](ai-assisted-pair-programming-reduces-programming-anxiety.md) — related
- [Students on AI-inclusive teams showed lower participation, responsivity, and social impact in discourse than students on all-human teams](ai-presence-lowers-human-gca-relational-integration.md) — a study of teams in which adding AI went with less participation and social impact
