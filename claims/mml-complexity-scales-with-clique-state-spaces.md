---
type: claim
title: Computational complexity of the graph-based MML procedure scales with the number of latent variables within a conditionally independent subset, and brute-force integration scales exponentially with dimensionality
description: Computational complexity of the graph-based MML procedure scales with the number of latent variables within a conditionally independent subset, and brute-force integration scales exponentially with dimensionality
id: mml-complexity-scales-with-clique-state-spaces
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-27
evidence_strength: weak
newest_evidence: 2009
sources:
  - id: rijmen-2009
    resource: "https://doi.org/10.1002/j.2333-8504.2009.tb02160.x"
    title: "Rijmen, F. (2009). Efficient Full Information Maximum Likelihood Estimation for Multidimensional IRT Models. ETS Research Report RR-09-03. http://www.ets.org/research/contact.html [doi:10.1002/j.2333-8504.2009.tb02160.x](https://doi.org/10.1002/j.2333-8504.2009.tb02160.x)"
    author: Rijmen, F.
    q: 2
    i: "?"
    kind: theoretical
    rigour: 2
  - id: rijmen-2009-2
    resource: "https://doi.org/10.1002/j.2333-8504.2009.tb02160.x"
    title: "Rijmen, F. (2009). Efficient Full Information Maximum Likelihood Estimation for Multidimensional IRT Models. ETS Research Report RR-09-03. http://www.ets.org/research/contact.html. [doi:10.1002/j.2333-8504.2009.tb02160.x](https://doi.org/10.1002/j.2333-8504.2009.tb02160.x)"
    author: Rijmen, F.
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# Computational complexity of the graph-based MML procedure scales with the number of latent variables within a conditionally independent subset, and brute-force integration scales exponentially with dimensionality

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r2`–`r3` · `q2`
> **Currency** · newest study 2009 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The computational complexity of a full information MML procedure exploiting the model's conditional independence relations scales with the number of latent variables within a subset, which may be substantially lower than the total number of latent variables. [→ Rijmen 2009](#rijmen-2009)
`q2 i?` Without imposed conditional independence structure, full information MML estimation remains infeasible as dimensionality grows. [→ Rijmen 2009 (2)](#rijmen-2009-2)

## Evidence

### Rijmen 2009

Rijmen, F. (2009). Efficient Full Information Maximum Likelihood Estimation for Multidimensional IRT Models. ETS Research Report RR-09-03. http://www.ets.org/research/contact.html [doi:10.1002/j.2333-8504.2009.tb02160.x](https://doi.org/10.1002/j.2333-8504.2009.tb02160.x)

`q2 · i?` · `theoretical · r2`

Analytical statement from the introduction, elaborated in the junction tree algorithm section where the E-step's complexity is stated to scale with "the sum of the clique state spaces", so smaller clique state spaces yield greater efficiency gains over the standard EM algorithm.

> "The level of computational complexity of a full information MML procedure that exploits the conditional independence relation implied by the model scales with the number of latent variables within a subset, which may be substantially lower than the total number of latent variables."

### Rijmen 2009 (2)

Rijmen, F. (2009). Efficient Full Information Maximum Likelihood Estimation for Multidimensional IRT Models. ETS Research Report RR-09-03. http://www.ets.org/research/contact.html. [doi:10.1002/j.2333-8504.2009.tb02160.x](https://doi.org/10.1002/j.2333-8504.2009.tb02160.x)

`q2 · i?` · `theoretical · r3`

Boundary-condition statement from the Discussion, grounding the earlier observation that with Gaussian quadrature "the number of calculations involved increases exponentially with the number of dimensions". Such unstructured models are mostly considered at an exploratory stage, where MML results are not crucial.

> "When one is not willing to impose any conditional independence relations, full information MML estimation still becomes infeasible with an increasing number of dimensions."

## Discussion


## Related Claims
- [Full information MML estimation of the bi-factor model requires only two-dimensional integrations under more general conditions than the probit-link, multivariate-normal derivation of Gibbons and Hedeker](mml-bifactor-two-dimensional-integrals-general-conditions.md) — a narrower finding that bears on this claim
- Junction-tree factorization reduces EM algorithm complexity for latent growth IRT models from exponential to linear in the number of measurement occasions — a narrower finding that bears on this claim
- Bifactor and second-order structures within measurement occasions keep multidimensional growth IRT models computationally tractable — a narrower finding that bears on this claim
- [Full information MML estimation of a multidimensional IRT model with a second-order dimension also requires only two-dimensional integrals](mml-second-order-dimension-two-dimensional-integrals.md) — a narrower finding that bears on this claim
- Adding Markov structures for both general and specific dimensions over time yields a model that does not scale well with the number of measurement occasions — related
- [Multidimensional IRT scores that account for latent variable covariances over time produce better recovery of growth parameters in longitudinal growth models than sum scores and other IRT approaches](multidimensional-irt-covariance-scores-better-growth-recovery.md) — related
- [The integrated G4L approach combining graph-based modeling, database-driven tracking, and generative content creation successfully supported learner navigation and domain comprehension](g4l-integrated-approach-supports-navigation.md) — related
- [The linearity bias heuristic enables robust alignment with low-dimensional embeddings on standard CPUs, lowering computational prerequisites](linearity-bias-lowers-computational-prerequisites.md) — related
- [Multidimensional latent variable models rarely support more than about four to six latent variables, limiting fine-grained SKIVE modeling](latent-variable-models-limit-grain-size.md) — related
- [Under the conditional-independence assumption, per-entity computation in the adapted HSRDM scales linearly in the number of students](hsrdm-linear-scaling-group-size.md) — related
- [The EM-based MML procedure applies to general item-response models lacking simple sufficient statistics for ability](em-mml-applies-to-general-irt-models.md) — related
- [The bi-factor restriction permits conditional dependence within identified subsets of items under marginal maximum likelihood estimation](bifactor-permits-conditional-dependence-item-subsets.md) — related
