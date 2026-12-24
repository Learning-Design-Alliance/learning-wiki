---
type: claim
title: Improvement across critique axes during iterative UI generation is not monotonic
description: Improvement across critique axes during iterative UI generation is not monotonic
id: non-monotonic-improvement-across-critique-axes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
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

# Improvement across critique axes during iterative UI generation is not monotonic

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` During the self-improving UI generation phases, improvement along different critique axes is not monotonic, which the authors attribute to the delicate interplay of components within a learning interactive. [→ Alisa Kovshov 2026](#alisa-kovshov-2026)

## Evidence

### Alisa Kovshov 2026

Alisa Kovshov, Anisha Choudhury, Anna Iurchenko, Amy Keeling, Avinatan Hassidim, Ayelet Shasha Evron, Ayça Çakmakli, Diana Akrong, Femi Olanubi, Gal Elidan, Ian Li, Ido Lerer, Katherine Chou, Lidan Hackmon, Michal Gordon, Nir Kerem, Niv Efron, Preeti Singh, Rena Levitt, Rotem Yulzary, Shlomi Ben Shimon, Sophie Allweis, Tracey Lee-Joe, Tzvika Stein, Yaniv Carmel, Yael Haramaty, Yishay Mor, Yossi Matias and Yuri Lev. (2026). Harnessing Generative UI for Education: Tailored Learning Interactives. Google Research. https://arxiv.org/abs/2609.20738 [doi:10.48550/arxiv.2609.20738](https://doi.org/10.48550/arxiv.2609.20738)

`q2 · i?` · `design · r2`

Observation from the breakdown of critique-failure percentages across the UI generation improvement rounds shown in Figure 6, covering the four critique categories. The authors' interpretation is that "improvement along different axes during the process is not monotonic."

> "Interestingly, improvement along different axes during the process is not monotonic because of the delicate interplay of components within a learning interactive."

## Discussion


## Related Claims
- [Iterative generate-then-refine with multi-axis critiques raises the share of generated simulations that pass all of the system's own critiques from 3.5% after first generation to 69.3% after 10 improvement rounds](generate-then-refine-raises-usable-simulations-3-5-to-69-3.md) — related
- [MAIC-UI, generating interactive STEM courseware from instructor documents, reported gains in learning agency in classroom deployment (attributed)](maic-ui-learning-agency-gains-attributed.md) — related
