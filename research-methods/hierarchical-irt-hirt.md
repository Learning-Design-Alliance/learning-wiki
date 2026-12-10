---
type: research-method
id: hierarchical-irt-hirt
title: Hierarchical IRT (HIRT)
description: "HIRT augments one-parameter IRT, in which the probability a student s answers item i correctly is f(θs−βi), with knowledge of item groups: \"Each item i is associated with a group j(i) whose diﬃculty is distributed normally around a per-group mean\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
---

# Hierarchical IRT (HIRT)

> **Research Method** · [All research methods](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (1 associational, 1 theoretical), `q1`–`q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
HIRT augments one-parameter IRT, in which the probability a student s answers item i correctly is f(θs−βi), with knowledge of item groups: "Each item i is associated with a group j(i) whose diﬃculty is distributed normally around a per-group mean". Group means carry a hyperprior, expressing the belief that items in the same group (e.g., a shared template or skill) have similar difficulty. The article fits HIRT by MAP ascent of the modified log posterior and evaluates it on online response prediction, where it was the best-performing model overall.

## Accounts
<!-- How each source describes or uses the method -->
- **Hierarchical IRT: a Bayesian extension of one-parameter IRT that models item difficulty as grouped around per-group means**: HIRT augments one-parameter IRT, in which the probability a student s answers item i correctly is f(θs−βi), with knowledge of item groups: "Each item i is associated with a group j(i) whose diﬃculty is distributed normally around a per-group mean". Group means carry a hyperprior, expressing the belief that items in the same group (e.g., a shared template or skill) have similar difficulty. The article fits HIRT by MAP ascent of the modified log posterior and evaluates it on online response prediction, where it was the best-performing model overall. (Kevin H. Wilson et al. (2016))
- **Hierarchical IRT model for item families generated through combinations of design rules, with within-family items differing only in surface features**: The article discusses a hierarchical item response theory model in which items belong to families generated through the application of different combinations of design rules. Within each family, the items are assumed to differ only in surface features, so family-level structure captures what the items share while surface variation is handled hierarchically. The model underpins computerized algorithmic item generation, its stated obvious application. (Hanneke Geerlings et al. (2011))

### Claims
- [Hierarchical IRT, which exploits item grouping structure, was the best-performing model across the board except on one metric](../claims/hirt-best-performing-item-grouping.md) [+M]
- [A simulation study was conducted to evaluate parameter recovery for the item-family model](../claims/item-family-model-parameter-recovery-simulation.md) [+W]

## Related Research Methods
-

## Key Sources
- Kevin H. Wilson, Yan Karklin, Bojian Han, Chaitanya Ekanadham. (2016). Back to the basics: Bayesian extensions of IRT outperform neural networks for proficiency estimation. arXiv:1604.02336v2 [cs.AI]. https://arxiv.org/abs/1604.02336
- Hanneke Geerlings, Cees A. W. Glas, and Wim J. van der Linden (2011). Modeling Rule-Based Item Generation. Psychometrika, Volume 76, Issue 2, pp. 337-359. https://doi.org/10.1007/s11336-011-9204-x
