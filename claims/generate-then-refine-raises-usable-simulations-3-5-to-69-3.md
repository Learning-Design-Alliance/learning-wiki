---
type: claim
title: "Iterative generate-then-refine with multi-axis critiques raises the share of generated simulations that pass all of the system's own critiques from 3.5% after first generation to 69.3% after 10 improvement rounds"
description: "Iterative generate-then-refine with multi-axis critiques raises the share of generated simulations that pass all of the system's own critiques from 3.5% after first generation to 69.3% after 10 improvement rounds"
id: generate-then-refine-raises-usable-simulations-3-5-to-69-3
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-22
sources:
  - id: alisa-kovshov-2026
    resource: "https://doi.org/10.48550/arxiv.2609.20738"
    title: "Alisa Kovshov, Anisha Choudhury, Anna Iurchenko, Amy Keeling, Avinatan Hassidim, Ayelet Shasha Evron, Ayça Çakmakli, Diana Akrong, Femi Olanubi, Gal Elidan, Ian Li, Ido Lerer, Katherine Chou, Lidan Hackmon, Michal Gordon, Nir Kerem, Niv Efron, Preeti Singh, Rena Levitt, Rotem Yulzary, Shlomi Ben Shimon, Sophie Allweis, Tracey Lee-Joe, Tzvika Stein, Yaniv Carmel, Yael Haramaty, Yishay Mor, Yossi Matias and Yuri Lev. (2026). Harnessing Generative UI for Education: Tailored Learning Interactives. Google Research. https://arxiv.org/abs/2609.20738 [doi:10.48550/arxiv.2609.20738](https://doi.org/10.48550/arxiv.2609.20738)"
    author: Alisa Kovshov, Anisha Choudhury, Anna Iurchenko, Amy Keeling, Avinatan Hassidim, Ayelet Shasha Evron, Ayça Çakmakli, Diana Akrong, Femi Olanubi, Gal Elidan, Ian Li, Ido Lerer, Katherine Chou, Lidan Hackmon, Michal Gordon, Nir Kerem, Niv Efron, Preeti Singh, Rena Levitt, Rotem Yulzary, Shlomi Ben Shimon, Sophie Allweis, Tracey Lee-Joe, Tzvika Stein, Yaniv Carmel, Yael Haramaty, Yishay Mor, Yossi Matias and Yuri Lev
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Iterative generate-then-refine with multi-axis critiques raises the share of generated simulations that pass all of the system's own critiques from 3.5% after first generation to 69.3% after 10 improvement rounds

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-22 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` Single-prompt Gen-UI generation passes all of the system's critiques only 3.5% of the time; iterative self-correction across visual, solution, telemetry and mechanical critiques raises the pass rate to 69.3% after 10 rounds. [→ Alisa Kovshov 2026](#alisa-kovshov-2026)

## Evidence

### Alisa Kovshov 2026

Alisa Kovshov, Anisha Choudhury, Anna Iurchenko, Amy Keeling, Avinatan Hassidim, Ayelet Shasha Evron, Ayça Çakmakli, Diana Akrong, Femi Olanubi, Gal Elidan, Ian Li, Ido Lerer, Katherine Chou, Lidan Hackmon, Michal Gordon, Nir Kerem, Niv Efron, Preeti Singh, Rena Levitt, Rotem Yulzary, Shlomi Ben Shimon, Sophie Allweis, Tracey Lee-Joe, Tzvika Stein, Yaniv Carmel, Yael Haramaty, Yishay Mor, Yossi Matias and Yuri Lev. (2026). Harnessing Generative UI for Education: Tailored Learning Interactives. Google Research. https://arxiv.org/abs/2609.20738 [doi:10.48550/arxiv.2609.20738](https://doi.org/10.48550/arxiv.2609.20738)

`q2 · i?` · `design · r2`

Numerical result of the generate-then-refine UI generation phase, given validated simulation ideas and levelled goals, summarized in Figure 5. A simulation counts as usable when it passes all of the system's own critiques, which are also the feedback that drives the refinement; learners were not involved. The article reports that "the percentage of usable simulations rises from a mere3.5%after the first generation to a69.3%after 10 generation improvement rounds."

> "the percentage of usable simulations rises from a mere3.5%after the first generation to a69.3%after 10 generation improvement rounds."

## Discussion


## Related Claims
- [In a usability study, 12 U.S. STEM teachers rated all generated learning interactives 7 or above for usability, averaging above 8.1, with 3 of 36 requests deemed too low quality to present](teacher-usability-study-average-rating-above-8-1.md) — related
- [Independent expert teachers accepted 86% of generated STEM learning interactives, rating most as good or excellent, with biology simulations weakest on aesthetics and UX](expert-rating-40-requests-86-percent-acceptance.md) — related
- [Improvement across critique axes during iterative UI generation is not monotonic](non-monotonic-improvement-across-critique-axes.md) — related
- [Review-revise iterations improve synthesized problem quality, with gains largely stabilizing by the third iteration](review-revise-iterations-quality-stabilizes.md) — related
- [Beam search-based self-refinement improves simulated solution alignment with predicted student behavior](beam-search-self-refinement-improves-solution-simulation.md) — related
- [Refinement gains stabilize or decline beyond three iterations, and beam-size gains become negligible beyond two samples](refinement-iterations-and-beam-size-tuning-results.md) — related
- [The authors argue that having students validate and iteratively refine AI-generated simulations strengthens physics understanding and problem-solving skills](student-validation-of-ai-simulations-promotes-understanding.md) — related
- [The system receives a good average usability rating (SUS 69.7, grade B) but with wide individual variation, which the authors take to suggest UI consistency issues](photon-fusion-sus-good-but-variable-usability.md) — related
- [The article argues that QIS education needs design-based research, which promotes iterative design, theory building, and evidence-based refinement in authentic learning contexts, beyond simply evaluating whether learning happened.](dbr-needed-for-qis-education.md) — related
