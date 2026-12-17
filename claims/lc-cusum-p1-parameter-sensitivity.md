---
type: claim
title: The LC-Cusum p1 parameter strongly affects competency classification, with 0.20 appearing to be an appropriate minimum value for colonoscopy CIR monitoring
description: The LC-Cusum p1 parameter strongly affects competency classification, with 0.20 appearing to be an appropriate minimum value for colonoscopy CIR monitoring
id: lc-cusum-p1-parameter-sensitivity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-10
evidence_strength: moderate
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: ward-stephen-thomas-2014
    resource: "https://doi.org/10.1136/gutjnl-2013-305973"
    title: "Ward Stephen Thomas, Mohammed Mohammed A, Walt Robert, Valori Roland, Ismail Tariq, Dunckley Paul. (2014). An analysis of the learning curve to achieve competency at colonoscopy using the JETS database. Gut. https://doi.org/10.1136/gutjnl-2013-305973"
    author: Ward Stephen Thomas, Mohammed Mohammed A, Walt Robert, Valori Roland, Ismail Tariq, Dunckley Paul
    q: 3
    i: "?"
    kind: associational
    rigour: 2
  - id: ward-stephen-thomas-2014-2
    resource: "https://doi.org/10.1136/gutjnl-2013-305973"
    title: "Ward Stephen Thomas, Mohammed Mohammed A, Walt Robert, Valori Roland, Ismail Tariq, Dunckley Paul. (2014). An analysis of the learning curve to achieve competency at colonoscopy using the JETS database. Gut. https://doi.org/10.1136/gutjnl-2013-305973"
    author: Ward Stephen Thomas, Mohammed Mohammed A, Walt Robert, Valori Roland, Ismail Tariq, Dunckley Paul
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# The LC-Cusum p1 parameter strongly affects competency classification, with 0.20 appearing to be an appropriate minimum value for colonoscopy CIR monitoring

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2`–`r3` · `q2`–`q3`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Changing p1 from 0.20 to 0.25 increased the proportion of trainees deemed competent after 200 procedures from 41% to 88%. [→ Ward Stephen Thomas 2014](#ward-stephen-thomas-2014)
`q2 i?` All 15 independent colonoscopists with CIR of at least 90% over 12 months crossed the LC-Cusum upper control limit when p1 was 0.20 or higher, but some failed when p1 was below 0.20. [→ Ward Stephen Thomas 2014 (2)](#ward-stephen-thomas-2014-2)

## Evidence

### Ward Stephen Thomas 2014

Ward Stephen Thomas, Mohammed Mohammed A, Walt Robert, Valori Roland, Ismail Tariq, Dunckley Paul. (2014). An analysis of the learning curve to achieve competency at colonoscopy using the JETS database. Gut. https://doi.org/10.1136/gutjnl-2013-305973

`q3 · i?` · `associational · r2`

Sensitivity analysis of the LC-Cusum unacceptable failure rate parameter using the trainee dataset: table 2 shows proportions competent after 200 procedures of 0% (p1=0.15), 41% (0.20), 88% (0.25) and 96% (0.30).

> "Adjustment of the p1 value from 0.20 to 0.25 increased the proportion of trainees that were deemed competent by the LC-Cusum method from 41% to 88%."

### Ward Stephen Thomas 2014 (2)

Ward Stephen Thomas, Mohammed Mohammed A, Walt Robert, Valori Roland, Ismail Tariq, Dunckley Paul. (2014). An analysis of the learning curve to achieve competency at colonoscopy using the JETS database. Gut. https://doi.org/10.1136/gutjnl-2013-305973

`q2 · i?` · `associational · r3`

Validation using sequential 12-month data from 15 independent colonoscopists at two hospitals, all achieving CIR of at least 90% and performing more than 140 procedures. The study concludes "the lower limit for p1 used in LC-Cusum analysis of colonoscopy competency should be around 0.20."

> "All practitioners crossed the upper control limit with p1 set to values of ≥0.20. When p1 was <0.20, some independent practitioners failed to reach LC-Cusum defined competence."

## Discussion


## Related Claims
- [A cohort of early-stage colonoscopy trainees reaches a mean caecal intubation rate of 90% at 233 procedures by moving average analysis](colonoscopy-cir-90-percent-at-233-procedures.md) — related
- [Trainee-submitted JETS e-portfolio procedure counts correlate strongly with local endoscopy reporting system records, with small under-reporting](jets-data-validation-correlation.md) — related
- [By LC-Cusum analysis, 41% of trainees with 200 or more procedures were deemed competent, rising to 76% after 250 procedures](lc-cusum-41-percent-competent-after-200.md) — related
- [In one group with no comparison group, all participants crossed the procedural proficiency threshold in simulated preterm airway endoscopy within 12 assessed trials, with most crossing by the second trial](lc-cusum-proficiency-preterm-airway-endoscopy-simulation.md) — related
