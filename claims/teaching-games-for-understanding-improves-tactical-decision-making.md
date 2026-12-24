---
type: claim
title: Teaching Games for Understanding improves tactical decision-making more than traditional physical education instruction.
id: teaching-games-for-understanding-improves-tactical-decision-making
description: Across 65 quasi-experimental physical education studies, Teaching Games for Understanding outperformed traditional technique-led instruction on tactical decision-making (SMD 0.83), the only model in the network whose estimate on that outcome clearly excluded zero.
status: review
generated:
  by: claude/unspecified
  at: 2026-09-24
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-05
sources:
  - id: guo-et-al-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.1766890"
    title: "Guo, J., Yu, Q., & Malik, Z. bin A. (2026). A network meta-analysis of pedagogical models in physical education: Evaluating multidimensional learning outcomes and instructional duration effects. *Frontiers in Psychology, 17*, 1766890. [doi:10.3389/fpsyg.2026.1766890](https://doi.org/10.3389/fpsyg.2026.1766890)"
    author: "Guo, J., Yu, Q., & Malik, Z. bin A."
    q: 3
    i: 3
    n: 65 studies (8,027 participants)
    kind: quant-synthesis
    rigour: 3
---

# Teaching Games for Understanding improves tactical decision-making more than traditional physical education instruction.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · `q3` network meta-analysis of quasi-experiments · `i3` large · n=65 studies (8,027 participants)
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

Teaching Games for Understanding (TGfU) sets students a tactical problem in a modified game before any
technical skill work, where traditional physical education drills the technique first and plays the
game afterwards. The claim is about the comparison with that traditional sequence, in school physical
education, on decision-making in games.

## Subclaims

`q3 i3` In a Bayesian network meta-analysis of 65 quasi-experimental physical education studies, TGfU outperformed traditional instruction on tactical decision-making, SMD = 0.83 (95% credible interval 0.36 to 1.31), from head-to-head studies. [→ Guo et al. 2026](#guo-et-al-2026)

`q3 i2` TGfU also outperformed traditional instruction on motor skill execution, SMD = 0.56 (95% CrI 0.25 to 0.87), but the authors detected publication bias on skill-execution outcomes (Egger's test p = 0.0077) and ask for that effect to be read cautiously. [→ Guo et al. 2026](#guo-et-al-2026)

`q3 i?` In subgroup analyses by instructional duration, TGfU's effects against traditional instruction were larger above about 720 minutes, roughly one sustained instructional unit (decision-making SMD 0.95 at 720–1,440 min vs 0.45 below; skill execution 0.72 vs 0.01), and the authors treat ≈720 minutes as a threshold. The pattern was not consistent across models and outcomes: Sport Education's motivation and enjoyment estimates were slightly smaller at 720–1,440 min, and heterogeneity rose in some longer-duration subgroups (TGfU skill execution, I² 52% to 83%). [→ Guo et al. 2026](#guo-et-al-2026)

## Evidence

### Guo et al. 2026

Guo, J., Yu, Q., & Malik, Z. bin A. (2026). A network meta-analysis of pedagogical models in physical education: Evaluating multidimensional learning outcomes and instructional duration effects. *Frontiers in Psychology, 17*, 1766890. [doi:10.3389/fpsyg.2026.1766890](https://doi.org/10.3389/fpsyg.2026.1766890)

`q3 · network meta-analysis of quasi-experimental studies` · `i3 · SMD 0.83 on decision-making` · `n=65 studies (8,027 participants)` · `quant-synthesis · r3`

A Bayesian random-effects network meta-analysis of 65 pre/post studies from 16 countries, K-12 through higher education, with middle-school students the largest group. It compared five pedagogical models (Sport Education, TGfU, [Cooperative Learning](../principles/cooperative-learning.md), Teaching Personal and Social Responsibility, and hybrids of these) with traditional [direct instruction](../elements/direct-instruction.md) of physical education. The authors describe all 65 as quasi-experimental pre/post studies, although the search admitted randomised trials and at least one included study is titled a group-randomised controlled trial (Viciana et al., 2020); study quality was rated with MINORS, a tool for non-randomised studies: 35 high, 26 medium, 4 low. The structured record of the study is `observations/guo-2026.yaml`.

## Studies bearing on this claim

<!-- synthesis:start -->
*Does teaching through modified games improve tactical decisions over traditional physical education?* This table gathers the studies behind this claim and the 3 narrower claims that bear on it: **4 distinct studies** (2 causal, 1 quant-synthesis, 1 review), `q1`–`q3`, 3 of 4 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Guo et al. 2026](https://doi.org/10.3389/fpsyg.2026.1766890) | q3 · quant-synthesis · r3 | i3 · SMD 0.83 on decision-making | this claim |
| [Barba-Martín Raúl A. 2020](https://doi.org/10.3390/ijerph17093330) | q3 · review · r3 | i? | [TGfU studies generally report positive results for game performance and understanding, but](tgfu-positive-results-with-social-domain-weakness.md) (supports) |
| [Galeano-Rojas D 2026](https://doi.org/10.3389/feduc.2026.1901352) | q2 · causal · r2 | i2 | [After a TGfU football unit that also taught gender equality, students reported higher intr](tgfu-posttest-outperforms-control-psychosocial-game-performance.md) (supports) |
| [Práxedes A 2018](https://doi.org/10.1371/journal.pone.0190157) | q1 · causal · r1 | i3 | [Passing decisions and execution changed across four phases that included games-based train](omnibus-multivariate-change-both-groups.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

**Why TGfU and not the model that ranked highest.** Hybrid models ranked first for tactical
decision-making in the network's probability ordering (SUCRA 80.1%), and TGfU ranked first for
student [motivation](../learner-variables/motivation.md) (SUCRA 82.1%). A SUCRA is a rank, not a
size: it says where a model sits and nothing about how much better it is. On decision-making the
hybrid estimate against traditional instruction was larger (SMD 1.41) but its credible interval ran
from −0.07 to 2.92, and Sport Education, Cooperative Learning and TPSR all had intervals spanning
zero. TGfU's is the one decision-making estimate the evidence actually separates from no effect, and
it rests on direct comparisons rather than on inference through the network.

**Strength is limited by the primary studies.** The authors describe the included studies as quasi-experimental, so the
pooled estimate inherits whatever selection and teacher effects those designs carry. The
publication bias found for skill execution is a warning that the same may hold for other outcomes,
where it was not detected. The claim is rated moderate for that reason rather than on the size of
the effect.

**Duration matters for design.** The 720-minute figure comes from subgroup analyses across several
models, not a TGfU-only result, and it held in some comparisons and not others. For a designer it argues for committing a whole unit to a game-centred model rather
than inserting one or two lessons into a technique-led programme.

**Scope.** School and university physical education, in person. Nothing here tests transfer of
tactical understanding to other domains.

## Related Claims

- [Newly arrived migrant children taught Italian through games showed larger vocabulary gains than traditionally taught peers on a vocabulary checklist inventory, not a direct test.](game-based-practice-outperforms-traditional-l2-vocabulary-instruction.md) — a game-centred design against a traditional one in a very different domain.
- [Classroom physical activity increases children's on-task behaviour, with mixed results on attention and other cognitive tests](classroom-physical-activity-improves-attention.md) — related
- [Inquiry Based Teaching Improves Science Achievement](inquiry-based-teaching-improves-science-achievement.md) — related
- [Action, strategy-intelligence, role-playing and sport traditional game genres positively predict social problem-solving scores](traditional-game-genres-positive-spsic-predictors.md) — related
- [Teachers actively highlight specific in-game actions as examples of tactical decision-making, including distinguishing sound tactical reasoning from negative outcomes](teachers-highlight-tactical-decisions-debriefing.md) — related
- [Students appropriate the concept of tactics in their own post-game reasoning through thematization of general principles and framing performance in terms of creating dilemmas for the opponent](students-appropriate-tactics-thematization-dilemmas.md) — related
- [A prior meta-analysis found tactical interventions significantly improved decision-making but not skill execution compared with technical approaches](prior-meta-analysis-decision-making-not-skill-execution.md) — related
- [Comparative studies commonly show TGAs improving tactical skill, skill execution, affective, procedural knowledge and/or physical activity, while TAs improve skill execution and technical skill](tga-vs-ta-outcome-patterns-pe-review.md) — related
- [Primary pupils in grade levels taught dance with gamified exergaming scored higher on a rhythmic motor skill exam than those taught it the traditional way](gamified-exergaming-better-rhythmic-motor-skill.md) — related
- [In the under-18 primary network, Hybrid TGfU-SE, Nonlinear, and Functional games are the only nodes whose estimates versus Control exclude zero, led by Hybrid TGfU-SE (SMD 1.35)](tgfu-se-nonlinear-functional-games-beat-control-under18.md) — related
- [Traditional instruction is approximately null versus Control in the primary network, and the analysis does not support claims that every active or structured node outperforms Control](traditional-null-versus-control-no-universal-superiority.md) — related
- [TGfU studies generally report positive results for game performance and understanding, but reveal weaknesses in the social domain relative to other models](tgfu-positive-results-with-social-domain-weakness.md) — a broader claim this one bears on
- [TGfU implementations in schools are typically short-term, which the review judges too short to achieve significant outcomes](tgfu-short-implementation-duration-limitation.md) — related
- [Junior high classes taught with TGfU-SE made better decisions in games than classes taught with TGfU alone, but did not differ significantly in skill execution or support](tgfu-se-game-performance-decision-making-only.md) — related
- [Cooperative Learning in physical education enhances game play intensity, motor skill replication, and tactical understanding, attributed to promotive face-to-face interaction](cl-pe-academic-learning-physical-cognitive.md) — related
- [After a TGfU football unit that also taught gender equality, students reported higher intrinsic motivation and equal treatment and scored higher on decision-making, support and game performance than classes in the regular football unit](tgfu-posttest-outperforms-control-psychosocial-game-performance.md) — related
- [Text and graphic cue-based action observation improve novices' working-memory accuracy for badminton tactical decisions more than plain action observation or control](cued-action-observation-improves-working-memory-accuracy-novices.md) — related
- [All five technical-tactical outcomes showed significant group × time interactions, with SGA + LS showing higher decision-making than control but not than direct instruction](sga-ls-technical-tactical-improvements.md) — related
