# LearnLab instructional principles mapped against the learning-design wiki

Prepared 2026-12-04, read-only. Sources fetched with curl, at about one request a second (44 LearnLab pages, two interactive-site files, about 140 Crossref calls):

- LearnLab Main_Page: <https://learnlab.org/mediawiki-1.44.2/index.php?title=Main_Page>
- The "Instructional Principles" outline: `Instructional_Principles_and_Hypotheses` (the main page's left-menu `InstructionalPrinciples` page is a copy of it). It covers the generalization hierarchy, the candidate principles and the learning processes.
- `Category:Instructional_Principle` (14 pages). Every principle page and the candidate pages that cite studies were read.
- The overview of the 30 principles in Koedinger, Booth & Klahr (2013), *Science* 342:935 (doi 10.1126/science.1238056). The main page links "an interactive website" (edugames.design/principles), which redirects to <https://eharpste.github.io/interactive-principles/>. The names, contrasts and citations for the 30 come from the data in that site's `main.js`. `File:Instructional_Principles_Table.xlsx` returns 404.

Wiki state: read from `/home/user/learning-wiki` (`wiki-index/*/*.ndjson`, `claims/*.md` (91,794 files), `sources/manifest.ndjson`, plus the principle, element, pattern, strategy, theory, design and product pages for "cited elsewhere"). A batch was writing at the time, so counts may move.

## 1. Principles mapped to wiki pages

Note column: **exact** means a wiki principle states the same relationship. **partial** means a wiki principle covers it in a broader, narrower or different framing. **element only** means the idea exists as an element (or strategy) but no principle carries it. **none** means nothing at principle or element level.

### The 30 principles of Koedinger, Booth & Klahr (2013)

| # | Principle (contrast) | Closest wiki page(s) | Note |
|---|---|---|---|
| 1 | Spacing (spaced > massed practice) | principle/spaced-learning; pattern/spaced-learning; element/spaced-repetition | exact |
| 2 | Sequence scaffolding (sequence toward higher goals > no sequencing) | principle/sequencing; principle/scaffolding-and-fading | exact (sequencing); scaffolding-and-fading covers the fading half |
| 3 | Needs expectations (students expect a test > no test expected) | none; strategy/comprehension-test-expectancy-instruction-strategy | none: only a strategy. Szpunar et al. (2007) is not in the wiki either |
| 4 | Recall practice (quiz > restudy) | principle/retrieval-practice; element/retrieval-practice | exact |
| 5 | Segmenting (learner-paced segments > continuous) | principle/segmenting | exact |
| 6 | Feedback (feedback > none) | principle/feedback-loops; element/feedback; principle/immediate-feedback | partial: feedback-loops is framed around "closing the loop", not feedback vs none |
| 7 | Pretraining (practise key prior skills first) | principle/pretraining | partial: the wiki's page is Mayer's names-and-components primer; KBK's is practising prerequisite skills |
| 8 | Worked example (examples + problems > problems alone) | principle/worked-examples; pattern/worked-examples; element/worked-examples | exact |
| 9 | Concrete grounding (concrete to abstract) | principle/concreteness-fading | exact |
| 10 | Guided attention (organization cues) | principle/signaling; principle/clear-structure | exact |
| 11 | Linking (integrate instructional components) | principle/multimodal-instruction; principle/knowledge-organization | partial |
| 12 | Goldilocks (intermediate difficulty) | element/adaptive-difficulty; theory/vygotsky-zone-of-proximal-development; principle/deliberate-practice (in part) | element only |
| 13 | Activate preconceptions (cue prior knowledge) | principle/activation; element/prior-knowledge-activation | exact |
| 14 | Immediate feedback timing (immediate > delayed) | principle/immediate-feedback | exact |
| 15 | Interleaving (mixed > blocked) | principle/interleaving | exact |
| 16 | Application (practise applying > none) | principle/active-learning; element/application | partial |
| 17 | Variability (varied instances > similar) | principle/transfer-of-learning; principle/cognitive-flexibility | partial: both carry varied surface forms, but neither is a variability principle |
| 18 | Comparison (compare instances > one) | principle/analogical-reasoning; element/comparing-cases | partial: the principle covers a provided analogue, the element covers case comparison |
| 19 | Multimedia (graphics + words > words) | principle/multimedia-learning; principle/dual-coding | exact |
| 20 | Narration (audio > on-screen text) | principle/modality | exact |
| 21 | Redundancy (audio > audio + text) | principle/redundancy | exact |
| 22 | Spatial contiguity | principle/contiguity | exact (one page covers spatial and temporal) |
| 23 | Temporal contiguity | principle/contiguity | exact (same page) |
| 24 | Coherence (exclude extraneous material) | principle/coherence | exact |
| 25 | Realistic challenge (real-world > abstract problems) | principle/problem-based-learning; element/real-world-problems | partial |
| 26 | Metacognition (supported > not) | principle/self-regulated-learning (alias `metacognition`); element/metacognition | partial |
| 27 | Explanation (prompt for self-explanation > give explanation > no prompt) | element/self-explanation; strategy/self-explanation-prompts; principle/cognitive-activation (alias `self-explanation`) | **element only**: Koedinger's point. The only principle-level trace is an alias on the broader cognitive-activation page |
| 28 | Questioning (time for reflection and questioning) | principle/elaborative-reasoning; principle/reflection | partial |
| 29 | Cognitive dissonance (present incorrect or alternative views) | principle/cognitive-disequilibrium; principle/error-analysis; element/erroneous-examples | exact |
| 30 | Interest (relevant to interests) | principle/personalization; learner-variable/interest | partial: the wiki's personalization tailors support and pace, with interest one factor among several |

### Further principles on the LearnLab outline, category and candidate list

| LearnLab principle | Closest wiki page(s) | Note |
|---|---|---|
| Optimized scheduling | principle/spaced-learning (aliases on Leitner calibration); element/spaced-repetition; principle/adaptive-learning | partial: nothing about model-computed schedules beating fixed or self-chosen ones |
| Feature focusing | principle/signaling; element/attention | partial |
| Visual-verbal integration | principle/multimedia-learning; principle/multimodal-instruction; principle/dual-coding | partial: the LearnLab version requires supported coordination; multimodal-instruction is closest |
| Example-rule coordination | (principle/worked-examples, principle/cognitive-activation) | none: no principle about combining examples with rules |
| Prompted self-explanation | element/self-explanation; strategy/self-explanation-prompts; strategy/prompt-learners-to-self-explain-during-study | **element only** (as Koedinger noted) |
| Corrective self-explanation | principle/error-analysis; element/erroneous-examples | exact (error-analysis: explain the error, compare with correct) |
| Analogical comparison | principle/analogical-reasoning; element/comparing-cases | partial: the wiki's principle uses a provided analogue, not comparison of two examples |
| Personalization (interests and experiences) | principle/personalization; learner-variable/interest | partial: different sense of "personalization" |
| Accurate knowledge estimates | principle/mastery-learning; principle/adaptive-learning; theory/bayesian-knowledge-tracing-two-state-model | partial |
| Help seeking (Roll) | element/hints; strategy/normalize-destigmatize-help-seeking-classroom; research-method/seventeen-log-derived-help-seeking-features... | none at principle level |
| Invention / IPL (preparation for future learning) | principle/productive-failure (alias `invention-before-instruction`); element/invention | exact |
| Co-presence of text | none | none |
| Deep-level questions (candidate) | principle/elaborative-reasoning; strategy/elaborative-interrogation | partial |
| Vicarious learning (candidate) | principle/modeling; principle/observationshadowing | partial |
| Post-practice reflection (candidate) | principle/reflection | exact |

The other candidate and glossary pages (Tutoring feedback, Peer tutoring, Collaboration scripts, Fading, Scaffolding, Fluency pressure, Explicit/implicit instruction, Knowledge construction dialogues, Instructional explanation, Practice at retrieval and others) were fetched. They are glossary stubs that cite no studies, so they add no rows.

## 2. Key studies per LearnLab principle page

The studies come from each page's reference list, plus studies its "Experimental support" section names. The 30-principles overview's `evidence` citations are listed separately at the end (its `origin` and `games` citations are left out). That makes 129 studies in all (96 from LearnLab pages and 33 from the overview), each listed once under its first page. Books and chapters are kept because the pages cite them, and marked in the Kind column.

**DOI rule.** A DOI was accepted only when the Crossref record matched on title words (at least 70% of ours, and at least 50% of its own), first-author surname and year. Seven matches failed only on hyphen, diacritic or subtitle handling. They were accepted after reading the record and are noted in the table. One page DOI was replaced by its publisher DOI, and one search hit was a technical report that was replaced by the journal record. Where nothing matched, the cell is blank and the note says why.

**"In wiki?" rule.** **yes** means the DOI appears in a claim page or `sources/manifest.ndjson`, or a citation line in `claims/` carries the first author, the year and at least 60% of the title words. Three automatic matches were false positives, checked by hand and corrected: del Soldato 1995 (the manifest has the 2015 "20 years on" paper), Mayer 2001 *Multimedia learning* (the hits were Mayer, Heiser & Lonn 2001 and a 2004 book review) and Reinwein 2012 (named only in prose). **no** can still note that a claim names the study in prose without an evidence entry, or that a non-claim page cites it.

Two limits on matching. The wiki sometimes cites a paper under a different DOI from the one Crossref search returns (Chi 1989 and Chi 1994 appear under the 10.1207 Wiley DOIs, not the 10.1016 Elsevier ones), so title matching was needed as well. A "no" is a no in `claims/` and the manifest, not proof of absence in every form.

### Prompted self-explanation principle

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Prompted_self-explanation_principle>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Aleven, V., & Koedinger, K. R. (2002). An effective metacognitive strategy: Learning by doing and explaining with a computer-based Cognitive Tutor. | study | 10.1016/s0364-0213(02)00061-7 | **no** (named in prose only: self-explanation-prompts-improve-transfer, se-prompts-harder-to-guess-questions) |  |
| Chi, M. T. H., de Leeuw, N., Chiu, M.-H., & LaVancher, C. (1994). Eliciting self-explanations improves understanding. | study | 10.1016/0364-0213(94)90016-7 | **yes** - title match in `claims/self-explanation-improves-conceptual-understanding.md` | Crossref search gives the Elsevier DOI; the wiki cites the same paper under 10.1207/s15516709cog1803_3. |
| Chi, M. T. H., Bassok, M., Lewis, M. W., Reimann, P., & Glaser, R. (1989). Self-explanations: How students study and use examples in learning to solve problems. | study | 10.1016/0364-0213(89)90002-5 | **yes** - title match in `claims/self-explanation-improves-conceptual-understanding.md` | Crossref search gives the Elsevier DOI; the wiki cites the same paper under 10.1207/s15516709cog1302_1. |
| Bielaczyc, K., Pirolli, P., & Brown, A. L. (1995). Training in self-explanation and self-regulation strategies: Investigating the effects of knowledge acquisition activities on problem solving. | study | 10.1207/s1532690xci1302_3 | **no** |  |
| Hausmann, R. G. M., & Chi, M. T. H. (2002). Can a computer interface support self-explaining?. | study |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Hausmann, R. G. M., & VanLehn, K. (2007). Explaining self-explaining: A contrast between content and generation. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Renkl, A. (1997). Learning from worked-out examples: A study on individual differences. | study | 10.1016/s0364-0213(99)80017-2 | **yes** - DOI in 7 claim(s), e.g. `claims/negative-monitoring-correlates-poorer-performance.md`; manifest: drive-renkl-1997-learning-from-worked-out-examples-a-study-on-individual-diff |  |
| McNamara, D. S., Levinstein, I. B., & Boonthum, C. (2004). iSTART: Interactive strategy training for active reading and thinking. | study | 10.3758/bf03195567 | **no** |  |
| Lovett, M. C. (1992). Learning by problem solving versus by examples: The benefits of generating and receiving information. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Trafton, J. G., & Reiser, B. J. (1993). The contributions of studying examples and solving problems to skill acquisition. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| VanLehn, K. (1988). Toward a theory of impasse-driven learning. | chapter | 10.1007/978-1-4684-6350-7_2 | **yes** - DOI in 5 claim(s), e.g. `claims/always-borrow-left-two-column-ambiguity.md`; manifest: gap4-vanlehn-1988 |  |

### Prompted Self-explanation

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Prompted_Self-explanation>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Chi, M. T. H. (2000). Self-explaining: The dual processes of generating and repairing mental models. | chapter |  | **no** | No Crossref record matched on title, first author and year; left blank. |

### Worked example principle

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Worked_example_principle>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Sweller, J., & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. | study | 10.1207/s1532690xci0201_3 | **yes** - DOI in 9 claim(s), e.g. `claims/cognitive-overload-degrades-learning.md`; manifest: sim16-sweller-1985-the-use-of-worked-examples-as-a-substitute-for-proble |  |
| Zhu, X., & Simon, H. A. (1987). Learning mathematics from examples and by doing. | study | 10.1207/s1532690xci0403_1 | **no** | Search returned the DTIC report (10.21236/ada204495); the Cognition and Instruction article DOI was looked up directly and matches. |
| Paas, F. (1992). Training strategies for attaining transfer of problem-solving skill in statistics: A cognitive-load approach. | study | 10.1037/0022-0663.84.4.429 | **no** (named in prose only: single-item-effort-rating-reliability-problematic) |  |
| Anderson, J. R., Fincham, J. M., & Douglass, S. (1997). The role of examples and rules in the acquisition of a cognitive skill. | study | 10.1037/0278-7393.23.4.932 | **no**; cited on 1 non-claim page(s), e.g. `theories/skill-acquisition-theory-second-language.md` |  |
| Atkinson, R. K., Derry, S. J., Renkl, A., & Wortham, D. (2000). Learning from examples: Instructional principles from the worked examples research. | review | 10.3102/00346543070002181 | **yes** - DOI in 15 claim(s), e.g. `claims/alternating-example-problem-pairs.md`; manifest: syn-atkinson-2000-learning-from-examples-instructional-principles | Search returned the JSTOR DOI 10.2307/1170661; the publisher DOI is listed. |
| Kalyuga, S., Chandler, P., Tuovinen, J., & Sweller, J. (2001). When problem solving is superior to studying worked examples. | study | 10.1037/0022-0663.93.3.579 | **yes** - DOI in 5 claim(s), e.g. `claims/instruction-experience-interaction-performance-measures.md`; manifest: drive-kalyuga-2001-when-problem-solving-is-superior-to-studying-worked-examples |  |
| Renkl, A., & Atkinson, R. K. (2003). Structuring the transition from example study to problem solving in cognitive skill acquisition: A cognitive load perspective. | review | 10.1207/s15326985ep3801_3 | **yes** - DOI in 6 claim(s), e.g. `claims/expertise-reversal-effect.md` |  |
| Salden, R., Aleven, V., Renkl, A., & Schwonke, R. (2008). Worked examples and tutored problem solving: Redundant or synergistic forms of support?. | proc |  | **no** | Crossref has the journal version (Topics in Cognitive Science, 2009, doi 10.1111/j.1756-8765.2008.01011.x) with the same title; the cited 2008 CogSci proceedings paper has no DOI, so none is asserted. |
| Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. | theory | 10.1207/s15516709cog1202_4 | **yes** - DOI in 3 claim(s), e.g. `claims/cognitive-overload-degrades-learning.md` |  |
| Sweller, J., van Merrienboer, J. J. G., & Paas, F. G. W. C. (1998). Cognitive architecture and instructional design. | review | 10.1023/a:1022193728205 | **yes** - DOI in 3 claim(s), e.g. `claims/architecture-generated-novel-instructional-procedures.md`; manifest: cc-sweller-1998-cognitive-architecture-and-instructional-design, pg-sweller-1998-cognitive-architecture-and-instructional-design |  |
| Clark, R. C., & Mayer, R. E. (2003). e-Learning and the Science of Instruction. | book |  | **no**; cited on 1 non-claim page(s), e.g. `elements/addressing-student-misconceptions.md` | No Crossref record matched on title, first author and year; left blank. |
| Sweller, J. (1999). Instructional design in technical areas. | book |  | **no** | No Crossref record matched on title, first author and year; left blank. |

### Visual-verbal integration

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Visual-verbal_integration>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Bodemer, D., Ploetzner, R., Feuerlein, I., & Spada, H. (2004). The active integration of information during learning with dynamic and interactive visualisations. | study | 10.1016/j.learninstruc.2004.06.006 | **no** (named in prose only: (1 claim, prose)) |  |
| Butcher, K. R. (2006). Learning from text with diagrams: Promoting mental model development and inference generation. | study | 10.1037/0022-0663.98.1.182 | **no** |  |
| Butcher, K. R., & Aleven, V. (2007). Integrating visual and verbal knowledge during classroom learning with computer tutors. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Butcher, K. R., & Aleven, V. (2008). Diagram interaction during intelligent tutoring in geometry: Support for knowledge retention and deep understanding. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Davenport, J. L., Yaron, D., Klahr, D., & Koedinger, K. (2008). When do diagrams enhance learning? A framework for designing relevant representations. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Hegarty, M., & Just, M. A. (1993). Constructing mental models of machines from text and diagrams. | study | 10.1006/jmla.1993.1036 | **no** |  |
| Mayer, R. E. (1989). Systematic thinking fostered by illustrations in scientific text. | study | 10.1037/0022-0663.81.2.240 | **no**; cited on 1 non-claim page(s), e.g. `strategies/pictures-visuals.md` |  |
| Mayer, R. E., & Anderson, R. B. (1992). The instructive animation: Helping students build connections between words and pictures in multimedia learning. | study | 10.1037/0022-0663.84.4.444 | **no** |  |
| Mayer, R. E., Moreno, R., Boire, M., & Vagge, S. (1999). Maximizing constructivist learning from multimedia communications by minimizing cognitive load. | study | 10.1037/0022-0663.91.4.638 | **no** |  |
| Moreno, R., & Mayer, R. E. (1999). Cognitive principles of multimedia learning: The role of modality and contiguity. | study | 10.1037/0022-0663.91.2.358 | **no**; cited on 1 non-claim page(s), e.g. `strategies/modality.md` |  |
| Van Meter, P. (2001). Drawing construction as a strategy for learning from text. | study | 10.1037/0022-0663.93.1.129 | **no** |  |
| Van Meter, P., Aleksic, M., Schwartz, A., & Garner, J. (2006). Learner-generated drawing as a strategy for learning from content area text. | study | 10.1016/j.cedpsych.2005.04.001 | **no** (named in prose only: constructing-drawings-no-benefit-elementary-guidance-sixth-graders, drawing-ineffective-elementary) |  |
| Mayer, R. E. (2001). Multimedia learning. | book | 10.1017/cbo9781139164603 | **no**; cited on 9 non-claim page(s), e.g. `elements/progressive-disclosure.md` |  |

### Analogical comparison principle

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Analogical_comparison_principle>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Gick, M. L., & Holyoak, K. J. (1983). Schema induction and analogical transfer. | study | 10.1016/0010-0285(83)90002-6 | **yes** - DOI in 6 claim(s), e.g. `claims/diagrams-alone-never-spontaneously-noticed.md`; manifest: sim17-gick-1983-schema-induction-and-analogical-transfer |  |
| Kurtz, K. J., Miao, C.-H., & Gentner, D. (2001). Learning by analogical bootstrapping. | study | 10.1207/s15327809jls1004new_2 | **no** |  |
| Gentner, D., Loewenstein, J., & Thompson, L. (2003). Learning and transfer: A general role for analogical encoding. | study | 10.1037/0022-0663.95.2.393 | **yes** - DOI in 11 claim(s), e.g. `claims/cognitive-flexibility-theory-multiple-cases.md`; manifest: sim16-gentner-2003-learning-and-transfer-a-general-role-for-analogical-e | LearnLab cites the 2004 CogSci proceedings "Analogical encoding: Facilitating knowledge transfer and integration"; the journal paper (J. Educ. Psych. 95) is listed. |
| Ross, B. H. (1987). This is like that: The use of earlier problems and the separation of similarity effects. | study | 10.1037/0278-7393.13.4.629 | **no** |  |
| Richland, L. E., Zur, O., & Holyoak, K. J. (2007). Cognitive supports for analogies in the mathematics classroom. | study | 10.1126/science.1142103 | **no**; cited on 2 non-claim page(s), e.g. `elements/analogies-and-prior-knowledge-activation.md` |  |
| Chi, M. T. H., Feltovich, P. J., & Glaser, R. (1981). Categorization and representation of physics problems by experts and novices. | study | 10.1207/s15516709cog0502_2 | **yes** - DOI in 7 claim(s), e.g. `claims/expert-basic-approaches-principle-level.md`; manifest: drive-chi-1981-categorization-and-representation-of-physics-problems-by-expe |  |
| Larkin, J., McDermott, J., Simon, D. P., & Simon, H. A. (1980). Expert and novice performance in solving physics problems. | study | 10.1126/science.208.4450.1335 | **no** |  |
| Chase, W. G., & Simon, H. A. (1973). The mind's eye in chess. | chapter | 10.1016/b978-0-12-170150-5.50011-1 | **no** (named in prose only: expertise-depends-on-domain-specific-pattern-base, expert-memory-advantage-disappears-random-arrangement, chess-masters-encode-chunks-not-deeper-search) |  |
| Nokes, T. J., & VanLehn, K. (2008). Bridging principles and examples through analogy and explanation. | proc |  | **no** | Crossref has only related papers (Nokes & VanLehn 2007 PERC; Nokes-Malach et al. 2013 EJPE "Coordinating principles and examples through analogy and self-explanation"); none asserted. |

### Corrective self-explanation

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Corrective_self-explanation>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Siegler, R. S. (2002). Microgenetic studies of self-explanation. | chapter | 10.1017/cbo9780511489709.002 | **no** |  |
| Siegler, R. S., & Chen, Z. (2008). Differentiation and integration: Guiding principles for analyzing cognitive change. | study | 10.1111/j.1467-7687.2008.00689.x | **no** |  |
| Grosse, C. S., & Renkl, A. (2007). Finding and fixing errors in worked examples: Can this foster learning outcomes?. | study | 10.1016/j.learninstruc.2007.09.008 | **no**; cited on 1 non-claim page(s), e.g. `strategies/erroneous_examples.md` | Accepted on inspection (registry spells the author Große). |
| Rittle-Johnson, B. (2006). Promoting transfer: Effects of self-explanation and direct instruction. | study | 10.1111/j.1467-8624.2006.00852.x | **no** |  |
| Booth, J. L., Pare-Blagoev, J., & Koedinger, K. R. (2010). Transforming equation-solving assignments to improve algebra learning: A collaboration with the SERP-MSAN Partnership. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |

### Example-rule coordination principle

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Example-rule_coordination_principle>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Rittle-Johnson, B., Siegler, R. S., & Alibali, M. W. (2001). Developing conceptual understanding and procedural skill in mathematics: An iterative process. | study | 10.1037/0022-0663.93.2.346 | **no** (named in prose only: (1 claim, prose)); cited on 7 non-claim page(s), e.g. `strategies/connecting_concepts_to_procedures.md` |  |
| Rittle-Johnson, B., & Koedinger, K. R. (2002). Comparing instructional strategies for integrating conceptual and procedural knowledge. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Holland, J. H., Holyoak, K. J., Nisbett, R. E., & Thagard, P. R. (1986). Induction: Processes of inference, learning, and discovery. | book | 10.7551/mitpress/3729.001.0001 | **no** | MIT Press book DOI; registry title "Induction: Processes of Inference". |
| Blum, A., & Mitchell, T. (1998). Combining labeled and unlabeled data with co-training. | proc | 10.1145/279943.279962 | **no** |  |

### Feature focusing

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Feature_focusing>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Bauer, A., & Koedinger, K. R. (2007). Selection-based note-taking applications. | proc | 10.1145/1240624.1240773 | **no** |  |
| Bauer, A., & Koedinger, K. R. (2006). Pasting and encoding: Note-taking in online courses. | proc | 10.1109/icalt.2006.1652559 | **no** |  |
| Bauer, A., & Koedinger, K. R. (2008). Note-taking, selecting, and choice: Designing interfaces that encourage smaller selections. | proc | 10.1145/1378889.1378961 | **no** |  |
| Reder, L. M., & Anderson, J. R. (1980). A comparison of texts and their summaries: Memorial consequences. | study | 10.1016/s0022-5371(80)90122-x | **no** |  |

### Optimized scheduling

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Optimized_scheduling>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Pavlik, P. I., & Anderson, J. R. (2008). Using a model to compute the optimal schedule of practice. | study | 10.1037/1076-898x.14.2.101 | **no** | Page cites "(Pavlik, accepted)" for the lab result; resolved to the published Pavlik & Anderson (2008) JEP: Applied paper. |
| Pashler, H., Zarow, G., & Triplett, B. (2003). Is temporal spacing of tests helpful even when it inflates error rates?. | study | 10.1037/0278-7393.29.6.1051 | **no** |  |
| Pavlik, P. I., Presson, N., & Koedinger, K. R. (2007). Optimizing knowledge component learning using a dynamic structural model of practice. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Pavlik, P. I., Presson, N., Dozzi, G., Wu, S.-m., MacWhinney, B., & Koedinger, K. R. (2007). The FaCT (Fact and Concept Training) System: A new tool linking cognitive science with educators. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Pavlik, P. I. (2007). Timing is an order: Modeling order effects in the learning of information. | chapter | 10.1093/acprof:oso/9780195178845.003.0010 | **no** |  |

### Personalization

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Personalization>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Cordova, D. I., & Lepper, M. R. (1996). Intrinsic motivation and the process of learning: Beneficial effects of contextualization, personalization, and choice. | study | 10.1037/0022-0663.88.4.715 | **no** (named in prose only: (1 claim, prose)); cited on 4 non-claim page(s), e.g. `strategies/choice-based_quiet_time_activities.md` |  |
| Lepper, M. R. (1988). Motivational considerations in the study of instruction. | review | 10.1207/s1532690xci0504_3 | **no** |  |
| Schraw, G., & Lehman, S. (2001). Situational interest: A review of the literature and directions for future research. | review | 10.1023/a:1009004801455 | **no**; cited on 1 non-claim page(s), e.g. `strategies/brainstorming_topics_of_interest.md` |  |
| Schiefele, U. (1999). Interest and learning from text. | review | 10.1207/s1532799xssr0303_4 | **no** | Page gives "Shiefele (2000)"; the Scientific Studies of Reading 3(3) article is 1999. |
| Beck, J. E. (2007). Does learner control affect learning?. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| del Soldato, T., & du Boulay, B. (1995). Implementation of motivational tactics in tutoring systems. | study |  | **no** | Only the 2015 retrospective "Implementation of motivational tactics in tutoring systems: 20 years on" is in the manifest. |
| Bandura, A. (1997). Self-efficacy: The exercise of control. | book |  | **yes** - title match in `claims/self-efficacy-predicts-academic-persistence.md` | No Crossref record matched on title, first author and year; left blank. |

### Accurate knowledge estimates principle

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Accurate_knowledge_estimates_principle>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Corbett, A. T., & Anderson, J. R. (1995). Knowledge tracing: Modeling the acquisition of procedural knowledge. | study | 10.1007/bf01099821 | **yes** - DOI in 3 claim(s), e.g. `claims/kt-external-validity-test-prediction.md`; manifest: drive-corbett-1995-knowledge-tracing-modeling-the-acquisition-of-procedural-kno, drive2-corbett-1995-knowledge-tracing-modeling-the-acquisition-of-procedural-kno |  |
| Corbett, A. T., & Bhatnagar, A. (1997). Student modeling in the ACT programming tutor: Adjusting a procedural learning model with declarative knowledge. | proc | 10.1007/978-3-7091-2670-7_25 | **no** (named in prose only: averaging-across-problems-captures-path-to-mastery) |  |
| Baker, R. S. J. d., Corbett, A. T., & Aleven, V. (2008). More accurate student modeling through contextual estimation of slip and guess probabilities in Bayesian knowledge tracing. | proc | 10.1007/978-3-540-69132-7_44 | **yes** - DOI in 6 claim(s), e.g. `claims/contextual-guess-slip-higher-accuracy.md`; manifest: gap3-baker-2008 |  |
| Baker, R. S. J. d., Corbett, A. T., & Aleven, V. (2008). Improving contextual models of guessing and slipping with a truncated training set. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Cen, H., Koedinger, K. R., & Junker, B. (2007). Is over practice necessary? Improving learning efficiency with the Cognitive Tutor through educational data mining. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Murray, T., & Arroyo, I. (2002). Toward measuring and maintaining the zone of proximal development in adaptive instructional systems. | proc | 10.1007/3-540-47987-2_75 | **no** |  |
| Bloom, B. S. (1976). Human characteristics and school learning. | book |  | **no** | No Crossref record matched on title, first author and year; left blank. |

### Roll help seeking principle

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Roll_help_seeking_principle>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Wood, H., & Wood, D. (1999). Help seeking, learning and contingent tutoring. | study | 10.1016/s0360-1315(99)00030-5 | **yes** - DOI in 7 claim(s), e.g. `claims/aptitude-process-interactions-help-seeking.md`; manifest: sim16-wood-1999-help-seeking-learning-and-contingent-tutoring |  |
| Conati, C., & VanLehn, K. (2000). Toward computer-based support of meta-cognitive skills: A computational framework to coach self-explanation. | study |  | **no** | IJAIED 11 (2000); Crossref has only the 2016 commentary; none asserted. |
| Roll, I., Aleven, V., McLaren, B. M., & Koedinger, K. R. (2011). Improving students' help-seeking skills using metacognitive feedback in an intelligent tutoring system. | study | 10.1016/j.learninstruc.2010.07.004 | **no**; cited on 1 non-claim page(s), e.g. `strategies/encouraging_students_to_ask_for_help.md` | Not in the page reference list; the page describes this in vivo study, published as Roll et al. (2011). |

### IPL Instructional Principles

<https://learnlab.org/mediawiki-1.44.2/index.php?title=IPL_Instructional_Principles>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Schwartz, D. L., & Martin, T. (2004). Inventing to prepare for future learning: The hidden efficiency of encouraging original student production in statistics instruction. | study | 10.1207/s1532690xci2202_1 | **yes** - DOI in 2 claim(s), e.g. `claims/invention-tasks-prepare-future-learning.md` |  |
| Kirschner, P. A., Sweller, J., & Clark, R. E. (2006). Why minimal guidance during instruction does not work. | review | 10.1207/s15326985ep4102_1 | **yes** - DOI in 11 claim(s), e.g. `claims/expertise-reversal-effect.md` | Accepted on inspection (subtitle). LearnLab page dates it 2004. |

### Co-presence Of Text

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Co-presence_Of_Text>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Wiley, J. (2001). Supporting understanding through task and browser design. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |

### Deep-level question

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Deep-level_question>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Craig, S. D., Sullins, J., Witherspoon, A., & Gholson, B. (2006). The deep-level-reasoning-question effect: The role of dialogue and deep-level-reasoning questions during vicarious learning. | study | 10.1207/s1532690xci2404_4 | **no**; cited on 1 non-claim page(s), e.g. `strategies/specific_goal_questioning.md` |  |
| Graesser, A. C., & Person, N. K. (1994). Question asking during tutoring. | study | 10.3102/00028312031001104 | **no**; cited on 9 non-claim page(s), e.g. `elements/conceptual-questioning.md` |  |
| Gholson, B., & Craig, S. D. (2006). Promoting constructive activities that support vicarious learning during computer-based instruction. | review | 10.1007/s10648-006-9006-3 | **no** |  |
| McNamara, D. S., & Kintsch, W. (1996). Learning from texts: Effects of prior knowledge and text coherence. | study | 10.1080/01638539609544975 | **no** (named in prose only: (1 claim, prose)); cited on 1 non-claim page(s), e.g. `strategies/simplifying-language.md` |  |
| Ausubel, D. P. (1960). The use of advance organizers in the learning and retention of meaningful verbal material. | study | 10.1037/h0046669 | **no** (named in prose only: (1 claim, prose)); cited on 35 non-claim page(s), e.g. `elements/conceptual-overviews.md` |  |

### Vicarious learning

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Vicarious_learning>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Craig, S. D., Driscoll, D. M., & Gholson, B. (2004). Constructing knowledge from dialog in an intelligent tutoring system: Interactive learning, vicarious learning, and pedagogical agents. | study |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Craig, S. D., Gholson, B., Ventura, M., & Graesser, A. C. (2000). Overhearing dialogues and monologues in virtual tutoring sessions: Effects on questioning and vicarious learning. | study |  | **no** (named in prose only: (1 claim, prose)) | No Crossref record matched on title, first author and year; left blank. |
| Bandura, A. (1986). Social foundations of thought and action: A social cognitive theory. | book |  | **no**; cited on 3 non-claim page(s), e.g. `principles/modeling.md` | No Crossref record matched on title, first author and year; left blank. |

### Post-practice reflection

<https://learnlab.org/mediawiki-1.44.2/index.php?title=Post-practice_reflection>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Katz, S., Allbritton, D., & Connelly, J. (2003). Going beyond the problem given: How human tutors use post-solution discussions to support transfer. | study | 10.3233/irg-2003-13(1)07 | **yes** - DOI in 4 claim(s), e.g. `claims/post-solution-dialogue-roles-conceptual-integration.md`; manifest: jrnl-504bfcc04e7f |  |
| Katz, S., Connelly, J., & Wilson, C. (2007). Out of the lab and into the classroom: An evaluation of reflective dialogue in Andes. | proc |  | **no** | No Crossref record matched on title, first author and year; left blank. |
| Lee, A. Y., & Hutchison, L. (1998). Improving learning from examples through reflection. | study | 10.1037/1076-898x.4.3.187 | **no** |  |
| VanLehn, K., Lynch, C., Schulze, K., Shapiro, J. A., Shelby, R., Taylor, L., Treacy, D., Weinstein, A., & Wintersgill, M. (2005). The Andes physics tutoring system: Lessons learned. | study | 10.3233/irg-2005-15(3)02 | **no** |  |

### 30-principles overview (interactive site)

<https://eharpste.github.io/interactive-principles/>

| Study | Kind | DOI (Crossref-verified) | In wiki? | Note |
|---|---|---|---|---|
| Cepeda, N. J., et al. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. | evidence | 10.1037/0033-2909.132.3.354 | **yes** - DOI in 10 claim(s), e.g. `claims/expanding-isis-better-than-fixed-tentative.md`; manifest: drive-gap-cepeda-2006, syn-cepeda-2006-distributed-practice-in-verbal-recall | Principle: Spacing. |
| Szpunar, K. K., McDermott, K. B., & Roediger, H. L. (2007). Expectation of a final cumulative test enhances long-term retention. | evidence | 10.3758/bf03193473 | **no** | Principle: Needs expectations. |
| Roediger, H. L., & Butler, A. C. (2011). The critical role of retrieval practice in long-term retention. | evidence | 10.1016/j.tics.2010.09.003 | **no** (named in prose only: active-homework-retrieval-practice-effectiveness); cited on 3 non-claim page(s), e.g. `strategies/confidence-based-quizzing.md` | Principle: Recall practice. |
| Yang, C., et al. (2021). Testing (quizzing) boosts classroom learning: A systematic and meta-analytic review. | evidence | 10.1037/bul0000309 | **yes** - DOI in 13 claim(s), e.g. `claims/classroom-quizzing-improves-exam-performance-across-grades-and-content.md`; manifest: syn-yang-2021-testing-quizzing-boosts-classroom-learning | Principle: Recall practice. |
| Mayer, R. E., & Chandler, P. (2001). When learning is just a click away: Does simple user interaction foster deeper understanding of multimedia messages?. | evidence | 10.1037/0022-0663.93.2.390 | **no**; cited on 1 non-claim page(s), e.g. `strategies/segmenting.md` | Principle: Segmenting. |
| Hattie, J., & Timperley, H. (2007). The power of feedback. | evidence | 10.3102/003465430298487 | **yes** - DOI in 4 claim(s), e.g. `claims/feedback-answers-three-questions-improves-learning.md`; manifest: doi:10.3102/003465430298487, syn-hattie-2007-the-power-of-feedback | Principle: Feedback. |
| Kluger, A. N., & DeNisi, A. (1996). The effects of feedback interventions on performance. | evidence | 10.1037/0033-2909.119.2.254 | **yes** - DOI in 10 claim(s), e.g. `claims/agent-feedback-amount-weak-climate-strong-performance.md`; manifest: doi:10.1037/0033-2909.119.2.254 | Accepted on inspection: the registry title adds the subtitle "A historical review, a meta-analysis, and a preliminary feedback intervention theory". Principle: Feedback. |
| McNeil, N. M., & Fyfe, E. R. (2012). Concreteness fading promotes transfer of mathematical knowledge. | evidence | 10.1016/j.learninstruc.2012.05.001 | **no**; cited on 1 non-claim page(s), e.g. `strategies/concrete-representational-abstract-cra.md` | Principle: Concrete grounding. |
| Fyfe, E. R., & Nathan, M. J. (2019). Making concreteness fading more concrete as a theory of instruction for promoting transfer. | evidence | 10.1080/00131911.2018.1424116 | **no** | Principle: Concrete grounding. |
| Kokkonen, T., & Schalk, L. (2021). One instructional sequence fits all? A conceptual analysis of the applicability of concreteness fading. | evidence | 10.1007/s10648-020-09581-7 | **yes** - DOI in 4 claim(s), e.g. `claims/chemistry-representation-sequences-no-significant-differences.md` | Principle: Concrete grounding. |
| Schneider, S., Beege, M., Nebel, S., & Rey, G. D. (2018). A meta-analysis of how signaling affects learning with media. | evidence | 10.1016/j.edurev.2017.11.001 | **no** | Principle: Guided attention. |
| Metcalfe, J., & Kornell, N. (2005). A region of proximal learning model of study time allocation. | evidence | 10.1016/j.jml.2004.12.001 | **no** | Principle: Goldilocks. |
| Hattan, C., Alexander, P. A., & Lupo, S. M. (2024). Leveraging what students know to make sense of texts: What the research says about prior knowledge activation. | evidence | 10.3102/00346543221148478 | **yes** - manifest: jrnl-1b0d79e2e714 | Principle: Activate preconceptions. |
| Kulik, J. A., & Kulik, C.-L. C. (1988). Timing of feedback and verbal learning. | evidence | 10.3102/00346543058001079 | **no**; cited on 2 non-claim page(s), e.g. `strategies/behavioral-feedback-for-responses.md` | Principle: Immediate feedback timing. |
| Mathan, S. A., & Koedinger, K. R. (2005). Fostering the intelligent novice: Learning from errors with metacognitive tutoring. | evidence | 10.1207/s15326985ep4004_7 | **no** | Principle: Immediate feedback timing. |
| Rohrer, D., Dedrick, R. F., Hartwig, M. K., & Cheung, C.-N. (2020). A randomized controlled trial of interleaved mathematics practice. | evidence | 10.1037/edu0000367 | **yes** - DOI in 4 claim(s), e.g. `claims/interleaved-practice-beats-blocked-delayed-test-rohrer-2019.md`; manifest: doi:10.1037/edu0000367, eric-ed595322 | Principle: Interleaving. |
| Koedinger, K. R., Kim, J., Jia, J. Z., McLaughlin, E. A., & Bier, N. L. (2015). Learning is not a spectator sport: Doing is better than watching for learning from a MOOC. | evidence | 10.1145/2724660.2724681 | **no** | Principle: Application. |
| Alfieri, L., Nokes-Malach, T. J., & Schunn, C. D. (2013). Learning through case comparisons: A meta-analytic review. | evidence | 10.1080/00461520.2013.775712 | **yes** - DOI in 6 claim(s), e.g. `claims/cognitive-flexibility-theory-multiple-cases.md` | Principle: Comparison. |
| Sidney, P. G., Hattikudur, S., & Alibali, M. W. (2015). How do contrasting cases and self-explanation promote learning? Evidence from fraction division. | evidence | 10.1016/j.learninstruc.2015.07.006 | **no** | Principle: Comparison. |
| Mayer, R. E. (2008). Applying the science of learning: Evidence-based principles for the design of multimedia instruction. | evidence | 10.1037/0003-066x.63.8.760 | **yes** - DOI in 21 claim(s), e.g. `claims/clear-structure-improves-learning.md`; manifest: syn-mayer-2008-applying-the-science-of-learning | Principle: Multimedia. |
| Noetel, M., et al. (2021). Multimedia design for learning: An overview of reviews with meta-meta-analysis. | evidence | 10.3102/00346543211052329 | **yes** - DOI in 15 claim(s), e.g. `claims/captioning-second-language-videos-large-benefits.md`; manifest: syn-noetel-2021-multimedia-design-for-learning-an | Principle: Multimedia; Redundancy. |
| Ginns, P. (2005). Meta-analysis of the modality effect. | evidence | 10.1016/j.learninstruc.2005.07.001 | **yes** - DOI in 5 claim(s), e.g. `claims/modality-effect-field-of-study-moderator.md`; manifest: syn-ginns-2005-meta-analysis-of-the-modality-effect | Principle: Narration. |
| Reinwein, J. (2012). Does the modality effect exist? And if so, which modality effect?. | evidence | 10.1007/s10936-011-9180-4 | **no** (named in prose only: modality-effect-narration-over-text) | Mentioned in prose inside another study's entry only; not an evidence entry. Principle: Narration. |
| Adesope, O. O., & Nesbit, J. C. (2012). Verbal redundancy in multimedia learning environments: A meta-analysis. | evidence | 10.1037/a0026147 | **yes** - DOI in 11 claim(s), e.g. `claims/images-animation-eliminate-redundancy-benefit.md`; manifest: syn-adesope-2012-verbal-redundancy-in-multimedia-learning | Principle: Redundancy. |
| Ginns, P. (2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity effects. | evidence | 10.1016/j.learninstruc.2006.10.001 | **yes** - DOI in 12 claim(s), e.g. `claims/cognitive-load-reduction-improves-learning.md`; manifest: syn-ginns-2006-integrating-information-a-meta-analysis-of | Principle: Spatial contiguity; Temporal contiguity. |
| Moreno, R., & Mayer, R. E. (2000). A coherence effect in multimedia learning: The case for minimizing irrelevant sounds in the design of multimedia instructional messages. | evidence | 10.1037/0022-0663.92.1.117 | **no** | Principle: Coherence. |
| Sundararajan, N., & Adesope, O. (2020). Keep it coherent: A meta-analysis of the seductive details effect. | evidence | 10.1007/s10648-020-09522-4 | **yes** - DOI in 3 claim(s), e.g. `claims/coherence-principle-irrelevant-material-hurts-learning.md` | Principle: Coherence. |
| Zepeda, C. D., Richey, J. E., Ronevich, P., & Nokes-Malach, T. J. (2015). Direct instruction of metacognition benefits adolescent science learning, transfer, and motivation: An in vivo study. | evidence | 10.1037/edu0000022 | **no** | Principle: Metacognition. |
| Guo, L. (2022). Using metacognitive prompts to enhance self-regulated learning and learning outcomes: A meta-analysis of experimental studies in computer-based learning environments. | evidence | 10.1111/jcal.12650 | **yes** - DOI in 3 claim(s), e.g. `claims/metacognitive-prompts-improve-learning.md` | Accepted on inspection (registry title uses non-ASCII hyphens). Principle: Metacognition. |
| Bisra, K., Liu, Q., Nesbit, J. C., Salimi, F., & Winne, P. H. (2018). Inducing self-explanation: A meta-analysis. | evidence | 10.1007/s10648-018-9434-x | **yes** - DOI in 9 claim(s), e.g. `claims/assisting-self-explanation-prompt-effect.md`; manifest: syn-bisra-2018-inducing-self-explanation-a-meta-analysis | Principle: Explanation. |
| McLaren, B. M., Adams, D. M., & Mayer, R. E. (2015). Delayed learning effects with erroneous examples: A study of learning decimals with a web-based tutor. | evidence | 10.1007/s40593-015-0064-x | **yes** - DOI in 7 claim(s), e.g. `claims/delayed-advantage-mixed-across-schools.md`; manifest: cc-mclaren-2015-delayed-learning-effects-with-erroneous-examples-a-study | Principle: Cognitive dissonance. |
| Koedinger, K. R., Booth, J. L., & Klahr, D. (2013). Instructional complexity and the science to constrain it. | evidence | 10.1126/science.1238056 | **no** | Principle: All 30 (source paper). |
| Koedinger, K. R., Corbett, A. T., & Perfetti, C. (2012). The Knowledge-Learning-Instruction framework: Bridging the science-practice chasm to enhance robust student learning. | evidence | 10.1111/j.1551-6709.2012.01245.x | **yes** - DOI in 5 claim(s), e.g. `claims/desirable-difficulties-cognitive-load-opposition.md`; manifest: zot-koedinger-2010-the-knowledgelearninginstruction-kli-framework-toward-b | Accepted on inspection (non-ASCII hyphens). Principle: Framework (main page). |

## Summary

1. The 30 principles: 17 map to an existing wiki principle exactly and 9 partially (26 in all). 2 exist only as an element (Goldilocks; Explanation/prompted self-explanation), and 1 maps to nothing at principle or element level (Needs expectations, which exists only as a strategy).
2. The 15 further LearnLab principles: 3 map exactly (Corrective self-explanation to error-analysis, Invention to productive-failure, Post-practice reflection to reflection) and 8 partially. 1 is element only (Prompted self-explanation), and 3 map to nothing (Example-rule coordination, Help seeking, Co-presence of text).
3. Koedinger's two examples are confirmed. "Prompting self-explanation" is an element (element/self-explanation), with only an alias on principle/cognitive-activation. Aleven & Koedinger (2002) has no evidence entry anywhere in `claims/`; it is named in the prose of 2 claims (self-explanation-prompts-improve-transfer, se-prompts-harder-to-guess-questions).
4. Studies found: 129 (96 from LearnLab principle pages, 33 from the 30-principles overview).
5. Already in the wiki: 38 (20 of the LearnLab-page studies, 18 of the overview's evidence).
6. Missing from the wiki: 91 (76 LearnLab-page studies, 15 overview studies); 62 of the missing are primary studies or proceedings papers, the rest reviews, books, chapters or theory. Among them is the source paper itself, Koedinger, Booth & Klahr (2013).
7. Verified DOIs: 101 of 129; 64 of the 91 missing studies have one (in `learnlab-missing.ndjson`); 28 were left blank (mostly proceedings, books and chapters with no Crossref record).
8. The largest gaps are on Visual-verbal integration (all 13 page studies missing, including the in vivo Butcher & Aleven and Davenport work), Optimized scheduling (all 5, the Pavlik work included), Deep-level questions (all 5), Corrective self-explanation (all 5), Feature focusing and Example-rule coordination (all 4 each) and Prompted self-explanation (8 of 12).
9. Several missing studies are already named in claim prose without an evidence entry: Aleven & Koedinger 2002, Van Meter et al. 2006, Chase & Simon 1973, Paas 1992, Corbett & Bhatnagar 1997 and Roediger & Butler 2011. Adding them as entries would be cheap.
10. Outputs: this file and `/tmp/claude-0/s/434237422685/scratchpad/learnlab-missing.ndjson` (one line per missing study, with key, authors, year, title, doi or null, principle, learnlab_page and type). Nothing in any repository was changed.
