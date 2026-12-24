---
type: claim
title: "In asynchronous online courses, students who interacted more often had higher posttest scores or grades, though not in every case"
description: "In asynchronous online courses, students who interacted more often had higher posttest scores or grades, though not in every case"
id: interaction-quantity-correlates-posttest-online-groups
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2020
source_checked: 2026-12-24
sources:
  - id: brewer-2003
    resource: "https://eric.ed.gov/?id=ED484997"
    title: "Brewer, S. A., & Klein, J. D. (2003). Small Group Learning in an Online Asynchronous Environment. https://eric.ed.gov/?id=ED484997"
    author: "Brewer, S. A., & Klein, J. D."
    q: 3
    i: "?"
    kind: associational
    rigour: 2
  - id: lowes-et-al-2015
    resource: "https://doi.org/10.18608/jla.2015.22.13"
    title: "Lowes, S., Lin, P., & Kinghorn, B. (2015). Exploring the Link between Online Behaviours and Course Performance in Asynchronous Online High School Courses. *Journal of Learning Analytics, 2*(2), 169-194. [https://doi.org/10.18608/jla.2015.22.13](https://doi.org/10.18608/jla.2015.22.13)"
    author: "Lowes, S., Lin, P., & Kinghorn, B."
    q: 2
    i: 2
    n: 689 high school students
    kind: associational
    rigour: 2
  - id: saqr-et-al-2020
    resource: "https://doi.org/10.1038/s41598-020-71483-z"
    title: "Saqr, M., Nouri, J., Vartiainen, H., & Tedre, M. (2020). Robustness and rich clubs in collaborative learning groups: a learning analytics study using network science. *Scientific Reports, 10*(1), 14445. [https://doi.org/10.1038/s41598-020-71483-z](https://doi.org/10.1038/s41598-020-71483-z)"
    author: "Saqr, M., Nouri, J., Vartiainen, H., & Tedre, M."
    q: 2
    i: 2
    n: one class of medical students (31 degrees of freedom in the correlations)
    kind: associational
    rigour: 1
---

# In asynchronous online courses, students who interacted more often had higher posttest scores or grades, though not in every case

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 3 associational `r1`–`r2` · `q2`–`q3` · `i2` medium
> **Currency** · newest study 2020 · checked against its sources 2026-12-24 (automated, 3 of 3 entries) · not reviewed by a person
> **Evidence quality** · The claim was first written from an ERIC document (a report, conference paper or thesis). Studies with a DOI have since been added beside it; read what each one tested before relying on the claim.

## Subclaims
`q3 i?` A significant positive correlation was found between quantity of interactions and posttest score. [→ Brewer 2003](#brewer-2003)
`q2 i2` In asynchronous high school courses, students who wrote more posts had higher final grades, but participation was part of the grade and attendance was a stronger correlate. [→ Lowes et al. 2015](#lowes-et-al-2015)
`q2 i2` In one small class, the number of interactions was related to exam grades only when discussion was collaborative, and then for replies received, not reliably for messages sent. [→ Saqr et al. 2020](#saqr-et-al-2020)

## Evidence

### Brewer 2003

Brewer, S. A., & Klein, J. D. (2003). Small Group Learning in an Online Asynchronous Environment. https://eric.ed.gov/?id=ED484997

`q3 · i?` · `associational · r2`

Correlational analysis within the same experiment relating observed interaction counts from newsgroup transcripts to individual posttest scores; the article reports "a significant positive correlation" with no printed coefficient.

> "A correlation analysis was conducted to determine the relationship between posttest score and quantity of interactions and revealed a significant positive correlation, indicating that participants with higher numbers of interactions attained higher posttest scores."

### Lowes et al. 2015

Lowes, S., Lin, P., & Kinghorn, B. (2015). Exploring the Link between Online Behaviours and Course Performance in Asynchronous Online High School Courses. *Journal of Learning Analytics, 2*(2), 169-194. [https://doi.org/10.18608/jla.2015.22.13](https://doi.org/10.18608/jla.2015.22.13)

`q2 · observational study of platform logs` · `i2 · medium, r = .365 for posts written` · `n=689 high school students` · `associational · r2`

Logs from 12 fully asynchronous two-year courses for high school students covered 689 students who completed the year. The number of posts written correlated with final grade (r = .365), and more strongly for males (.454) than for females (.287). Reading posts was related less strongly (.244), and days online more strongly (.565). Forum participation was part of the grade, which by itself would create some of the link. The courses used discussion forums and group projects, and the article does not say whether the forum discussions were held in small groups.

> "These provide statistical evidence that all five behaviours are correlated with final grades (p < .001 for all), but that the interactivity behaviours are not as strongly correlated as the attendance behaviours."

### Saqr et al. 2020

Saqr, M., Nouri, J., Vartiainen, H., & Tedre, M. (2020). Robustness and rich clubs in collaborative learning groups: a learning analytics study using network science. *Scientific Reports, 10*(1), 14445. [https://doi.org/10.1038/s41598-020-71483-z](https://doi.org/10.1038/s41598-020-71483-z)

`q2 · observational network analysis` · `i2 · medium, rs = 0.47 for replies received in the collaborative phase` · `n=one class of medical students (31 degrees of freedom in the correlations)` · `associational · r1`

One class of medical students discussed clinical cases in an online forum over four months, and their interactions were set against exam grades. In the first half, led by the teacher, neither messages sent (rs = 0.20, p = 0.27) nor replies received (rs = 0.07, p = 0.67) was related to grades. In the second half, after training in collaboration, replies received were related to grades (rs = 0.47, p = 0.01), but messages sent were not reliably so (rs = 0.44, p = 0.07). More than a dozen network measures were tested on a very small class.

> "Our findings indicate that there was no statistically significant correlation among the grades and the thirteen centrality measures studied in the teaching network."

## Studies bearing on this claim

<!-- synthesis:start -->
*Do learners who post and interact more in an online course's discussions get better grades?* This table gathers the studies behind this claim and the 8 narrower claims that bear on it: **10 distinct studies** (8 associational, 1 causal, 1 review), `q1`–`q3`, 5 of 10 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| Brewer 2003 | q3 · associational · r2 | i? | this claim |
| [Lowes et al. 2015](https://doi.org/10.18608/jla.2015.22.13) | q2 · associational · r2 | i2 · medium, r = .365 for posts written | this claim |
| [Saqr et al. 2020](https://doi.org/10.1038/s41598-020-71483-z) | q2 · associational · r1 | i2 · medium, rs = 0.47 for replies received in the collaborative phase | this claim |
| [Jaebong Yoo & Jihie Kim 2014](https://doi.org/10.1007/s40593-013-0010-8) | q2 · associational · r1 | i1 | [Simple participation quantity measures (total and reply message counts) correlate with pro](message-frequency-correlates-grades.md) (supports) |
| Jorczak and Dupuis 2011 | q2 · causal · r1 | i2 | [In the online sections, exam scores correlated moderately with both online discussion part](exam-correlations-discussion-and-other-activities.md) (supports) |
| [Saqr M 2018](https://doi.org/10.1371/journal.pone.0203590) | q2 · associational · r2 | i? | [Students' SNA centrality measures (participation, information exchange, connectedness, soc](sna-centrality-correlates-with-pbl-performance.md) (supports); [In-degree centrality, but not degree or out-degree, is moderately correlated with final gr](in-degree-centrality-moderately-correlated-final-grade.md) (qualifies) |
| [Cristian Candia 2022](https://doi.org/10.48550/arxiv.2203.05621) | q2 · associational · r2 | i? | [Node degree in the discussion-forum co-participation network has a significant positive ef](forum-node-degree-positive-gpa-effect.md) (supports) |
| [Adrienne Traxler 2018](https://doi.org/10.1103/physrevphyseducres.14.020107) | q2 · associational · r1 | i0 | [Total forum contribution count correlates with final grade only in Semester 3](post-count-grade-correlation-only-semester3.md) (qualifies) |
| [Picciano 2002](https://doi.org/10.24059/olj.v6i1.1870) | q1 · associational · r? | i? | [The Web-based learning literature supports the assumption that interaction is important fo](interaction-assumed-important-online-course-questions-remain.md) (qualifies) |
| [Simon Fauvel 2016](https://doi.org/10.48550/arxiv.1601.06862) | q2 · review · r2 | i? | [Forum reputation system increases speed and volume of responses but does not improve grade](reputation-system-responses-not-grades.md) (counts against) |
<!-- synthesis:end -->

## Discussion

All three studies are correlational, so more able or more motivated students may simply post more. They count different things: interactions within small groups, posts in class sections, and links in a discussion network. They also use different outcomes: a posttest, a final grade that includes participation, and an exam. One of them found no link at all while the teacher led the discussion. The original paper found a positive correlation but does not print its size.

## Learner Variables
- [Collaboration](../learner-variables/collaboration.md) — predictor: learners who differ on it differ in outcomes

## Related Claims

- [In one online case-based course social presence had the strongest association with metacognition and teaching presence no reliable one, but two other surveys found teaching presence related to regulation](social-presence-strongest-metacognition-association-cbi.md) — the general claim this finding bears on, with the studies behind it

- [In school studies, cooperative and peer-learning methods that reward groups on every member's individual learning raised achievement more than methods without such rewards](cooperative-learning-group-rewards-and-individual-accountability.md) — the general claim this finding bears on, with the studies behind it
- [No reliable difference in posttest achievement was detected between role, reward, combined or no structured interdependence for undergraduate business majors in asynchronous online small group work](interdependence-type-no-achievement-effect-asynchronous.md) — related
- [In one online experiment, groups without structured interdependence had the most cognitive interactions, role groups the most group processing and reward groups the most off-task behavior](interdependence-type-shifts-interaction-nature.md) — related
- [In one experiment with undergraduate business majors in asynchronous online small groups, reward interdependence raised agreement that group work was beneficial and generated better ideas](reward-interdependence-benefit-attitudes.md) — related
- [In one online unit, participation in an assessed student-led small-group discussion was generally sustained across the semester, and its interaction maps were denser than that of a teacher-led whole-class board](student-led-discussion-task-sustains-online-participation.md) — related
- [All three structured interdependence conditions produce higher agreement that team members' sense of obligation to contribute aided learning, compared with no structured interdependence](structured-interdependence-contribution-obligation-attitude.md) — related
- [Learner–learner interaction was perceived as significantly more work than learner–content interaction in an online asynchronous undergraduate course](learner-learner-interaction-perceived-more-work-than-learner-content.md) — related
- [Posting quantity does not reflect the cognitive quality of online discussion](posting-quantity-does-not-reflect-cognitive-quality.md) — reports the opposite
- [Simple participation quantity measures (total and reply message counts) correlate with project grades](message-frequency-correlates-grades.md) — message counts and project grades, a weak link (r = .17)
- [Teaching, social, and cognitive presence each significantly positively predict learning performance in blended learning](three-presences-predict-performance-blended.md) — perceived presence, not counts, and performance
- [First-year online students wrote slightly more discussion posts in sections where instructors kept automatic reply titles than where instructors personalized their post titles](nonpersonalized-subject-headings-higher-post-quantity.md) — related
