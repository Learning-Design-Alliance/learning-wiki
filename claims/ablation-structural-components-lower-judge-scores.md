---
type: claim
title: "Transcripts from a tutoring-agent system without its competency map and ontology constraints scored lower with an LLM judge than transcripts from the full system, most of all on challenge quality, intent alignment and domain grounding"
description: "Transcripts from a tutoring-agent system without its competency map and ontology constraints scored lower with an LLM judge than transcripts from the full system, most of all on challenge quality, intent alignment and domain grounding"
id: ablation-structural-components-lower-judge-scores
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
source_checked: 2026-12-05
sources:
  - id: hornung-2026
    resource: "https://doi.org/10.48550/arxiv.2608.07965"
    title: "Hornung, I., Marasinghe Arachchige, D., Kumarage, T., Agrawal, G., Deng, Y., Chen, Y.-C., & Liu, H. (2026). CyberAGENTS: Structured Autonomy for Agentic Gamified Learning in Cybersecurity. Preprint. https://arxiv.org/abs/2608.07965 [doi:10.48550/arxiv.2608.07965](https://doi.org/10.48550/arxiv.2608.07965)"
    author: "Hornung, I., Marasinghe Arachchige, D., Kumarage, T., Agrawal, G., Deng, Y., Chen, Y.-C., & Liu, H."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Transcripts from a tutoring-agent system without its competency map and ontology constraints scored lower with an LLM judge than transcripts from the full system, most of all on challenge quality, intent alignment and domain grounding

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q1 i?` The version without the competency map and ontology-based constraints scored lower on all reported LLM-judge dimensions, with the largest degradations in challenge quality, learner intent alignment, and domain grounding. [→ Hornung 2026](#hornung-2026)

## Evidence

### Hornung 2026

Hornung, I., Marasinghe Arachchige, D., Kumarage, T., Agrawal, G., Deng, Y., Chen, Y.-C., & Liu, H. (2026). CyberAGENTS: Structured Autonomy for Agentic Gamified Learning in Cybersecurity. Preprint. https://arxiv.org/abs/2608.07965 [doi:10.48550/arxiv.2608.07965](https://doi.org/10.48550/arxiv.2608.07965)

`q1 · i?` · `design · r2`

Preliminary ablation comparing the full CyberAGENTS framework (n=74 interactions) against an ablated version (n=26 interactions) without the competency map and ontology-based constraints, scored by the LLM-as-judge. Table 3 shows e.g. Challenge Quality 4.20 vs 3.46 and Domain Relevance 4.46 vs 3.77. The transcripts were not paired and no significance test is reported; the authors interpret the difference descriptively.

> "Compared with the full system, the ablation yields lower scores on all reported dimensions and the largest degradations appear in challenge quality, learner intent alignment, and domain grounding"

## Discussion


## Related Claims
- [Pipeline components play complementary roles: hierarchical generation has the largest effect, grounding improves specificity and factual accuracy, and cluster-informed TOC planning improves structure and audience fit](pipeline-components-complementary-ablation.md) — related
- [Static Knowledge Grounding and Dynamic Personal Memory are complementary: removing both yields the largest quality degradation](skg-dpm-complementary-ablation-deeptutor.md) — related
- [LLM-as-judge evaluation scored CyberAGENTS highest on domain grounding (4.46) and agent role fidelity (4.35)](cyberagents-llm-judge-high-domain-grounding.md) — related
- [Each pedagogical verification component contributes to a distinct quality dimension: layout verification most strongly](verification-components-ablation-contributions.md) — related
- [Ablation study shows metadata-enriched embeddings produce the largest accuracy drop, while attention masking, KV caching and dynamic batching primarily support inference efficiency](ablation-metadata-embeddings-largest-accuracy-drop.md) — related
- [Three education experts rate PsyScore feedback significantly higher than all LLM baselines on every dimension (p < .001), with the No-IRT ablation declining in Adaptivity and Accuracy (p < .05)](psyscore-expert-evaluation-outperforms-baselines.md) — related
- [Hierarchical Acceptance Rate aligns with expert acceptance decisions better than single-dimension and holistic LLM judges](har-outperforms-llm-judge-acceptance-alignment.md) — related
- [A reasoning-oriented LLM outperformed a standard LLM on scenario quality and feasibility of generated design problems, with no differences on alignment, cognitive complexity, or clarity](reasoning-llm-outperforms-standard-on-dp-quality.md) — related
- [Taxonomy quality drives CLARA performance: degraded taxonomies reduce alignment, and removing SEL causes the largest degradation](clara-taxonomy-quality-ablation.md) — related
- [Removing real-time adjustment or personalized recommendations lowers engagement and retention in ablations](ablation-realtime-personalization-components.md) — related
- [Decoupling intent recognition from response generation (Auxiliary Agent) yields the largest gains on case consistency, controlled disclosure, and cross-turn stability](auxiliary-agent-architectural-control-gains.md) — related
