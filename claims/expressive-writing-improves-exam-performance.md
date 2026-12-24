---
type: claim
title: "Brief expressive writing before an exam can raise test-anxious students' scores, but across the wider literature its effect on test performance is negligible"
status: review
generated:
  by: claude/unspecified
  at: 2026-09-25
id: expressive-writing-improves-exam-performance
evidence_strength: 
newest_evidence: 2026
sources:
  - id: ramirez-and-beilock-2011
    resource: "https://doi.org/10.1126/science.1199427"
    title: "Ramirez, G., & Beilock, S. L. (2011). Writing about testing worries boosts exam performance in the classroom. *Science, 331*(6014), 211–213. [doi:10.1126/science.1199427](https://doi.org/10.1126/science.1199427)"
    author: "Ramirez, G., & Beilock, S. L."
    q: 3
    i: 2
    n: 106 (51 + 55 ninth-graders across two classroom cohorts)
    kind: causal
    rigour: 2
  - id: omeara-and-lovett-2026
    resource: "https://doi.org/10.1080/10615806.2025.2552857"
    title: "O'Meara, P., & Lovett, B. J. (2026). Single-session expressive writing interventions for test anxiety: A meta-analysis. *Anxiety, Stress, & Coping, 39*(1), 21–34. [doi:10.1080/10615806.2025.2552857](https://doi.org/10.1080/10615806.2025.2552857)"
    author: "O'Meara, P., & Lovett, B. J."
    q: 4
    i: 0
    n: 1,457 participants across 21 studies, 30 effect sizes
    kind: quant-synthesis
    rigour: 3
---

# Brief expressive writing before an exam can raise test-anxious students' scores, but across the wider literature its effect on test performance is negligible

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r2`, 1 quant-synthesis `r3` · `q3`–`q4` · `i0`–`i2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

<!-- title before 2026-10-15: Expressive Writing Improves Exam Performance -->

Brief expressive writing about exam-related worries, completed shortly before a high-stakes test, can offload anxious thoughts and free working-memory resources for the exam task itself. The claim concerns *performance* under pressure — helping students show what they already know — not the acquisition of new knowledge.

## Subclaims

`q3 i2` A brief (10-min) expressive-writing exercise immediately before a high-stakes classroom exam raised final-exam scores for habitually test-anxious ninth-graders and eliminated the usual negative correlation between test anxiety and performance. [→ Ramirez and Beilock 2011](#ramirez-and-beilock-2011)

`q4 i0` A meta-analysis of 21 studies (N=1,457) finds only a negligible, statistically fragile effect of single-session expressive writing on test performance (r=.06 after outlier removal, p=.06) and no reliable effect on test anxiety itself — qualifying the original finding as not well supported across the wider literature. [→ O'Meara and Lovett 2026](#omeara-and-lovett-2026)

## Evidence

### Ramirez and Beilock 2011

Ramirez, G., & Beilock, S. L. (2011). Writing about testing worries boosts exam performance in the classroom. *Science, 331*(6014), 211–213. [doi:10.1126/science.1199427](https://doi.org/10.1126/science.1199427)

`q3 · peer-reviewed experiment (2 lab experiments + 2 randomized field experiments, not pre-registered)` · `i2 · medium effect, d=0.57` · `n=106 (51 + 55 ninth-graders across two classroom cohorts)` · `causal · r2`

Two laboratory studies (Ns=20, 47) and two randomized field experiments in ninth-grade biology classrooms (Ns=51, 55) tested a 10-minute expressive-writing exercise done immediately before a high-pressure math test or the first high-school final exam. In the classroom studies, test anxiety predicted lower final-exam scores in the control condition (combined r=−.51) but not in the expressive-writing condition (combined r=−.14), and among students high in test anxiety, writers outscored controls on the final exam by about 6 percentage points [t(52)=2.08, P<0.05, d=0.57]; low-anxiety students showed no writing-condition difference. The lab studies (d=0.47–2.48) showed that writing specifically about exam-related worries — not writing about an unrelated topic — prevented the usual pressure-induced accuracy drop.

### O'Meara and Lovett 2026

O'Meara, P., & Lovett, B. J. (2026). Single-session expressive writing interventions for test anxiety: A meta-analysis. *Anxiety, Stress, & Coping, 39*(1), 21–34. [doi:10.1080/10615806.2025.2552857](https://doi.org/10.1080/10615806.2025.2552857)

`q4 · meta-analysis (21 studies, 15 documents)` · `i0 · negligible effect, r=.06 (n.s.) on performance after outlier removal; r=−.05/−.10 on anxiety` · `n=1,457 participants across 21 studies, 30 effect sizes` · `quant-synthesis · r3`

A meta-analysis of the single-session expressive-writing literature (the paradigm Ramirez and Beilock's classroom studies exemplify) found only a negligible, nonsignificant effect on test anxiety (r=−.05, p=.57; r=−.10, p=.08 after removing an extreme outlier) and an effect on test performance that was significant before outlier removal (r=.09, p=.02) but shrank to nonsignificance after it (r=.06, p=.06). Heterogeneity across studies was substantial and the moderators tested did not explain it robustly. The authors conclude the broader literature "fails to support single sessions of expressive writing as a treatment for test anxiety," which qualifies rather than confirms the original classroom finding as a general effect.

## Studies bearing on this claim

<!-- synthesis:start -->
*Does a brief regulation exercise before an evaluation (writing about worries, relabelling the feeling) protect anxious learners' performance?* This table gathers the studies behind this claim and the 7 narrower claims that bear on it: **12 distinct studies** (5 causal, 3 quant-synthesis, 3 associational, 1 theoretical), `q1`–`q4`, 7 of 12 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Ramirez and Beilock 2011](https://doi.org/10.1126/science.1199427) | q3 · causal · r2 | i2 · medium effect, d=0.57 | this claim |
| [O'Meara and Lovett 2026](https://doi.org/10.1080/10615806.2025.2552857) | q4 · quant-synthesis · r3 | i0 · negligible effect, r=.06 (n.s.) on performance after outlier removal; r=−.05/−.10 on anxiety | this claim |
| [Conijn 2022](https://doi.org/10.1111/jcal.12651) | q2 · associational · r2 | i? | [Test anxiety is negatively associated with exam performance, and no moderation by proctori](test-anxiety-negative-exam-performance.md) (qualifies) |
| [Barroso et al. 2021](https://doi.org/10.1037/bul0000307) | q3 · quant-synthesis · r2 | i2 · medium effect, r=-.28 | [Math anxiety has a small-to-moderate negative correlation with math achievement (r = −.28)](math-anxiety-degrades-performance.md) (qualifies) |
| [Lau et al. 2022](https://doi.org/10.1073/pnas.2115855119) | q2 · associational · r3 | i1 · small to medium effect, Δ = 0.390 to 0.524 | [Math anxiety has a small-to-moderate negative correlation with math achievement (r = −.28)](math-anxiety-degrades-performance.md) (qualifies) |
| [Sorvo et al. 2019](https://doi.org/10.1016/j.lindif.2018.12.005) | q2 · associational · r2 | i? | [Math anxiety has a small-to-moderate negative correlation with math achievement (r = −.28)](math-anxiety-degrades-performance.md) (qualifies) |
| [Caviola 2022](https://doi.org/10.1007/s10648-021-09618-5) | q4 · quant-synthesis · r3 | i2 | [Math anxiety has a small-to-moderate negative correlation with math achievement (r = −.28)](math-anxiety-degrades-performance.md) (qualifies) |
| [Kircanski et al. 2012](https://doi.org/10.1177/0956797612443830) | q3 · causal · r2 | i2 · medium-to-large effect, d=0.64–0.85 at 1-week follow-up | [Putting fear into words during exposure reduces later physiological fear more than reappra](emotion-labeling-improves-regulation.md) (supports) |
| [François PARLANT 2025](https://doi.org/10.35542/osf.io/bmh7k_v1) | q1 · theoretical · r2 | i? | [Micro-interventions work by targeting the cognitive appraisal sequence: altering primary a](micro-intervention-targets-cognitive-appraisal-sequence.md) (qualifies) |
| [Rozek Christopher S. 2019](https://doi.org/10.1073/pnas.1808589116) | q3 · causal · r2 | i2 | [Brief pre-exam emotion regulation writing exercises significantly improve final examinatio](pre-exam-emotion-regulation-boosts-lower-income-exam-performance.md) (qualifies) |
| [Harris Rebecca B. 2019](https://doi.org/10.1187/cbe.18-05-0083) | q2 · causal · r2 | i? | [Combined expressive writing and arousal reappraisal interventions raised exam points for a](test-anxiety-interventions-raise-exam-points-for-all-students.md) (qualifies) |
| [Usichenko Taras 2020](https://doi.org/10.1371/journal.pone.0238307) | q3 · causal · r2 | i? | [Exam performance (pass or fail) was comparable across the auricular stimulation, expressiv](exam-performance-comparable-three-conditions.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

**Proposed mechanism.** The claim rests on a working-memory account: test anxiety consumes working-memory capacity with intrusive, ruminative worry, and writing those worries down externalizes them so they no longer compete with task-relevant processing. This aligns with the broader finding that cognitive overload degrades learning and performance — see [Cognitive overload degrades learning.](cognitive-overload-degrades-learning.md) — and with evidence that reducing unnecessary load frees capacity for the target task, as in [Chunking reduces working memory load.](chunking-reduces-working-memory-load.md).

**Boundary conditions.** The effect is expected to be strongest for students who are chronically anxious about tests and for high-stakes situations; for low-anxiety students, writing about worries may be neutral or even counterproductive by directing attention to failure. Timing matters — the writing must occur close to the exam, before the pressure peaks, and should focus on thoughts and feelings rather than essay-quality prose or study content. The intervention is a performance lever, not a learning lever: it changes how well students can *express* what they know under pressure, not what they know — unlike [Active learning improves exam performance.](active-learning-improves-exam-performance.md), which operates on encoding.

**Practical implementation.** In classroom terms, the intervention is cheap and scalable: roughly ten minutes of unstructured writing about worries immediately before an exam, framed as a routine opportunity to "download" concerns rather than as a therapeutic exercise. Framing matters — if students perceive the writing as an assessment or as an implicit signal that they are expected to be anxious, the offloading benefit may be undermined.

**Open questions.** The recorded evidence is mixed: the original classroom experiments found a medium effect for highly test-anxious students, and a later meta-analysis of 21 studies found a negligible effect on test performance. Open issues include dosage (how long a writing session must be), durability across repeated exams, and whether effects hold in low-stakes or online assessment contexts. Replication across age groups and subject domains is also needed before the claim can be generalized beyond the populations in which it was first tested.

## Learner Variables
- [Academic Anxiety](../learner-variables/academic-anxiety.md) — moderator: an instructional effect differs with it

## Related Claims

- [Students taking online and proctored online exams report higher test anxiety than students taking on-campus exams and non-proctored online exams](proctored-online-exams-increase-test-anxiety.md) — the general claim this finding bears on, with the studies behind it

- [Test anxiety is negatively associated with exam performance, and no moderation by proctoring was detected](test-anxiety-negative-exam-performance.md) — the general claim this finding bears on, with the studies behind it

- [Cognitive overload degrades learning.](cognitive-overload-degrades-learning.md) — the working-memory mechanism the writing intervention targets
- [Chunking reduces working memory load.](chunking-reduces-working-memory-load.md) — another route to freeing capacity under load
- [Belonging interventions improve outcomes.](belonging-interventions-improve-outcomes.md) — brief pre-assessment psychological interventions with similar logic
- [Active learning improves exam performance.](active-learning-improves-exam-performance.md) — an alternative lever on the same exam-performance outcome
- [Expressive Writing Improves Health Outcomes](expressive-writing-improves-health-outcomes.md) — a broader claim this one bears on
- [A brief values-affirmation writing exercise raised African American seventh-graders' grades in two small field experiments, but a large replication in another district found no effect, one year after the same team had found a small benefit there](self-affirmation-improves-outcomes.md) — related
- [Writing about content during instruction gives a small average gain in achievement over conventional teaching, with a medium-sized difference in one two-class study](writing-to-learn-improves-understanding.md) — related
- [Growth-mindset interventions have weak average effects on achievement, including a negligible GPA gain (d = 0.11) for lower-achieving US ninth-graders in one preregistered national trial](growth-mindset-improves-achievement.md) — related
- [Math anxiety has a small-to-moderate negative correlation with math achievement (r = −.28) in a meta-analysis of correlations from 223 studies](math-anxiety-degrades-performance.md) — related
- [Micro-interventions work by targeting the cognitive appraisal sequence: altering primary appraisal of threat and bolstering secondary appraisal of coping resources](micro-intervention-targets-cognitive-appraisal-sequence.md) — a broader claim this one bears on
- [Anticipatory test anxiety can set off a downward spiral of maladaptive cognitions, emotions, and behaviors](anticipatory-test-anxiety-downward-spiral.md) — related
- [Using students as their own within-subject controls, the Study Skills intervention was associated with maintained or better grade performance for highly math-anxious students relative to the Emotion Regulation group](within-subject-grade-difference-ss-maintained-performance.md) — related
- [Reduced anxiety redirects attention from task-irrelevant worry to the writing assignment itself](anxiety-reduction-frees-attention-for-writing.md) — a broader claim this one bears on
- [Combined expressive writing and arousal reappraisal interventions raised exam points for all students, with no differential benefit for women or highly anxious students](test-anxiety-interventions-raise-exam-points-for-all-students.md) — related
- [Expressive writing did not reduce exam anxiety; state anxiety increased from baseline through exam day and was indistinguishable from the no-intervention condition](expressive-writing-no-anxiety-reduction-this-trial.md) — related
- [Brief pre-exam emotion regulation writing exercises significantly improve final examination performance for lower-income ninth-grade students](pre-exam-emotion-regulation-boosts-lower-income-exam-performance.md) — a broader claim this one bears on
- [Brief expressive writing before a test improves performance by freeing WM resources tied to worries about failure](expressive-writing-frees-wm-from-test-worry.md) — related