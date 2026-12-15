---
type: design
id: nihss-certification-dual-scoring-qi-intervention
title: NIHSS certification quality improvement intervention with dual blinded EM–neurology scoring
description: A six-month quality improvement intervention implemented April 2022 at Zuckerberg San Francisco General Hospital in which NIHSS certification was required for all EM residents (PGY 2–4) and attending physicians via a...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: roces-matthew-md-2025
    resource: "https://doi.org/10.5811/westjem.39671"
    title: "Roces Matthew MD, Alacala-Arcos Trinidad BS, Addo Newton BS, Boyle Michael MD, Hewlett Meghan MD, Nguyen Reginald MD, Wong Angela BSN, Peabody Christopher R. MD, Madhok Debbie Y. MD. (2025). Emergency Medicine Residents’ Performance with National Institutes of Health Stroke Scale and Its Impact on Key Stroke-care Metrics. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.39671"
    author: Roces Matthew MD, Alacala-Arcos Trinidad BS, Addo Newton BS, Boyle Michael MD, Hewlett Meghan MD, Nguyen Reginald MD, Wong Angela BSN, Peabody Christopher R. MD, Madhok Debbie Y. MD
---

# NIHSS certification quality improvement intervention with dual blinded EM–neurology scoring

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A six-month quality improvement intervention implemented April 2022 at Zuckerberg San Francisco General Hospital in which NIHSS certification was required for all EM residents (PGY 2–4) and attending physicians via a "6-part 8 hour online module through the American Heart Association". During the pilot, EM and neurology residents separately recorded NIHSS scores for each patient using a REDCap survey form, with results blinded until both scores were submitted, then displayed side by side for discussion. The NIHSS served as the main clinical decision-making tool for stroke management.

## Design Implications

### Context
#### Requirements
- Requires NIHSS certification of EM residents and attendings through the American Heart Association online module
- Requires paired EM and neurology resident scoring via the REDCap survey form with blinding until both scores are submitted
#### Constraints
- The examination was performed in tandem and was not completely blinded
- Surveys were voluntarily submitted and anonymized; resident level of training was not recorded

### Target Learners
- emergency medicine residents (PGY 2–4) and attending physicians

### Learning Goals
- competent NIHSS-based assessment and management of acute ischemic stroke

### Claims
- [Em Resident Nihss Training No Stroke Metric Delay](../claims/em-resident-nihss-training-no-stroke-metric-delay.md) [+M]
- [Em Neurology Resident Nihss Substantial Agreement](../claims/em-neurology-resident-nihss-substantial-agreement.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **AHA certification module** (certify): no wiki element named. Complete the required 6-part, 8-hour online American Heart Association module to earn NIHSS certification.
2. **Independent dual scoring** (score): [Performance-Based Assessment](../elements/performance-based-assessment.md). EM and neurology residents separately perform and record an NIHSS score for each patient during the pilot.
3. **Blinded submission** (submit): [Submission](../elements/submission.md). Enter scores into the REDCap form, kept hidden until both raters have submitted.
4. **Side-by-side discussion** (compare): [Peer Review](../elements/peer-review.md). See both raters' scores displayed together and discuss the scoring.

## Related Designs

- [Dual-use NIHSS documentation with standardized and screening checkboxes in electronic health records](nihss-dual-use-documentation-checkbox.md)

## Examples
-

## Key Sources
- Roces Matthew MD, Alacala-Arcos Trinidad BS, Addo Newton BS, Boyle Michael MD, Hewlett Meghan MD, Nguyen Reginald MD, Wong Angela BSN, Peabody Christopher R. MD, Madhok Debbie Y. MD. (2025). Emergency Medicine Residents’ Performance with National Institutes of Health Stroke Scale and Its Impact on Key Stroke-care Metrics. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.39671
