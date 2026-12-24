---
type: claim
title: "Students working with a human partner reported more collaboration and social presence than students working with only an AI partner or alone"
description: "Students working with a human partner reported more collaboration and social presence than students working with only an AI partner or alone"
id: human-pairing-highest-collaboration-social-presence
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: fan-2025
    resource: "https://doi.org/10.1186/s40594-025-00537-3"
    title: "Fan, G., Liu, D., Zhang, R., & Pan, L. (2025). The impact of AI-assisted pair programming on student motivation, programming anxiety, collaborative learning, and programming performance: a comparative study with traditional pair programming and individual approaches. International Journal of STEM Education. https://doi.org/10.1186/s40594-025-00537-3"
    author: "Fan, G., Liu, D., Zhang, R., & Pan, L."
    q: 2
    i: 1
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

# Students working with a human partner reported more collaboration and social presence than students working with only an AI partner or alone

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q2`–`q3` · `i1` small · n=20 computer science students in 10 pairs
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q2 i1` Human–human pairs rated collaborative learning (d = 0.30) and social presence (d = 0.43) higher than AI-assisted students did, and students working alone gave the lowest ratings on both. [→ Fan 2025](#fan-2025)

## Evidence

### Fan 2025

Fan, G., Liu, D., Zhang, R., & Pan, L. (2025). The impact of AI-assisted pair programming on student motivation, programming anxiety, collaborative learning, and programming performance: a comparative study with traditional pair programming and individual approaches. International Journal of STEM Education. https://doi.org/10.1186/s40594-025-00537-3

`q2 · i1` · `causal · r2`

MANOVA on CLS and SPQ at T3 in the 234-student quasi-experiment showed a significant multivariate effect, Wilks' λ = 0.742, F(6, 458) = 12.376, p < 0.001, η2p = 0.139; the overall group effects were η2p = 0.234 for collaborative learning (CLS) and η2p = 0.198 for social presence (SPQ), both self-report scales. Against the two AI-assisted groups combined, the human pairs' advantage was d = 0.298 on CLS and d = 0.425 on SPQ. On CLS, the Human–Human Pair group "scored significantly higher than both AI-Assisted groups".

> "Post hoc comparisons using the Tukey HSD test revealed that for CLS, the Human–Human Pair group scored significantly higher than both AI-Assisted groups (pGPT-3.5 = 0.031, pClaude 3 = 0.047), which in turn scored significantly higher than the Individual group (all ps < 0.001)."

### Daryanto et al. 2026

Daryanto, T., Ding, X., Ping, K., Wilhelm, L. T., Chen, Y., Brown, C., & Rho, E. H. (2026). Human-Human-AI Triadic Programming: Uncovering the Role of AI Agent and the Value of Human Partner in Collaborative Learning. *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems*, 1-21. [https://doi.org/10.1145/3772318.3791773](https://doi.org/10.1145/3772318.3791773)

`q3 · within-subjects experiment, order counterbalanced` · `i? · no effect size reported` · `n=20 computer science students in 10 pairs` · `causal · r2`

20 computer science students, in pairs who already knew each other, solved programming problems in three ways: two people sharing one AI helper, two people each with their own AI helper, and one person alone with an AI helper. Order was counterbalanced, and after each task they filled in the same two questionnaires as the original study. Ratings of collaborative learning (F(2, 37) = 7.31, p < .01) and social presence (F(2, 37) = 9.45, p < .001) were higher in both conditions with a human partner than with AI alone. Every condition included AI and there was no group of two people without it, so the study shows the value of adding a person, not that human pairs without AI rate highest.

> "participants in both HHAI conditions reported significantly higher social presence"

## Studies bearing on this claim

<!-- synthesis:start -->
*Does an AI partner or companion give learners the sense of company that a human partner does?* This table gathers the studies behind this claim and the 3 narrower claims that bear on it: **5 distinct studies** (3 causal, 2 qualitative), `q2`–`q3`, 1 of 5 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Fan 2025](https://doi.org/10.1186/s40594-025-00537-3) | q2 · causal · r2 | i1 | this claim |
| [Daryanto et al. 2026](https://doi.org/10.1145/3772318.3791773) | q3 · causal · r2 | i? | this claim |
| [Qian Xu 2026](https://doi.org/10.3390/educsci16020278) | q3 · causal · r1 | i? | [Learners using the learning-pal feature did not differ significantly in perceived social p](learning-pal-did-not-increase-social-presence.md) (qualifies) |
| [social-shared](https://doi.org/10.1145/3816972) | q2 · qualitative · r2 | i? | [Both students and teachers believe AI cannot capture social dynamics and emotional feeling](ai-cannot-capture-social-emotional-dynamics.md) (supports) |
| [Annamalai N 2026](https://doi.org/10.3389/fpsyg.2026.1875727) | q2 · qualitative · r3 | i? | [Students experience a perceived sense of support and connectedness through conversational ](chatgpt-perceived-relatedness-support.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

A second, much smaller experiment used the same questionnaires and also found that people felt more collaboration and social presence with a human partner than with AI alone. Its human pairs always had an AI helper, so it does not test the ranking of human pairs without AI. It suggests that the human partner matters, and that adding AI to a pair need not remove the benefit. Both studies rely on self-ratings straight after the work, and neither shows that a stronger sense of presence led to more learning.

## Related Claims
- [AI-assisted pair programming significantly increased undergraduate intrinsic motivation compared to individual programming, with outcomes comparable to human–human pair programming](ai-assisted-pair-programming-increases-intrinsic-motivation.md) — related
- [AI-assisted pair programming groups outperformed both individual and human–human pair groups on programming performance](ai-assisted-pair-programming-outperforms-on-performance.md) — related
- [Perceived usefulness of the AI assistant significantly and partially mediated the relationship between AI-assisted programming and collaborative outcomes and performance](perceived-usefulness-mediation-ai-programming-outcomes.md) — related
- [AI-assisted pair programming significantly reduced programming anxiety compared to individual programming](ai-assisted-pair-programming-reduces-programming-anxiety.md) — related
- [Students on AI-inclusive teams showed lower participation, responsivity, and social impact in discourse than students on all-human teams](ai-presence-lowers-human-gca-relational-integration.md) — a study of teams in which adding AI went with less participation and social impact
