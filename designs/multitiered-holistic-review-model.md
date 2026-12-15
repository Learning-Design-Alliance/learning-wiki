---
type: design
id: multitiered-holistic-review-model
title: Multitiered holistic applicant review model with hidden tier status and an internal review committee
description: The article describes a two-tier review model in which all applicants are reviewed without overloading the committee.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: wilson-marenda-a-2019
    resource: "https://doi.org/10.1187/cbe.18-06-0103"
    title: "Wilson Marenda A., Odem Max A., Walters Taylor, DePass Anthony L., Bean Andrew J. (2019). A Model for Holistic Review in Graduate Admissions That Decouples the GRE from Race, Ethnicity, and Gender. CBE—Life Sciences Education 18(1). https://doi.org/10.1187/cbe.18-06-0103"
    author: Wilson Marenda A., Odem Max A., Walters Taylor, DePass Anthony L., Bean Andrew J
---

# Multitiered holistic applicant review model with hidden tier status and an internal review committee

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes a two-tier review model in which all applicants are reviewed without overloading the committee. Tier I applicants (GPA ≥ 3.0 and GRE above the 50th percentile) go directly to formal committee review, but their "tier I statuses are hidden." Tier II applicants are reviewed by "an internal admissions committee of three assistant/associate deans who have doctoral degrees in the biomedical sciences," and advance to full committee discussion when at least two of three members consider their applications potentially acceptable. Committee scores are simple averages of member scores and inform deans' admission decisions.

## Design Implications

### Context
#### Requirements
- An internal review committee of doctoral-degree-holding institutional leaders to review tier II applicants
- Tier labels undisclosed to the formal admissions committee so prior triage does not influence scoring
#### Constraints
- Described and evaluated in the context of one centralized biomedical sciences graduate admissions process

### Target Learners
- Doctoral applicants to biomedical sciences graduate programs

### Learning Goals
- Fair, data-driven assessment of applicant potential for success in doctoral study

### Claims
- [Holistic Review Increased Urm Applicants Reviewed](../claims/holistic-review-increased-urm-applicants-reviewed.md) [+M]
- [Multitiered Review Uniform Assessments Residual Differences](../claims/multitiered-review-uniform-assessments-residual-differences.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Application submission** (submit): no wiki element named. Applicants submit their materials for review at the structured checkpoint of the centralized admissions process.
2. **Tier triage** (screen): no wiki element named. Applications are sorted into tiers by GPA and GRE thresholds, with Tier I routed straight to formal committee review.
3. **Internal committee review** (pre-review): [Assess performance](../elements/assess-performance.md). Tier II applicants are scored by an internal committee of three doctoral-degree-holding deans.
4. **Advancement gate** (filter): no wiki element named. Tier II applicants move forward only when at least two of three internal reviewers judge them potentially acceptable.
5. **Blind formal committee review** (score): [Assess performance](../elements/assess-performance.md). The formal admissions committee scores all advancing applications without knowing their tier labels, so triage does not bias scoring.
6. **Admission decision** (decide): no wiki element named. Deans use the averaged committee scores to make final admission decisions.

## Related Designs
- 

## Examples
-

## Key Sources
- Wilson Marenda A., Odem Max A., Walters Taylor, DePass Anthony L., Bean Andrew J. (2019). A Model for Holistic Review in Graduate Admissions That Decouples the GRE from Race, Ethnicity, and Gender. CBE—Life Sciences Education 18(1). https://doi.org/10.1187/cbe.18-06-0103
