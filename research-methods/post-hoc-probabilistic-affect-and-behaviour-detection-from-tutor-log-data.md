---
type: research-method
id: post-hoc-probabilistic-affect-and-behaviour-detection-from-tutor-log-data
title: Post-hoc probabilistic affect and behaviour detection from tutor log data
description: "The article uses \"Affect and behaviour detectors\" that estimate student states \"based on post-hoc analysis of tutor log-data\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
---

# Post-hoc probabilistic affect and behaviour detection from tutor log data

> **Research Method** · [All research methods](index.md)
> **Evidence** · 5 claims (5 for) · 3 studies (2 causal, 1 associational), `q3` · 1 of 3 report an effect size · 5 claims rest on one study

## Description
The article uses "Affect and behaviour detectors" that estimate student states "based on post-hoc analysis of tutor log-data". For every student action in the tutor, the detectors output a probability that the student is bored, in engaged concentration, confused, or frustrated, plus the probability that the student is off-task or gaming. These per-action estimates supply the features for the study's correlational and predictive analyses.

## Accounts
<!-- How each source describes or uses the method -->
- **Automated affect and behaviour detectors estimating per-action probabilities of boredom, engaged concentration, confusion, frustration, off-task and gaming**: The article uses "Affect and behaviour detectors" that estimate student states "based on post-hoc analysis of tutor log-data". For every student action in the tutor, the detectors output a probability that the student is bored, in engaged concentration, confused, or frustrated, plus the probability that the student is off-task or gaming. These per-action estimates supply the features for the study's correlational and predictive analyses. (Pardos et al. (2014))
- **Machine-learned confrustion and gaming detectors built from Decimal Point gameplay logs**: The authors built affect and behavior detectors from student interaction logs in the Decimal Point game. They applied text replay coding to label 1,560 clips (irr κ = .74) and trained detectors on 23 interaction features (attempts, time spent, restart behavior). The confrustion detector used an XGBoost classifier (AUC ROC = .97, κ = .81) and the gaming detector a J-Rip classifier (AUC ROC = .85, κ = .62). (Bittencourt Ig Ibert et al. (2020))
- **Log-based gaming and confrustion detectors built with text replay coding and XGBoost**: The authors developed four automated detectors (gaming and confrustion, each in problem-solving and self-explanation steps) using labels from text replay coding of student interaction logs. In total, "800 problem-solving clips and 1,500 self-explanation clips were coded and used to construct the automated affect detectors." Detectors were built with the XGBoost classifier and validated via 10-fold student-level cross-validation, with AUCs ranging from 0.889 to 0.999. (Richey et al. (2021))

### Claims
- [A unified model combining affect, disengaged behaviour, and in-system performance achieves high overall correlation to standardized exam scores](../claims/unified-affect-behavior-performance-model-predicts-exam-scores.md) [+M]
- [Confrustion is a significant negative predictor of posttest performance in a decimals learning game, even after controlling for pretest](../claims/confrustion-negative-predictor-posttest-decimals-game.md) [+M]
- [Gaming the system is a significant negative predictor of posttest performance in the decimals game, controlling for pretest](../claims/gaming-negative-predictor-posttest-decimals-game.md) [+M]
- [Students in the non-game condition gamed the system at nearly twice the level of students in the game condition during problem solving](../claims/non-game-condition-double-gaming-the-system.md) [+M]
- [Confrustion during self-explanation was positively related to learning outcomes in the non-game condition but unrelated in the game condition](../claims/confrustion-self-explanation-condition-interaction.md) [+M]

## Related Research Methods
-

## Key Sources
- Pardos, Z. A., Baker, R. S., San Pedro, M., Gowda, S. M., & Gowda, S. M. (2014). Affective States and State Tests: Investigating How Affect and Engagement during the School Year Predict End-of-Year Learning Outcomes. Journal of Learning Analytics, 1(1), 107-128. https://doi.org/10.18608/jla.2014.11.6
- Bittencourt Ig Ibert, Cukurova Mutlu, Muldner Kasia, Luckin Rose, Millán Eva, Mogessie Michael, Richey Elizabeth J., McLaren Bruce M., Andres-Bray Juan Miguel L., Baker Ryan S. (2020). Confrustion and Gaming While Learning with Erroneous Examples in a Decimals Game. Artificial Intelligence in Education. https://doi.org/10.1007/978-3-030-52240-7_38
- Richey, J. E., Zhang, J., Das, R., Andres-Bray, J. M., Scruggs, R., Mogessie, M., Baker, R. S., & McLaren, B. M. (2021). Gaming and confrustion explain learning advantages for a math digital learning game. https://doi.org/10.1007/978-3-030-78292-4_28
