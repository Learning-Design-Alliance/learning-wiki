---
type: product
id: asreview
title: ASReview
description: ASReview is an open-source machine-learning platform developed for efficient abstract screening in systematic reviews by iteratively prioritizing records for reviewer classification.
product_kind: software
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-21
---

# ASReview

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
ASReview is an open-source machine-learning platform developed for efficient abstract screening in systematic reviews by iteratively prioritizing records for reviewer classification.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **ASReview open-source machine-learning abstract screening software**: ASReview is an open-source machine-learning tool for abstract screening in systematic reviews, used in this study's retrospective simulation. The article states that "the ASReview software, an open-source platform, provides multiple learning algorithms for both feature extraction and classification." Researchers install it, load a study database (titles and abstracts), classify a small initial subset, then choose a feature extraction method, classifier, balancing strategy (default dynamic resampling), and query strategy (default certainty-based sampling). The algorithm iteratively suggests the study predicted most relevant for the reviewer's include/exclude decision. (Campos et al. (2024))
- **ASReview Lab with the SAFE procedure for machine-learning-assisted systematic review screening**: The review used ASReview Lab (version 2.1.1) to prioritize records for title-abstract screening via active learning, following the five-step SAFE stopping procedure: random training-set screening, model-prioritized review with the ELAS-u4 model, stopping after at least 50 consecutive irrelevant records, a second pass with ELAS-h3, and quality assurance of the 10 highest- and lowest-ranked unscreened records. The authors state that "ASReview was used to prioritize records for screening, and screening continued until the predefined stopping rules (SAFE…) were met." Of 2,822 deduplicated records, 477 were manually reviewed and 32 studies included. (Arianpoor Arash et al. (2026))
- **ASReview COVID-19 plugin with three automatically updated datasets**: The COVID-19 extension for ASReview "contained three databases that are updated automatically whenever a new version is released by the owners of the data": the CORD-19 database of COVID-19 and other coronavirus research (updated daily), a daily subset of studies published after December 1st, 2019, and a dataset of COVID-19 preprints from over 15 preprint servers published since January 1st, 2020 (updated weekly). Preprints are not readily available through regular search engines such as PubMed, so their inclusion added value. (van de Schoot et al. (2021))

### Claims
- [In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened](../claims/asreview-simulation-wss95-average-83-percent.md) [+W]

## Related Products and Programmes
-

## Key Sources
- Campos, D. G., Fütterer, T., Gfrörer, T., Lavelle-Hill, R., Murayama, K., König, L., Hecht, M., Zitzmann, S., & Scherer, R. (2024). Screening Smarter, Not Harder: A Comparative Analysis of Machine Learning Screening Algorithms and Heuristic Stopping Criteria for Systematic Reviews in Educational Research. Educational Psychology Review. https://doi.org/10.1007/s10648-024-09862-5
- Arianpoor Arash, Pena Alexia, Mercer Annette, Cox Jennifer, Lekkas Dimitra, Geronimo Francis Ruel, Waldron Heidi, Randal John, Dabner Marcus, Lynagh Marita, Pather Nalini, Shepherd Nicole, Robb Nigel, Berdin Rose, Wilkinson Tim, Hu Wendy, Shulruf Boaz, Huang Pin-Hsiang. (2026). Socioeconomic and economic factors affecting access and progression in medical schools: a systematic review and meta-analysis. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.6
- Rakesh, D., Lee, P. A., Gaikwad, A., & McLaughlin, K. A. (2025). Annual Research Review: Associations of socioeconomic status with cognitive function, language ability, and academic achievement in youth: a systematic review of mechanisms and protective factors. Journal of Child Psychology and Psychiatry, 66(4), 417–439. https://doi.org/10.1111/jcpp.14082
- van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L. (2021). An open source machine learning framework for efficient and transparent systematic reviews. Nature Machine Intelligence, 3, 125–133. https://doi.org/10.1038/s42256-020-00287-7
