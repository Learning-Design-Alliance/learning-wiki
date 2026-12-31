# Agent history

Dated entries moved out of `CLAUDE.md` on 2026-10-09, verbatim, newest first. Each records what
a session changed across the wiki, why, and the numbers that justified it. `CLAUDE.md` keeps the
standing rules these entries produced; read the entry before changing one of them. New entries go
at the top, under this paragraph.

## 2026-12-30 · Figures a model read out of published articles have a basis in the research layer

- A release may now declare an analysis with `ai_processing: true` when its inputs are results of groups taken from published articles (maintainer approved, 2026-12-30). Nobody's data is processed, so there is nobody to disclose it to, and the check had no way to say so.
- It is narrow: declared on the dataset, never the protocol; `aggregate` only; no result of a single person; a column naming each row's article and one naming its page or table; and a sentence saying that a model read them. One table of learners' records among the inputs brings the ordinary rule back. `research/SCHEMA.md`, "Figures read out of published articles"; `scripts/test_published_group_results.py` breaks each condition in turn, in CI.

## 2026-12-31 · Sixty references the maintainer supplied, and a page for each work held back

- **References:** 60 the maintainer had given another session and the wiki lacked, on motivation, helplessness, test effort, copying, memory, worked examples, order of teaching and situated action. 55 are in: 71 new claims, evidence on 8 existing ones, and the page
  `theories/learned-helplessness`. Five are left out (four could not be read; one is measurement mathematics). Most were read only in their abstracts, and each entry says so. A second agent tested about 500 statements; about 46 said too much or had a detail wrong, and are fixed.
- `theories/situated-learning` now sets out the 1993 debate between Vera and Simon, Greeno and Moore, and Clancey, for both sides.
- **The 17 works held back have a page each** (maintainer: "You could make a page with a link and a simple statement saying as much on each page"), marked `named_only: true`: the work, a link, and that nothing is taken from it and why. The linker leaves them alone.

## 2026-12-31 · Founding works of fourteen research traditions, as theory pages

- **The gap** (maintainer's reading list, 228 works that at least two scholars of a tradition name; an audit of theoretical perspectives found the wiki leaning away from them): six of the 228 were cited anywhere. The Critical Pedagogy page rested on a
  content-site article, and there was no page on culturally relevant pedagogy, critical race theory, feminist or queer pedagogy, disability studies, or the structure of classroom talk.
- **What was made:** 58 theory pages, one per idea and not one per work, about 18 rewritten or extended, and 35 claims. 121 of the 211 works tried are taken in, 22 are named as another source describes them, 68 are left out (nothing readable, a research handbook, or
  no account of learning). Each page sets out the argument whole, then `## What it rests on` and `## Objections and limits`, so a theory is neither graded as a weak trial nor offered as proof that a method works.
- **Most were read only in a publisher's or ERIC summary**, and each Key Sources line says which. Twelve were read in full text, the long books in part.
- **A second agent tested every page against its sources:** about 900 statements, about 155 wrong and fixed. The commonest: a warning with no source, an author's point sharpened or turned round, the favourable half of a finding left out, one invented quotation.
- **Held for the maintainer:** the fifteen works on Indigenous education, Smith's *Decolonizing Methodologies* and Grande's *Red Pedagogy*. Published principles (CARE, OCAP) ask that such knowledge not be taken without asking. No page draws on them; do not ingest them until the maintainer decides.
- `situated-learning-theory-review-account` is now `legitimate-peripheral-participation` (old name kept as an alias).

## 2026-12-25 · "Compared with" on retrieval practice, productive failure and flipped learning

- Three more pages now show, study by study, which of two designs did better, for whom and when it was tested (maintainer approved, 2026-12-24; method in `eval/compared-with/`): 51 rows from 30 studies. One agent wrote each section and another
  checked it against the articles before opening the page; the checkers found no wrong score or winner, and added three results the writers had left out.
- 29 study records and one claim are new. Another 36 claims gained printed scores or cautions, and markers on null results that read `[-W]` are now `[~W]`. Every new DOI was checked for title and first author.

## 2026-12-24 · A change to a shared script or stylesheet reaches readers with the deploy

- The section bar was live but missing for the maintainer on the wiki: browsers keep `lda-bar.js` and the other shared files for four hours, so a returning reader ran the old one. Every link to a shared file now ends in
  `?v=` and a hash of those files (`two_tier.VERSION`), so a changed file is a new address. A new shared file must be linked the same way and added to that hash.

## 2026-12-24 · A bar that says where you are on a long page, on all three sites

- **What it does** (maintainer: "use the sections as breadcrumbs in the header and when you select it it opens a drop down that's a table of contents"). Once a page's title has scrolled away, a slim bar under the header reads
  "Worked Examples > Compared with > Fading the steps"; selecting it opens the page's contents. It is built in the reader's browser from the page's headings, so no page needs anything added; a page with fewer than three sections gets none.
- It is in `branding/lda-bar.js` and `lda-bar.css`, the files the wiki, the reports and the simulator share, so all three change together. Tested on live pages of the three sites, on a phone and a wide screen, light and dark, by mouse and by keyboard.
- Material's own "back to top" button is off (`navigation.top`): it sat where the bar is, and the menu opens with "Top of the page".

## 2026-12-24 · Question pages checked a second time; the flagged general claims settled

- **Question pages:** a second fact check of 855 statements on the 52 pages found 36 wrong, one of them misleading (the first check had found 30 misleading in about 900). All are fixed.
- **The 105 study entries the judge flagged on general claims** were read against their articles: 78 corrected (44 claims retitled), 27 dismissed because the page was right. One citation carried a DOI with its ending written twice.

## 2026-12-24 · Deploys publish in under a minute instead of 80

- **A deploy failed and the next waited three hours.** The publishing action empties a checkout with `git rm -r *`, which takes 75 minutes at 300,000 files. A PR preview written to gh-pages in that window made GitHub refuse
  the push, twice in one run. `scripts/publish_site.sh` replaces it: it builds the new tree straight from the site folder without checking the branch out, adds the open PRs' previews from the branch as it stands at that moment, and
  repeats a refused push on the newer branch. Timed locally at 150,000 files: 25 seconds.
- The deploy also fetches one commit instead of all history (12 minutes).

## 2026-12-24 · Unused claims placed by the wiki's own links, and general claims compared with their sources

- **The graph predicts where a claim belongs; words alone do not do as well.** Every topic-page link of 2,500 claims was hidden. Text found the right page among its first three for 54% of them, text and links
  together 73% (+17 points in a paired test, interval 15 to 18); a graph neural network added one more point and was left out. `scripts/graph_links.py` (`--test`, `--out`). This is a different question from search, where
  three pre-registered tests found following links did not help.
- **2,358 of the 32,560 claims no topic page used now have one.** The method found a likely page for about 14,000; the 5,884 resting on a q3 or q4 study were put to one model and what it accepted to a second, which kept 2,358 of
  4,166 (`link_pages.py --orphan-claims --candidates`). The rest stay as they are: nearly every weaker one has already been judged for pruning and kept.
- **The general claims heading study tables were compared with their sources** (`check_load_bearing.py`, 922 claims, 980 study entries not judged before): 737 pass, 138 have only an abstract that cannot settle them, 105 failed.
  105 failures are waiting for a reader, listed in `eval/load-bearing/open-hubs-2026-12-24.ndjson`; **the judge has been wrong before, so nothing was changed on its word**.
- **Topics with many claims and no page of their own** (clusters in the claim graph, for the maintainer): school absence (154 claims), student depression and anxiety as they relate to school (401), screen and sedentary
  time (290), charter schools (172), admission tests (222), and how accurately AI models answer exam questions (644). No page was written.
- **Long claim lists are folded shut on the site** (more than 20 bullets; `page_metadata._fold_long_lists`), so the guidance on a page is not lost between them. The pages themselves are unchanged.

## 2026-12-24 · Study tables for every design page, 114 study records, question pages, and a checking standard

- **1,335 study tables, from 480.** 98% of claims rest on one study, so a designer reading one claim met one result. For each of the 306 principle and pattern pages an agent read every claim the page cites
  (11,300 in no table), searched for null and contrary results, and grouped what tests one question under the claim that answers it most generally (`scripts/install_synthesis_specs.py` folds the groupings into
  `eval/synthesis/`; the rule is three distinct studies or no table). About 10,000 claims now sit in a table.
- **Every new table was judged blind by a second reader**: shown the general claim's evidence with its title withheld, they wrote what it shows, then coded each member's direction without seeing the first reader's.
  The two agreed on 85% of 8,160 placements and were opposite on 5. A member the second reader said does not test the question was taken out; where directions differed the member is `~`. 28 tables were dropped.
- **The read-back caught 251 titles wider than their evidence.** Two models then read the full entry, quotations included: 166 retitled to what the reader found, 47 objections dismissed, the rest left as they
  are and recorded (`eval/readback/hubs.ndjson`).
- **Reported problems settled**: 462 claims the readers flagged gave 96 merges of one finding written twice, 89 retitles, 55 corrections, 29 citations taken off pages they are not about, 13 markers. The rest needed
  nothing. `merge_claims.py` now relinks once for a whole list (it took 25 seconds a pair).
- **`disagreements.md`** (generated, `build_disagreements.py`): the questions on which at least two studies stand on each side, and the tables of eight or more studies with no contrary result, where a search for
  nulls would teach most. `eval/readback/no-general-claim.json` holds 148 questions several studies bear on with no claim general enough to head a table.
- **Study records**: 114 of the 120 studies design pages rely on most now have a record in `observations/` (376 studies, 3,993 results). Six had only a preview page or no usable result.
- **`questions/`**: 52 plain-language pages for people who are not researchers. One agent wrote each and another tested it as a reader, then checked its statements: about 900 checked, 109 minor faults and 30
  misleading ones, all fixed. The fixes have not had a second check.
- **A checking standard, worked out and never declared** (`scripts/page_standard.py`, shown on `checks.md`). It, the read-back and the rule that a check lapses when what it checked changes come from the
  standard of the mathematics library `formal-math-library/quantum-topology`.
- A claim in a study table is exempt from Tier B pruning: it is often the null result.

## 2026-12-24 (evening) · Recovered articles read, study tables unstuck, and the claims designs lean on re-judged

- **The 232 open copies found by the "could not open" search are used up.** 88 were articles whose claims had already been checked against the full text this week; 136 new ones were
  read as batch `j-rec2612` (four were already in the wiki under other records). Agents read each of the 626 claims against its article: about a third stood as written, 85 were removed and the rest corrected.
  31 studies cited a working paper, a journal home page, a search page or a video; each now cites the published record, checked on title and first author, and says which earlier version was read.
- **100 of the 455 study tables had stopped refreshing**, because one removed claim in a spec stopped the whole spec, and December's removals reached many. `synthesize_claim.py --tidy` takes removed claims out of
  the specs and follows merges; it runs in every batch before the tables are rendered. 159 removed claims came out of 114 specs; 19 tables with nothing left to gather were dropped.
- **Load-bearing claims:** 351 evidence entries on claims that three or more design pages use had open failures, most of them on pages rewritten in the last three days. Agents read each against its article: 233
  corrected, 118 dismissed with the reason recorded; what the re-judging raised was settled the same way. No failure is open.
- Rendering tables side by side overwrote 22 claim pages with nothing but their table; lint caught it before anything was committed, the pages were put back from the last commit with the day's edits, and `synthesize_claim.py --apply` now takes a lock.
- Study-limits lines were written on 92 claims from the second readings of study validity, and three self-report titles reworded.
- `syn-barbieri-2023` in the manifest was never that review: the text read was the NAEP 2019 report card. A correcting entry is appended. The review itself still has no readable open copy.

## 2026-12-24 (afternoon) · 1,029 claims back, 642 out, on how their reports' studies were done

- **What was judged.** The report check read 2,761 reports with no DOI: the ones behind claims removed on 2026-10-15 and 2026-11-28 for having none, and the ones behind
  standing claims. About $75. 1,476 of them were then read in full by agents. **Readers trusted 451 of the 552 the check had passed (82%) and overruled it on 304 of the 924 it had
  failed**, usually where a well-described study left one detail out. So a pass is enough for a claim to stand and a fail is only a reason to read. Readers' verdicts are in `sources/reports.ndjson`
  under `reader` and stand over the models'.
- **Back: 1,029 claims from 1,094 reports**, eight of them folded at once into a claim that already said the same. The old pages were recovered from history and each was checked against its report; 3,204 stayed out (costs, staffing counts, satisfaction, other
  authors' findings, repeats, or a study not sound enough). Nearly every one that returned was corrected first: p values and sizes added, non-significant results
  worded as "no reliable difference detected", correlations no longer called effects. 28 arXiv and 6 other reports turned out to have DOIs, now verified and cited.
- **Blind check** of 60 of them by ten fresh readers: 31 faithful, 29 with a minor slip, none misleading. They doubted the study behind 8 of the 60. The slips are fixed.
- **Out: 642 standing claims**: 604 whose every report failed and was read in full, and 38 that were not their report's own finding or were false to it. None was cited by a
  principle, a pattern, ten or more designs or an observation record. The log is `eval/removed/pages.ndjson`.
- 83 standing claims kept on sound reports had their wording corrected (9 of them had been marked for removal). 557 links into topic pages were added, each confirmed by a second model, and 117 into
  learner-variable pages, whose old sections on the restored claims were dropped and rebuilt because some said instruction changed an outcome the study found unchanged.
- **Not judged, and left alone:** claims whose report could not be downloaded. Mathematica's robots.txt refuses automated readers, so its reports were read only where ERIC holds a copy.
  Four claims cite "Who Needs to Recover Algebra Credit" (hub-5676) while the cached text is another brief of that series: check them against the right one.
- Six 1910s-1920s journal records had a modern article cached under their id. Their claims stay out, and the check's verdicts on those texts were dropped.

## 2026-12-24 (midday) · Reports with no DOI are judged on how the study was done, not on who published them

- **Asked for by the maintainer**: "a better way to get and add reports to the trusted list based on quality of research not the organization's reputation
  so you don't have to ask me each time." The list of organisations (`EVAL_ORG` in lint) is gone; its names survive only as words masked before judging.
- **`scripts/report_quality.py`**: two models answer a fixed checklist from the report's text, each yes needs a quotation that code finds in the text, and a rule for the
  kind of study gives the verdict. A third model votes where they differ and takes a second look at one or two missing checks. About 1.5 cents a report.
- **Tested before use**, on three draws of 60 reports each read by agents who gave their own verdict: 44 of 51 agreed with the first version, 45 of 56 with the second, and
  **52 of 60 with the version kept** (17 of the 20 it passed were trusted; 17 of the 22 trusted ones passed). Three of the five misses were surveys and reviews
  failed because the models could not agree what kind of study they were; such a report is now held to the kind it comes nearest. That change came after the test and has been tried only on those cases.
- **What the names had hidden:** of 17 reports from listed organisations in the first draw, 4 passed. Many are guides, briefs or summaries, not studies.
- Every batch judges its new reports; lint's `claim_url_only` warning now says whether the report failed or has not been judged. An unread report is never a reason to remove a claim.
- `source_lists.eric_twin` accepts ERIC's copy of a report when ERIC only adds a series and number to the title. It never accepts a snapshot, appendix or brief.
- **Next, in the following entries:** the claims removed for having no DOI whose reports pass (7,112 old pages recovered from history) come back only after a reader has checked each
  against its report, and standing claims whose every report failed are pruned.

## 2026-12-24 (morning) · Education Endowment Foundation trials restored

- **The gap.** The no-DOI rule keeps a claim that rests on a named evaluation organisation's report, but the list left out the Education
  Endowment Foundation, which publishes England's independent school trials, mostly without DOIs. The 2026-11-28 removal took 351
  claims from 69 of its reports; the maths-review test found the hole. Restored at the maintainer's request; the foundation is now in `EVAL_ORG`.
- **Not put back as they were.** Fifteen agents read each report in full: 1 claim faithful as it stood, 262 corrected and restored, 88 left out (costs, take-up,
  logistics, satisfaction, background). Six trials whose main result no claim stated correctly now have one. Most corrections turned a difference that could be chance, or
  "months' progress", into "no reliable difference detected" with the printed effect size and interval. Each now cites the ERIC copy of its report.
- **Blind check** of 40 by five fresh readers: 32 faithful, 8 minor slips, none misleading; the five that mattered are fixed.
- Two pairs of restored claims were the same finding and were merged. 50 links into concept pages and 627 between claims were added, two models agreeing on the first kind.
- Many of the reports contradict themselves (summary against tables, misprinted intervals). The claims follow the tables and say so where it matters.
- **Not restored:** 7 claims from the Achievement Network trial (Center for Education Policy Research, Harvard), removed the same day; that centre is not on the list.
- PR 740 (Sarama et al. 2021) was brought up to date with main and landed through PR 744.

## 2026-12-24 (night) · The claim check behind principle and pattern pages is finished

- **630 more articles read** (arXiv and ERIC finds), 718 claim readings: 279 faithful, 399 corrected, 40 removed. With part 1 that is
  **4,452 of 5,370 studies and 6,250 claims: 37% faithful, 59% corrected, 4% removed.** 915 studies could not be fetched. 464 edits on principle
  and pattern pages follow the claims; markers with no claim link beside them fell from 180 to 64.
- **Blind check of the corrections:** 60 corrected claims drawn at random (40 from part 1, 20 from part 2) were judged against their
  articles by five fresh readers who did not know what had been changed. 49 faithful, 11 with a minor slip, none that would mislead (so
  probably under 6% of corrected claims do). The six slips worth fixing are fixed.
- **Eight claims counted one study twice**, as a preprint and its later version or as two articles on one experiment; each now has it once.
- **Still unchecked:** `pd-implemented-with-high-fidelity-95-hour-contrast`, `pthv-home-visits-improve-attendance-slightly`,
  `smtv-better-retention-test` and four `pals-*` claims (the text found was another document); about 15 entries that cite a journal
  editorial for another paper's finding (`eval/source-validity/reader-notes.ndjson` names the originals); at least 328 entries on 274
  claims that rest on an abstract.

## 2026-12-24 (later) · Pages that lean on claims with a contrary study reread

- 33 of the 224 claims above met an independent study with an opposite result. The **84 principle and pattern pages** that cite them were
  reread against the claim pages by seven agents: 298 edits on 80 pages, each read before it was applied, every added number checked against the
  claims cited. Most name the disagreeing study beside advice that stands; supporting markers became mixed (never a letter higher), and
  a few defaults are now conditional (on-screen text for second-language learners, completion examples with a hint at each gap).
- 11 markers and 8 quotations in the contract views follow the pages.

## 2026-12-24 · 5,594 claims behind principle and pattern pages read against their articles; second studies; a maths review rebuilt

- **Articles read in full or by section by agents: 3,822 studies, 5,594 claims** (5,643 readings): 37% faithful, 59% corrected, 4% (225)
  removed. In a hand-sorted random 100 of the corrections, 64 changed what a reader would have been told: a before-after change or a
  non-randomised difference written as caused (17), an outcome overstated (16), an author's remark written as a finding (11), a wrong
  comparison (9), scope too broad (6), a wrong number (4), a citation (1). The rest added detail (17) or changed codes only (19). A second look at another
  random 40 found one wrong. 1,513 edits on 263 principle and pattern pages follow the claims, and 407 markers were lowered. Still to
  come: about 370 arXiv articles, 148 ERIC finds, and some 180 markers with no claim link beside them.
- **Full texts from the maintainer (Chi 1994, Chi 2001, Kalyuga 2007).** Chi 2001 had been written from its abstract as "significantly
  better transfer"; the article finds no significant difference on any question type. 17 pages repeated it. At least 332 entries on 277
  claims behind principle and pattern pages still say they rest on an abstract.
- **Second studies searched for 224 much-used single-study claims.** 440 entries from 356 studies. 79 claims gained independent support
  (47 of them a contrary or null result as well); 113 gained a contrary result (33 opposite, 80 no difference detected); 58 gained only
  related evidence or none, 6 an overlapping synthesis, 15 are nulls the new study fits. Only openly readable studies could be used, so
  this is not the balance of the literature. 34 of 131 proposed retitles were made and 5 duplicate pairs merged. The entries have no
  evidence cells yet, and pages citing the contrary claims have not been re-read for wording.
- **Can the wiki rebuild a published synthesis? No.** Against Pellegrini et al. (2021), elementary maths, with the plan written first:
  it holds 17 of 87 studies, 6 of the 17 with a usable effect, 4 of those 6 within 0.10; its average was 0.27 against 0.09. Reading 20 of
  the reports blind did better (16 of 19 within 0.10). 52 of the 70 missing studies were never reviewed; 13 were read and their claims
  later removed, many of them Education Endowment Foundation trials, which `EVAL_ORG` does not list. This supports the rule that the
  wiki pools nothing itself.
- **The docs deploy tries a refused push once more**: a pull request preview written while a deploy prepared its push made GitHub refuse it.
- **`fetch_article` checks robots.txt at every redirect**, not only the first address: a doi.org link could reach a publisher that refuses
  automated clients (`scripts/eval/test_fetch_redirects.py`, in CI).

## 2026-12-23 · One labelled simulator line is allowed on a page of design guidance

- **The rule of 2026-11-27 changed** (maintainer: "Yes, allow the labeled simulator line on wiki pages"). It had let a
  simulator discovery in as a flagged hypothesis page "and nothing else of the simulator does". An existing principle, pattern,
  element or strategy page may now also carry one line saying what LearnerSim predicts, agreeing with the page or not, with the
  tagged version and the share of its plausible settings that give the prediction. The reason: design guidance is
  kept in one place, this wiki, and the simulator's site links here instead of giving its own.
- `scripts/simulator_line_lib.py` holds the form; `lint.py --type simulator_lines` refuses anything else, including a mention of
  the simulator elsewhere on those pages (there was none).
- `scripts/test_simulator_line.py`, now in CI, plants 22 malformed lines and 13 wrong places, and runs twelve evidence
  tools and the evidence graph on a small copy of the wiki with and without the line: every output is the same. A control line that
  cites a claim with a support marker does change them, and lint refuses it.
- `contract_view.py`, `draft_contracts.py` and `find_page_syntheses.py` drop the line before reading a page's evidence, so no
  contract can quote it as a source.
- **No line has been added.** Each needs a public release that prints the share.
## 2026-12-23 · One header and footer across the wiki, the reports and the simulator

- **The three sites share three files, byte for byte** (`scripts/lda_bar.py`, `branding/lda-bar.css`, `branding/lda-bar.js` here):
  the mark and the site's name, then Reports, Simulator and Wiki, a GitHub icon and one theme button (system, light, dark), and the same footer bar
  (maintainer: the sites should be "in alignment", with different treatments of the brand's colours "so they don't all feel like
  the same page"). The wiki is lapis on lavender. Change them in all three repositories together.
- Curated pages get the header in place of Material's (`docs_hooks/two_tier.py`, `_header`); long-tail pages, which had no
  GitHub link or theme switch, get it from one cached script. The wiki now follows the reader's system unless they choose; a
  reader who had chosen dark keeps it. The footer bar links Lazuli.
## 2026-12-24 · Independent studies looked for behind 224 single-study claims

- **What was done.** The claims principle and pattern pages lean on most rested on one study each. For 224 of them (the replicable ones among
  the first 470 or so by principle and pattern citations) agents searched OpenAlex, Crossref, ERIC and the wiki for independent studies,
  with at least one search aimed at null or opposite results, and read the full text before proposing anything. Every entry's quotation and
  numbers were matched to the text, and its DOI to the registry's title, first author and year.
- **What came of it.** 200 of the 224 gained at least one entry (440 entries), and 200 now rest on two or more distinct studies. By claim, not entry:
  79 gained an independent study finding the same thing, 113 gained one that detected no difference or found the opposite (47 of these are among
  the 79), 15 are nulls that later studies are consistent with, 6 gained only a synthesis that shares studies with the one already there, 34 only
  related evidence, and 24 nothing. 131 title changes were proposed and 34 made. Of 38 pairs proposed as the same finding, two models agreed on 5,
  which were merged.
- **What the balance does not mean.** Only openly readable studies could be used, and several studies whose abstracts report a benefit could
  not be opened. The pages name them. A result of no reliable difference is written as that, never as proof of no effect.
- **Rules applied throughout.** One rule each for: statistics that cannot be reconciled (the study is not used, and the page says so where it
  matters: Zeng 2015, Kim 2023, Aldalalah & Fong 2010); sources without a DOI (used only when read in full from ERIC, cited by their ERIC
  address); a claim that is itself a null (a matching null is "consistent with it", not support). A title was changed only where it said more than all
  its evidence supports, not because one or two small studies found nothing against a meta-analysis.
- **Header lines corrected.** On 23 pages the line saying no study behind the claim has a DOI was no longer true and now says what the claim was
  first written from. On 123 pages `source_checked` was removed and the line counts only the entries the load-bearing judge had read.
- **Not done.** The new entries have no evidence cells yet, so `claim-index/` has no scope rows for them, and the paid judges (load-bearing,
  study validity) have not read them. The `[+M]` markers on pages citing a claim that gained contrary evidence were not re-read.

## 2026-12-23 (later) · Pooled estimates page folded up; a preview no longer blocks the deploy

- **`pooled-estimates.md` is a list of 45 closed rows under seven themes** (maintainer: "hard to navigate with the ultra long
  scrolling lists"). A row says how many reviews and estimates there are and which way they point; an approach with more than ten
  estimates opens to its outcomes first. The same 971 estimates and labels; links such as `#feedback` still open their section.
- **Two deploys failed at 1,473 and 1,519 MB, and the wiki was not the cause**: each carried the full preview of an open pull request
  (#735), a second copy of the site. The deploy now leaves out a preview that would take the site past 850 MB, and previews are built
  with 200 long-tail pages a folder (`LONGTAIL_SAMPLE`, `build_longtail.sampled`).

## 2026-12-23 · December refresh finished: batches c, d and e, and the prune

- **918 more sources** (c 316, d 294, e 308; e was extracted by agents), read in three git worktrees beside batch b and merged with the
  new `scripts/merge_batches.py`. Where a batch and the corrections above rewrote the same line of an older page, the corrected wording
  stays, and links only the batch added are kept (1,250 bullets). With b and the earlier batches the month's queue of 2,178 sources is read.
- **Load-bearing failures**: all 164 raised in c, d and e settled, about three in four by correcting the page.
- **Tier B prune of the month's claims**: 2,576 new candidates read by agents, who would drop 523; the second model agreed on 181, of
  which 108 were removed and 73 stay because a page added in the same month cites them (the reverse index was stale when they were listed).
- **Site size**: 732 MB on the last deploy before these batches (141,700 pages), 741 MB with batch b; see the entry above for the
  two deploys that failed after it.
- 51 study-table specs no longer name removed claims.

## 2026-12-23 · Corrections to published claims; leftovers of removed claims cleared

- **The agents' corrections to pages already published** (the last four rows of the table below): about 2,150 claims corrected and
  648 removed, their labels on citing pages updated. On 55 principle and pattern pages 104 sentences or table rows had rested on a
  removed claim; each was read and either rests on its other claims, says it is an untested default, or is gone.
- **40,737 bullets on 24,047 pages still stated removed claims as plain text.** `remove_pages.py` dropped a bullet only when it was
  nothing but the link; "- [title](link) - related" lost its link and kept its words, in every pruning since October. They are cleared
  and the tool now drops the whole bullet unless it also links a page that stays.
- **About 750 citation lines that linked to a search page or a licence** now carry the work's own DOI or address, looked up one by one.
  Three sources have none to give (a federal slide deck, a 1921 notices column, a conference talk) and carry no link.
- Two contract views lost their only direct evidence for one action (`summative-assessment` check-scorers, `stress-inoculation-training`
  multi-week follow-up); their expected status is now `extrapolated`.

## 2026-12-23 · Claims checked against the full article by agents; two fetching errors fixed

At the maintainer's request (agent quota to use by 2026-12-25), agents read the articles behind 12,392 claims in full or by
section and gave each claim a verdict: faithful, correct it, or remove it. `scripts/check_claims_with_agents.py` makes the
packets, applies the verdicts and imports their study-validity reads; every correction is made only where the quoted text is
found in one unambiguous place. Agents are recorded as `claude/unspecified`. A long source was often read by section and
search, not end to end.

| Set | Articles | Claims | Faithful | Corrected | Removed |
|---|---|---|---|---|---|
| New in this refresh, written by the rented extractor (batches b, c, d) | 901 | 4,220 | 46% | 39% | 16% |
| New in this refresh, written by agents (batch e, a sample) | 20 | 91 | 78% | 22% | 0 |
| Published earlier this month (batches 1 to 4 and a) | 474 | 2,215 | 58% | 31% | 10% |
| Behind principle and pattern pages, text in the container | 521 | 2,426 | 64% | 28% | 9% |
| From the articles those pages cite most, refetched | 913 | 3,305 | 71% | 24% | 5% |
| Read again after being written from an abstract page | 50 | 135 | 1% | 67% | 33% |

The usual corrections: a before-after change in one group, or a difference between groups that were not randomised, written as
an effect; a rating written as a tested skill; an effect size on the wrong contrast; an impact code with no printed effect
size. The usual removals: baseline checks, participant counts, satisfaction with no comparison. **The batch's own judges had
passed most of these**, so the check now runs between ingest and `--post-only`. An agent's note that an article's printed
statistics cannot be right goes to `eval/source-validity/reader-notes.ndjson` and into the claim's Discussion; studies whose
main result cannot stand were taken out.

- **The fetcher read landing pages as articles.** On an OJS journal it followed the viewer link (`/article/view/12/34`), got
  HTML, and kept the abstract page. It now follows the PDF the journal declares (`citation_pdf_url`). About 135 texts of the
  219 suspects in this container were refetched in full. Older batches' texts are gone with their containers, so how many earlier sources were read this
  way is unknown; an article whose quotations all come from its abstract is a suspect.
- **JMIR's editors and reviewers were cited as authors** (25 articles, 160 pages): its PMC text lists them above the authors.
  Those lines are now labelled, and the registry's authors are on every affected page.
- **A container restart moved the proxy** at 17:30 and three batches failed every model call for half an hour while reporting
  progress. After a restart, compare a batch's `HTTPS_PROXY` with the shell's (CLAUDE.md, Batches).
- Batches ran side by side in git worktrees, one branch each, merged with `merge_main.py --ref`.
- **Landing order.** Batch j-r2612-b (291 sources) lands with this entry; batches c, d and e, and the corrections to pages published
  earlier, follow in their own pull requests. Of the 58 failures the load-bearing judge raised in b, 37 were page errors, now
  corrected, and 21 were the judge's (a registry's authors or year it did not know, or another version of the text), dismissed with a reason.

## 2026-12-23 · First Tier B pruning; study-validity second reads by agents

- **5,032 claims removed** (`prune_tier_b.py --apply`): one study at q2 or below, cited by no design-side page, and two
  readers from different model families agreeing a designer could not act on it. At the maintainer's suggestion agents
  (`claude/unspecified`) read all 21,200 undecided candidates; the 8,840 they would drop went to a second model, which
  agreed on 4,967. Thirty sampled removals were read and all stood. Every vote is in `eval/prune/tier-b.ndjson`.
- **1,170 study-validity entries** from batch j-r2612-a were second-read by agents from the full text, a different family from
  the first judge. 641 claims gained a Design limits line, 14 had limits added to theirs, and 23 that stated a self-report
  as a tested result were retitled. Agents agreed with only a third of the first judge's "bundled" flags.
- **A retracted article was found by a reader, not by the checks**: Shi (2027) is stamped RETRACTED on every page, but has no
  DOI on its record to look up. Its six claims and one design are removed, and `stat_checks.retracted_stamp` now reports any
  source stamped this way as high severity.
- Five claims from Weicker's thesis cited the DOI of one of its published studies; each now cites the right work.

## 2026-12-23 · December refresh, second pass (batches from j-ref202612-3 on)

New since 2026-12-17: PubMed Central 27 (24 passed), OpenAlex 27 (24), arXiv 11 (3), ERIC none, and the HCI universe's first
refresh 1,340 (939 passed; 296 of those turned away as single-product or measuring-method studies). With the 1,309 papers
the first pass screened and did not read, 1,916 were queued, ordered syntheses first (`order_refresh.py`).
**The six-batch monthly cap is gone** (maintainer; it was an agent's precaution): a month reads its whole queue, stops at
850 MB of site, and ends with Tier B pruning. The scheduled task says the same.

- `j-ref202612-3` (syntheses): 92 ingested, 5 rejected for invalid extractions; 379 claims, 20 designs, 17 products,
  71 strategies. Three load-bearing failures settled.
- `j-ref202612-4`: 102 ingested, 9 rejected for invalid extractions; 498 claims, 53 designs, 43 products, 69 strategies.
  Five claims corrected against their sources. A source read in batch 3 was taken back out with its eight pages: a company's own web
  summary of a 2013 book, deposited on Zenodo, which repeats other people's studies second-hand (E3).
- `j-r2612-a` (labels 5 to 7 ingested together, so the wiki-wide steps ran once): 297 ingested, 27 rejected for invalid
  extractions; 1,474 claims, 144 designs, 80 products, 184 strategies. Eight claims corrected against their sources. One
  study (Gutiérrez Fresneda et al. 2026) prints multivariate tests that do not give its own p values; its six claims say so.
- **Study-validity backlog cleared** (maintainer approved the budget; $40.54): 2,754 entries the first judge had flagged were
  read by the second. A Design limits line was written on 1,347 claims. 66 claims that stated a self-report result as if a
  skill or knowledge had been tested were retitled to say what was measured.
- **Ingest is faster**: the citation gate rebuilt the whole wiki's citation table for each page written, and the ledger was
  re-read for each source (75 minutes for 324 sources). `check_citations.citations_by_doi` reads only the page's DOIs;
  checked identical on 4,300 DOIs and 77 live findings.
- **Batch budgets raised** (`run_scrape_batch.py`): the study-validity judge stopped at its $1 budget before the second
  judge ran, so entries the first judge flagged stayed unread. Budgets on the per-batch judges are now ceilings
  against a runaway, and those steps ask 16 at a time.
- `stat_checks.anova_rows` no longer reads a "mean n SD t" row with a negative t as an ANOVA row.

## 2026-12-23 · Published pooled estimates side by side; the rest of the HCI queue turned away

- **`pooled-estimates.md`** (maintainer: "try the pooled estimates update") replaces the "Toward pooled estimates" note in
  `evidence.md`. It lists meta-analyses' own main results by teaching approach, as printed, and averages nothing. Two models
  labelled about 3,950 printed effects from meta-analysis entries (about $3), agreeing on role for some 92%; a row needs both to call
  the number a main result of the same approach. Read by an agent against the claim pages: 77 rows, 2 wrong (one end of a
  range; a What Works Clearinghouse single study, a kind now excluded).
- **Effect reader fixed** (`build_claim_index.parse_effects`, so `claim-index/` too). An effect could take the interval of the
  next number in its sentence; intervals written "CI of", "CrI" or "confidence interval", and "SMD 0.88" without an equals
  sign, were missed.
- **HCI queue closed.** 190 sources left at the end of the queue were turned away at the maintainer's request, 173 of them
  single-product evaluations or measuring-method studies, which `INCLUSION.md` now excludes; `rank_hci.py --drop` applies the
  rule to each monthly refresh. The 118 that could not be fetched keep their place.

## 2026-12-23 · HCI sweep, batch 4

`j-scrhci-4`: 94 ingested, 4 rejected for invalid extractions; 437 claims, 32 designs, 31 products, 6 research methods,
65 strategies. Settled 6 load-bearing failures. A container restart stopped it part-way; it was finished with
`--post-only --verified`. This is the last batch of learning studies, syntheses and design comparisons: what remains
in the queue is single-product usability evaluations and measurement studies, held for the maintainer.

## 2026-12-22 · HCI sweep, batch 3

`j-scrhci-3`: 92 ingested, 6 rejected for invalid extractions; 381 claims, 28 designs, 21 products, 7 research methods, 76 strategies. Settled:
2 load-bearing failures (1 reworded, 1 dismissed). No lint issue, stripped DOI or open validity finding.

## 2026-12-22 · HCI sweep, batch 2

`j-scrhci-2`, the first batch from the reordered queue: 120 taken, 86 fetched, 82 ingested; 400 claims, 27 designs, 13
products, 52 strategies, almost all learning effects, design comparisons or syntheses. It ran in under two hours, from
over three. Settled: 3 load-bearing failures, one invented DOI (Bujic 2023, on eight pages), and a correct DOI stripped
from seven claims because the gate compared the cited year only with the print year; it now accepts any year the
registry records for the work (online or print).

## 2026-12-22 · HCI sweep, batch 1; queue ordered by kind of evidence; slow steps and DOI bugs fixed

The maintainer approved the HCI sweep (671 queued sources). Batch `j-scrhci-1`: 120 taken, 82 fetched, 81 ingested,
354 claims written (334 after the sort and merges), 25 designs, 39 products, 58 strategies.

- **The queue is ordered now** (`scripts/sweep/rank_hci.py`). About a third of this batch was one-off usability testing
  of a single site, which seldom changes a design decision. Two models sort each source by what its abstract reports
  (votes in `eval/screening/openalex-hci-learning-kinds.ndjson`, agreeing on 589 of 667): learning studies and
  syntheses go first, single-product evaluations last. Nothing is excluded; whether to read the tail is the maintainer's call.
- **Slow steps.** The citation gate loaded every citation in the wiki three times a page, each source re-read every
  claim's anchors, and the study-table step listed the claims folder 13,000 times. Each now does it once or not at all,
  with the same output. A batch passed two hours before; it was finished with `--post-only --verified`.
- **DOI bugs.** Names with letters Unicode does not decompose (Yildirim, printed with a dotless i) never matched, so the
  gate stripped a correct DOI: the only one of 97 past strips with that cause. A link pattern cut DOIs at their first
  parenthesis and doubled the ending on 10 pages. DOIs registered with Airiti, mEDRA and others are now checked
  against that agency's own record instead of being called dead.
- **Findings settled.** 11 load-bearing failures (10 pages reworded, 1 dismissed), 12 sources with a high-severity
  statistic (3 confirmed) and 5 study-design flags. One claim was removed: a group by grade interaction with a sum of
  squares of 0.000 had been read as "partial eta squared 0.991", which is its p value.

## 2026-12-23 · HCI layer: scope rule, pilot, universe; 75 load-bearing failures fixed

The maintainer asked whether interface and interaction design belongs in the wiki, then for a pilot and a
universe. Settled as a narrow layer inside the existing kinds (`INCLUSION.md`, CLAUDE.md under *Batches*).

- **Pilot.** Ten syntheses, each DOI checked on Crossref and none yet cited. Seven could not be fetched (paywalls,
  JavaScript pages), so three were read: Bodily & Verbert 2017 (student-facing dashboards), Damgaard & Nielsen 2018
  (nudging in education) and Gernsbacher 2015 (video captions). They wrote 18 claims and 3 strategies. No new
  principle formed: promotion needs two independent sources. The coder offered `usability` and `accessibility` but
  coded none, correctly, since these sources measured learning outcomes.
- **Universe** `openalex-hci-learning`: 37,154 OpenAlex works read, 1,109 kept by the HCI word lists, 749 passing
  the two-model screen (78 on a split vote), 323 already in the wiki or turned away; 671 queued for the sweep.
- **Load-bearing.** The pilot's judge reached claims newly cited by three design pages: 41 failures, then 34 more
  on a re-run. Seven agents fixed or dismissed all 75 against their sources (years corrected on Crossref or
  DataCite, causal wording on one-group and non-random comparisons, a misread effect-size label, titles that
  overstated). Open failures: 0. A wrong DOI (10.33682/a3vc-nfcx, a 2020 VUE article) sat on ten citations of a
  2019 LPI report; `standardize_citations.py` had spread it from the majority. It is removed everywhere.
- **An accident, recorded so it is not repeated.** One fixing agent ran a shell loop whose search pattern was empty
  and emptied 7,597 files; it restored them from the last commit, which lost the batch's uncommitted edits to design,
  element and pattern pages. They were rebuilt by `run_scrape_batch.py --post-only --verified` (its decisions are
  cached), and the one new design page by `settle_candidates.write_design` from its recorded decision. Agents that
  edit pages here should use single-file edits, never a loop that opens files for writing.

## 2026-12-22 · Claim scope index; contract views for every converted page; issue #717

Three pieces, each at the maintainer's request.

- **Claim scope index** (`claim-index/`, CLAUDE.md proposals 1 and 3). `build_claim_index.py` writes, per claim,
  one row per coded study result from the evidence cells: variable, outcome, timing, direction, design, setting,
  duration, age, expertise, knowledge type, a rule-derived population band and the effect sizes as printed. To
  cover the whole wiki, 16,362 uncoded or rewritten entries were coded (about $40); about 19,000 more whose
  citation alone had changed kept their cells (`build_claim_index.current`), and `code_evidence_axes.py` no
  longer pays to re-code those. 102,382 of 103,370 claims are indexed; the other 988 were coded and hold no
  study result. Each new cell record names its coder. Two models agree where both state a value (design 0.90,
  timing 0.90, age 0.94), and most disagreement is over whether a value is stated at all
  (`eval/claim-index/AGREEMENT.md`). The rule-derived population band agreed with a model on 93% of entries
  where both stated one, on a sample drawn after the rule was tuned. The MCP `search` takes `scope`, and
  `fetch` returns a claim's scope. No human-coded sample, by the maintainer's decision.
- **Issue #717** on the three pilot views: premise kinds and value provenance, minimal sufficient premises with
  a counterexample, activity roles and reactive reads, claim transport kept apart from the workflow check,
  `menu()`, `consequences()` and stop kinds, with 15 tests (`eval/contracts/REVIEW-717.md`).
- **Contract views beyond the pilots.** `draft_contracts.py` drafted a view for 283 of the 303 other converted
  principle and pattern pages, each kept only if it passed the fixture tests and a second model found every
  item faithful to its quotation (about $45 in all). The 20 that failed even with a stronger model are the
  longest pages; they are listed in `eval/contracts/drafting.ndjson` and have no view. `--stale` re-drafts a
  view whose page has moved on, in every batch.

## 2026-12-19 · Contract views for three patterns (issue #715); evidence markers capped

The maintainer's issue #715 proposed typed "contracts" for principles, patterns and operations, to be piloted
read-only on public pages before any schema work. Built as proposed, and nothing more:

- **`scripts/contract_view.py`** validates a fixture against its live page (every slot, action, constraint and
  diagnosis quotes the page under a named heading; dimensions and controlled values come from
  `evidence-dimensions.json`; an evidence reference must be a claim this page cites with that marker under that
  heading; a causal contrast must rest on causal or meta-analytic evidence), evaluates guards over a partial brief
  with four values (true, false, unknown, inconsistent), returns a decision record per action, checks sequential
  composition (every output record of A's exit against B's entry) and checks a design instance's bindings.
- **Three fixtures** (`eval/contracts/`): worked examples, mastery learning and formative assessment, each with
  a full brief, an opposing brief and a withheld one. All unreviewed. Worked examples' met exit composes into
  mastery learning's parallel recheck; an answer with solution hints or unknown help does not.
- **27 tests** (`scripts/test_contract_view.py`, in CI), covering the issue's positive and negative cases and
  showing every guard fail as well as succeed (learning-design-spec decision 0006).
- **Gaps found on the pages**, left unknown in the fixtures: no stop rule for the worked-example and formative
  loops, no dose or fading threshold for worked examples, no cut score for mastery learning (by design).

**Markers capped.** Reading the pages turned up citations stronger than their claim's evidence allows.
486 of 125,912 claim citations on 345 pages were above `strength_cap` (458 M to W, 28 S to M), mostly where a claim
lost a study after the marker was written. `scripts/cap_evidence_markers.py --apply` lowered them; it changes only
the strength letter, never the direction, and leaves links inside comments alone.

## 2026-12-15 · Graph expansion for evidence questions: third test, not supported

Pre-registered (`eval/search/graph-evidence/PREREGISTRATION.md`) and frozen before ranking: 60 new evidence questions,
the re-test's 240 as the tune set. G2-route − S on balanced recall@50: **−0.001 [−0.012, +0.009]**, not supported.
The expansion reached claims only through related-claim and citation edges and swapped relevant claims for other
relevant claims (433 in, 430 out). By the rule fixed in advance, graph expansion is dropped from the search roadmap
and the `CLAUDE.md` proposal is closed. Judge kappa 0.78 with a second judge on 15%. About $5.50.

## 2026-12-15 · Kind filter applied; patterns given phases; gap elements; strategies linked to patterns

Done on the maintainer's list after the re-test confirmed the kind filter.

- **Kind filter in search** (`mcp_server.py`): `search` takes `intent` or `kinds` and routes an unlabelled question with
  `route_intent`'s rules; `eval_search.py` checks the routing (9/9). Proposal 11 in `CLAUDE.md` is marked applied.
- **Settled pattern links pruned** (`link_design_patterns.py --prune-settled`): the 239 design-pattern links only the
  third model had accepted were removed (audit: 14 of 19 correct, below the other tiers), with 168 pattern `## Examples`
  lines.
- **Phases and elements on the original patterns** (`sequence_designs.py --patterns`): 51 of 54. `blended-learning`,
  `online-course-design` and `professional-development` describe a format, not a sequence, and got none.
- **Gap elements** (`scripts/write_gap_elements.py`): the mined patterns named 30 phases the wiki had no element for;
  29 element pages were written and 29 patterns relinked to them (`linked-representations` is held as a likely
  duplicate). 19 patterns still name an element the wiki lacks. `creative-thinking-development-sequence`, held at the
  first write, was written on retry and passes `check_design_page.py`.
- **Strategies linked to patterns** (`link_design_patterns.py --strategies`, $20.57): one model proposed from each
  strategy's six nearest patterns, a second confirmed. 6,048 proposals on 5,891 strategies, 2,815 confirmed; **2,729
  strategy pages gained `## Related Patterns`** naming the phase each carries out. Only the strategy page is written:
  a pattern's `## Examples` stay designs.
## 2026-12-17 (later) · Known errors fixed; arXiv joins the monthly refresh; a size budget for the site

The maintainer asked to fix the wiki's known errors, then for a clearer plan for the OpenAlex articles with
arXiv in the monthly refresh and pruning to stay under GitHub Pages' 1 GB.

**Load-bearing failures: 691 open items on 632 claims, now 1.** The 2026-12-15 design linking made about
7,900 claims load-bearing and most were judged for the first time. Twelve agents read every item against its
source (the article where cached or fetchable, else Crossref and the abstract) under the runbook in
`eval/load-bearing/README.md`: 515 fixed, 69 fixed and then dismissed, 106 dismissed as the judge's error or
the wrong text (175 dismissals in `reviewed.ndjson`), 195 claims retitled with slugs kept. A re-judge of the
edited claims left 54; a second round took them to 1, which needs the article
(`pair-c-scaffolding-shows-mixed-evidence-for-emergent-phenomena-instruction`: the page reports p = .059-.095,
the abstract says "significantly improves"; every copy refused automated access). What was wrong, most often:
years and author lists from OpenAlex instead of Crossref, figures and words not in the source, causal wording
on associations, `i` codes without a printed effect size (and printed ones coded `i?`), titles stretched past
the finding, and DOIs belonging to another paper.

**Wrong DOIs, wiki-wide.** The triage found 17 DOIs pointing at another work (an ACM template placeholder,
a food-science paper for a physics one, companion papers swapped). A further pass replaced them on 88 pages,
each replacement checked in Crossref or DataCite on title, first author and year, then worked the citation
checks: DOI collisions 18 to 0, invented titles to 6 formatting-only variants, split citation conflicts 22 to 6.
2,158 link texts on other pages that repeated a changed claim title were updated.

**Other counts taken to zero:** 21 unmarked claim citations (claim links filed under Related Designs or Related
Strategies, now with markers and real titles); `i` codes without a printed statistic; 11 cross-folder
collisions (6 recorded as different objects, 5 folded across kinds: BIOME, e-GAL, ORaClES, WoT4EDP,
rapid-cycle deliberate practice); two pages whose author name carried a control character.

**arXiv in the monthly refresh.** export.arxiv.org's robots.txt refuses automated clients, so the refresh
reads DataCite, which registers every arXiv paper with its categories, abstract and creation date, through the
snapshot's filter and the subject-only rescreen. First run: 148 new since 2026-09-16, 77 passed. OpenAlex's
refresh now splits a year past 10,000 results into months; its first run found 1,703 new papers naming a
synthesis or a trial, 1,301 passed. Both queues wait for the monthly run.

**Size budget** (`scripts/sweep/README.md`). A long-tail claim's evidence, discussion and related claims are
kept out of Pagefind's index: a full build measured 728 MB (876 MB on 2026-12-16) with the index at 193 MB
(347 MB). Search matches a claim on its title, header lines and subclaims. Tier B pruning
(`scripts/prune_tier_b.py`) is built and piloted, not run: claims on one study coded q2 or below that no
design-side page cites (20,700 after exemptions), judged by two models on whether a designer could act on
them; the pilot removed 65 of 299. Above 950 MB after both, the long tail has to move hosts.

**Left for a person:** the PAIR-C article; slugs that now contradict their retitled claims (listed in the
retitles files of this session); evidence headings that keep an old year so their anchors hold; three
claims whose only work has no DOI (Yurt 2022; the EEF Menzies report, as EEF is not on the evaluation-
organisation list; Dejonckheere's IEJEE version); two works with two live DOIs (Raaijmakers 2003,
Turaev 2026); 79 "fill" citation conflicts for `standardize_citations.py`.

## 2026-12-17 · Monthly source refresh built; first run reads 223 new PubMed Central articles

The maintainer asked how articles published since the last scan get in, then asked for a monthly refresh,
starting with PubMed. The four universes were frozen lists (PMC and ERIC built 2026-10-31, OpenAlex
2026-11-28, arXiv from a snapshot); the PMC and ERIC queries also stopped at 2026, so from January they would
have missed every new year's papers. The OpenAlex universe needed 10 citations, which a new paper never has.

**The tool.** `screen_sources.py --refresh <universe>` writes a dated addition,
`eval/screening/<universe>--<date>.ndjson`, holding only sources no earlier file of the universe has, with the
query it ran in its header. PubMed Central asks for records PubMed added since the universe's last file
(Entrez date) with no upper year; ERIC re-runs its query to this year; OpenAlex reads this year and last with
no citation minimum (about 18,000 works in 2025-2026 against 2,836 with ten citations, so its first refresh
will be large). Additions are screened and recorded by name. `rebuild_queues.py` sends their passes to
`sweep-refresh.ndjson` and split votes to `sweep-refresh-split.ndjson`; `drive.sh` reads those first, under
month-stamped labels (`j-ref202612-1`), and `SWEEP_ONLY` restricts it to them. `scripts/sweep/refresh.sh` runs
the three sources. A monthly scheduled task (2nd of the month, 19:32 UTC) runs it in a fresh session,
caps the run at six batches and opens one PR for a person to merge.

**First run (PubMed Central only).** 226 records added since 2026-10-31; 223 new to the universe. Both models
passed 200, split on 11 and excluded 11. Three batches (`j-ref202612-1`, `-2`, `j-refsplit202612-1`) read
all 211 passes: 209 ingested, 2 validation errors. They added 1,119 claims, 157 strategies, 61 designs,
56 products and 13 research methods; 50 pages were removed by the batches' scope and research-practice steps
and by hand. Two claims both study-validity models flagged were removed: a trial protocol's stated hypothesis
and an unpublished pilot it mentions in passing. Two of batch 1's claims failed the load-bearing judge and
were corrected against the article (a printed rank-biserial r of 0.824 coded `i3`; a repeated
cross-sectional study no longer called a review); both now pass.

**Found on the way, not fixed here.**
- **632 open load-bearing failures** across the wiki, against 0 on 2026-10-20. Only two were this refresh's.
  The design linking of 2026-12-15 put about 7,900 claims at three or more design pages, so most were judged
  for the first time; the judge's `--top 5000 --min-designs 3` reaches them all. They need the procedure in
  `eval/load-bearing/README.md`, as a separate pass.
- 21 claim citations without a marker and one `i1` entry whose magnitude is printed in words
  (`relative-age-lowers-maths-science-scores-grades-4-8`), both already on `main`.
- A fresh container has none of the ignored caches, so the first batch's load-bearing judge spends hours
  on about 4,800 full-text lookups (noted in the sweep README).
- `reverse-index.json` passed GitHub's 50 MB warning (51 MB); the hard limit is 100 MB.

## 2026-12-16 · Docs deploy fixed: search index built in parts, designs moved to the long tail

The maintainer asked why the site showed 54 patterns when `main` had 130. Every Deploy Docs run from 2026-12-02
to 2026-12-16 (about 60) had failed with "the hosted runner lost communication", so the site stayed on its
2026-12-01 build; pull requests stayed green and nothing reported it. Reproduced on a 4-CPU, 15 GB machine like
the runner: mkdocs and the long tail built, and Pagefind, indexing 140,681 pages in one run, passed 13.6 GB and
was killed for memory. A run over 12,335 pages peaked at 2.0 GB.

- **Search index in parts** (`scripts/build_search_index.py`): at most 20,000 pages a part, a folder larger than
  that split by its slugs' first character, each part a separate Pagefind run, merged in the browser. 9 parts,
  140,232 pages indexed, peak 3.7 GB for the index step and 4.3 GB for the whole build. Every page must fall in
  exactly one part and Pagefind's file count must match each part's, or the build fails. Checked in a browser:
  results come from every part, and the Main pages list still works.
- **Designs moved to the long tail**: with the index fixed, the site measured 1,070 MB, over GitHub Pages' 1 GB
  limit (it was already 911 MB on 2026-12-01). A design page through mkdocs was 31 KB, mostly theme and
  navigation; as a compressed long-tail page the folder went from 215 MB to 23 MB. Site: **876 MB**. Same URLs.
- **A failed deploy is now visible**: `deploy-watch.yml` opens or updates a "Deploy Docs is failing" issue
  after a failed run and closes it after a successful one; the deploy stops with an error at 1,000 MB.

876 MB is past the 850 MB warning. The next step when it grows is the one this file has named since October:
the long tail moves off GitHub Pages.

## 2026-12-16 · Derived values in observation records: calculated, labelled, recomputed

The maintainer asked for "the calculations we made to fill in missing data" to be added to the wiki, each saying it
was calculated from the report's data. The learning-graph simulator (LearnerSim) reads 29 of its figures off
observation records by a calculation the source does not print (a d from two arm means and their SDs or SEs or an
ANOVA's MSE, the ratio of two arm means, the change in a d between two delays), and until now the record held only
the inputs.

- **Schema** (`observation_lib.py`, `observations/SCHEMA.md` "Derived values"): an optional `derived:` list beside
  `observations:`, at the record level because a calculation reads several observations. Each entry has `metric`,
  `value`, `source: computed` (the only value), `method` (the simulator's derivation kinds: ratio, share,
  difference, d_from_means_sd / _se / _mse, se_from_ci, half_width, negate, scale), `inputs` (observation and
  field in the same record), `computed_by` and a fixed-form note ("Calculated from the data reported in <source>;
  not reported by the source."). The validator recomputes every value from its inputs and refuses a mismatch, an
  input that does not resolve or is not a reported number, `source` other than `computed`, and any computed marker
  inside a `result`. Verified by mutation: a changed value, `source: reported`, a field with no number, an unknown
  observation, a wrong note, `computed_by` in a result and `derived:` on an observation each fail.
- **Compiler** (`compile_observations.py`, version 6): each derived value is its own `derived_value` line, never a
  `research_observation`; `--explain` prints it under "CALCULATED FROM THIS RESULT (not reported by the source)".
- **CLAUDE.md**: the rule "Never convert a metric during ingestion" stands; a labelled computed value in `derived:`
  is now allowed beside it.
- **Data**: 26 derived values in 22 records (29 simulator references; three repeat a value), each recomputed here
  from the record and compared with the simulator's figure after its own remaining steps (scale, bound) at the
  figure's printed precision: 29 of 29 agree.

## 2026-12-15 · Designs written as element sequences; rejected pattern links re-judged

Before the search change, the maintainer asked whether designs could link better to elements, patterns and principles.
Measured first: of 6,889 designs, 27 linked an element, 50 a principle and 909 a pattern, and only 13 had a sequence
section, because a design's steps lived in its Description prose.

- **Element sequences** (`scripts/sequence_designs.py --all`, $22.65 plus about $3 to re-ask the 709 designs whose
  first reply was empty). One model writes the design's phases in order, each with a verbatim quote from the page and
  an element chosen from the canonical elements nearest the design plus every element a Lazuli pack realises (the
  spec's catalog is read, never written); code drops a phase whose quote is not in the page; a second model confirms
  each element. **4,848 designs now carry a `## Sequence`**, 12,081 phases with a confirmed element across 299
  elements. Where the page says it applies a canonical principle (quoted, and confirmed), it gets
  `## Principles Applied`: **1,197 designs**.
- **Rejected pattern links re-judged** (`link_design_patterns.py --rejudge`, $7.82). The first run's checking model
  had seen each pattern's title and description but not its phases, and a hand read of 8 rejections found three or
  four wrong. With the phases, it accepted 139 of 2,227; a third model (`google/gemini-3.6-flash`) settled the rest,
  accepting 239. **375 more designs link a pattern (1,271 in all).** The checking prompt now always shows phases.
- **Audit** (`scripts/audit_design_links.py`, $1.06): a model that made none of these decisions graded a seeded 100
  of each. Element links **98 of 100** correct [0.93, 0.99]; pattern links **86 of 100** [0.78, 0.92], by tier 63/70
  first-pass, 9/11 re-judged by the checker, 14/19 settled by the third model. Most pattern failures are loose
  matches (a design that merely spreads sessions linked to spaced learning). `eval/design-links-audit/hand-check.md`
  lists 30 links for a person to grade.

Both scripts run on every batch's new designs. About $35.

## 2026-12-15 · Search re-test on the relinked wiki: the kind filter is confirmed, graph expansion is not

The pre-registered re-test (`eval/search/graph-relinked/`) ran the graph-task study's code on the wiki after the 76
mined patterns and 873 new design-pattern links: the first study's 160 queries became the tune set, 80 new queries
written before any ranking were the test set, and every list was filtered to the kinds the routed family asks for.
**Keeping to the asked-for kinds is supported** for exemplar questions (+0.504 nDCG@10 [0.430, 0.575]) and
recommendations (+0.099 [0.066, 0.132]), Holm-adjusted. **Graph expansion is not**, for recommend (+0.012), exemplar
(−0.014) or evidence questions (+0.020 [−0.000, 0.044]). Unlike the first study, the graph did use the new links
(tuning gave the design-pattern edge full weight for exemplars, and it filled 49 of 200 top-10 slots), but the designs
it brought in were judged no better than those embedding search already found; two thirds of judged-relevant
exemplars still link no pattern. Recommendation: ship routing plus the kind filter, keep the links for navigation and
course building, not ranking. Second judge kappa 0.796. About $6.60.

## 2026-12-15 · 76 patterns mined from the designs, and 873 designs linked to the patterns they use

The graph-task study found the wiki had 54 patterns and 18 of 6,889 designs linking one, so nothing connected a
pattern to the courses that run it. At the maintainer's direction (2026-12-14) patterns were mined from the designs
and strategies before any search re-run, each drafted as a sequence of phases on wiki elements (the spec resolves an
element to the Lazuli packs and components that realise it; pages name no pack, maintainer's choice).

- **Mining** (`scripts/mine_patterns.py --mine`, $8.88): every strategy screened, 586 seeds (377 design clusters and
  209 strategies), each drafted by one model and checked by another; 150 candidates both agreed were new and general.
- **Joining** (`--join`, $0.96): two models judged 488 close candidate pairs and each candidate against its three
  nearest existing patterns. Single linkage chained unrelated candidates (BOPPPS, story-based lessons and drama in one
  group), so a group now joins only when both models put every pair in it together: 117 groups, 13 folded into an
  existing pattern. 60 of 152 drafted element gaps were matched to an existing canonical element by both models.
- **Pages** (`scripts/write_mined_patterns.py`, $32): 79 groups were new and met the promotion rule. Jigsaw is
  already an alias of `fostering-communities-of-learning-fcl`, and a cognitive-behavioural therapy programme is not
  instruction; both were skipped. One model wrote each page in the conditional-model format from a fixed list of
  claims (its designs' claims and the nearest by embedding, each with its capped marker); code checked links,
  capped markers and ran `check_design_page.py`; a second model read the page against the same claim text and listed
  unsupported statements, and the writer revised up to five rounds. **76 written, 1 held**
  (`creative-thinking-development-sequence`). `## Phases and elements` and `## Key Sources` are written by code,
  never by a model. The record is `eval/mine-patterns/`.
- **Links** (`scripts/link_design_patterns.py --all`, $6.63): every design against its six nearest patterns plus its
  mined one; one model proposes, a second confirms. 2,284 designs had a proposal, and **873 designs gained 893 links
  across 107 patterns** (from 18). The second model is strict (about one proposal in four survives), which is the
  intended error. Decisions are committed in `eval/design-patterns/decisions.ndjson`; it now runs on every batch's
  new designs (`run_scrape_batch.py`, after settling).

Same-name strategies (`strategies/differentiated-instruction`, `service-learning`, `gradual-release-of-responsibility`,
`predict-observe-explain`) were **not folded** into the new patterns as first proposed: a strategy slug is something a
shipped course's phase can name (`strategy:`), and the strategy is the classroom recipe while the pattern is the
general design, the same split as `design-thinking` across process and strategy. The search re-test on the relinked
wiki is pre-registered in `eval/search/graph-relinked/`. About $49 in all.

## 2026-12-14 · Graph-task search study: graph expansion not kept; kind filter and pattern links come first

A second pre-registered study (`eval/search/graph-tasks/`, PR #704 for the plan) tested typed graph expansion on
the four questions designers ask: recommend a strategy or pattern for these learners (A), all the evidence for and
against X (B), what we know about theory or principle Y (C), exemplars of Z (D). 160 queries written by the agent
from randomly drawn subjects, half held out; 16,509 pairs graded by a model, a second model agreeing at weighted
kappa 0.815. **No family passes the Holm-corrected rule.** B comes closest: +0.095 balanced recall@50 over
embedding search, 95% CI [0.020, 0.162], p 0.008 against a threshold of 0.006; the gain is largest on queries that
avoid the page's title words, where the graph finds differently worded contradicting claims. On A and D tuning set
every graph weight to zero, because **only 18 of 6,889 designs link a pattern** and the wiki has 54 patterns: the
graph has nothing to traverse there. An exploratory kind filter (keep only the kinds the question asks for) took
exemplar search from 0.04 to 0.53 nDCG@10 and recommendation from 0.44 to 0.58, the largest effect measured. The
written answers did not differ (net win rate +0.07 [−0.12, 0.25]). Three token-cap faults were repaired by
re-judging only the empty replies (`DEVIATIONS.md`), and study 1 was found to have dropped all 61,038
strategy-sourced edges from its graph. Next, at the maintainer's direction (2026-12-14): no search re-run until
patterns are mined from designs and strategies (`scripts/mine_patterns.py`, dry run committed) and designs are
linked to them; a pattern is to be described as a collection of packs and components, as Lazuli builds courses.
About $12.8.

## 2026-12-14 · The second backward citation chase is finished

Eighteen batches, j-cite-1 to j-cite-18, ran through `eval/runs/queues/citation-chase-2.ndjson`. That queue
holds 1,200 works co-cited by two or more of the wiki's strongest studies, and only works with an open copy
were listed. Each batch merged through its own PR. j-cite-19 took 0 entries, so the queue is drained. The
last three batches (j-cite-16 to j-cite-18) took only the remainder: 12 and 3 articles for the final two.
Works that could not be fetched are in `eval/runs/queues/fetch-failed.ndjson`, which is ignored, and they are
not retried. A further chase starts from a new co-citation queue, not from this one.

## 2026-12-13 · Search signals: a block-model (graphon) term tested and not kept

The maintainer asked whether search would improve by combining semantic similarity S, explicit-link relevance T and a
block-model term H (the histogram estimator of a graphon fitted to the link graph):
score = α·S + β·T + γ·H. The study is in `eval/search/signals/`, run by `scripts/search_signals.py`.

**How it was run.**
- **Queries first.** 150 designer queries, each tagged `direct` or `indirect-hop`, author recorded, with a seeded
  77/73 tune/test split. They were committed together with the pre-registration before any ranking ran.
- **Blind judging.** The top 20 from each signal were pooled: 12,328 pairs, graded 0–3 by one judge model, blind
  to system and rank, for $1.52.
- **Agreement.** A second judge graded a 15% sample.
- **Weights.** Tuned on the tune split only.
- **Decision.** A paired bootstrap on test, with H kept only if the lower end of its 95% interval over S + T is
  above zero for both recall@10 and nDCG@10.

**H is not kept.**
- Tuning gave H weight 0 for both embedding models, so test Δ = 0.000, with interval [0.000, 0.000].
- Forcing γ > 0 lowered tune nDCG@10 every time.
- The 400-block fit (the largest pre-registered k, still improving) has blocks of 2 to 29,600 pages. The
  histogram graphon's density score favours tiny dense blocks over the seeds' own.
- T added nothing over the chosen embedding either.

**Semantic search is the finding.**
- `qwen/qwen3-embedding-8b` beat the rival `BAAI/bge-base-en-v1.5` on tune nDCG@10: 0.861 against 0.730.
- On test, it beat today's keyword search: nDCG@10 0.827 against 0.593, Δ +0.235 [0.187, 0.286].
- The gain is largest on indirect-hop queries: 0.758 against 0.441.

Nothing in search was changed: wiring S into the MCP tool or the site is the maintainer's decision.

**One deviation** (DEVIATIONS.md): the rival's vectors came from OpenRouter's copy of the same weights, after the same
512-token truncation, checked equal to the CPU run (cosine ≥ 0.99994). The CPU run would have taken about 9.8 hours.

## 2026-12-02 · OpenAlex in the pipeline, the citation chase, and the simulator's sources

**OpenAlex became part of the source tools** (`scripts/openalex.py`, #642), in the four uses the maintainer approved:
- `chase_citations.py` unions Crossref and OpenAlex reference lists, and `--forward` finds newer syntheses and trials
  that cite the wiki's most-cited studies.
- Open copies are tried from OpenAlex first, then Unpaywall.
- `check_source_validity.py` lists an OpenAlex retraction flag for a person; only a Crossref notice records one.
- `screen_sources.py` has a new universe, `openalex-education-syntheses-trials`: 3,214 open syntheses and trials from
  the 100 venues the wiki cites most. 2,472 passed the screen.

Cursor paging now needs an API key, so the universe is built one query a year with page numbers.
`OPENALEX_API_KEY` is sent when the environment sets one.

**The citation chase ran before the sweep**, at the maintainer's request, because it was likely to be more useful.
- The queued 600 papers (200 forward, 400 backward) were run in batches `j-cite-1` to `j-cite-6` (#645–#650).
- About 40% of fetches fail: publisher 403s, robots.txt refusals and landing pages with no text.
- The backward chase found 5,906 candidates with open copies. Only the 400 most co-cited were queued.

**Two OpenAlex sweep batches ran first** (`j-scroa-1`, `j-scroa-2`; #643, #644). The sweep driver's counter stands at
2, and about 2,150 of the universe remain.

**LearnerSim's source registry** (Learning-engineering-research `data/articles.json`; the simulator is now LearnerSim, the
`learnersim` repository):
- 68 entries with an open location not yet in the wiki were queued. 41 came in (`reg-` and `regd-` ids), four of them
  from Drive-library copies.
- 13 methods papers from outside learning that no simulator file uses were left out under the 2026-11-24 rule.
- The maintainer-supplied and simulator-registry ids (`drive*`, `sim*`, `gap*`, `reg-`, `regd-`) are sources a
  person or the simulator asked for. Exempt them from any pruning tier, as Tier A exempted `drive*` and `sim*`.

**The simulator's 1 Dec estimate-updates handoff was answered** (Learning-engineering-research#48,
`wiki-estimate-updates-response-2026-12-01.md`). Every row was checked against its source.
- `observations/sabella-1999.yaml` was added. It covers the same students as `steinberg-1997`, so it is not an
  independent study.
- `baker-2008-study3` gained the H10 item.
- Two claim pages were corrected:
  - one had the high- and low-knowledge groups swapped in its title;
  - one repeated reviews calling Bastani et al.'s same-session exam a delayed test.
- The standing arrangement: the simulator session appends to that handoff file, and the source decides between the two
  sides.

**Fixes found on the way:**
- `fetch_article.py` now gives an OpenAlex PMC id its `PMC` prefix.
- A study-table spec still named two claims removed in Tier A.
- Trapmann et al. (2007) was ingested without its DOI. The DOI was checked against Crossref and added.

**Long jobs and the container.** The container is reclaimed a few minutes after the session goes idle, and background
jobs die with it. A batch must be watched from an active turn. A batch stopped after ingest is finished with
`--post-only` (plus `--verified` once the flagged edits are read). A batch stopped during ingest needs the half-written
article undone before ingest is rerun.

## 2026-11-28 · OpenAlex pilot, and two retractions it found

The maintainer approved the OpenAlex pilot proposed with the pruning tiers. It measured four uses on samples
(`scripts/openalex_pilot.py`, results and outputs in `eval/openalex-pilot/`). OpenAlex is CC0, so its derived lists
are committed.

- **Backward citations** (300 strong-study seeds): OpenAlex holds reference lists for 288 seeds against Crossref's
  256, and gives 709 co-cited works not in the wiki against Crossref's 485, almost all of Crossref's included.
- **Forward citations** (the 100 most-leaned-on studies): 192 newer syntheses and trials not in the wiki, mostly
  on-topic, such as teacher professional development, growth mindset and feedback.
- **Open copies**: 22 of the 125 failed fetches that have a DOI list an open PDF.
- **Retractions**: OpenAlex flags 2 retractions the wiki had not recorded, and misses 8 it has. Neither source is
  complete.
- **The two retractions were confirmed** by `check_source_validity.py`'s Crossref look-up and recorded:
  McLaren et al. (2016), whose only claim page is about the retraction, and a PLOS ONE (2025) study of
  problem-based learning in Ethiopian nursing education, retracted 2026-11-10. Its eight claims rested on it alone
  and were removed.
- **Not built yet** (proposals in the pilot's README): OpenAlex references in `chase_citations.py`, a
  forward-citation pass, a retry of the open PDFs, and OpenAlex as a second retraction source.

## 2026-11-28 · Tier A pruning: the 2026-10-15 no-DOI rule re-run

The maintainer approved Tier A of the pruning proposal: re-run the 2026-10-15 "quality over quantity" rule, which
had not been run since, on claims ingested after it.

- **Selection.** Claims with no DOI on any evidence entry and no evaluation-organisation report (lint's
  `EVAL_ORG`), carrying no `Evidence quality` line: 6,545. The rule's own exemptions held: a principle or pattern
  cites the claim (804 kept), or 10 or more designs do (none of these did). The maintainer asked that nothing the
  simulator depends on be removed, so four exemptions were added: a canonical theory page cites the claim (339 kept),
  an `observations/` record names it (25), Learning-engineering-research references it (1), or it came from a source
  the maintainer supplied or the simulator cites (`drive*` and `sim*` manifest ids, 20).
- **DOI recovery first, in two passes.**
  - Pass 1: `find_missing_dois.decide` (title, first author, year within one, form and venue) on the 1,678 distinct
    citation lines. 456 matched, written onto 1,916 evidence entries on 1,914 claims. A sample of 15 was read by eye.
    One borderline match was left: Koedinger et al. (2008) matched the same authors' 2009 handbook chapter.
  - Pass 2, after a first removal took 97 claims from sources the maintainer had supplied (that removal was undone):
    the DOI printed in the cached article where its Crossref title matches the source's title, and for `drive` and
    `sim` sources a Crossref search on the source title, kept only when the first author and the year in the source id
    agree. 92 entries on 75 claims got DOIs, among them Ericsson & Kintsch (1995), Carroll (1963), Bahrick (1987),
    Gray-Lobe et al. (2021, the NBER paper) and Cunha & Heckman (2007). Pass 1 had missed them for two reasons: the
    model wrote wrong years (Ericsson "1993", Carroll "1962", Hausknecht "2005"), now corrected to the record's, and
    the title extractor keeps the venue text ("NBER Working Paper No. 28756"), so `same_title` fails on it. Pass 2
    matched on the source's own title instead.
  - 53 DOIs contain parentheses and use the `<...>` link form.
- **Removed: 4,519 claims** (`remove_pages.py`, logged in `eval/removed/pages.ndjson`). 14,187 links came off about
  8,000 pages, none of them principles or patterns, and 3,401 `log.md` links became plain text
  (`remove_research_practice.plain_log_links`). Most removed claims cited ERIC records (3,847 URLs), PubMed Central
  pages with no DOI match, or Google Scholar links. Git history keeps every page.
- **Found on the way:** the four Cowan (2014) claims from `j-drive-k63` cited a section heading and a Wikipedia URL
  in place of the paper. The PubMed Central copy had been cached from its abstract onward, with no title for the
  model to read. They are corrected to the Crossref record (doi:10.1007/s10648-013-9246-y). No other page from this
  session's batches had the fault. A cached text should start with the article's title.
- **`remove_pages.py` is now one pass.** It used to run a recursive grep per removed page, which at 4,600 pages ran
  21 minutes without finishing. It now reads the content folders once. On a 30-page sample the two versions found
  the same 173 links. The full dry run took 50 seconds.
- **Still proposed, not run:** Tier B (weak claims that only other claims cite, judged by two models) and Tier C.

## 2026-11-28 · Theory pages for the simulator's spacing card

The mechanism-link pilot (27 Nov) found that the spacing card's forgetting form and its rival accounts had no wiki
page. Nine of the sources were read from open copies and ingested in batch `j-drive-gap` (47 claims). Four
canonical theory pages were then written by hand from those claims, each checked against its paper's text:
`power-law-of-forgetting` (Wixted & Ebbesen 1991; Rubin & Wenzel 1996), `act-r-activation-model-of-spacing`
(Pavlik & Anderson 2005), `multiscale-context-model-of-spacing` (Mozer et al. 2009) and
`study-phase-retrieval-account-of-spacing` (Benjamin & Tullis 2010; Cepeda et al. 2006).

- **Already covered, so no new page:** the retrieval-effort hypothesis (Pyc & Rawson 2009) and Bjork's new theory
  of disuse (Bjork & Bjork 2020). The settle step attached both to
  `strength-and-retrieval-effort-account-of-retrieval-practice`, which is the hub for that account.
- **A settle mistake, corrected by hand:** the settle step had attached the two multiscale-context-model claims to
  `exponential-forgetting-curve-with-item-difficulty` as a variant. MCM is a separate model, so those two lines
  moved to its own page. The decision record in `eval/candidates/decisions/` still names the old target.
- **The Sweller, Ayres & Kalyuga (2011) book is not needed.** What the cognitive-load card cites it for is in
  journal articles the wiki already cites: Sweller (2010), Sweller, van Merriënboer & Paas (1998, 2019), and
  Kalyuga (2007).
- **Then, from the maintainer's 28 Nov copies (batch `j-drive-gap2`):** `sam-model-of-spacing-and-repetition`
  (Raaijmakers 2003), `encoding-specificity-principle` (Tulving & Thomson 1973) and `inert-knowledge` (Renkl, Mandl &
  Gruber 1996). The settle step had attached SAM to `study-phase-retrieval-account-of-spacing`, encoding specificity
  to `information-processing-theory` and Renkl's ACT* compilation account to `act-r-activation-model-of-spacing`.
  Each is a reasonable neighbour but not the page the simulator's cards name, so each now has its own page. Only
  the recognition-failure claim had actually been attached, to information-processing-theory, and it stays there.
  Bjork & Bjork (2011) went in on its retry and attached to the retrieval-effort hub.
- **Relational complexity:** Halford, Wilson & Phillips (1998) went in on a later retry (`j-drive-halford`, with
  `--rereview`, after two-column text was re-extracted in reading order). That gave `relational-complexity-theory`
  its own page. Of its five claims, both sort models filed two definitional ones as out of scope and they were
  removed; the page keeps the three that remain and states the definitions in its description.
- **The maintainer's 17 further copies (batch `j-drive-k63`, then retries `j-drive-retry6` and `j-drive-retry4`):**
  these are early-childhood, kindergarten, teacher value-added and ICC papers, plus Cowan (2014). Rockoff (2004), Rothstein (2008) and
  Votruba-Drzal (2008) failed quote validation at first because `pdftotext -layout` interleaves two columns; `-raw`
  with de-hyphenation fixed all three. Cooper et al. (2010) was trimmed to the meta-analysis itself, because an advocacy
  guide is bound in after it, and Hedges & Hedberg (2007) was read by OCR.
- **Commit between batches.** The retry batches stopped at `verify_citation_edits` because the previous batch's
  uncommitted edits counted as theirs. The 16 flagged files were read and all were legitimate link and header
  edits, so the batches were finished with `--post-only --verified`.

## 2026-11-27 · Simulator hypotheses: flagged principles, and the intake for them

The maintainer settled where the learning-graph simulator meets the wiki, after the simulator sources were all
recorded:
- The simulation index, configurations and ensemble results live in the simulator repository.
- A pattern the simulator discovers is written here as a principle flagged as a hypothesis, stated with its learner
  and context qualifiers.
- The study that would test it is filed in the simulator repository as an `experiment` issue, which the simulator
  generates.

Writing hypotheses as principles, not as a kind of their own, was the maintainer's choice. Every tool that trusts
principles therefore has to check the flag, so the flag is defined once and called everywhere:
- `scripts/hypothesis_lib.py` defines the four flat frontmatter fields (`hypothesis`, `hypothesis_status`,
  `simulated_by`, `proposed_study`), the banner line and `problems()`.
- `lint.py --type hypotheses` fails an incomplete or misplaced flag: a missing field, a status outside the four, a
  release without a version, a study still `pending` once testing has begun, `canonical: true`, a missing banner, a
  `[+]` support marker on a claim, or a flag outside `principles/`. Nine mutations of a test page each failed it.
- `check_principles_missing_claims` no longer expects claims on a hypothesis.
- `upgrade_worklist` gives a hypothesis the step `hypothesis`. Otherwise a page with no studies would have been
  scheduled for search and then folded away.
- `link_pages` leaves hypotheses out on both ends, so they collect no claims as evidence and are never offered to
  other pages.
- `build_wiki_index` carries the four fields into the page records, so the design-spec side sees them.
- The MCP server adds a `hypothesis` block to `search`, `fetch` and `resolve` results, with a note saying not to cite
  it.
- `build_situation_index` labels a hypothesis's table rows `basis_kind: simulated`, so `situations` with
  `tested_only` leaves them out.
- `ingest_simulator_hypothesis.py` writes the page from the simulator's discovery record. It first resolves every
  learner variable, configuration id and claim against `wiki-index.json`, and every condition against
  `evidence-dimensions.json`. A sample discovery rendered and passed lint, and a broken one was refused on all four
  defects.

Nothing on today's wiki changes: no page carries the flag yet, and the generated indexes are byte-identical. The
discovery record format is a draft until the simulator session agrees it.

## 2026-11-27 · Observation records batch 16: every simulator source is now settled

The batch adds 14 files and 97 observations. The sources came from the maintainer's Drive folder, or from public
URLs the maintainer supplied (the two reports):
- Bilalić et al. (2008), Experiments 1–2.
- Tarmizi & Sweller (1988), Experiment 4.
- Penk et al. (2014), Fuchs et al. (2024), Wigfield et al. (1997), Latimier et al. (2021).
- Brunmair & Richter (2019), Schmidt et al. (2003), Reeve et al. (2005), O'Neil et al. (2005).
- Silvia et al. (2008), Study 1.
- Ofqual (2016) and NWEA (2026), two reports.

With it, all 176 simulator sources in the research repo's register are settled: 163 have observation records and 13
get none.
- Cowan (2014), Custers (2010), Loibl (2016) and Sala (2017) are reviews, so their figures belong to the studies
  they review.
- MacKay (1992), van der Maas (2006), Bock & Aitkin (1981) and de la Torre & Douglas (2004): the simulator takes only
  a model form or an algorithm from each.
- Yonelinas (2002), Frisbie (1988), van der Maas (1992) and Kalyuga (2003): the simulator uses no figure the paper
  prints of its own.
- Koedinger et al. (2012) prints no sample size, so a record would have to invent one.

Page images settled the text-layer gaps:
- Wigfield is a scan with no text layer.
- In Tarmizi the OCR garbles every F and MSe.
- Brunmair's Table 1, the Schmidt, Reeve and O'Neil tables, Bilalić's GEE row and Fuchs's alphas.

Lesson, from the maintainer: the two reports were reachable all along. They have no DOI, so the register's location
field and OpenAlex never found them. Search by title before listing a source as unreachable. The maintainer's Drive
folder now has an index Doc, "INDEX - which article is in which file", built by reading every file's first pages. Add
a line to it whenever a file is added.

Findings for the simulator to check:
- O'Neil et al. (2005): the within-group correlations .02 and .12 are in the 2004 CRESST report (CSE Report 625), not
  the article, which prints only the whole-sample r = .10.
- Ofqual (2016): exact agreement .947, within one mark .994 and SD .275 are not printed. They were computed from the
  2015 count table, which the record keeps.
- Wigfield et al. (1997): the competence–interest correlation at Grade 6 is .52 for math (Table 5), not .53.
- Penk et al. (2014): ".143 [.124, .162]" and ".065" are standardised figures the article does not print. It prints
  unstandardised coefficients (Model 2 19.64, SE 1.33).
- Tarmizi & Sweller (1988): the d values are the simulator's own. The article prints F and MSe only.
- Bilalić et al. (2008): Experiment 1 prints "Z = 8.4" with p = .004, which do not agree with each other. Both are
  recorded as printed.
- Brunmair & Richter: for words the text gives "p > .001", where Table 2 prints .005.

## 2026-11-27 · Observation records batch 15, and `study.publication_status` for withdrawn sources

The batch adds 6 files and 60 observations from open copies that were reachable this time, and one PDF from the
maintainer's Drive folder:
- Arens et al. (2019), peDOCS accepted manuscript.
- Rohrer et al. (2020), ERIC accepted manuscript.
- Ghosh et al. (2020), arXiv copy.
- Brimi (2011), publisher full text.
- Zhang et al. (2019), the ERIC copy of the EDM paper.
- Cen et al. (2008), from the Drive folder.

The Ghosh table quotes, one Rohrer row and the Arens Table 2 cells were checked against page images.

Zhang et al. (2019) has no `doi` field. Crossref and DataCite found none, but a search that finds nothing does not
establish that none is registered, which is what `doi: null` asserts.

Johansson et al. (2024) was first recorded as withdrawn and then corrected the same day. Crossref registers a
version 2 of the preprint, posted 2026-01-16, with the title "WITHDRAWN", but the DOI still resolves to version 1.
The maintainer reports from the simulator session that the server's moderators withdrew version 2 four minutes
after posting, for a missing contact email: an administrative withdrawal. The record reads version 1, so it carries
no withdrawal flag; its header says what happened.

`study.publication_status` stays in the observation schema for real withdrawals, retractions and expressions of
concern:
- Fields are `{status, date, notice, note}`, and status is `withdrawn`, `retracted` or `expression-of-concern`.
- `notice` is required: the DOI or URL that states the status.
- Absent means nothing is known against the source.
- `compile_observations.py` emits the field on every row, and `--explain` prints it under the citation.

The four mutations that should fail it (a status outside the set, a missing notice, an impossible date, a scalar in
place of the mapping) each fail validation. Before setting it, check what the DOI resolves to: a withdrawn later
version is not a withdrawn source.

Findings for the simulator to check:
- Rohrer et al.: the pilot (d 0.97 [0.52, 1.43], n 83) is a different sample and is not recorded.
- Brimi: the results text says eight papers scored 75; Appendix C gives 5. Neither is recorded.
- Cen et al. (2008): the simulator takes only the model form. The record holds the paper's real-data Table 2.

Still needed are 16 sources: 10 closed, 4 open copies this container cannot reach, and 2 reports. They are listed
with full references in the maintainer's to-do document.

## 2026-11-27 · Observation records batches 13 and 14, and three citation repairs

The two batches add 19 files and 117 observations:
- Kievit et al. (2019), Kirya et al. (2025), Malmberg & Martin (2019), Marinelli et al. (2021).
- Miller & Brownell (1975), Mogessie et al. (2020), Rau et al. (2010).
- Poortvliet et al. (2007), Studies 1 and 2.
- Semb & Ellis (1994), Seol & Jung (2013), Shavelson et al. (1999), Starch & Elliott (1912, 1913).
- Tullis & Goldstone (2020), Wang et al. (2021), Zhang et al. (2017).
- Zheng et al. (2025), Experiments 1 and 2.

Four simulator sources get no record:
- MacKay (1992) and van der Maas et al. (2006): the simulator takes only a model form from each, and no printed figure.
- Koedinger, Corbett & Perfetti (2012): the simulator cites one theoretical sentence. The paper's own data (Fig. 2) are
  approximate time ranges given in words, with no sample size, so a record would have had to invent one.
- Johansson et al. (2024): the PsyArXiv preprint was withdrawn on 2026-01-16 (version 2 is titled "WITHDRAWN"). A draft
  record is held outside the repo until the maintainer decides whether the simulator should keep its figures.

Some text-layer gaps were filled from page images, using PDFs in the maintainer's Drive:
- Miller & Brownell: the cached text is the 1974 ERIC report, so the record quotes the published Child Development
  article from its page images.
- Shavelson et al.: the residual variance component (0.47, 18.70%) was read from the Table 2 page image.
- Poortvliet et al.: the two columns interleave in the text layer, so the quotes come from page images.

Citation repairs:
- Starch & Elliott: on eleven claim pages the English study was dated 1911 and the mathematics study 2017 (the JSTOR
  download year). Each linked to JSTOR's terms-of-use page. They are now 1912 and 1913 with their Crossref-checked
  DOIs, volumes and pages.
- Mogessie et al. (2020): on five claim pages the authors had been listed after the five volume editors, who were
  named as authors too. The citation now has the five authors in the Crossref record.

Findings for the simulator to check:
- Rau et al. (2010): ".51 blocked vs .27 interleaved" may misread Table 1. In the text order the run ending .27 looks
  like the Moderate condition. The table cannot be read reliably without a PDF, so neither figure is recorded.
- Starch & Elliott: the English per-paper probable errors (A 4.0, B 4.8) are printed only in the 1913 sequel. The
  1913 article says 138 teachers remained but splits them 43 + 75 + 10 = 128; the simulator's 128 is that sum.
- Miller & Brownell: 52 of 60 is 27 + 25 and 3 + 5 summed by the simulator; the article prints the per-task counts.
- Marinelli et al.: the fitted power law (T = 45 + 95.6 N^-0.86) is garbled in the text layer and not recorded.
- Kirya et al.: the keyed answer to item 17 was marked by typography the text layer lost, so it is not recorded.
- Seol & Jung: Table 1's significance stars are detached from the cells, so p < .001 for r = .32 is not recorded.
- Kievit et al. (2019): an erratum exists (10.1177/0956797619860523) and was not read.

## 2026-11-27 · Observation records batch 12, and two citation repairs

The batch adds 13 files and 106 observations:
- Cen, Koedinger & Junker (2006), Ilhan et al. (2020), Abdulghani et al. (2015), Jiang & Zhang (2021).
- Ashman et al. (2020), Experiments 1 and 2. The key keeps the register's 2019, the online-first year.
- Bailey et al. (2018), Bastani et al. (2025), Benden & Lauermann (2022) Study 1a, diSessa et al. (2004).
- Gick & Holyoak (1983), Experiments 4–6.

Custers (2010) gets no record: it is a narrative review, and the simulator's retention figures are its summary of
other studies. Bock & Aitkin (1981) waits: only its abstract is in the cache.

Citation repairs:
- Six claim pages dated Cen, Koedinger & Junker 2005. It is LNCS 4053 (ITS 2006), so the year, headings and anchors
  were corrected.
- Six Gick & Holyoak claim pages printed the DOI with a garbled suffix, ")90002-4". It was removed;
  `verify_citation_edits.py` shows every edit on a citation line.

A schema gap, for the maintainer: Bastani et al. randomised classrooms, but print only "about fifty" of them. The
cluster family requires an exact allocation count, so the record says `randomized-controlled-trial` and gives the
clustering in its design detail and models. Allowing an unreported allocation count would fix it.

Findings for the simulator to check:
- Bailey et al. (2018): "stable factors correlate above .90" is not in this article; it seems to be Bailey et al.
  (2020). Footnote 2's ".29 SD (= .18/.63)" for kindergarten conflicts with the rescaled .46 in the text and Table 1.
- Ashman et al.: the pooled −0.20 [−0.33, −0.08] is the simulator's own calculation, not printed.
- Jiang & Zhang: the interval [.11, .43] paired with r .28 comes from Hidiroglu & Sungur, not this article.
- diSessa et al.: the 0.15 within-minus-across agreement band is not in the article. Its front matter prints
  10.1016/j.cogsci.2004.05.003, which Crossref does not know; 10.1207/s15516709cog2806_1 resolves to it.
- Gick & Holyoak: the one-analog pair 30/75 and the 10% base rate are Gick & Holyoak (1980), restated on p. 4.
- Abdulghani et al.: the text says the KR-20s "were more than 0.92"; Table 1 prints 0.92 for two exams.
- Benden & Lauermann: read from the authors' July 2021 preprint; the published figures may differ.

## 2026-11-27 · Observation records batch 11

The batch adds 15 files and 107 observations:
- Bahrick & Hall (1991), Marsh, Cairns et al. (1984), Smith et al. (2009), Jonsson & Svingby (2007).
- Baker et al. (2008), Studies 1–3.
- Bailey et al. (2020), Chen et al. (2020).
- Chandler & Sweller (1991), Experiments 1, 2 and 6.
- Giancola et al. (2024), Hermes et al. (2021), Delgado et al. (2018).

Cowan (2014) gets no record: it is a review, and the simulator cites it only for the direction of capacity growth with age (its rate, .25 per half-year, is the simulator's own judgement).

Tables the text layer garbled were read from page images of PDFs in the maintainer's Drive folder:
- Bahrick & Hall: Tables 5, 6 and 8. These give the steps and weights for the rate of loss, and three claim pages gained edges.
- Hermes et al.: Table 1. The low achievers' voluntary-tasks effect, treatment against control, is 0.209 (SE 0.199), N 378.

Findings for the simulator to check:
- Bahrick & Hall: GRADE × ATIME is a significant weight on the rate of loss (−1.134, t −2.75, p .01), while the authors call
  grades' effect on the rate trivial. The record carries a `qualifies` edge to
  `grades-sat-predict-level-not-decline-rate` beside its `supports` edge. ALGNUM × ATIME is negative (−2.046, p .05)
  even though course-taking reduces loss overall; the authors say the course variables are confounded with each other.
- Bahrick & Hall: two reliability pairs are printed for the same tests. The Method gives .94 and .93 (Spearman-Brown
  split-half). The Discussion gives .98 and .95 and names no coefficient.
- Hermes et al.: the voluntary-tasks figure is a linear combination with no significance star. The 0.39 SD in the
  Results is the Treat × Low interaction (0.388, SE 0.192), not the treatment effect for low achievers.

## 2026-11-27 · Observation records batch 10, and the Cutrona year

The batch adds 13 files and 100 observations:
- Atteberry & McEachin (2021), Lichtenfeld et al. (2023), Jerrim et al. (2018), Tudge (1992), Shin (2023), Bahrick et
  al. (1993), Schwinger et al. (2022) and Erbeli et al. (2021).
- Delaney et al. (1998), two analyses.
- Foroughi et al. (2015), Experiments 1–3.

Yonelinas (2002) and Frisbie (1988) get no record. Neither prints a figure of its own that the simulator uses: Yonelinas's
own estimates are plotted only, and Frisbie's ".50" is the author's summary of other work.

Tables and signs the text layer garbled were read from page images of PDFs in the maintainer's Drive folder: Tudge's
results, Lichtenfeld's Tables 1 and 4, and Bahrick's Table 4 (recall 43–76% by interval and sessions).

Five claim pages cited Cutrona, Russell & Jones as 1985; the article is JPSP 47(5), 1984. Their headings, citations,
anchors and currency fields were corrected, and the two observation records' anchors with them.

Findings for the simulator to check:
- Jerrim et al.: the simulator's figures are the 2016 EEF report's, not the article's. Maths is 0.01 [−0.15, 0.16] in
  EEF and 0.001 [−0.149, 0.151] in the article; science is −0.01 in EEF and −0.03 in the article.
- Atteberry & McEachin: the summer betas (−4.6, −4.3, −4.0) print with a garbled minus in the text copy and are not
  yet recorded. In the AERJ version Table 4 is maths and Table 3 is ELA, not the other way round.
- Tudge: the 2.3 ratio and its interval are the simulator's own; the article prints 4 of 7 against 3 of 3.
- Delaney et al.: the four strategy slopes are means of per-person fitted slopes (Table 4); the Reder & Ritter shift
  counts 2.39 and 2.12 are not assigned to experiments in the article.
- Erbeli et al.: parameter SEs and p values are only in the figures.
- Shin: Table 3's column headings do not match its blocks; only values the text names are recorded.

## 2026-11-27 · Observation records batch 9: twelve more simulator sources

The batch adds 16 files and 162 observations:
- Reeve (2013), Studies 1–3.
- Mwangi & Sweller (1998), Experiments 2–3.
- Cutrona et al. (1984), Studies 1–2.
- Gentner et al. (2003), Experiment 2.
- Marsh & Hau (2003), Kitchener et al. (1993), Kibble & Johnson (2011), Payne et al. (2012), Pavlik et al. (2009),
  Donner & Hardy (2015), Clinton (2019) and Breuer et al. (2023).

Some text layers garbled tables, symbols or signs, so those figures were read from page images of PDFs in the
maintainer's Drive folder:
- Marsh & Hau, Kitchener (Table 2) and Reeve (Tables 3 and 5, Study 3).
- Clinton's minus signs: the abstract and p. 19.

Payne's sample age is unreported: the article prints a mean only for each condition.

Claim pages for an editor to look at:
- The five Cutrona claim pages head the entry "Cutrona 1985"; the article is 1984.

Findings for the simulator to check:
- Mwangi & Sweller print no effect sizes. The d and g values (1.36, .43, −.34, .04, .22, .00) and the pooled g .46 are
  the simulator's own.
- Kitchener et al. print no paired d; the support effect is F(1, 363) = 59.99.
- Cutrona et al. print no maths-versus-verbal figure; their only cross-domain figure is the achievement–affiliation
  factor correlation (.929 to 1.00).
- Payne et al.: the 24 h figures (+0.7 against −6.5) are garbled in the text copy and not yet recorded. The 5.8 is the
  sleep-interval forgetting average, not a sleep-minus-wake gap.
- Donner & Hardy: R² > .99 for averaged curves is scrambled in the text copy and not yet recorded.
- Breuer et al. print extraction ICCs (0.96 and 1.00), not only screening ICCs.
- Pavlik et al.'s Table 2 Algebra log-likelihoods print without a minus sign in the copy read.

## 2026-11-27 · Observation records batch 8: twelve more simulator sources

The batch adds 21 files and 173 observations:
- Logan (1988), Experiments 1–4. Experiment 5 is not used by the simulator.
- Sweller & Cooper (1985), Experiments 2–5.
- Muldner et al. (2011), one file for each tutor corpus (Andes and the Algebra Cognitive Tutor).
- Corbett & Anderson (1995), Experiments 1 and 4, from the CMU technical report.
- Banerjee et al. (2025), study 3, one file for each sample (working children and school children).
- Bahrick & Phelps (1987), Potkin & Bunney (2012), Penk & Richter (2017), Alexandron et al. (2017), Workman et al.
  (2023), Stewart et al. (2007) and Putwain et al. (2019).

Text came from the wiki's cache. Tables the text layer garbled were read from page images, using PDFs from the
maintainer's Drive folder or the publisher:
- Logan's Tables 2 and 3.
- Sweller & Cooper's Tables 3, 5 and 8.
- Bahrick & Phelps' Table 2 and its ANOVAs.
- Potkin & Bunney's Table 1.
- Stewart et al.'s Tables I and II, as a check.

Penk & Richter's Figure 3 (an R² of .22) is still unread, because the repository copy could not be downloaded.

Figures removed or not recorded:
- Workman et al.'s "more than 90 percent reliable" describes the ECLS-K instrument. It comes from that instrument's
  documentation, so it was moved to not_yet_extracted.
- Alexandron et al.'s "roughly 15 to 75" ages describe the course's participants, not the sample, so age is unreported.

Findings for the simulator to check:
- Corbett & Anderson print no knowledge-tracing parameter values. Their third-test accuracy is 0.86 in the text and
  0.81 in Table IV. The Experiment 4 error figures in the text are Experiment 3's.
- Muldner et al. call the student and problem figures self-correlations, not split-half reliabilities; no
  Spearman-Brown correction is printed.
- Potkin & Bunney do not print the +12.6 gap or the SE of 5.5.
- Workman et al. do not print the ≈.32 and ≈.39 "SD of spring score" or the ≈.06 and ≈.19 date-to-date values.
- Putwain et al. do not print an observed-score r of .34. Their value → achievement path is β −.01 in the text and .01
  in Table 4.
- Banerjee et al.'s 425/542 and 394/542 counts are in the supplement, which was not read.
- Penk & Richter: the "value → post β −.05" is not in readable text.
- Logan's fitted parameters are now recorded, though the simulator cites the article for direction only.

## 2026-11-26 · Observation record: Norman et al. (1985)

Norman et al. (1985), which had been treated as unavailable, was found by the maintainer. Its record
(observations/norman-1985.yaml, 11 observations) was written from the page images, because the scan's OCR layer is
unreliable. It holds the Table 4 same-problem generalizability coefficients (diagnosis .60, significant findings .37,
critical findings .13, investigations .07), the Table 3 residual variance shares (62, 87, 40 and 93%), the two printed
agreement figures for the diagnosis across two presentations (kappa .12 in the text, weighted kappa .06 in Table 5), and
the finding that MCQ knowledge was unrelated to performance on any problem.

The simulator cites this paper (doi:10.1111/j.1365-2923.1985.tb01336.x) on its theory page, but the research repo's
register has no entry for it.

## 2026-11-26 · Observation records batch 7: eight simulator sources from open copies

The batch adds 8 files and 49 observations: Fritz et al. (2023), Guo et al. (2016), Kai et al. (2018), Northcutt et al.
(2016), van Rijsewijk et al. (2018) and (2019/2020), Hass et al. (2018), and Lee et al. (2025).

Every copy is open access and was found before anyone was asked for one:
- Publisher sites: Kai, Hass, van Rijsewijk (2018).
- University repositories: Fritz (Freiburg), Guo (Konstanz).
- arXiv: Northcutt, the preprint of the published article; the header says the figures may differ from the version of
  record.
- PubMed Central XML: Lee, van Rijsewijk (2019).

Northcutt et al.'s claim pages cite the preprint DOI (10.48550/arxiv.1508.05699); the record cites the published
version. Kai et al.'s DOI is a Zenodo concept DOI, confirmed on DataCite.

Claim pages for an editor to look at:
- educational-level-moderates-mastery-approach-dishonesty gives Fritz et al.'s secondary stratum as r = −0.197. That is
  the meta-regression beta; Table 5 prints r = −.213. The article's own Results text mislabels it the same way.
- van Rijsewijk et al. (2019) was published online in April 2019 and in the March 2020 issue; the claim pages cite 2019.
- The Kai et al. claim page lists the authors out of order.

Findings for the simulator to check:
- Kai et al.: the ≈10% non-persistent share is not printed; the article prints 43.8% of the 66,533 pairs that stopped
  early. The article prints no kappa.
- van Rijsewijk et al. (2018): the 45–49% reciprocity is cited from another study, and no share of help flowing from
  higher to lower achievers is printed.
- Hass et al.: the single-rater reliabilities (.746, .601) are the simulator's own derivation from Table 2. Table 2 and
  Table 4 print the Consequences person component as .067 and .068.
- Guo et al.: the abstract gives 1,868 students and the Method 1,978.

## 2026-11-26 · Observation records batch 6: twelve more simulator-cited sources

The batch adds 12 files and 109 observations, one file per source:
- Tatel & Ackerman (2025), Sala & Gobet (2016), Schroeder & Kucera (2022), Rodriguez (2003), Lei et al. (2018).
- Siegler & Stern (1998), Crouch & Mazur (2001), Marsh (1984), Marsh et al. (2024), van Rijsewijk et al. (2016).
- Snell et al. (2007), Olds et al. (2010).

Ten copies came from the maintainer's Drive folder, and Olds and Marsh (2024) from the wiki's cache. Where a text layer
scrambled a table or printed symbol-font characters, the quote was taken from the page image, and the file header says
so. The Snell, Siegler, Crouch and Marsh (1984) page-image quotes were checked against the pages.

Clock times (Snell, Olds) are recorded as minutes after midnight, so that a mean and its SD share one unit. Each
observation keeps the printed time in its unit and interpretation. This is a change of notation, not a converted metric.

Four claims that Tatel & Ackerman's record had first been linked to were dropped from its appears_in: on those pages the
Tatel entry describes Arthur et al. (1998) or Wang et al. (2013), not Tatel's own results.

Claim pages for an editor to look at:
- marsh-2024's two claims (rem-reciprocal-effects-ri-clpm-clpm-palma, asc-achievement-temporal-asymmetry) say the
  article prints no numeric effects. It does, and the record now carries them.
- cultural-value-moderates-engagement-achievement repeats Lei et al.'s "higher for Western students (r = .354) than for
  Eastern students (r = .377)" without noting that the numbers say the opposite.
- stem-equivalent-items-higher-mc-cr-correlations quotes Rodriguez's p. 177 interval (0.913, 0.969); Table 6 and the
  Discussion print (0.907, 0.971).

Findings for the simulator to check:
- Crouch & Mazur: the 6% right-to-wrong is a share of all answer pairs, not of answers that were right before
  discussion, and the wrong-to-right share is printed (32%, inside Figure 4). The article prints no ratio.
- Marsh (1984) prints no reading × maths correlation for any attribution scale. The only cross-domain figure is a factor
  correlation of .10 between reading and maths ability attributions.
- Sala & Gobet (2016) holds the chess figures; the 0.34 [0.24, 0.44] and the active-control 0.10 are from the 2017
  review.
- Tatel & Ackerman: 6.5 months is when a linear model's mean loss reaches half the gain, not a fitted half-life. The
  acquisition effect sizes are given as 793, but the three categories sum to 863.
- Marsh et al. (2024): the abstract gives N = 3527 and the Method N = 3370. The text gives lag-1 self-concept stability
  as r = .71 (.68–.78), while Table 2's adjacent waves are .66, .66, .75 and .78.
- Olds et al.: the simulator's 45-minute bedtime SD and 30-minute wake SD are its own choices within the printed
  ranges (0:43–1:04 and 0:25–0:40 for ages 9–14).
- Snell et al.: bedtimes at ages 9, 10, 12 and 13 are drawn only in Figure 2.
- Siegler & Stern: the next-session figures the simulator reads off Figure 6 are drawn only; the text prints only that
  fewer than 25% used the shortcut on any of the first six trials.

## 2026-11-26 · Observation records batch 5, and the tables batch 4 left out

The batch adds 20 files and 216 observations, covering 13 sources:
- Adesope et al. (2017), Pan & Rickard (2018), Sisk et al. (2018, both meta-analyses), Ginns (2006), Korpershoek et
  al. (2020), Fang et al. (2018), Gerwig et al. (2021), Kim (2005) and Pardos et al. (2014).
- Rohrer & Taylor (2007), two experiments, and Kang & Pashler (2012), two experiments.
- Smith & Karpicke (2014), four experiments and the pooled estimate.
- Conway et al. (1991).

Batch 4 had left three tables out because their text layers were unreadable. All three were read from page images and
added: Sadler et al.'s Table 3, Goetz et al.'s Tables 2, 5 and 6, and Steinberg & Sabella's Table I. Copies came from the
maintainer's Drive folder, the University of Konstanz repository (Goetz) and ERIC (Kim). An open copy is now searched for
before a source is reported as blocked.

Every quote was checked against its text layer, or against the page image where the text layer was unreadable; each
file's header says which. Figures that are only drawn in a chart, with no printed number, were not recorded:
Conway's per-interval values and Steinberg & Sabella's Figures 4 and 6.

Brunmair & Richter (2019) still has no record. OpenAlex, Unpaywall, Semantic Scholar and Europe PMC list it as closed,
and its OSF project holds only the coded data. Estimates computed from that data would be ours, not the paper's.

Findings for the simulator to check:
- Pan & Rickard: the author manuscript prints N = 10,396 and an application/inference d of .33. The simulator has
  10,382 and .32, probably from the version of record. The record follows the manuscript.
- Steinberg & Sabella: the +11, +14, −7 and −2 contrasts the simulator uses are not printed in the article.
- Kim: Table 1 swaps the "above" and "below IQ 120" rows against its own Results text; the record follows the text.
  The titles of Tables 9 and 10 are swapped.
- Fang et al.: Table 3 prints the primary-school interval as [−0.29, −0.29], which cannot contain its estimate of
  −0.21.
- Smith & Karpicke, Experiment 3: the text gives a 13% second-period gap and Table 6 gives .97 against .80.
- Pardos et al.: the text gives the scaffold-item correlations the same t values as the original-item ones. The
  detector's F-measure is .687 in the text and .750 in Table 2.
- Ginns: the senior-primary estimate (k = 2) does not name its two studies, and the pair the simulator assumes is not
  the pair Table 1 codes "senior primary".

## 2026-11-26 · Observation records batch 4: ten more simulator-cited sources

Nine of the ten sources get records, as 15 files with 93 observations:
- Sinha & Kapur (2021), Yeager et al. (2019), Becker et al. (2017), Fuchs et al. (2009), Goetz et al. (2007),
  Sadler et al. (2013) and Steinberg & Sabella (1997).
- Rickard (1997), two experiments.
- Richland et al. (2009), five experiments.

Sala & Gobet (2017) gets no record. It is a short review whose figures all come from the authors' three earlier
meta-analyses (chess, doi:10.1016/j.edurev.2016.02.002; music, doi:10.1016/j.edurev.2016.11.005; working memory,
doi:10.1037/dev0000265). Records for the simulator's figures from it belong on those papers.

Every quote was checked against its text layer. Richland's quotes were taken from the PDF page images, where the text
layer has symbol-font substitutes and drops hyphens. Becker's quotes give the comparison signs as the article prints
them, where the text layer escaped them. Steinberg & Sabella was read from an OCR copy.

Left out, and why:
- Sadler et al.'s Table 3: the text layer prints minus signs as a leading "2". It needs a page image.
- Goetz et al.'s Table 2 coefficients with a coded minus sign. Steinberg & Sabella's Table I: the OCR splits it across a
  page break.
- Rickard's fitted CMPL parameters, which are printed only as figure curves.

Findings for the simulator to check:
- Sinha & Kapur's Table 4 interval for grades 2–5, [−0.92, −0.16], does not contain its estimate of −0.09. The same is
  true for two other grade bands. It is recorded as printed, not as a CI.
- Sala & Gobet's passive-control working-memory interval, 0.18 [−0.09, 0.26], should be checked against the 2017
  working-memory paper.
- Yeager et al. print the school-achievement interaction as B = −0.07 with an interval of (0.02, 0.13).
- Richland et al.'s Experiment 4 prints two standard errors for each of its two main means.
- Steinberg & Sabella do not print the 36% figure the simulator attributes to them. It comes from Bao & Redish.

## 2026-11-26 · Observation records batch 3: ten more simulator-cited sources

The batch covers the next ten most-used sources with full text, as 12 files with 93 observations:
- Simonsmeier et al. (2021), Pavlik & Anderson (2005), Wood & Wood (1999), Schwinger et al. (2014), Burnette et al.
  (2013), Lepper et al. (2005), Cepeda et al. (2008) and DeCaro & Rittle-Johnson (2012).
- Kalyuga et al. (2001), two experiments.
- Bursztyn & Jensen (2015), two settings.

Brunmair & Richter (2019), the most-used source of all, is not here: the wiki holds only its abstract.

Every quote was checked against its text layer. Some quotes were taken from PDF page images because the text layer is
scrambled or drops minus signs: Pavlik's Table 1, Simonsmeier pp. 10-12, Wood's Table 3, Burnette's Table 2 and three
DeCaro statistics. Pavlik's and Simonsmeier's were checked against the pages by a second reader. Lepper's and Schwinger's
quotes now use the article's characters where the text layer had symbol-font substitutes.

Findings for the simulator to check:
- Burnette et al. print the ego-threat moderator as B = .104 in the text and −.104 in Table 2.
- Simonsmeier et al.'s abstract gives rP+ = .534 and its Results give .531.
- Cepeda et al.'s 35-day d of 0.6 does not fit their t(111) = 8.9 and cell sizes; it is recorded as printed and
  flagged.
- Several figures the simulator uses are its own conversions or come from supplements, not from the articles: the
  DeCaro d values, Cepeda's ratios and Simonsmeier's 0.091. They are not recorded.

## 2026-11-26 · j-sim-19: Breuer et al. (2023) with a stronger extraction model

Breuer et al. (2023) had failed structural validation twice with the default extraction model (`z-ai/glm-5.3-flash`).
That model gave impact codes to meta-regression moderators without quoting a printed effect size. Retried with
`anthropic/claude-opus-5.5`, the same pipeline passed validation with 0 errors after one correction pass. It wrote
8 claims, for example the pooled CE–OE difference, d = −0.65, coded `i2`.

All of Breuer's citations were checked against Crossref: none removed, none flagged. Neither scope model voted a page
out, and the citation-edit check flagged only 3 added lines. Norman et al. (1985) is treated as unavailable
(maintainer), so every source the simulator cites now has its text in the wiki.

## 2026-11-26 · j-sim-18: Jin et al. (2026) and two retries

The batch queued Jin et al. (2026), from the maintainer's Drive copy, with three retries from j-sim-16. Three of the
four were ingested; 20 new pages in all.

- Jin et al. (2026) ingested.
- DeCaro & Rittle-Johnson (2012) ingested on its retry.
- Seol & Jung (2013) ingested once it was queued under its Korean title. The article prints the English title only
  beside the English abstract at the end, so the first attempt's title check failed.
- Breuer et al. (2023) failed structural validation a second time. It is a meta-regression, and the extraction model
  gives impact codes to moderator findings without quoting a printed effect size. It is to be retried with a stronger
  extraction model.

Both scope models voted one Jin claim out of scope: that understanding, interest and liking correlate in cross-sentence
reading. The simulator does not cite Jin, so the methods rule does not keep it, and it was removed with
`remove_pages.py`. All 51 edits flagged by the citation-edit check were added claim links and header counts. Lint 0.

## 2026-11-26 · j-sim-16 and j-sim-17: the simulator's missing sources, and observation records batch 2

**Ingest.** The maintainer supplied copies of the simulator-cited sources the wiki had no text for. Four more were
open access on PubMed Central: Breuer et al. (2023), Chen et al. (2020), Giancola et al. (2024) and Zheng et al. (2025).

- j-sim-16 queued 34 sources and ingested 31. Breuer et al. (2023) and DeCaro & Rittle-Johnson (2012) failed structural
  validation and are to be retried. Seol & Jung (2013) is in Korean, and the fetch's title check compared it with the
  English title, so it is to be retried with the Korean one.
- Shavelson et al. (1999) and Gick & Holyoak (1983) were image scans. The maintainer had Google Drive OCR them, and
  j-sim-17 ingested both. The OCR misreads some table figures (Shavelson's text says ".063" where Table 1 prints 0.63),
  so any record built on those figures is checked against the page images.
- j-sim-17 stopped at the citation-edit guard. All 456 flagged edits were of expected kinds: added claim links and
  updated evidence header counts, three judged claim merges (the two Jerrim chess claims, and Schwinger 2014 with 2022
  on self-handicapping), trailing whitespace and one `source_checked` date. The run was finished with
  `--post-only --verified`.

Together the two runs wrote 167 claims, 4 designs, 4 products, 5 research methods and 7 strategies. Neither scope model
voted any of these pages out of scope; 11 split votes keep their pages.

**Observation records, batch 2.** 14 files, built from the article text by agents with the pilot's corrections in their
brief, and then checked by script:
- Cooper et al. (1996), Feng et al. (2009), Mezulis et al. (2004), Rowland (2014), Tetzlaff et al. (2025) and Wang et al.
  (2020).
- Roediger & Karpicke (2006), two experiments.
- Kornell et al. (2009), six experiments.

Changes made after the agents finished:
- Two sources have no record. van der Maas & Molenaar (1992) and Kalyuga et al. (2003) print no data of their own; their
  figures belong to the studies they review.
- Quotes keep the article's characters ("=" and "−") where the PDF text layer had symbol-font substitutes (⫽, ⫺).
- Nine Roediger & Karpicke quotes were rewritten from the page images (pp. 251, 253), because the JSTOR text layer had
  scrambled its two columns.

One finding for the simulator: Tetzlaff et al.'s Table 1 uses dummy coding with Primary as the reference row, so its
other rows may be differences from Primary rather than each stratum's own effect. The record includes only the pooled
effects and the Primary rows.

## 2026-11-25 · Fitted estimates: published ones are recorded

The maintainer settled the question the pilot left open. A fitted estimate printed in a published paper is recorded
in `observations/`, like any other figure the paper reports. A parameter we fitted ourselves stays in the simulator's
documentation. Koedinger et al.'s (2023) iAFM θ and δ therefore stay in `koedinger-2023`. `observations/SCHEMA.md`
had said that no source model's fitted parameters are recorded here, and now states the rule as decided.

## 2026-11-25 · Observation records pilot: ten simulator-cited sources

The pilot for recording the learning-graph simulator's sources in `observations/`, using the new reliability, mean
and age fields. It covers the ten most-used sources with readable full text: Baker et al. (2004), Bao & Redish (2006),
Garon-Carrier et al. (2016), Koedinger et al. (2023), Lazarides et al. (2019), Möller et al. (2009), Paschke et al.
(2025, two datasets), Rohrer et al. (2015), Schwartz et al. (2011, two studies) and Taylor & Rohrer (2010). That is
12 files and 108 observations.

Agents wrote the records, two sources each, at five to ten minutes of working time per source. Every `source_quote`
was then checked verbatim against the source text, and every recorded number found in it, by a script outside the
agents.

Four corrections were made after the agents finished:
- Rohrer's quotes take the article's symbols where the ERIC text layer had glyph codes.
- Rohrer's age is `unreported`, because the source prints no figure ("nearly every student was 12").
- Schwartz's ">98%" coder agreement is listed as not extracted, because it is a bound, not a measured value.
- Garon-Carrier's motivation-scale reliability is listed as not extracted, because it was cited from Guay et al.
  (2010) and not computed in this sample.

Koedinger's iAFM estimates (θ, δ) are recorded as the paper's findings, pending the maintainer's view on fitted
parameters.

Figures the simulator uses that are not in the article are left out, and each record says so: Baker's interval for
the partial correlation, Garon-Carrier's [.17, .27], and Koedinger's per-student-KC count, which is in the SI.

## 2026-11-25 · Observation schema: reliability, single-group means and structured ages

Checking the sources the learning-graph simulator cites against `observations/`, three kinds of figure had nowhere
to go. Grading sources report reliability and agreement, several sources report one group's mean, and ages were
held only in prose. All three additions are optional and the schema stays at version 2:

- `measure_type: reliability`, with `result.reliability: {statistic, over, form}`. The statistics are ICC, the
  kappas, KR-20, alpha, percent agreement and `other`; `over` is raters, items, occasions, forms or `other`.
- `measure_type: mean`, which requires `result.unit`, takes an `sd`, and names its group with `arm_ref`. `arm_ref`
  may now be a list.
- `population.age: {unit, min, max, mean, median, sd, note}`, beside the population prose, or the literal
  `unreported`.

Each addition was tested on a real record:

- Van Yperen et al. (2014), new: coder kappa .58 and 79.5% agreement, `age: unreported`, and four
  mastery-approach correlations, whose `k` counts effect sizes.
- Marsh et al. (2015) Study 1, new: an alpha range of .79–.85 over five scales, and an age range of 12–18
  (M 14.24, SD 1.6).
- Gupta & Zheng (2020): two posttest means that had been kept only in a note, a posttest interrater alpha of .969,
  and a mean age of 23.25 (SD 6.01).

Twenty-one mutations of the new fields each fail validation.

Bao & Redish (2006) was not used. Its only means are Table 2's model-density matrices, and the manuscript's text
layer prints those with reversed digits and an unclear model order.

The compiler (version 5) now emits `configuration.about_arms`. Until now an observation resting on no contrast
compiled without naming its arm. A source model's fitted parameters stay in the simulator's documentation, not here
(maintainer).

## 2026-11-25 · j-sim-15: four more simulator-cited sources

Seven sources the learning-graph simulator cites were queued, with Fang et al. (2018) retried after its failed
validation in j-sim-14. Four were read and ingested, writing 22 claims and 3 strategies: Fang et al. (2018, the
big-fish-little-pond meta-analysis), Marinelli et al. (2021, instance consolidation and power-law practice curves),
Putwain et al. (2019, expectancy, value and engagement) and Shin (2023, friend and help networks). The scope
models split on two Shin network claims, and both were kept, since a split vote keeps a page. Not read: Foroughi et
al. (2015), which has no readable open copy; Johansson et al. (2024), whose OSF preprint file is gone (410); and Penk
& Richter (2017), whose extraction failed structural validation (a failed run, to retry). Lint 0.

## 2026-11-25 · j-sim-14: fifteen simulator-cited sources from open copies

Twenty sources the learning-graph simulator cites (Learning-engineering-research `data/articles.json`) with an open
copy were queued, with Vasalampi et al. (2021) retried after a 503. Fifteen were read and ingested, writing 71 claims,
2 designs, 2 products, 2 research methods and 4 strategies: Abdulghani et al. (2015), Baker et al. (2004), Banerjee
et al. (2025), Frisbie (1988), Ilhan (2020), Jiang (2021), Kirya et al. (2025), Mogessie et al. (2020), Olds et al.
(2010), Payne et al. (2012), Potkin & Bunney (2012), Starch & Elliott (1912, 1913), Vasalampi et al. (2021) and Wang
et al. (2020). Both scope models voted six Olds sleep-norm claims and the Wang (2020) competition starter kit out of
scope; they were kept under the methods rule, because the simulator's `constants.yaml` takes its sleep settings from
Olds and its `targets.yaml` takes targets from Wang. Not read: Bailey et al. (2020), Delaney et al. (1998) and Pavlik &
Anderson (2005), whose open links were landing pages; Brimi (2011), whose fetched file was not the article; and Fang et
al. (2018), whose extraction failed structural validation (a failed run, to retry). Lint 0.

## 2026-11-25 · j-drive-13: four simulator-cited effort, motivation and learning-curve studies

Seven sources the learning-graph simulator cites (Learning-engineering-research `data/articles.json`) were queued; four
were read and ingested. Kramer et al. (2024, daily variation in adolescents' motivation to invest effort, Cog-ED task),
Marsh et al. (2015, dimensional comparison theory; read from the accepted manuscript in the maintainer's Drive folder,
cached, not committed), Myung, Kim & Pitt (2000, the power-law artifact of arithmetic averaging) and Tudge (1986,
reasoning and conflict in peer collaboration; ERIC report) wrote 21 claims, one product (the Cog-ED task), one research
method and one strategy. Both scope models voted two Myung pages out of scope as statistics; they were kept, because
the paper is about the shape of learning and forgetting curves and the simulator's 2026-11-25 rung audit rests on it.
Not fetched: Vasalampi et al. (2021; the Jyväskylä repository returned 503, to retry), Jin et al. (2026; the open link
is a landing page, the maintainer's upload is the copy to use) and Malmberg & Martin (2019; ora.ox.ac.uk's robots.txt
forbids the fetch, so it needs a copy from the maintainer). Lint 0.

## 2026-11-25 · j-drive-12: Underwood & Keppel (1962) from the maintainer's OCR conversion

Underwood & Keppel (1962), "One-trial learning?" (doi:10.1016/S0022-5371(62)80013-9), the last paper in the
maintainer's Drive folder, failed three times on quotations because the PDF's text layer interleaves its two columns.
The maintainer converted it with Google Docs OCR; the cleaned single-column text (50,148 characters, title and author
matched) was cached for extraction and is not committed. Ingested with 6 claims (Hull-type threshold theory accommodating
Estes's data, retained subthreshold strength on missed items, the repaired-list experiment, repetition rates below 100%,
the list-length effect, and the unresolved overlearning by retention-interval question). Both scope models kept every
page (one judge's reply on the threshold-theory claim did not parse; the other voted in scope). Settling also wrote
`designs/processing-instruction-vanpatten-model.md` from a requeued candidate. Lint 0 after regeneration.

## 2026-11-25 · j-drive-11: Lemaire & Siegler on retry; Underwood & Keppel still unreadable

`j-drive-11` retried the two j-drive-10 failures. Lemaire & Siegler (1995) ingested on the same OCR text: 8
claims on second graders' multiplication strategies (repertoire, retrieval use, execution, choice adaptiveness,
early errors predicting later strategy use). Its first run had failed only on `i3` codes with no printed effect
size, so the retry was a fresh model run, not a text fix. The candidate step also wrote one research-method page
from j-drive-10's Alibali & Goldin-Meadow candidate (baseline-adjusted, construct-distinct readiness designs).
All 9 pages in scope by both models.

Underwood & Keppel (1962) failed a third time, again on quotations: its text is a two-column scan whose columns
the text layer interleaves, and neither the column splitter nor a retry recovers sentences that match. It needs
a clean copy (an OCR conversion of the maintainer's PDF) before another try.

## 2026-11-25 · j-drive-10: four image-only papers, by OCR and by the maintainer's transcription

`j-drive-10` read 7 sources: four papers from the maintainer's Drive folder whose PDFs are page images with no
text layer, and three retries from j-drive-9. The image papers could not be read here: model transcription of
whole articles was refused, so the text came from elsewhere. Lemaire & Siegler (1995), Webb (1993, *Educational
Assessment*) and Alibali & Goldin-Meadow (1993) came from Google Docs' own OCR of the maintainer's copies
(line-end hyphens rejoined before caching). Steinberg & Sabella (1997), where Drive's OCR returned only the cover
page, came from a transcription the maintainer supplied. As before, no source text or PDF is committed.

Five ingested, 30 pages (27 claims, 2 strategies, 1 research method): Glenberg (1976) on its third try, now
that `ground_truth.DOI_RE` reads its parenthesised DOI; Tudge (1992), Alibali & Goldin-Meadow, Steinberg &
Sabella and Webb. No page had two out-of-scope votes. The split votes fell on Glenberg's lag-effect pages, a
simulator source. Two failed validation and are retried in the next batch: Lemaire & Siegler, where every
error was an `i3` with no printed effect size (the model's coding, not the text), and Underwood & Keppel (1962),
where one quotation still fails against text whose two columns OCR interleaves.

The Webb journal article is the published version of the CRESST report ingested in j-drive-8 (no DOI). The
batch's merge step folded one pair (trying to understand help, into understanding procedures predicts
individual success). Five more cross-version pairs were sent to the merge judges by hand
(`judge_claim_merges.py --pairs`), and both judges called all five different findings, so they stay. One is a real
difference between the versions: the report finds a marginal association between group behaviour and ethnic
background, and the article none. The ethnicity claim links to `race-and-ethnicity` with the group-difference
wording.

## 2026-11-25 · j-drive-9: the cusp literature, and DOIs with parentheses

`j-drive-9` read 21 sources: 16 from the simulator's cusp-literature list (Rickard 2004, Baker, Goldstein &
Heffernan 2011, Baker et al. 2013, Dawson-Tunik 2005, Straatemeier 2008, Opfer & Siegler 2007, Alibali 1999,
Edelsbrunner 2018, Kainulainen 2017, Hartelman 1998, Underwood & Keppel 1962, Schneider & Hardy 2013,
Schapiro & McClelland 2009, Haider & Frensch 2002, Suppes & Ginsberg 1963), Siegler & Stern 1998, and five
`j-drive-8` failures. 18 were ingested and 115 pages kept, with no citation removed or flagged; Corbett 1995,
Deary 2007 and Lohbeck 2019 went through on this retry. Hardy 1996 and Cohen, Pargman & Tenenbaum 2003 were
left out under the methods-paper rule: they test the cusp model on sport anxiety, and the simulator takes
nothing from them. Both scope models judged the research-method page on catastrophe theory out of scope; it
is kept, because the simulator's phase self-check takes its catastrophe flags from that framework.

Glenberg 1976 failed for the second time because of a bug in the extraction validator, not the model.
`scripts/eval/ground_truth.py`'s `DOI_RE` stopped at the first `)`, so `10.1016/S0022-5371(76)90002-5` was
looked up as `10.1016/S0022-5371(76` and reported as "does not resolve to any real work — likely
fabricated". It is the same parenthesis bug the link-repair tools shipped on 2026-08-31. Every older
Elsevier DOI of that shape was being rejected the same way. The pattern now takes a balanced bracketed group
whole. Underwood 1962 and Tudge 1992 failed on quotations, both because the scans' text layers interleave
the two columns in places.

## 2026-11-25 · j-drive-8: 26 simulator sources from the maintainer's Drive folder

`j-drive-8` read 26 sources: Tudge 1992 from the clean Wiley copy the maintainer sent, 21 newly uploaded
simulator sources (Carroll 1963, Kail 1991, Kane 2013, Smith & Karpicke 2013, Glenberg 1976, Backhaus 2008,
the self-concept and achievement-goal studies from Wolff, Lohbeck, Weidinger, Schneider & Sparfeldt, Jansen,
Mägi, Kilp-Kabel and Guo, and others), and four `j-drive-5` failures re-extracted from the Drive PDFs
(Bahrick 1991, Deary 2007, Poortvliet 2007, Snell 2007), whose cached text had interleaved columns. Corbett
1995 was retried from its earlier text, because the Drive copy is image-only. 21 were ingested and 121 pages
kept, with no citation removed or flagged. Five failed validation: Corbett 1995, Deary 2007 and Lohbeck 2019
on impact codes that do not match a printed statistic, Tudge 1992 on one quotation, and Glenberg 1976 because
the model cut its DOI off at the parenthesis. Two pages were removed because both scope models judged them
out of scope: a product page for Kail's compiled set of response-time pairs (a review's dataset is not a
product) and a strategy recommending bedtimes to control children's weight. Two Kail claims that both scope
models also judged off-topic are kept, because the simulator's `mechanisms.yaml` takes its exponential
capacity growth from Kail 1991, which the methods-paper rule allows. Snell's and Poortvliet's other claims
stay for the same reason. Steinberg & Sabella 1997, Lemaire & Siegler 1995, Webb 1993 and Alibali &
Goldin-Meadow 1993 are image-only PDFs with no text layer, so they were not read.

## 2026-11-24 · j-drive-7: Kuncel 2004 and Schwinger 2014 on a third try; Tudge 1992 needs OCR

`j-drive-7` re-ran the three sources still failing after `j-drive-6`. Schwinger 2014 was re-extracted from
the maintainer's PDF first, which put its two columns back in reading order. Kuncel 2004 (7 pages) and
Schwinger 2014 (8 pages) were ingested, with no citation removed or flagged; settlement also wrote one
research-method page from an earlier candidate. Kuncel's claim that job complexity moderates the
validity of g was judged off-topic by both scope models and is kept anyway, as a validity source under the
maintainer's ruling that workforce performance is still performance. Tudge 1992 failed again on twelve
quotations: the JSTOR scan's text layer interleaves the two columns and cuts words off at line ends
("defin", "perfor"), so no extraction of it, by column split or word coordinates, gives text a quotation can
be checked against. It needs a fresh OCR of the scan or another copy.

## 2026-11-24 · j-drive-6: retrying the seven j-drive-5 failures

`j-drive-6` re-ran the seven sources that failed validation in `j-drive-5`. Kim 2005, Perruchet 1998 and
Tudge 1992 were re-extracted from the maintainer's PDFs first, because the cached text had its two columns
interleaved, which is why their quotations could not be found. Four were ingested this time: Kim 2005,
Perruchet 1998, Ployhart 2008 and Van Iddekinge 2024 (26 pages). Three failed again: Kuncel 2004 (an
impact code one tier below the printed r = .41), Schwinger 2014 (an impact with no printed statistic, and
two quotations from text whose columns are still interleaved) and Tudge 1992 (the model returned no
`article` object). Three pages were removed because both scope models judged them not about learning or
performance: Van Iddekinge's turnover-intentions claim, and Ployhart's full-KSAO-battery claim and
six-step selection strategy. The other Ployhart and Van Iddekinge claims stay as validity sources, on the
maintainer's ruling that workforce performance is still performance.

## 2026-11-24 · j-drive-5: the J to Y simulator sources

`j-drive-5` read 60 sources from the maintainer's Drive folder (the J to Y set, the K's missed earlier,
and Talsma 2018 and Tamblyn 2007, which the maintainer sent separately because the Drive copies were not
the articles). Six non-learning methods papers were left out under the new rule (Warton 2015, Kolda 2009,
Plate 1995, Kashtan 2005, Wang 2014, Marsman 2017). MacKay 1992 and Molenaar 2004 were kept because the
simulator's code uses them. 52 were ingested and 296 pages written; none had a citation removed or flagged. 7
failed validation (Kim 2005, Kuncel 2004, Perruchet 1998, Ployhart 2008, Schwinger 2014, Tudge 1992,
Van Iddekinge 2024), and Sackett 1988 was judged out of scope. Six pages were removed because they were
not about learning: four misfiled strategies (an active-learning query rule from MacKay, a
personnel-selection pairing rule, a grey-literature search rule and a longitudinal-design rule) and two
research-software products (Van der Maas's mutualism simulation and the Amsterdam time-series freeware).
The claims from MacKay, Molenaar, Sackett 2022 and Keil 2001 stay as simulator sources, even though
the scope screen found some of them off-topic. Wise & Kong is cited as the ERIC conference paper. The
model attached the journal DOI, which is now labelled as the published version.

## 2026-11-24 · simulator sources from the maintainer's Drive folder; methods papers

The maintainer collected the simulator's paywalled sources in a Drive folder; batches `j-drive-1` to
`-4` ingested them (PRs #598 to #601) and a fifth carries the J to Y set. Of the 105 sources listed on
2026-11-23, nine have no usable copy: Carroll 1963, Kail 1991, Kane 2013, Merk et al. 2018, Norman et al.
1985, Smith & Karpicke 2013, Steinberg & Sabella 1997, and Talsma et al. 2018 and Tamblyn et al. 2007,
whose Drive files are a preview and a different article. Five Drive copies are ERIC report versions of
journal articles (Miller & Brownell, Marsh 1984, Shavelson et al., Wise & Kong, Webb) and are cited as
the ERIC documents, not under the journal DOI, because the quotes come from the report text.

- **Simulator sources are kept against the scope screen** when they are about learners or teaching
  (attribution style, retention, organisational learning). Pages that filed workplace-ergonomics,
  production-cost or group-estimation methods as teaching strategies were removed.
- **Methods papers** (CLAUDE.md, Batches): only those whose formula or configuration the simulator
  uses. MacKay 1992 (`mechanisms.yaml`), Bedny & Harris 2005 (`learner-sim/performance_structure.py`)
  and Becker et al. 2017 (a target source) stay. Grimm et al. 2005 and Bedny & Harris 2013 were removed
  (four claims); Brown et al. 2014 and Evensen 1994, which the extractor had already rejected, and
  Warton 2015, Kolda & Bader 2009, Plate 1995, Kashtan & Alon 2005, Wang et al. 2014 and Marsman et al.
  2017 were not ingested. The check was a search of the simulator's `.py`, `.yaml` and `.toml` files
  outside its output folders, at origin/main of 2026-11-24.
- **Text from two-column PDFs** that Drive returned interleaved was re-extracted with `pdftotext`
  (Perkins & Salomon 1989, Stewart et al. 2007, Kibble & Johnson 2011); a second pass of the extraction
  recovered four of nine sources that failed structural validation, and Bahrick & Hall 1991, Corbett &
  Anderson 1995, Deary et al. 2007, Poortvliet et al. 2007 and Snell et al. 2007 failed twice.

## 2026-11-23 · source sweep complete; four rules from the maintainer on 2026-11-22

The source sweep (`scripts/sweep/`) finished at 14:19 UTC: every queue is settled, PMC teaching
trials, the arXiv education-research universe, ERIC intervention studies and, last, the 846 sources
the screening models split on (eight batches, `j-scrsplit-1` to `-8`, PRs #589 to #595). Each batch
was triaged and merged on a green `validate`.

- **Scope.** Both scope models agreeing that a page is not about learning removed it, logged in
  `eval/removed/pages.ndjson` (780 such removals across the sweep). The split-vote batches carried far
  more of them than earlier tranches, chiefly machine-learning papers in which "teacher", "student",
  "curriculum" and "in-context learning" are models, and practitioner surveys and clinical work. Pages
  both models voted out were kept when they bear on teaching: AI tutors' reliability on physics test
  items, automated-scoring agreement, classroom lab hardware and simulations, a teaching card game,
  learning-curve claims, and academic outcomes.
- **DOIs from other agencies count** (CLAUDE.md, the DOI rule): Bouchefra 2023 (mEDRA) on nine claims;
  DataCite and Zenodo records (Mahdaviazad 2021, Mann et al. 2024, the EDM society's deposit) by the
  same title, first-author and year check.
- **Lint warns on a URL-only claim** (`claim_url_only`): 7,408 claims cite a URL but no DOI and no
  evaluation report, almost all written 2026-10-31 to 11-08 by batches whose lint accepted any URL.
  The maintainer chose a warning over a failure or a removal pass.
- **"Originally published YYYY" is written only from the source**: in every batch checked by hand
  most such notes were unsupported. The check reads the article's front matter and ignores data
  ranges, template dates, meeting dates, study names and "to appear" notices (six known cases).
- **Glyph-coded PDF text is refused** (`fetch_article._refuse_garbled`): 5 of 15,147 cached texts;
  hex codes are decoded, TeX codes refused. One claim had quoted a source as raw hex; it was decoded.
- **Two operational lessons.** A container restart mid-ingest leaves the batch on a dead proxy: let
  ingest finish, stop the batch, rerun `enrich.verify_page_citations` on its pages through the live
  proxy, then `--post-only` (split batch 5; no DOI was removed). And `drive.sh` writes the batch counter
  only when a batch completes, so after killing one, set `counter-<tranche>` before `start.sh`, or the
  restarted driver reuses the label. A `git fetch` that runs out of disk leaves a
  `.git/objects/pack/tmp_pack_*` file (10.5 GB here) that is safe to delete.

## 2026-11-20 · a third published LDA research release enters the wiki as a cited source

(Corrected the same day: the first version of this entry called it the first. Two earlier
releases, `ai-grader-reliability-2026` and `learning-graph-budget-2026`, came in by the same route
with PR #441 on 2026-10-31; the stale CLAUDE.md line had not been updated then.)

PR #523 (the maintainer's) adds three claims and one observation record from research release
`checklist-grading-2026` 1.0.1, published on Zenodo (DOI 10.5281/zenodo.24023968, checked on
DataCite: findable, title and author matching) from learning-research-reports, where its protocol,
code, per-case outputs and audits live. The wiki cites the release by DOI rather than holding a
release file in `research/releases/`, so `research/` stays synthetic scaffolding and the
`study.release` edge is not used. Each claim is `status: review` and carries an *Evidence quality*
line saying it rests on one release, not peer-reviewed, carried out by an AI system under one
author and not independently replicated. The record is `source_type: platform-experiment`, so it is
never pooled with depositors' findings. An earlier version of the PR still carried embargo banners,
`status: draft` and a `study.release` reference to a file not in this repo, and was held for that.
The branch conflicted with main only in generated files and logs; it was merged into the sweep
branch with `merge_main.py` (8 conflicts settled, lint 0, research, observations, embargo and index
checks clean). The rule "No LDA research is published in this wiki yet" in `CLAUDE.md` and the first
line of `research/PUBLISHING.md` were updated to name the published releases.

## 2026-11-17 · a preprint and its published version are one study

The maintainer, after the first two arXiv batches: arXiv holds preprints of published articles, so the
sweep must not duplicate them. Two places a duplicate can come from, and what was found in each:

- **Unread preprints whose published version is already in.** Of the arXiv universe's unsettled members,
  30 matched an ingested non-arXiv source by title (ERIC, PMC, journal lists, the curated hubs) or by the
  arXiv snapshot's published DOI cited on another source's page. `scripts/sweep/dedupe_preprints.py
  --apply` recorded 29 of them as `already-covered` (the thirtieth had been read in batch 3 by then).
- **Preprints already read whose published version is also in**: 15, six from the sweep and the rest
  from earlier topic searches and curated lists. Their claims were paired with the published version's
  (83 pairs) and judged with the new `judge_claim_merges.py --pairs`: none was the same finding, so
  nothing was merged. The overlap is one study written up twice, which a shared DOI makes countable.

So the DOI an arXiv-read entry carries now prefers the published version. `scripts/sweep/arxiv_dois.py`
does it entry by entry (a page-level pass had put one paper's DOI on another's entry where a page cited
two): the source from the citation's title against the batch's manifest, then the snapshot's published
DOI or a Crossref title search, accepted on aligned title, first author and a year within one, and only
then the preprint's DataCite DOI. Batch 3 took 217 published DOIs and 211 preprint DOIs; `--upgrade`
moved 317 entries of batches 1 and 2 from the preprint's DOI to the published version's.

## 2026-11-16 · physics written for teaching is out of scope; the arXiv universe is rescreened

The first arXiv batch (`j-scrarxiv-1`, 112 sources) held about as many physics papers as learning
studies: quark flavour symmetry, an infinite plane in general relativity, a dipole formula, a sound-card
timer, a rubidium spectroscopy experiment, a Majorana lecture. The source screen had passed them, because
"a way to introduce hadronic spectroscopy to students" reads as being about teaching, and the claim
sort had no category for a claim that is not about learning at all, so their claims were filed as
components and kept. The maintainer's answer was to keep only things related to learning.

- `sort_claims.py` gained `out-of-scope` (and `--claims`, to sort named claims again; the last record per
  claim wins, as `add_currency.py` and the removal already read it). Re-sorting the batch's 438 claims
  settled 166 as out of scope and 4 as research practice; 56 were disputed and stay. One out-of-scope
  claim, from Bing & Redish's study of students' epistemic framing, was kept by hand, and the record of
  that says so (`decided_by` in `eval/claim-sort/sort.ndjson`).
- `remove_research_practice.py` removes both categories. The batch lost 169 claims (196 links on 97
  pages) and six non-claim pages two models judged out of scope (`eval/scope/pages.ndjson`: two
  apparatus write-ups, a SAS macro, a Java field-line program, R, BIOS settings); 13 split votes stayed.
- `screen_sources.py --rescope` re-asks every source still passing with the subject test alone, and
  `--abstracts` rebuilds an arXiv universe's abstracts from DataCite (each arXiv paper's own DOI record
  carries its abstract), since the Kaggle snapshot the universe was built from is not in the container.
- The batch's 269 remaining claims cite their source by DOI: the arXiv paper's DataCite DOI, verified on
  title, first author and year, or the published version on Crossref (Conlin 2006, AIP proceedings;
  Bing & Redish 2009, PRST-PER). Thirty-five citations carried a year the model had written wrong
  (Weichman 2018 for a 2007 preprint); the manifest names the arXiv paper each claim was read from, and
  where its title and first author matched, the year was corrected to the record's.

## 2026-11-09 · `pages` leaves wiki-index.json; the page records are read from the shards

Asked for by the maintainer ("move the readers to the shards"). `wiki-index.json` had reached
53.7 MB and drew GitHub's 50 MB warning on every push. Its page records have been written to
`wiki-index/<kind>/<xx>.ndjson` since 2026-11-07, so the remaining step was moving the readers.

- **Readers found:** one outside this repo, `studies/producers/pipeline/wiki_agent.py` in
  Learning-engineering-research, and one inside, `scripts/mcp_server.py`. The second reader CLAUDE.md
  named, learning-design-spec's `tools/check-wiki-links.py`, never read the file: it checks page URLs on
  the published site and raw files on GitHub. learning-engine-ai-frontend has no reference to it. The
  other scripts here read only `resolve` or `moved`.
- **Moved:** both readers load the shards and fall back to `pages` for an older checkout. The outside
  one merged as Learning-engineering-research#35, checked to give the same 93,996 records as `pages`.
- **Dropped:** `build_wiki_index.py` now writes `pages` to the shards only. `wiki-index.json` is 9.4 MB,
  with `resolve`, `moved`, `kinds` and `counts`. `--check` still checks both, and the MCP `resolve` and
  `fetch` tools were run against the new layout.
- **Also:** `.claude/settings.local.json` is ignored. It is where Claude Code saves "don't ask again"
  permission rules verbatim, and those can carry a secret from a command line; it has never been
  committed here.

## 2026-11-07 · the candidate ledger is sharded, and wiki-index.json's page records are written sharded too

Asked for by the maintainer ("do what you recommend for the file splitting"). A push of batch
j-scrpmc-31 drew GitHub's large-file warning. Measured across the last batches, three committed
files grew about 0.5-1 MB a batch: `eval/candidates/candidates.ndjson` (50.2 MB),
`wiki-index.json` (48.1 MB) and `eval/candidates/decisions.ndjson` (40.8 MB). GitHub refuses a file
over 100 MB, which the first two would reach in about 50 batches, partway through the arXiv tranche.

**The candidate ledger** is internal, so it was split outright, by the rule the evidence cells
already use (2026-10-24): the first two characters of the candidate's slug
(`candidates_lib.shard_key`), as `eval/candidates/candidates/<xx>.ndjson` and
`eval/candidates/decisions/<xx>.ndjson`. Every line for one candidate lands in one shard in the
order written, so the loaders' "first line wins" and "latest line wins" mean what they did; only
the order of different candidates relative to each other changes, and nothing settles by it.
Verified on the live ledger before the single files were removed (21,743 candidate lines and
85,385 decision lines, 586 shards each, the largest 3.8 MB): both loaders return identical
dicts and every shard holds its lines in their original order;
`settle_candidates.py --report` prints the same lines, re-ordered. `merge_main.py` and
`.gitattributes` treat the shards as append-only, as they did the single decisions file (the
candidates file had been missing from both).

**wiki-index.json** is read from two other repos (Learning-engineering-research's `wiki_agent.py`
reads `pages`; learning-design-spec's `check-wiki-links.py` checks page URLs), and CLAUDE.md allows
it only additive changes. So its 82,538 page records (41 MB of the 48) are now also written to
`wiki-index/<kind>/<xx>.ndjson`, one record per line, 2,639 files, the largest 1.2 MB, and its
`note` tells readers to read them there. `pages` stays in `wiki-index.json` until both readers
have moved; then it leaves, and the file keeps `resolve` (7.8 MB), `moved`, `kinds` and `counts`.
That is a change in the other two repos and was not made here. `build_wiki_index.py --check`
fails on a stale or stray shard.

## 2026-11-04 · causal titles on single-group pre-post claims are reworded in every batch

Asked for by the maintainer ("add the batch check for causal titles and fix existing claims").
`judge_study_validity.problems()` flags a missing comparison group but not a single-group pre-post
design, and across PubMed Central batches 1-3 about 14 of 19 load-bearing failures were causal
titles ("improves", "increases") on uncontrolled designs that no earlier step had caught. Of
18,283 judged causal entries, 1,530 are single-group pre-post.

`scripts/retitle_causal_prepost.py` picks a claim when every causal entry's verdict, in both judges
where both exist, is `pre-post-single-group` or `none` and at least one is pre-post; claims resting
only on `none` are left out by default (`--include-none-only`), because they are mostly surveys and
rewording them was noise. One model rewrites the title, description, H1 and subclaims; a second
checks that the rewrite is faithful and not causal; deterministic checks keep every code span and
link byte-identical, refuse new numbers, refuse a rewrite whose only reason is a synonym swap, and
refuse "self-rated"/"self-reported" unless the committed evidence cells also code the outcome as
self-report (the two judges alone called the ISBAR Communication Clarity Scale self-report; its cell
codes it skill performance). Link text on citing pages follows the new title. Decisions go to
`eval/causal-wording/decisions.ndjson`. It runs in `run_scrape_batch.py` right after
`judge_study_validity.py --annotate --apply`, on the batch's new claims. On a 40-claim sample: 22
reworded, 13 already descriptive, 5 refused by the checker, $0.20. The backlog (about 1,390 claims)
is a separate run, shown to the maintainer as a sample first.

## 2026-11-03 · a screened-queue entry that cannot be fetched is recorded, not taken again

`run_scrape_batch.py` recorded a fetch failure in `eval/runs/queues/fetch-failed.ndjson` only for
entries carrying `list_key` (the curated hub and AIED lists). The screened ERIC, PMC and arXiv
queues carry none, so a dead entry was taken again by every batch: the ERIC queue ended in batches
of 15, 3 and 1 article, each paying the full post-ingest cost, and the last (a scanned PDF with no
text layer) stopped its batch at ingest with nothing fetched. Any entry taken from `--queue` is now
recorded, which the queue reader already skips.

## 2026-11-03 · settling no longer recreates a page that was folded into another kind

j-screric-27 wrote `research-methods/action-research` again, although j-screric-14 had folded it into
`strategies/action-research`, whose frontmatter says `moved_from: [research-method/action-research]`.
`settle_candidates.write_named` only looked for a page of the same name in its own folder. It now
reads `wiki-index.json`'s `moved` map first: a retired slug is written to the page that took it when
that page has the section (`## Accounts` or `## Components`), and otherwise nowhere. The page was
folded again. The same hold kept six DOI-less service-learning claims from Toronyi (2020), a
meta-synthesis in a journal that registers no DOIs, because principles cite them, and removed the
seventh, which nothing cites. It also corrected one claim's ANOVA statistic: the paper computes F
with 87 within-groups df for 60 learners.

## 2026-11-03 · learner-variable outcome links are worded neutrally; the heritage-language hub retitled

**Outcome role text.** `link_learner_variables.py` wrote "instruction changes it" on every claim where a learner
variable is the measured outcome, including one-group pre/post studies; the kind code `causal` does not separate
those from controlled ones, and agents hand-reworded the line at 5 of 6 triage holds. The maintainer chose the
neutral wording for new links (2026-11-03): "measured as an outcome of the instruction studied" (and the matching
forms for the group-category and learning-style variables). The marker still carries direction and strength. The
~9,350 existing lines keep the old wording; the model prompt that assigns the role is unchanged.

**Heritage-language hub.** `claims/heritage-language-preservation-supports-english-acquisition` claimed that
preserving the heritage language "supports rather than hinders" English acquisition, but none of its three entries
tests that (a narrative review, a study of relearning L2 vocabulary, and a parent-involvement source). Retitled,
with the maintainer's approval, to "Reviews and clinical guidance recommend supporting a bilingual student's
heritage language alongside English; no study cited here tests whether doing so aids English acquisition"; link
text updated on 29 pages; its markers had already been lowered to [+W]. The slug is kept.
## 2026-11-03 · the long tail is published compressed

GitHub Pages holds 1 GB and warns at 850 MB; the site was 749 MB and growing ~5 MB a batch, with ~120 PubMed Central
and arXiv batches still to come. A long-tail page averaged 7.4 KB, of which 1.8 KB is the template and only ~4.5 KB
content, and gzips to ~1.1 KB when 100 pages are compressed together. `build_longtail.py --compress` (run by
`build_site.sh` under `COMPRESS_LONGTAIL=1`, after Pagefind) writes each folder's articles into gzipped JSON shards
(FNV-1a of the slug, a power-of-two count per folder, so a batch rewrites only the shards it touches) and replaces
each page with a stub carrying its title, description, the light header and a "read on GitHub" fallback; one shared
loader (`lt-page.js`) fetches the page's shard, decompresses it in the browser and inserts the article. Full builds
measured 744.8 MB -> 481.2 MB (60,153 long-tail pages, 7.4 KB -> 3.0 KB each); with the flag off the build is
byte-identical to before except Pagefind's own run-to-run files. Checked in Chromium: content identical to the
uncompressed page, anchors, links, search, dark mode, odd-character slugs. Costs, accepted by the maintainer: no
JavaScript (and most crawlers) see only the stub; it needs Chrome 80+, Firefox 113+ or Safari 16.4+.

## 2026-11-03 · a DOI fill now checks where the cited article was published

Dejonckheere, De Wit, Van de Keere and Vervaet published "Exploring the classroom: Teaching science in early
childhood" twice in 2016: in the International Electronic Journal of Elementary Education 8(4), 537-558 (ERIC
EJ1109852, no DOI) and in the European Journal of Educational Research 5(3), 149-164 (10.12973/eu-jer.5.3.149).
j-screric-25's "filling agreed DOIs" step (`standardize_citations.py`) put the second's DOI on seven claims citing
the first: title, authors and year all agree, so every check the fill made passed. `fill_refusal` now also asks
`venue_mismatch`: a citation whose first page, or volume where the registry gives a plain number, differs from the
registry record is a different article and is not filled. The 14 wrongly filled citation lines were reverted; the
tool now reports those seven as not filled. A conflict remains on the author-year key `dejonckheere-2016`, and it
is the true state: two articles under one key.

## 2026-11-03 · "no effect size is printed, so impact is null" rewritten on 331 entries

The extraction model explained an `i?` entry as "No effect size is printed, so impact is null", which says
the opposite of the impact rule: `i?` means the source reports no magnitude and is never read as 0. 331
entries on 325 claim pages carried it, and the load-bearing judge failed such entries at each of the last
three holds. Each was rewritten to "so impact is coded i? (no magnitude reported; not a null effect)", only
in entries whose codes line carries `i?`. The one entry coded `i0` with no printed effect size was recoded
`i?` (an `i0` needs a printed effect below d 0.2). `ingest_extractions._no_null_impact` applies the same
rewrite at ingest, so new pages do not carry the wording.

## 2026-11-03 · the ANOVA-row check tries the readings a table's printing makes likely

Four holds running (j-screric-19 to -22) stopped on a source-validity "impossible statistic" that was the
parser's misreading, never the paper's: a df written as arithmetic, pairwise rows labelled "Groups 3 & 2",
an MS printed with a period as the thousands separator ("37.232" for 37,232), and a sum of squares that
PDF extraction split in two ("487.6 26" for 487.626). The first two were fixed at their holds. A row that
fails SS / df = MS is now reported only if it also fails both remaining readings: the first two numbers
joined into one, and MS read in thousands (to 0.5%). Over every cached source this removes exactly those
two findings and adds none. The point is that a person should only be stopped by a table that disagrees
with itself on every reasonable reading of its print. At the j-screric-23 hold two more were added, each
removing exactly its own false finding and adding none: an SS printed without its decimal point
("2734623" for 27346.23), and a row labelled "Group 5 (Control)", which is one group's descriptives.

## 2026-11-03 · evidence headings: two-author, mononym and compound-surname leads; header-only merges

**Headings.** The 2026-11-01 surname fix missed three common shapes, and the load-bearing judge
caught four of them in j-screric-20 alone (`Damianus D. Samo 2017`, `Tugba Inciman Celik 2021`):
- a two-author citation joined by `&` ("Maria Entezari & Mohammad Javdan") reached the check whole,
  because only commas were split on, and never matched;
- a record with a one-name author ("Samo, Damianus D., Darhim, Kartasasmita, Bana") has an odd
  number of parts, so no surnames were read; the first part is still the first surname and the
  citation gives the author count;
- a compound surname ("Inciman Celik") was compared against the lead's last word only.
The second surname now keeps the citation's spelling (`Dökme`, not ERIC's `Dokme`), in title case
when printed in capitals. Tested on every heading of the claim pages ingested since 2026-11-01:
968 of 8,629 change, all full name to surname form (the `&` case is most of them); the non-`&`
changes were read one by one. **Still not done:** the existing full-name headings. Renaming one
changes an anchor that subclaims, `sources[]` ids, observation records and other pages' links use,
so it needs a tool that re-points all of those, not a heading edit.

**Merges.** `merge_main.py` stopped on `strategies/family-engagement-in-homework.md`, where #471
and j-screric-20 had each added evidence and both had rewritten the `> **Evidence** ·` line and the
`generated:` stamp. A content page whose conflict touches only those lines (and the
`> **Currency** ·` line) is now merged with them blanked on all three sides; the stamp is taken
from the later side and the header lines are rebuilt on the merged tree. Any other overlap still
stops for a person. `revisions/*.md` is merged as an append-only log. (A NUL placeholder made
`git merge-file` treat the page as binary; the placeholder is printable.)

## 2026-11-02 · merging main is now a script, not a hand job

**What changed.** `scripts/merge_main.py` merges `origin/main`, or any `--ref`, into the current branch. It settles the conflicts that are not really conflicts and stops on the ones that are:
- **Append-only logs** (the source manifest, the authorities and retraction ledgers, the load-bearing, duplicate, claim-merge, candidate and missing-DOI decision logs, removed pages, `log.md`): every line from both sides is kept.
- **Generated files** (every `index.md`, `checks.md`, `evidence.md`, `reverse-index.json`, `wiki-index.json`, `situation-index.json`): rebuilt from the merged tree.
- **`README.md`**: merged with its generated page-count block blanked on all three sides, then rebuilt.
- **Any other conflicting file**: the merge is aborted and the file is named.

The merge commits only at lint 0. `.gitattributes` marks the same logs `merge=union`, so a plain local `git merge` keeps both sides of them too.

**Why.** Every PR commits the same generated files and appends to the same logs. Two branches that each add pages therefore conflict on about a dozen files, even when their content never touches. On 2026-11-02 the source sweep's PR (#469) conflicted twice with seven small ingest PRs (#461 to #467) from another session, and each time needed a hand merge in a separate worktree. GitHub runs no checks on a conflicted PR, so each conflict showed only as a PR with no check runs.

**Tested.** I replayed that conflict from the PR's pre-merge head. The script's result is byte-identical to both hand merges, including the manifest (14,191 lines; 80 from the branch and 6 from main were added in the first merge), and lint is 0. The source sweep's driver now runs it after every batch, on its own branch's remote copy and then on main.

**Also in this commit.** `stat_checks.anova_rows` now reads degrees of freedom written as arithmetic ("2-1=1", "200-2=198") as their result. Across the cached sources this removes the 2 false findings it caused (eric-ej1112852) and adds none.

## 2026-11-01 — evidence headings take the surname from the source record

The extraction model copies author names as an article's front page prints them ("Mohammad Mahmoud
Talal Mohaidat. (2018)"), and ingest takes everything before the citation's first comma as the
`### Author Year` heading, so ERIC claims carried headings like "Sabainah Oyebola Akinoso 2015". The
load-bearing judge flagged some as wrong citations, and agents corrected them by hand at most holds
(12 and 13 load-bearing items at j-screric-6 and -7, most with a name fix).

`ingest_extractions.py` now reads the batch manifest (`eval/corpus/manifest_<run-id>.json`), whose
records give authors as "Last, First", and writes the heading as "Surname", "Surname and Other" or
"Surname et al." when the citation's lead author is the full-name form of the record's first author and
the citation names the article itself (most of its title's words, or a year within one). A citation of
any other study, a lead already in surname form, and a record whose author list does not pair as Last,
First are left as they were. Tested on the extraction records of j-screric-1 to -7: 1,210 of 2,969
headings change, all full name to surname; a random sample of 15 was correct throughout.

Not done: the citation line and frontmatter `author:` still carry the printed names, and the 405+
existing malformed headings need their own pass (it changes anchors other pages link to).

## 2026-11-01 — two checks that raised false or avoidable triage items

**The ANOVA-row parser dropped APA decimals.** `stat_checks.anova_rows` matched numbers with a leading
digit only, so in a table printed `33.108 .000 .398` the last number it saw was F, reported as
"eta squared > 1". Every high-severity source-validity hold in j-screric-1 and -2 (three sources) was this.
Fixed to read `.398`; across the 9,686 cached sources the fix removes 10 such findings and adds none.

**Near-duplicate pages were judged before the step that writes most of them.** `run_scrape_batch.py`
ran `judge_duplicates.py` before `settle_candidates.py --apply`, which writes the batch's new design and
product pages, so the pairs those pages formed were left for triage (2 of the first 3 ERIC batches, every
pair a design or product). The judging step now runs right after settling. Same judge, same outcomes;
no step added or removed.

## 2026-11-01 — a batch that failed at ingest was committed as finished; three fixes

- **What happened.** j-scrsyn-8's ingest wrote `vp-passive-vs-active-comparison`, already an alias
  of `vp-passive-versus-active-comparison` from an earlier merge. `build_wiki_index.py` refused a slug
  resolving two ways, as it should, so ingest exited 1 at its last step and nothing after ingest ran:
  no banners, sort, research-practice removal, linking, merging, coding, judging or validity checks.
  The sweep driver did not read the exit and committed the 522 half-processed pages.
- **Ingest now skips a slug that is another page's alias** (`ingest_extractions.retired_slug_owner`,
  from `wiki-index.json`'s resolve map), so the collision cannot recur.
- **`run_scrape_batch.py --post-only`** runs exactly a batch's steps after ingest, with no regeneration
  and no second manifest entry; **`--verified`** continues past the citation-edit gate once its flagged
  edits are checked. They replace two hand-kept recovery scripts that had drifted and skipped every
  step added since they were written (the sort, the removal, merges, validity checks, currency).
- **Repair:** the duplicate folded into its survivor; the batch's pages untracked again (no rewrite of
  pushed history) and finished with `--post-only --verified`, which removed 62 research-practice claims
  and ran every check. Triage: 7 load-bearing entries, one of which had its finding backwards (the
  control group declined, not the practice group), so three pages' `[-W]` markers became `[+W]`; two
  merged Kononowicz entries had leaked out of a nested HTML comment; two research-method pages folded.

## 2026-10-31 — batches drop agreed research-practice claims themselves, before the expensive steps

- **What triage did by hand, the batch now does.** Every synthesis batch left its research-practice
  claims (both sort models agreeing, the 2026-10-16 rule) for the triage hold: 224, 62, 53 and 50 in
  four batches, up to 45% of a batch's new claims, each already linked, merged, coded and judged.
  `scripts/remove_research_practice.py` removes them (through `remove_pages.py`, which repairs the
  pages that linked to them) and makes log.md links to them plain text; `run_scrape_batch.py` now
  sorts right after ingest and runs it before linking. The rule is unchanged: a disputed sort stays.
- **Tested on real data first.** It made j-scrsyn-6's own removal at its triage hold: exactly the
  50 claims the hold listed, 172 links on 134 pages, 50 log.md links, nothing agreed left behind.
  Its list is computed as the triage list is. Every later `--new` step finds claims from the working
  tree or skips missing files, so removing them early cannot leave a step reading a deleted page.
- **One study-validity finding settled at the same hold:** Chen et al. (2024)'s PBL trial measured
  problem-solving, self-directed learning, communication and critical thinking by questionnaire, so
  both claims resting on it now say students rated themselves higher, not that they scored higher.

## 2026-10-31 — the ingest's citation gate re-read the whole wiki for every page it wrote

- **Found by profiling, not guessing.** j-scrsyn-3's `ingest_extractions.py` ran 105 minutes at 99% CPU.
  Stack samples (`py-spy dump`, a dozen, seconds apart) put nearly all of it in
  `check_citations.load_all_citations`, which `enrich.verify_page_citations` calls four times for every
  page written, each call reading and regex-parsing all ~50,000 content pages.
- **`load_all_citations` now caches each page's parsed citations**, keyed on the file's mtime, size and
  inode, and re-reads only pages that changed; it lists folders with `os.scandir`. It still reflects the
  files as they are on every call, and returns fresh dicts so a caller's edits cannot reach the next
  caller. Tested against the old function on the live tree (85,391 citations, 7,309 keys), after a
  caller mutates the result, and after a page is edited, added and removed: identical. Per written page
  the gate went from 15–18 s to 2 s; no check was removed or weakened.
- **The sweep's restarts were idle reclamation**, about an hour after the session's keep-alive ran out
  (15 of 22 resumes since 2026-10-26 came 60–75 minutes after the session went quiet). The check-in now
  replaces the keep-alive every hour; j-scrsyn-3 was the first batch since 2026-10-30 with no restart
  (3.4 h, against 5.5 h for j-scrsyn-2 with two). A bare `git fetch origin` pulled every remote branch
  into a 5.8 GB pack and left 4 GB of disk: fetch named branches only, as the session rules say.
- **224 of j-scrsyn-3's 493 new claims were research practice** (publication bias, heterogeneity,
  study counts in a review), removed on both sort models' agreement under the 2026-10-16 rule.

## 2026-10-30 — journal sweep complete; post-sweep health pass

- **The sweep is done.** 15 journal queues, batches of 80, ending with Computers & Education (j-ce-1 to
  j-ce-12, 702 entries, many paywalled: j-ce-9 fetched 14 of 80). Each batch merged on green `validate`.
- **9,862 claims had never been sorted.** `run_scrape_batch.py` ran no sort at all, so the research-practice
  removal rule (maintainer, 2026-10-16) and `add_currency.py`'s recheck years only reached claims sorted by hand.
  All 34,610 were sorted (`sort_claims.py --all`, $11.11). **642** settled research-practice claims were removed
  (`remove_pages.py`, 1,849 links on 1,355 pages; `log.md` links became plain text), and 1,384+ context claims
  gained a `recheck_by`. The sort is now a standing batch step, before the currency step. 6,250 claims stay
  disputed (the two models disagree), and disputed claims are kept.
- **13 study tables had stopped rendering**: their specs named claims since merged into others. The specs were
  repointed, and `synthesize_claim.resolve()` now follows `wiki-index.json` aliases, so a merge no longer breaks
  a table.
- **Citations.** Three author-year conflicts were distinct works, recorded in `eval/citations/distinct-works.ndjson`:
  Morris (2025) x2, Kohs (1917) Parts II and IV, Winch (1913) Parts I and II. Evans (1955): every page dropped "on"
  from the title, which blocked the DOI fill; corrected and 10.1037/h0042123 added to two pages. Three DOIs pointed at
  the wrong record: Pyc & Rawson (2007) now carries 10.3758/BF03192925 (19 pages); Sussman et al. (2022, LPI) and
  Chen et al. (2026, arXiv) carried a variant title of their own registered record (all authors, year and publisher
  match) and now carry the registry title.
- **Links.** `link_pages.py --unlinked --verify --apply`: 275 pages outside the main component linked (108 related,
  56 verified evidence links, 10 applies).
- **Left open:** 445 load-bearing claims not checkable (no abstract or DOI) and 259 the abstract could not settle;
  98% of claims still rest on one study.

## 2026-10-30 — lost minus signs: PDF text that read negative statistics as positive

- **Found by** the load-bearing judge on Cebollero-Salinas et al. (2022), batch j-ce-3: four claims gave its
  correlations and SEM betas as positive. Every minus sign in the extracted text was a NUL byte, so "r = −0.33"
  had become "r = \0 0.33", and the model writing the claims read it as 0.33. Maintainer approved a fix and an
  audit (2026-10-29).
- **Two encodings.** pypdf returns a NUL where a font maps the minus to no character (96 cached sources, 3,615
  signs), and "¡" where it maps it to that glyph (28 sources, 521 signs). `fetch_article._extract_pdf_text` now
  turns a lone NUL or "¡" before a number into "-". **A NUL is not always a minus**: one in a run, or beside
  another control character, is something else (Kendeou et al. 2007 encodes "=" as \x15 between NULs; a
  download stamp pads an IP address with NULs). The first version of the rule put three false minus signs into
  Kendeou's cache before an agent caught it, so the rule excludes both. A NUL inside a word is a lost ligature
  (fi, ffi) and is left alone. The cache (ignored, local) was repaired the same way; five "¡" right after a
  letter were left, since what they are cannot be told.
- **The audit was targeted, not a reread.** A claim was flagged only where it prints, without a minus, a number
  its own source prints with a restored one: 123 claims from 49 NUL sources and 16 from the "¡" sources (10 of
  them already on the first list). Four agents checked each against the repaired text.
- **Result: 42 claims corrected, none reversed in direction.** 13, 19 and 8 from the three NUL lists and 2 more
  in the j-ce-4 load-bearing triage; the "¡" list needed none. In every corrected claim the words ("lower",
  "negative", "decreased") were already right and only the printed number had lost its sign, so no marker
  changed polarity. Four retitles printed signed d values or softened a null result. Each corrected entry says
  "Signs restored: the PDF's extracted text had lost its minus signs." The re-judge found five unrelated faults
  on the corrected pages (an "omnibus" mislabel, a sample attributed to the whole review, a regression stated
  backwards, two pooled figures), fixed and passing.
- **Why direction survived when numbers did not**: the model reads the authors' prose for direction and copies
  numbers from tables and parentheses, where the lost sign sits. The risk is a reader comparing two printed
  values, not a reversed claim.

## 2026-10-25 — can the sources be believed? Source-validity checks, an audit, and a public checks page

- **Prompted by** O'Neill (2026, preprint), an audit of 14 AI-in-education meta-analyses that found 61% of
  the primary studies it vetted unsound or misaligned. The maintainer asked for the lessons to be applied to
  the primary research the wiki ingests, not only to meta-analyses, for an audit, and for a public page on
  how claims are validated ("transparency is key, especially if we want people to trust it").
- **The worst case was here.** Alneyadi & Wardat (2023, 2024) gave ten claims and a strategy page; the 2024
  ANOVA table prints a partial eta squared of 1.374 and mean squares that are not SS/df, and both papers cite
  "ChatGPT" studies dated 2017-2020. Confirmed against the papers' own text and removed (maintainer approved).
  The load-bearing judge had passed them: it checks that a page says what its source says, not that the
  source can be believed.
- **`check_source_validity.py`** (with `stat_checks.py`) reads 6,251 cached sources. Tuned on the whole
  cache from 196 flagged sources to 46 (4 high), by excluding scientific-notation p values, R squared as a
  percentage, running heads, ROUGE scores, one-tailed tests, reversed F degrees of freedom and N printed in
  the df slot. Of the 4 high: the two Alneyadi papers, Blackburne et al. 2014 (correlations of 2.07-2.66,
  nothing left resting on them) and one false alarm. Reference-DOI resolution over 610 AI-era sources is
  **review-level only**: extracted text breaks DOIs across lines and puts another reference beside a DOI, so
  most findings are layout.
- **Retractions**: all 7,156 cited DOIs looked up on Crossref (Retraction Watch data). Three retracted
  works were cited: Ariely & Wertenbroch 2002 (retracted 2026-09-02, time-boxing), Liu et al. 2020
  (game-based learning) and a 2019 multimedia meta-analysis whose page already discusses its retraction.
  `retracted.ndjson` is the ratchet lint reads; lookups older than 90 days are made again.
- **Invented DOIs**: 371 cited DOIs were registered nowhere and 404 at doi.org. `repair_dead_dois.py`
  replaced 25 with the DOI whose title, first author and year Crossref confirms (find_missing_dois rules)
  and removed 346 with their markers, almost all inline links on older strategy and element pages. Two
  traps found before applying: old SICI DOIs contain `<...>` (the pattern cut them), and a dead DOI can be
  the prefix of a live one (10.1001/jama.2013.2820 / ...282057); every match now ends where the DOI ends.
  Twelve claims lost their only DOI: five (Park & Park 2013) were removed under the no-DOI rule; seven were
  removed and restored the same hour, because the paper (Giacaman et al. 2026) is on DataCite under its arXiv
  DOI. The repair now tries an arXiv source's DataCite DOI first.
- **`judge_study_validity.py`** read 1,334 causal entries on AI claims ($5.42 first judge). The first judge
  alone flagged 42%; a second model from another provider (deepseek-v4-pro, about $9) agreed on 258, so the
  first judge alone overstated by half and only agreement counts. Agreed: unit of analysis 107, bundled
  intervention 94, no or contaminated comparison 71, self-report outcome behind a learning claim 6, design
  overstated 2. The 8 that misstate the page were rewritten by hand (four claims retitled to what was
  measured, Cheng 2026 recoded q2 and retitled, Thomas 2026 recoded q1 theoretical with the original study
  named); the rest are stated on 228 claims as a generated `> **Design limits** ·` header line.
- **`checks.md`** ("How Claims Are Checked", About menu) is generated from committed records only: each
  check, what it catches, what it cannot, and its coverage, with health at a glance. It says plainly that no
  page has been reviewed by a person.
- **Then on every causal claim** (maintainer, same day): 7,585 entries with a text (471 have none), $22 first
  judge, $34 second. Both agreed on 776 entries read from full text. 14 rewritten (self-report outcomes
  behind skill claims, designs called randomised that were not); 684 claims carry a Design limits line.
  **From an abstract only the outcome check counts**: 10 of the 13 "design overstated" findings were
  abstract-only, on randomised studies (Karpicke & Blunt 2011, Ramani & Siegler 2008, Cepeda et al. 2008)
  whose abstracts do not mention randomisation; both judges read silence as absence. Four earlier lines
  from abstracts were withdrawn.
- **Not done (AI pass)**: the first pass covered AI claims only. The review-level statistics findings (42 sources) and reference-DOI findings
  (202 sources) are listed, not worked.

## 2026-10-24 (later) — claims say how current they are

- **Prompted by the wiki's first outside feedback**: an agent quoting a learning-design claim with no owner
  and no review date presents it as settled. The commenter proposed an expiry date; the maintainer agreed
  agents need to know how stale a claim is, but "there is no expiry for research". So nothing expires.
- **`scripts/add_currency.py`** gives each claim three frontmatter fields and a `> **Currency** ·` header
  line under the evidence line: the newest study's year (`newest_evidence`), the date the load-bearing
  judge last found every entry faithful to its source (`source_checked`), and, only for the kinds whose
  findings age quickly (tool and model accuracy, local and general context), a `recheck_by` year: the
  newest study plus 3, 3 or 5 years. The line also says no person has reviewed the page, which was true of
  every page and visible only in the collapsed metadata panel.
- **At the first run**: 26,982 claims. 4,852 have every entry checked against its source, 124 some; 677
  rest on nothing newer than the 1920s (mostly this sweep's early *JEP* volumes); 5,711 carry a recheck
  year and 2,571 of those are already past it.
- **Agents see it where they read.** `wiki-index.json` carries the three fields (additive); the MCP
  server's search and fetch results return `currency` with `overdue` derived, and its instructions say
  what to do: still use the claim, state its age and whether it was checked, do not present it as
  settled, prefer a newer claim on the same question.
- **Not `verified:`.** Recording the judge as machine-confirmed `verified:` entries was considered and
  dropped: `dump_frontmatter` cannot write a list of mappings, so the next rewrite of a page would have
  corrupted it, and `verified` answers whether someone confirmed the page, not when its sources were last
  compared. The trust tier is unchanged.
- **Runs in every batch** after the judge, then the indexes. `--overdue` lists the claims past due; feeding
  them to the synthesis search (`find_page_syntheses.py`, `chase_citations.py`) is the next step.

## 2026-10-24 — evidence cells sharded by claim-slug prefix

- **`eval/runs/evidence-axes/cells.ndjson` split into `cells/<prefix>.ndjson`**, one shard per first two
  characters of the claim slug: 25,806 records in 509 shards, the largest 2.4 MB (`co`). The single file was
  53 MB and grew about 0.15 MB a batch; GitHub warns at 50 MB and refuses 100 MB. The maintainer asked for
  whatever is "easiest to search and maintain as it grows".
- **Shards, not gzip.** Git cannot delta a compressed file, so every batch would have added a whole new
  ~20 MB blob to history, and it could not be grepped or diffed. A shard is plain NDJSON, a claim's records
  are always in one predictable file, and a batch rewrites only the shards of the claims it coded. Room for
  about forty times the current corpus before any shard nears the 50 MB warning.
- **`scripts/evidence_cells.py`** is the one reader and writer (`read`, `keys`, `append`, `write`,
  `--migrate`, `--stats`); `code_evidence_axes.py` and `render_evidence_map.py` go through it. It still reads
  a legacy single-file run, and `write` retires one. Verified: `render_evidence_map.load_cells()` returns an
  identical result before and after the split (21,599 claims, 53,901 cells), and `--migrate` refuses to
  finish if any record differs.

## 2026-10-21 — misfiled products and research methods; title variants

- **31 review corpora removed from `products/`.** Batches had filed a review's or meta-analysis's set of
  included studies as a product ("PRISMA-guided corpus of 33 studies…", "Meta-analytic dataset of 38 RAE
  studies…"). A product is something others adopt or use; a review's study list is not, and its findings
  are already claims. Removed with `remove_pages.py` (log in `eval/removed/pages.ndjson`). Kept: named
  datasets others reuse (annotated corpora, benchmarks, a de-identified student-report dataset, the
  PRISMA-LLM checklist).
- **`research-methods/design-based-research-dbr` folded into `processes/design-based-research`**
  (`merge_pages.py`, `moved_from` recorded). The cause was the batch prompt: `settle_candidates.py`
  listed design-based research as an example research method, against the maintainer's 2026-10-20
  ruling. Both prompt passages now say it is a process, and that a review's study set is "drop".
- **`lint.py --type misfiled_kind`** fails on either misfiling, so a batch that brings one back stops
  for triage (lint is in the batch guard).
- **Four "invented title" citations were variants, not inventions**: each title matches Crossref. They
  were aligned to the form that matches the DOI: Meyer et al. (2026) to the NBER working paper its DOI
  names (17 citations had called it EdWorkingPaper 22-564 under the NBER DOI); Ritter et al. (2007)
  without the repeated year; Carver-Thomas (2018) with its place of publication; Li et al. (2023) to the
  published *Educational Psychology Review* article (Crossref author order Li, Peng, Ma, Ding, Zhao),
  noting the preprint it was read from. The batch guard now holds on a nonzero invented-title count.

## 2026-10-20 (later) — open items cleared before the sweep resumes; batches now clean up after themselves

- **Batches clean up after themselves** (`run_scrape_batch.py`; CLAUDE.md "Every batch cleans up after
  itself"): new claims linked into concept pages (verified), claim pairs merged on two-model agreement,
  new title pairs judged, inline citations linked, study tables re-rendered, every load-bearing claim
  judged. The sweep's guard also holds on unmarked citations, unsupported `i` codes and unjudged
  collisions (`journals/health_attention.py`, scratchpad).
- **Decisions are committed, so counts mean open work**: duplicate verdicts moved to `eval/duplicates/`;
  `find_title_duplicates.py` lists only unjudged pairs (554 → 0: 549 were already judged different, 5
  judged now); the 66 cross-folder collisions settled this morning are recorded; verified distinct works
  go in `eval/citations/distinct-works.ndjson` (citation conflicts 22 → 0).
- **Citations**: Xenidou-Dervou collision, Glenberg title, fabricated Mayer & Fiorella / Breakstone /
  Owen references replaced or commented out, Wineburg & McGrew corrected, DL2F's journal DOI replaced by
  its ERIC record. `check_citations.py` reads full citation lines and skips commented-out citations. Four
  "title" flags remain that differ only after the title (venue strings, place, pages).
- **Load-bearing**: `check_load_bearing.py` now judges against an open-access full text where one exists
  (199 found); abstract-unsettled 507 → 249. The 145 failures it surfaced were triaged against the
  sources (most fixed, some dismissed); 40 claims retitled, link text updated. Dismissed entries now
  count as checked in the health report.
- **Isolated pages** 210 → 53: 29 linked by the verified linker, 128 by hand; 53 flagged for the
  maintainer (duplicates to fold, research practice, out of scope, near-empty).
- **No copy of the wiki index exists outside this repo** (checked in the Lazuli app and the design-spec
  repo); CLAUDE.md corrected.

## 2026-10-20 — overnight fix pass: claim merging, duplicates, markers, load-bearing triage, retired names

- **Paper VI**: six claims realigned with the paper; slug renamed to
  `human-graders-agree-less-than-single-grade-ground-truth-implies` (old slug kept as an alias).
- **TODOs, drafts, evidence-less claims**: the remaining TODOs and the one draft fixed. Six claims that
  looked evidence-less had frontmatter broken by an unquoted `: ` or a control character. They were
  repaired, and `lint.py --type page_text` now catches both.
- **Evidence markers**: 245 added by reading each citing page (257 → 14 unmarked).
- **Duplicates**: 7 strategy folds; 87 cross-folder collisions judged (9 folded, 78 kept as different objects);
  134 isolated pages linked with verification. Related Claims written across the claims corpus from the
  wiki-wide `link_claims.py` pass (12 decision files, ~16,600 pages). The two-model merge judge ran on
  206 new pairs; 6 folded.
- **Load-bearing**: two triage rounds against the sources. Round 1: 144 failures, 126 fixed, 18 dismissed.
  Round 2: ~150 entries across six batches, most fixed, the rest dismissed as judge-wrong or
  registry-wrong. A wrong DOI (10.18289/oef.2015.002) was removed from four claims. `i` codes were recoded
  where the source prints, or does not print, an effect size.
- **Inline citations**: `link_inline_citations.py` linked 626 author-year citations to their work where
  the page, a cited claim, or a unique wiki-wide key settles it. 813 are left with no source and are listed,
  not guessed.
- **Design-based research** moved to `processes/` (maintainer): `research-methods/` is secondary.
- **Retired names across kinds**: `moved_from: [kind/slug]` plus a `moved` map in `wiki-index.json`
  (additive). `merge_pages.py` writes it; 1,570 retired ids
  backfilled.
- **Study tables** re-rendered for all 455 synthesis specs after the merges.

## 2026-10-19 — open-access journal sweep, orphan-claim linking, two re-read waves

- **Journal sweep** (`source_lists.py --list journal --issn`, OpenAlex with a Crossref + Unpaywall fallback when
  its daily budget runs out; repository copies preferred, `tandfonline.com` skipped as blocking): JLS 17 sources,
  Cognition and Instruction 10, IJCSCL 170, Instructional Science 242, Metacognition and Learning 125, Educational
  Psychology Review batch 1; 564+ sources, about 2,750 claims. Paused after `j-epr-1`; queues for EPR onward
  (RER, Educational Psychologist, L&I, JEP, npj SoL, IJAIED, ERR, ETR&D, C&E) are built and waiting on the
  maintainer. Two wrong-document ingests (a HAL copy of a different Sandoval paper; McCardle's thesis served as
  McCardle & Hadwin 2015) were caught and their pages removed; a DOI added to thesis-based claims was withdrawn.
- **Orphan-claim linking** (`link_pages.py --orphan-claims --verify --apply`, one model proposes, a second
  checks, about a quarter kept): 3,259 links over ~3,700 page changes, PRs #287–#290. Claims cited by a non-claim
  page: sweep claims 1,031 → 2,088 of 2,756; all claims 14,039 → 16,436 of 22,201; cited by a principle,
  pattern, element, strategy or theory 8,170 → 10,535.
- **The linker writes into a page's `## Claims` list, not its "Further evidence" section**, so
  `upgrade_worklist.py --step reread` does not see most of what it adds, and it counts annotated bullets as
  unread. The second wave was picked by counting bullets the linker added per page (`git diff`), ≥10.
- **Re-reads**: wave 1, 42 canonical pages (Further evidence); wave 2, 29 pages (the linker's additions), each
  passing `check_design_page.py`. Corrections worth knowing: modality's VR row (printed text beat narration in
  one VR study); productive failure's "short sessions reverse the benefit" rested on p = .055; game-based
  learning and digital learning each claimed "no claim tests X" while three meta-analyses / Triona & Klahr 2003
  were attached; spaced-learning's quiz row cited spaced-vs-massed retrieval as recall-over-rereading;
  simulations and games now expect an advantage over passive or no instruction only (Sitzmann 2011: d = −.19
  against active methods). One finding runs against a default: full complexity beat gradual build-up two days
  later (Zeitlhofer 2026), so cognitive-load-management now defers intrinsic load only for tasks learners cannot
  yet coordinate.
- **`lint.py` fix**: `check_broken_links` tested `page.md#section` destinations as files; it now strips the
  fragment (`check_dead_anchors` owns it).
- **Re-read commits must rebuild `reverse-index.json`**: they change which claims a page cites; CI caught one
  that did not.
- **Open**: the fragment step (59 non-canonical pages to fold) is not started; duplicate claim pairs flagged in
  passing (multiple-choice lure-feedback pair, two interleaving pairs); Ramírez Ruiz 2018 and Walkington 2013
  have no claim pages.

## 2026-10-17 (later) — existing pages enriched for competency-based online programmes

- `patterns/competency-based-learning`: 18 to 63 claims; 11 situation rows (self-paced online with mentors, health
  professions, teacher education, IT certification, business, AI tutors toward a competency check, AI role-play, AI
  scoring, attempt limits, mixed preparation, prior experience). Gaps stated: no whole-programme comparison with
  time-based study, nothing on credit for prior learning, no AI tested inside a competency-based programme, business
  barely covered.
- `principles/simulations-immersive-virtual-environments`: a virtual, remote and online laboratories subsection
  (stand in, supplement or keep hands-on, by outcome; who guides an online lab; AI lab assistants; safety and access;
  a labelled default) and 8 situation rows. The wiki has no claim on remote labs, home kits or sandboxes.
- `patterns/case-based-learning`: Kononowicz 2019 virtual-patient claims, Chernikova 2020 case-relevant moderators,
  online and AI-run case work, 8 situation rows. Online case evidence is correlational; business and technology
  cases are untested in the wiki.
- `elements/simulation.md` looked duplicated; its second copy is already inside a `<!-- merged -->` comment.

## 2026-10-17 — three patterns for competency-based online programmes; newpat-1

- **New patterns** (for a competency-based online university using cases, simulations and labs with mentors,
  wanting AI tutoring and role-play): `ai-tutoring`, `practice-with-simulated-people` (grain size unit) and
  `mentor-support-in-self-paced-online-learning`, all canonical and in the conditional-model format, each passing
  `check_design_page.py`. Each stays general; the client's setting is a set of situation rows, not a pattern
  (maintainer, 2026-09-30). The two AI pages draw on pedagogical agents, teachable agents and CSCL scripts
  (maintainer: "be sure to reference pedagogical agents, teachable agents and the cscl literature"). Claims were
  linked by two models (`all-links.ndjson` in the session scratchpad); 4 and 7 proposed links were dropped as
  off-topic.
- **Gaps the pages state** (in the wiki): no causal study of mentor support inside a competency-based programme;
  no study of when to hand a learner from AI help to a person; no whole-course or delayed outcome for an LLM tutor;
  no comparison of an LLM role-play partner with a human standardized patient on an outside-rated performance; no
  claim for the main effect of collaboration scripts, the protégé effect or Betty's Brain. Eight named syntheses
  for the last are queued (`eval/runs/queues/newpat-2.ndjson`, each checked on Crossref).
- **newpat-1** (syntheses for the three pages plus newly synced Zotero PDFs): 23 of 30 ingested. Kononowicz 2019
  arrived twice, once under its preprint DOI (`10.2196/preprints.14676`); five duplicate claims were folded and
  the preprint entry kept in a `<!-- merged -->` comment. The load-bearing judge failed an Abdelghani 2026 entry
  by reading the abstract's per-student finding as contradicting the cohort slope; the full text states both
  slopes verbatim, so it was dismissed as judge-wrong. Two research-practice claims removed.
- **newpat-2** (eight named syntheses on CSCL scripts, pedagogical agents and teachable agents): four had an open
  copy and were ingested (Vogel et al. 2016, Radkowitsch et al. 2020, Castro-Alonso et al. 2021, Biswas et al. 2016
  on Betty's Brain); Chen 2018, Jeong 2019, Chase 2009 (the protégé effect) and Schroeder 2013 are paywalled and left
  out. The script main effects (domain learning d = 0.20 / g = 0.24; collaboration skills d = 0.95 / g = 0.72), the
  agent meta-analysis (g+ = 0.20) and the Betty's Brain classroom findings were added to `ai-tutoring` and
  `practice-with-simulated-people`. The load-bearing check failed 17 entries the new pages cite: 13 pages fixed
  (overstated titles retitled, `i` codes without a printed effect set to `i?`, review-vs-primary wording), 4
  dismissed as judge-wrong after checking the full text.

## 2026-10-16 (later) — the Learner Variability Navigator, Breit et al. 2025, fix pass, hq-wave-1

- **Learner Variability Navigator** (Digital Promise, CC BY-NC 4.0): 368 factors in 10 models. 39 factors had no
  learner-variable page and now have one, written in the wiki's own words from the factor summaries across models,
  with the Navigator's measures, its factor connections as related variables, and the Navigator under Key Sources.
  `link_learner_variables.py` then linked 987 claims into them. The Navigator's "Math Mindset" describes
  self-efficacy and self-concept, so its connections point at `self-efficacy`, not `mindset`. Its reference lists
  (about 4,200 distinct works) were matched on Crossref by title, first author and year (3,407 matched; the 792
  unmatched carry no DOI); 1,220 have an open copy, and a title screen kept 960 that bear on learning
  (`eval/runs/queues/lvn-screened.ndjson`, ignored). Learning Commons' knowledge graph lists the Navigator but does
  not publish it yet.
- **Breit, Schneider & Preckel 2025** (systematic review of 30 meta-analyses of learner characteristics and
  mathematics achievement): 15 claims, one per characteristic, worded as correlations; nine further learner
  variables (spatial ability, number sense, academic self-concept, achievement goals, achievement emotions,
  personality traits, need for cognition, creativity, emotional intelligence); a *How strongly it relates to
  achievement* section on 18 variable pages.
- **Fix pass**: eight agents worked through the batch reports (wrong link targets, off-topic citations,
  overstated titles, unsupported i codes, DOIs). 18 duplicate claim pairs with an obvious survivor were folded;
  pairs whose titles disagree were left for the maintainer. 714 evidence markers above `strength_cap` were
  lowered (a header counting "sources" rather than "studies" had read as no evidence; corrected before applying).
- **hq-wave-1** (citation chase plus LVP-strategy citations): 62 of 107 fetched, 57 ingested. Two fetches from
  the old cache were other documents under a generic title (Zimmerman 1990 a Spanish thesis, Andrade 2009 a
  TESL Journal piece); their 13 pages were removed, and `fetch_article.matches_author` now requires the first
  author's surname in the opening, applied to cached texts too (refuses exactly those two of 62). The ingest
  citation parser read only "(2021)"; Chicago, dated APA and IEEE citations had fallen back to extraction anchors
  as headings ("formative-dk-1") on 14 pages, now repaired. The harness hung an hour on one judge request after
  generation; a `--resume` rerun finished it.
- **lvn-wave-1** (the first 250 of 960 screened Navigator references): 102 fetched, 101 ingested, no wrong
  documents. 90 failures were PMC pages: most are NIH author manuscripts, which the PMC Article Datasets on AWS
  publish under `license_code: TDM`; `fetch_article` now accepts those as well as the open-access subset (66 of 80
  sampled PMC rows). The maintainer's Zotero library (read through its API, key held outside the repo) gave 131
  synced PDFs the wiki did not cite, queued as `eval/runs/queues/zotero-library.ndjson`; Zotero's Find Available PDF
  found 5 of 113 paywalled articles, so without institutional access those are left out (maintainer).
- **Maintainer decisions**: the Navigator's Core Academic Literacies is general achievement across subjects and sits
  on `prior-knowledge`, not `academic-and-critical-literacy`; an astronaut sleep-deprivation study is unlinked from
  `sleep` and `physical-wellbeing` as too remote from learning.
- **zotero-1** (the maintainer's Zotero library, read through its API): 118 of 131 synced PDFs the wiki did not
  cite were ingested (13 failed validation), about 430 claims and 42 strategies. Two PDFs filed as chapters were whole
  edited books (Gaskins 2007 in Meltzer's *Executive Function in Education*; Gee 2025 in Sireci et al.'s assessment
  handbook); the extraction drew on the opening chapters and credited the editors, so their 7 pages were removed. A
  chapter queued from a book-length PDF is the gap the title and author checks do not close.
- **Research-practice claims removed** (maintainer: "we don't need research methods studies that don't directly
  impact design decisions"): `sort_claims.py --all` sorted every claim with two models; the 401 both filed as
  research practice (trial design, Bayesian analysis, sample-size formulas, bibliometric counts, reliability
  statistics) were removed with every link to them (2,700 links on about 1,000 pages). 2,100 disputed sorts stay.
- **lvn-wave-2**: 149 of 250 fetched (102 in wave 1; the PMC manuscript route), 132 ingested. The ingest
  citation parser now reads Harvard style ("Swords, L, ... 2011, 'Title'"); 14 claim pages whose headings had
  fallen back to extraction anchors (`ev-background`) were repaired, some from earlier batches.
- **Thin research-method pages** (maintainer: fold them): 244 of 492 cite one claim or none. Two models (a third
  settling disagreements) proposed a parent for 103, but a strict check, two models reading both pages in full
  and asking whether the thin page is the same method or a variant, passed only 16, which were folded
  (`merge_pages.py research-methods`). Most thin pages are one paper's own coding scheme, taxonomy or evaluation
  rubric with nothing general to fold into. The 138 that cite no claim were removed (maintainer, 2026-10-17);
  the 90 that rest on a claim stay. `research-methods/` went from 492 pages to 340.
- **lvn-wave-3**: 163 of 250 fetched, 140 ingested, no wrong documents; Moores et al. 2011's DOI added after a
  Crossref check. A second sort of the 1,614 unsorted claims (waves 2–3 and the Zotero batch) found 36 more
  research-practice claims, removed under the standing rule.
- **lvn-wave-4** (the last 201 screened Navigator references): 130 fetched, 121 ingested, no wrong documents;
  DOIs for Hall et al. 2012 and Howe & Zachariou added after a Crossref check. 4 research-practice claims removed.
  Across the four waves the Navigator's references added 494 articles.

## 2026-10-16 — citation chase, no drafts, duplicate folds, twelve learner variables, study tables for 249 pages

- **Citation chase** (`chase_citations.py`): works cited by two or more of the wiki's strongest studies. 134 were
  extracted; 83 pages were removed again: a retracted article ("RETRACTED ARTICLE: The effect of ChatGPT on
  students' learning performance..."), methods papers (P-curves, SEM validity, crowdsourcing platforms),
  prejudice-reduction studies, and seven fetches whose open-copy fallback returned another document (a GPT
  preprint, 2007 NAEP results, two Spanish theses). Guards: `fetch_article.matches_title` refuses a web or
  open-access document whose opening lacks most of its queued title's words (6 of the 7 caught, none of 127 good
  ones refused); the chase drops retracted works and more of the methods literature; `--open-only` queues only
  works with a legal open copy (Unpaywall), since the first run lost 369 of 500 to paywalls. A second queue of
  258 open works (19 syntheses, 12 trials) is in `eval/runs/queues/citation-chase-oa.ndjson`.
- **No drafts** (maintainer: "we've moved past that stage"): 24,380 pages promoted to `review`; new pages are
  written as `review`. Lint's DOI check now covers every claim: 22 failures, of which two got Crossref-confirmed
  DOIs, one an LPI URL, five uncited claims were removed and four principle-cited ones keep their
  `> **Evidence quality** ·` line, which lint now accepts as a stated gap.
- **Duplicates:** two models agreed on 53 page folds (10 strategies, 17 products, 14 elements, 11 theories, 1
  research method) and 12 claim merges; `judge_claim_merges.py --titles` adds title near-duplicates. Slugs in
  several folders (71) were left: they are mostly different objects of different kinds.
- **Learner variables:** 12 new pages (race and ethnicity, English-learner status, gender, age and
  developmental stage, self-efficacy, academic anxiety, interest, epistemic beliefs, mindset, learning-style
  preferences, general cognitive ability, executive function), 858 links to 811 claims.
- **Study tables:** 43 agents wrote specs for 249 canonical elements and theories, learner variables and
  unconverted principles and patterns (`eval/synthesis/`, now 456 specs); 501 general claims carry a table of
  the distinct studies behind them, and each page has `## The evidence by question`. Pages with no question
  reaching two studies got none (sentence starters, learning objectives, heritage-language listening, WIL
  talent framework, patient acceptability, self-controlled feedback, Mnemosyne logs).
- **Counting:** a study is now one study wherever it is cited with and without its DOI
  (`add_evidence_summary.study_groups`, 520 headers corrected) and in the tables
  (`synthesize_claim.study_key`/`author_year`).
- **Citations and links:** Kuhfeld et al. (2020) cited as the Educational Researcher article; nine Google Scholar
  links replaced with verified DOIs; 429 Examples bullets linked to the page they name.
- **For a cleanup pass** (the agents' reports, `specpass2/reports/` in the session scratch, not committed):
  mislabelled links whose text names a different claim; claims whose slug contradicts the title
  (`peer-assessment-structured-criteria-improve-learning`, `reflective-practice-evidence-mixed-...`); one study
  split into many claims (Tao 1997, Gousopoulos 2026, Reddy 2016); a few `i` codes without a printed d-family
  effect; datasets filed as elements (Mnemosyne logs, CoMTA/MathDial) that belong in products.

## 2026-10-15 — load-bearing failures triaged: 92 open to 1

The judge's report after the synthesis batch listed 92 failing entries on 84 load-bearing claims. Ten agents read
each against the source text (full text where it existed; several fetched open copies from PMC, ERIC and
publisher sites) and fixed the page or dismissed the finding (`eval/load-bearing/reviewed.ndjson`).

- **What was wrong on the pages:** counts and figures not in the source (Kulik 1990's 72 PSI / 36 LFM; MAP Growth
  CFI drops above 0.01 in 8 of 9 states that the prose called invariant; a blueprint figure reported only for
  maths applied to reading), causal wording on associations (Zell & Krizan 2014, Yang 2021's moderator, Cook
  2011's 405 single-group studies), "impact is null" where an effect size was printed (KIPP 0.29 and 0.19, now
  `i1`/`i0`; Voyager 0.28) or where none was, quotes from one work attributed to another (Wise & Kuhfeld 2020
  restored as its own entry), wrong author lists and years (Burgos 2021, Pollard 2025, Tangkiengsirisin 2026,
  Kraft 2018 "teacher coaching"), and titles stretched past one case or one study (19 retitles, 172 link texts).
- **What the judge got wrong:** OpenAlex truncating author lists, online-first years, abstracts with typos
  (Carter 2014's "Self-Before" for Self-Both, confirmed in the PMC full text), and ingested sources that differ
  from the version the judge was given (a working paper versus its journal article, a teacher edition versus the
  student edition).
- **Impact codes:** partial eta squared is not a d-family statistic, so the three Carter 2014 pages go to `i?`.
- **Left for the maintainer:** `reach-fewer-top-two-ratings-than-checklist` (the memo's date cannot be confirmed);
  the PAIR-C study (`pair-c-scaffolding-shows-mixed-evidence-for-emergent-phenomena-instruction`) needs its full
  text, which the publisher blocks, to settle whether "significantly improves" or the page's p = .059–.095
  stands; `prior-knowledge-needed-for-accurate-self-assessment` asserts necessity on two associational studies;
  kind doubts listed in the agents' reports (causal codes on one-group pre-post and interview studies, WWC
  reports coded `quant-synthesis` on one page and `review` on another).

## 2026-10-15 — quality over quantity: DOIs recovered, unsourced claims removed

The maintainer, seeing the state-of-the-evidence figures: "it's becoming clear how much chuff there is in Ed
research ... we really need to be strict on quality over quantity."

- **Synthesis search** (`find_page_syntheses.py`) on the 219 converted principles and patterns and the 238
  single-study claims cited by 4+ design pages: 1,339 works named, 1,088 confirmed on Crossref, 471 new, 94
  readable (the rest are paywalled; robots.txt and publisher blocks are respected). 89 ingested, 373 claims.
  The paywalled ones are ranked for manual download in the session notes; a PDF supplied by a person can be
  ingested directly.
- **Citation chasing** (`chase_citations.py`): the reference lists of the 295 strongest studies with a DOI
  (quantitative syntheses, `q4`, `q3` with a printed effect size) name 12,118 works; 1,230 are cited by two or
  more of them, are not in the wiki, and are not the meta-analysis methods literature. Leading venues: J.
  Educational Psychology, RER, Learning and Instruction, Educational Psychology Review.
- **DOI recovery**: 12,615 claims had no DOI on any evidence entry. Their 3,186 distinct citations were looked
  up: 591 arXiv preprints matched DataCite by title, 291 others matched Crossref on title, first author, year,
  form and venue (`find_missing_dois.decide`). 4,001 DOIs were written onto 3,997 claims.
- **Removal**: 2,845 claims still without a DOI, not resting on an evaluation report and not cited by a
  principle, pattern or 10+ design pages were removed (`remove_pages.py`, logged in `eval/removed/pages.ndjson`;
  8,446 links taken out). 5,005 rest on evaluation reports and stay. 802 are load-bearing and stay with an
  `Evidence quality` line under their banner.
- **Measured before the cut** (journal venue from Crossref for every study with a DOI): DOI-registered journal
  articles are 40% `q3`+ with 30% printing an effect size and 80% cited by a design page; studies with no DOI
  are 16%, 16% and 56%. Only 26% of studies had a DOI at all.
- Open: arXiv preprints now carry a DOI and so pass the rule, though they are the weakest channel (10% `q3`+);
  a second pass on preprints not cited by a design page is the next candidate. 23 load-bearing entries failed
  the judge in this batch's check and wait for triage.

## 2026-10-15 (overnight, part 3) — fragments folded into their canonical pages

- **153 fragment pages folded** (127 into principles, 26 into patterns) with `merge_pages.py`, each into the
  parent its triage row named, or the one `choose_fold_parent.py` chose (two models agreeing, or a third
  settling a disagreement). Every bullet the parent lacked joined it, every claim stays cited, the old body
  is kept in a `<!-- merged -->` block, and links were repointed.
- **Only pages on the fragment step were folded.** The chooser's decision file holds readings from earlier
  runs, and three of its pairs named pages converted earlier the same night (`patterns/self-directed-learning`,
  `patterns/emergent-curriculum`, `principles/learner-control-information-flow-with-on-demand-tools`). A first
  run folded them; it was discarded and rerun with pairs filtered against `upgrade_worklist.py --step fragment`.
  Filter the same way before any future fold run.
- 10 markers carried into converted parents above their claim's cap were lowered.
- **59 fragments are left for the maintainer**: neither model found a parent, or the third did not settle
  it. They stay on the fragment step:
  `patterns/evolving-technology-catalogue-for-adoption-survey`, `patterns/five-core-areas-classroom-technology-use`, `patterns/functional-approach-bics-to-calp-progression`, `patterns/goal-based-scenarios`, `patterns/grade-span-illustrative-objectives-pattern`, `patterns/ground-conversations-in-childrens-work`, `patterns/guided-practice-four-purposes`, `patterns/industrial-arts-pyramid-program-levels`, `patterns/iupui-epportfolio-taxonomy-four-attributes`, `patterns/level-differentiated-awareness-exploration-specialization`, `patterns/merrill-demonstration-application-integration-corollaries`, `patterns/process-oriented-guided-inquiry-learning-pogil`, `patterns/socratic-seminar`, `patterns/three-phase-dp-pp-practice-protocol`, `principles/accelerated-contextualized-basic-skills-cohorts`, `principles/assess-hll-nhll-listening-differences-first`, `principles/backward-design-goals-first-inquiry`, `principles/behavioral-science-coursework-human-side-enterprise`, `principles/career-education-through-industrial-arts`, `principles/common-language-talent-framework-wil-stakeholders`, `principles/complementary-delivery-modes-for-retrieval-tools`, `principles/comprehensible-input-communicative-reading-activities`, `principles/cross-university-collaboration-structural-administrative-reforms`, `principles/curriculum-embedded-teacher-led-sustained-pd`, `principles/easy-accurate-complete-access-motivates-retrieval-design`, `principles/eliminate-three-cueing-instruction`, `principles/establish-meaningful-communication-before-correction`, `principles/four-strategies-older-refugee-language-learners`, `principles/frequent-conversations-clear-limits-internet-safety`, `principles/gradual-empathic-concern-over-efficiency`, `principles/holistic-video-style-selection-principle`, `principles/institutional-supports-beyond-individual-motivation`, `principles/integrated-ef-sel-digital-literacy-intervention`, `principles/irt-preferred-for-repeated-measurement-linking`, `principles/learning-activities-legitimate-place-syllabus`, `principles/learning-activity-selection-principles`, `principles/library-school-joint-planning-principle`, `principles/mediate-cultural-choices-with-personal-meanings`, `principles/mentoring-and-coaching`, `principles/open-licensing-teachers-as-designers`, `principles/patient-acceptability-in-ebm-treatment-selection`, `principles/perspective-taking`, `principles/post-task-phase-focus-on-form`, `principles/preschool-curricula-ef-tom-training`, `principles/primary-and-secondary-program-themes`, `principles/prioritize-kinesthetic-sense-and-whole-body-connectedness`, `principles/real-world-problem-solving-maker-context`, `principles/realistic-contexts-elicit-subjective-probability`, `principles/satisfy-all-three-needs-campus-wide-retention`, `principles/skill-based-programmes-should-target-retention-and-sustainability`, `principles/social-constructivism`, `principles/supporting-students-with-autism-spectrum-disorder`, `principles/teach-civic-responsibility-not-proficiency`, `principles/teach-rhetorics-not-rhetoric`, `principles/teach-writing-based-on-reading`, `principles/theories-constrained-by-biological-hardware`, `principles/twelve-characteristics-of-effective-teachers`, `principles/universal-early-literacy-screening-thrice-yearly`, `principles/use-taxonomy-before-starting-evaluation`.

## 2026-10-15 (overnight, part 2) — wave 12, the reread step, and merges

- **Wave 11 brief test:** new pages won 77 of 120 blind pairs (sparse 42–18, complete 35–25). Old pages won
  both briefs on quiet learning spaces and video replay analysis.
- **Wave 12:** the last 15 pages on the convert step converted, each with a study-table spec where one fits
  (15 installed; one finding dropped for resting on one study). Brief test: new pages won 85 of 120 (sparse
  51–9, complete 34–26). The convert step is now empty.
- **Reread step:** all 36 converted pages with more than ten unread further-evidence claims were reread, one
  agent per page. Most claims were worked into steps, situation rows or "Evidence and qualifications"; the
  rest stay listed with a label saying how far they bear. Test status changed on three pages: scaffolding
  (two randomised AI-setting comparisons, one marginal, one null), PBIS (the Maryland SWPBIS cluster trial:
  fewer office referrals, no change in suspensions or achievement) and effective classroom management (one
  part, taught expectations, tested by a WWC K-5 guide).
- **Claim cleanup** from the reread and wave 12 reports, by eight agents: 95 retitles (880 link texts and 84
  descriptions updated), 24 duplicate claims merged, i codes recoded where they rested on r, ICC, odds
  ratios, partial eta squared or within-school pre-post d (three SWPBIS pages an agent had coded from
  within-school change went back to `i?`), duplicate entries for one paper folded into comments, citations
  checked on Crossref (Nomi & Allensworth 2009 for the double-dose pages, Waasdorp 2012, Xu 2010, Bryk &
  Schneider 2002). 11 markers lowered to their claim's cap after the merges.
- `choose_fold_parent.py --adjudicate` now skips pages removed since their first reading (it crashed on one).
- **Held for the maintainer:** `retention-interval-moderates-testing-effect` against
  `retrieval-practice-effects-larger-at-retention-intervals-over-one-day` (same Rowland moderator, but only
  the second carries g = .69 vs .41); the Ross 2025 preprint DOI (10.31234/osf.io/e6smh_v1 matches title and
  author but is dated 2026); `systemic-versus-unfocused-change-classification` (source unknown, amazon.com
  link); `elements/trust-in-schools-12-chicago-elementary-study` and
  `theories/relational-trust-framework-bryk-schneider` still carry source id `bryk-1988`; kind and rigour
  doubts in the cleanup reports (causal codes on interviews and non-randomised cohorts) were reported, not
  changed.

## 2026-10-15 (overnight) — waves 10 and 11, study tables for every converted page

The maintainer asked for all remaining pages to be run overnight.

- **Waves 10 and 11:** 30 principles and patterns converted (the convert step's next 30). Brief test for wave 10:
  new pages won 87 of 120 blind pairs (sparse 43–17, complete 44–16), the best wave so far. Wave 11's test is in
  the next entry.
- **Study tables for converted pages (the spec pass):** 120 converted pages had no synthesis spec; 30 agents read
  four pages each and wrote 116 specs (`eval/synthesis/`, names `<kind>_<slug>.json` where a short name was taken),
  each with a `## The evidence by question` section on its page. Findings resting on one study are dropped at install
  (`install_specs` in the session scratch: collision-safe names, the two-study rule, members unioned across shared
  hubs). A few pages got no spec: no claim tests their topic (anchored instruction, universal design for learning,
  internet search).
- **Claim cleanup:** findings from 60 agent reports worked through by nine cleanup agents: 27 retitles (275 link
  texts updated), 20 duplicate claims merged, i codes recoded to the printed statistic (partial eta squared, normalized
  gains, regression betas and within-group pre-post values are not d-family and give `i?`), duplicate entries for one
  paper folded into comments (six secondary reports of one GPT-4 trial were counted as six studies), citations checked
  on Crossref (Dorner 2012, Barbieri & Booth 2020, Bowe 2019, Carpenter 1989 corrected).
- **For the maintainer:** kind or rigour doubts are listed in the cleanup reports, not changed (theoretical codes on
  second-hand empirical reports, causal codes on regressions). Pages whose model now lags the wiki (flipped learning,
  PBIS, flexible grouping) go to the reread step.

## 2026-10-15 — conversion wave 9, with study tables

- **15 principles and patterns converted** (the next 15 from `upgrade_worklist.py --step convert`): game-based mastery
  learning, humanistic adult education, creative thinking, harmonising opposites, elaborative reasoning, visual reading
  aids, mindfulness, feedback frustration, positive comments on writing, self-affirmation, early language, systemic
  understanding, understanding cultivated, user-centred design, the workshop model. Two claims test their page's
  relationship (self-affirmation, mixed; elaborative interrogation, for facts and prose); the rest keep labelled
  default designs.
- **Study tables with each wave** (maintainer, 2026-10-15: "do 1 and 2 together"). Each agent wrote a synthesis spec
  where three or more claims bear on one question: 13 specs in `eval/synthesis/`. Three findings resting on one study
  and two whose hub did not fit the question were dropped. Shared hubs take the union of every spec's members.
- **Brief test:** new pages won 82 of 120 blind pairs (sparse 46–14, complete 36–24), the best wave so far. Lost a
  complete brief 1–3: game-based mastery learning, elaborative reasoning, understanding cultivated.
- **Claim cleanup:** 6 merges, 8 retitles, i codes recoded where no effect size is printed (the Woloshyn 1992 figures
  are Tukey HSD statistics), citations checked on Crossref or ERIC (Baird 2014 on the mindfulness page resolved to an
  octopus paper; Ellis 2012 carried an unrelated URL on eight pages). PDF glyph codes (`/H11005` and kin) repaired on
  30 pages.
- **Next:** wave 10 (45 left on the convert step), then specs for the converted pages that have none.

## 2026-10-14 (night) — nine principle pages the multimedia claims lacked

- **New canonical principles**, conditional format, each with a situation table and a synthesis spec
  (`eval/synthesis/`): modality, redundancy, segmenting, signalling, contiguity, coherence, pre-training,
  concreteness fading, pretesting. Many claims tested them (most rest on meta-analyses), but they were only
  treated inside the multimedia-learning umbrella or nowhere.
- **Claims:** 11 duplicates merged, 17 overstated titles rewritten (old title kept in a comment, description and
  178 links updated), codes recoded to the printed statistic, one Kalyuga 1999 DOI corrected against Crossref.
- **Shared hub tables:** 18 hub claims are named by more than one spec, and each `--apply` overwrote the last
  spec's table. Their members are now the union across specs, and every spec was re-applied. Fixed
  `synthesize_claim.py` cutting DOIs at a parenthesis.
- **Brief test:** new pages won 43 of 72 blind pairs against the umbrella (sparse 28–8, complete 15–21). On a
  complete multimedia brief the umbrella, which carries every principle at once, wins; a design names both, so
  the narrow pages were not reworked to compete.
- **Left for a person:** kind/rigour doubts on Mutlu-Bayraktar 2018 and Mayer 2008; q4/q3 disagreements on
  Rey 2019, Ginns 2005/2006, Adesope 2012; `signaling-effect-abstract-only` rests on p = .074.

## 2026-10-14 (evening) — conversion wave 8 and its claim cleanup

- **15 principles and patterns converted** (`eval/page-triage/wave-8.md`), the first wave taken from
  `upgrade_worklist.py`'s convert step. No claim tests 9 of them as a whole; 6 are partly tested. Pages that had
  just absorbed folded thin pages turned each folded recommendation into a step or a row.
- **Brief test:** new pages won 75 of 120 blind pairs (sparse 44–16, complete 31–29). Seven reworked pages won 33
  of 56 on re-test. New lessons, now general rules on those pages: run the brief's own assessment as given (keep a
  rubric's tool-use criterion and add an unaided check beside it); fit a short session (one product revised once,
  minutes that add up); add no test the brief did not ask for; use the learners' observed error as a compared case.
- **Claim cleanup:** 16 retitles, 15 merges, recodes to the printed statistic, Kosmyna et al. 2025 on six pages.
- **Next:** wave 9 from `python3 scripts/upgrade_worklist.py --step convert` (60 left), then the 212 fragments.

## 2026-10-14 (later) — thin principles and patterns: searched, then folded or deleted

The maintainer asked for every principle and pattern page to be brought up, since a course design names them,
and decided the thin ones fold into a parent, or are deleted where none exists ("If they are truly important
they'll show up in future sweeps and earn home"). `scripts/upgrade_worklist.py` gives each page its step.

- **Search.** 84 canonical pages rested on two studies or fewer. Linking claims already in the wiki added 7
  (`link_pages.py --claims-only --verify`; 52 of the 59 links the verifier kept were already there).
  `find_page_syntheses.py` had a model name the research testing each page's recommendation: 262 works, 187
  confirmed by Crossref, 151 not in the wiki. Batch 80 fetched 26 of them (the rest are mostly paywalled
  journal articles) and a second link pass added 12 more. Three pages reached three studies and go to
  conversion: the self-directed learning pattern, emergent curriculum, and learner control with on-demand tools.
- **Fold.** `choose_fold_parent.py` chose a parent where two models agreed (or a third, Kimi K3, settled a
  disagreement), widened to theories, elements and learner variables where no principle or pattern fit.
  53 pages folded with `merge_pages.py --note`; their claims and text survive on the parent.
- **Delete.** 28 pages had no parent: one source's stance, a policy, research-practice advice. Removed with
  `remove_pages.py` (49 links out of other pages; `eval/removed/pages.ndjson`), revision cards and log links
  cleaned. `supporting-students-with-adhd` was kept out of the fold (the models put it under classroom layout)
  and deleted with no claims.
- **Fixes.** `remove_pages.py` builds the reverse index fresh (the committed copy missed two links);
  `repoint_revision_cards.py` removes a card it has just folded even when the link pass edited it;
  `settle_candidates.py` survives a provider timeout; `merge_pages.py --note` says why a page was folded.
- **Now:** search 0, convert 75, fragment 212, reread 26, done 109. Wave 8 (15 pages) is next.

## 2026-10-14 — synthesis tables for 32 principles; DOIs found for Key Sources

- **Synthesis.** `eval/synthesis/` now has 32 specs (retrieval practice plus 31). 142 general claims carry
  a table of the distinct studies behind them and behind their narrower claims (median 4, 17 with 10 or
  more). The principle pages gained "The evidence by question", and every page missing "Fitting the
  design to a situation" got one: `check_design_page.py` reports 0 problems on 135 pages, from 63.
- **Missing DOIs** (`scripts/find_missing_dois.py`, maintainer on `patterns/case-based-learning`). 461
  Key Sources citations on principles, patterns, processes, methods, learner variables and designs had
  no DOI or link. 126 got one; 335 have no matching registry record and are left as they are (most are
  books). **The first run's rule was wrong, and none of it was written**: it compared Crossref's title
  with the whole citation line, and `titles_align()` is a guard against one shape, not a match, so 257
  "matches" included a Who's Who entry for Stein & Valters (2012) and "General psychology" for Hunter's
  *Mastery teaching*. A match now needs the cited title itself to agree (main title, 75% of words, or a
  prefix of five words or more), first author, year within one (a later edition is another record), the
  journal for an article, and the form (book or article). Each rule was added for a case it rejects.
  Decisions are in `eval/missing-dois/decisions.ndjson`.
- **Search.** A canonical page whose title and description carry every query word now joins the
  candidates even when it is outside the top 40 full-text rows: "feedback timing" returns Immediate
  Feedback first again.
- **Evidence review** re-measured and republished (614 MB site, 170 s build, 72% of claims cited by a
  concept page, 237 of 860 canonical concept pages on one study or none).

## 2026-10-13 (later) — claims sorted on design relevance; the "what isn't working" list

- **The claim sort** (`scripts/sort_claims.py`): the 6,686 claims no concept page cited, sorted on the
  maintainer's test, "could a design decision change because of this?", by two models from different
  families: 2,086 design choice, 1,415 general context, 964 component reliability (knowledge tracing,
  automated scoring, AI feedback and detection, early warning), 467 local context, 299 research
  practice, 1,455 disputed. The first sort's prompt had defined method as "not about learners
  learning", which filed component reliability as not-design; the maintainer caught it with
  knowledge-tracing accuracy, and the removal it drove was reverted (entry below).
- **Removed, maintainer-approved:** the 299 research-practice claims and 217 local-context claims that
  both models also judged not to report a programme or policy outcome (`eval/removed/pages.ndjson`).
  The 162 local claims that do report one stay.
- **Linked, each by two models:** 379 component claims onto their components' pages (202 research
  methods, 150 products, 27 elements: the research-methods kind is where component evidence lands, so
  it stays for now), and 983 general-context and disputed claims. `link_pages --targets`, `--only`
  and `--claims-only` are new.
- **Merged:** 172 duplicate claims, from 1,139 pairs `link_claims.py` had proposed, where two models
  agreed (`scripts/judge_claim_merges.py`). Most were one report extracted twice.
- **Effect sizes:** `recode_impact.py --fill` looks for a printed statistic in an `i?` entry's full
  text, confirmed by a second model. Two 150-entry samples found 3 and 2; most papers print no
  standardised effect for the finding, so the gap is mostly the literature's and the full run was
  not made.
- **Lint checked one page per slug.** Seven checks skipped folder-qualified keys, so a slug shared by
  two folders, and every index.md but one, was never checked: a link to a missing page passed.
  `each_page()` fixes it; the one hidden issue it found (a parenthesised filename in a generated
  index) is fixed in `build_indexes.py`.
- **New pages:** `principles/productive-failure` (Sinha & Kapur 2021, Kapur 2014 and 2016, Schwartz &
  Martin 2004) and learner variables `socioeconomic-status` (125 claims) and `learning-disabilities`
  (60). Thin principles and patterns got 51 verified claim links; 45 still cite no claim and 132 one
  study or none, mostly single-source recommendations no claim in the wiki bears on.
- **Syntheses:** 46 of 49 in, Kulik et al. (1990) and Donoghue & Hattie (2021) extracted by hand
  after automated extraction failed on their impact codes. Schneider et al. (2018) is paywalled and
  skipped; signaling is covered by three other syntheses.
- **Numbers after:** 17,780 claims; 4,953 cited by no concept page (was 7,592 before the sort); 465
  rest on two or more studies (was 377). Still open: real synthesis of single-study claims under
  general claims, and 1,877 revision cards whose pages were re-filed or merged.

## 2026-10-12/13 — the curated lists finished; evidence review and its fixes

- **Batches 49–70** finished both curated lists. The AIED entries no fetcher could reach (447) were
  worked three ways. `fetch_article.py` now falls back to an **open copy** found through an OpenAlex
  single-work lookup: PMC through the AWS open dataset, then arXiv, OSF and figshare, then other open
  PDFs, every request through `compliance.guard`. That recovered 101 (batch 68). **The maintainer
  saved 54 PDFs in a browser**, and `scripts/eval/import_pdfs.py` matched each by DOI or title against
  the queues and cached its text (batch 69). PDFs never enter the repo. About 305 stay unreachable,
  153 of them Elsevier: an Elsevier API key reaches Scopus but not ScienceDirect full text without an
  institutional entitlement. **Headless scraping and download scripts were declined**: robots.txt and
  publisher terms are what decide access here, not whether a link works in someone's browser.
- **The evidence review** (site size, graph, design questions; published as an artifact) found:
  - 612 MB and a 251 s build for 29,300 pages, about 21 KB a page, so the 1 GB Pages limit nears at
    about 48k pages, not the 85k CLAUDE.md estimated;
  - 85% of pages in one component;
  - 84% of claims resting on one study, and about 8,600 claims no concept page cited;
  - only 26% of coded evidence cells about an instructional design variable;
  - no canonical interleaving principle, and learner expertise unknown on 72% of cells.
  An NMAP-style automated synthesis was assessed: it lacks question-first search, full-text access
  at scale, effect-size extraction and pooling, study dedup and a human panel.
- **Fixes:**
  - **Search:** the MCP search now ranks a canonical page first when the query names it by title or
    alias.
  - **Syntheses by name:** 49 core learning-science syntheses were verified against Crossref and
    queued. 32 were read in batch 70; of the 5 that failed validation, Adesope & Nesbit 2012,
    Ma 2014 and Rohrer 2015 went in on retry (batches 71–72), and Noetel 2021 after its open copy,
    a Word file cached as zip bytes, was read properly (`--rereview`, batch 73). Donoghue &
    Hattie 2021 still fails. 17 await a readable copy.
  - **New and fixed principle pages:** `principles/interleaving` is a new canonical page (Brunmair &
    Richter 2019). `principles/multimedia-learning` gained its situation table.
  - **Duplicates:** 156 duplicate strategies were folded. `judge_duplicates.py` requires two models
    to agree, because title overlap alone pairs speech-to-text with text-to-speech.
  - **Linking:** the pages outside the main component were linked (1,889 → 959).
    `link_pages.py --orphan-claims` wrote 1,257 verified concept-page citations for claims nothing
    cited, but **334 of them landed inside `<!-- deprecated -->` blocks**, under the comment's own
    `### Claims` heading, and counted for nothing; they were moved out, and `insert()` and
    `links_to()` now ignore comments. Two more `link_pages` bugs were fixed: `verify()` dropped
    related/applies links, and concurrent modes shared one verify file.
  - **"Nothing to connect them to" was wrong** (maintainer challenged it). The first orphan pass
    offered only canonical pages and retrieved across the whole wiki, so 3,607 claims reached no
    model. Two classifiers (GLM, then GPT on what GLM did not call design) sorted the 7,592 left:
    about 41% design findings, 32% descriptive context, 19% research method or AI-model
    performance. Retrieval now runs per kind and offers strategies and learner variables; 932
    more verified links were written.
  - **Correction, same day: the removal below was reverted.** The maintainer had asked for a view,
    not a ruling, and then pointed out that "method" claims such as knowledge-tracing accuracy are
    design evidence for a course that relies on KT. The classifier's prompt had defined method as
    "not about learners learning", which filed component reliability as not-design by construction.
    The pages, revision cards and links were restored, and claims are being re-sorted on the test
    "could a design decision change because of this?" (CLAUDE.md).
  - **1,959 descriptive-context claims removed** (maintainer: "Context claims are only useful as
    filters on evidence, not evidence by itself"). Each was cited by no concept page and called
    context by both models. `scripts/remove_pages.py` took their links and revision cards with
    them; `eval/removed/pages.ndjson` lists each. Two that a principle cited were restored.
    Claims no concept page cites: 7,584 → 4,725.
  - **Not yet decided:** the 1,311 claims both models call method or AI-model performance, whether
    `research-methods/` stays (the maintainer is not sold on it), and how to stop new context
    claims at ingest (a prompt change through the ratchet, or a screening step after extraction).
  - **Coded cells:** structurally broken replies are refused, and 208 such records were recoded.
    `--expertise` filled learner expertise on 884 causal design cells, each answer resting on a
    verbatim quote.
  - **The cells store is committed** (maintainer); the standing rule is in CLAUDE.md.
- **Outcome timing** (immediate vs delayed test) was not coded; it is the obvious next axis to
  fill the same way.

## 2026-10-10 (sweep) — older elements, theories and designs re-filed into products and research methods

- **The sweep** (`scripts/sweep_kinds.py`, maintainer: "run the sweep between batches") re-read the
  pages batches wrote before the two kinds existed: 3,682 elements, theories (canonical ones included)
  and designs. A first read proposed product, research method, fold or keep. Product and method names
  were consolidated by a model, so one programme's pages land on one page. A second model confirmed
  each move, and refused 304 of the 2,239 proposed. Cost $8.73; decisions in
  `eval/candidates/sweep-kinds.ndjson`.
- **Applied: 1,323 pages to products** (about 925 names; a programme's elements become its
  `## Components`) **and 222 to research methods** (mostly psychometrics, value-added models,
  knowledge tracing and education-trial design). `products/` went to 1,038 pages and
  `research-methods/` to 211. 57 folds whose target was itself being re-filed followed it.
- **The 390 plain folds into a canonical page were not applied** (`--no-attach`). A sample showed
  too many loose matches (dialogism into connectivism, a stability framework into an L2 writing
  model), and a wrong fold makes the old slug an alias of the wrong page. They stay in the decisions
  file for review.
- **Cross-kind aliases removed.** `update_links_for_renames` recorded each re-filed page's old
  element/theory slug as an alias on its product page (1,188 times; `merge_pages` reports it as
  "gained alias … from the cross-kind map"). Aliases resolve within one kind, so the old slug could
  never resolve a design document's `element:` reference, only collide. They were stripped, as the
  rule for cross-kind merges says. Two new slugs with accented letters were renamed to ASCII.

## 2026-10-10 (later) — batches restarted; learner-variable pages linked to their claims

- **Batch 48**, the first on products and research methods, stopped at verify on 262 evidence-profile
  lines: pages #209 wrote or folded without regenerating their profiles, refreshed by the batch's own
  profile step. All were generated `> **Evidence** ·` lines, so the post-verify steps were run by hand.
  **Regenerate profiles (`add_evidence_profile.py --apply`) after writing or folding pages by hand.**
- **Learner variables were barely linked** (maintainer's retest, #210): 7 of 12 had an inbound link and
  nothing linked prior-knowledge, so the spec's learner dimensions reached almost no research.
  `link_learner_variables.py` retrieves candidate claims per variable by phrase (title and synonyms),
  has GPT keep those reporting a finding about the characteristic (predictor, moderator or outcome;
  baseline-equivalence checks, method claims and programme outcomes on other things excluded), caps
  markers at the claim's evidence, and writes both directions. 419 links on 408 claims ($0.22); every
  variable now has inbound links (prior knowledge 44, working memory 14, reading and language 84).
  A sample read about nine in ten as right; the misses were teacher expertise read as learner prior
  knowledge, and cognitive load read as working memory. Runs with `--new` in every batch.

## 2026-10-10 (later) — search for design work: situation index, learner variables canonical, a designer query set

The maintainer's retest asked how well the wiki serves learner analysis, context analysis and
choosing patterns and principles. 30 designer queries found: no learner-variable page in the top
ten even for its own title ("working memory"), no converted page in the top five for any of ten
learner queries, and the best guidance (the 1,117 rows of the 77 `## Fitting the design to a
situation` tables) reachable only from its own page.

- **`situation-index.json`** (`scripts/build_situation_index.py`, run by `build_indexes.py`,
  `--check` in CI) collects every row with its tags from `evidence-dimensions.json` (expertise,
  age, population band, knowledge type, setting, duration), the claims its basis cites with their
  markers, and `basis_kind` (`claim` 543, `untested` 573). 690 rows name their situation in words,
  not tags; conservative patterns read 567 of them as `inferred_tags` (single-session,
  workplace-clinical, classroom, online-self-paced, novice, child, adult), checked against the
  rows they match. `advanced` is never inferred: its patterns caught the teacher ("an
  inexperienced teacher"), and "adult" caught the facilitator ("scarce adult time"). 550 rows
  still carry neither; they name facets the vocabulary has no value for (second language of
  instruction, stakes, class size, scarce facilitator time), which the `text` argument reaches.
- **MCP `situations` tool**: tags and/or words → the matching rows, grouped by page, pages
  covering more of the tags first; no arguments returns the vocabulary.
- **Site: "Design for a Situation"** (`docs_hooks/situations.py`): one generated page per tag
  plus an index, 1,389 links, all resolving. No wiki page is edited.
- **Learner variables are `canonical: true`** (`settle_candidates.py --mark-canonical` now stamps
  every learner-variable page; they are not added to `canonical_keys()`, the ledger's index).
  Agent search also gives +10 to a page whose title *is* the query.
- **`eval/search/designer-queries.json` + `scripts/eval_search.py`**: 38 search queries with
  acceptable answers and 14 situation checks. main → this change: learner hit@5 42% → 67%, all
  68% → 76% (hit@1 37% → 45%); situations 14/14. Goal queries stay at 50%: "improve writing",
  "build conceptual understanding", "long-term retention" land on claims, not the principle,
  which goal-type hub pages would fix (a maintainer decision).
- **Found, not fixed: learner-variable pages are nearly unlinked.** Only 7 of 12 have any inbound
  link, and none links to `prior-knowledge`; claims reporting learner-characteristic findings do
  not link into them, which the learning-design-spec join (`spec/learners.md`) relies on.
  (Fixed since: `link_learner_variables.py`, above. This branch merged on 2026-10-19, when main had 76
  learner-variable pages, and `--mark-canonical` was re-run so all of them carry `canonical: true`.)

## 2026-10-10 — products and research methods; a tighter independence rule; search that finds the main page

- **Two kinds** (maintainer): `products/` for named products and programmes others adopt (a
  programme's own tools, frameworks and indicators are components on its page) and
  `research-methods/` for education-specific research methods (general social-science methods
  are not pages). The ledger's `artifact` outcome became `product` and `research-method`;
  re-settling the open candidates ($0.18) wrote 42 product and 32 method pages, and the
  duplicates it made (To&Through three ways, CRIS three ways, PAI, Freshman On-Track,
  Inclusive Innovation) were folded. The settle prompt now lists existing product and method
  names so later candidates reuse them. An AI-assisted qualitative codebook method was dropped.
- **Independence** (maintainer): two sources promote a cluster only when they share no author
  and no publisher (web domain, the publisher a report names, or a report's DOI prefix, which
  is the registrant's: 10.51388 is Digital Promise's). An unidentifiable source is not
  independent. Promoted clusters 39 → 21.
- **Search on the site** (maintainer's scale retest): Pagefind 1.3.0 dropped results for words
  at chunk boundaries ("retrieval practice" found 3 pages); 1.5.2 finds 884. The main page for
  a topic ranked 34th–70th; the search page's Main pages list now puts it first for retrieval
  practice, worked examples, phonics, growth mindset, cognitive load and spaced practice
  (spaced practice through the alias). Learning styles' key page is a claim, which the list
  does not search. One line per result; a header search box on every page.
- **Agent search** folds titles that differ by word ending, and weights inbound links more;
  99 stem-equal duplicates were folded (53 strategies, 20 elements, 9 theories, 17 claims).
- **Deploys replace the published tree**, keeping open previews, so gh-pages stops growing
  with renamed pages. Not done: moving the long tail off Pages, needed near 85,000 pages.

## 2026-10-09 (later) — the scale fixes: a two-tier site, Pagefind, rotated log, compact indexes, a shorter CLAUDE.md

After batch 47 the maintainer's scale test found the site heading past Pages' 1 GB limit, a 20 MB
lunr index, a 3.4 MB claims listing, a 5.3 MB log page, slow agent search and a 272 KB CLAUDE.md.
Fixed in four PRs (#205 ledger extension, #206 search, #207 generated files, and the site and
guide PR), measured on the same 18,600 pages, before → after:

| | before | after |
|---|---|---|
| built site | 658 MB | 251 MB (60 MB of it the Pagefind index, fetched in chunks) |
| site build | 284 s (mkdocs alone, locally) | 129 s (mkdocs 16 s, long tail 33 s, Pagefind ~80 s) |
| search download | 21 MB `search_index.json` | ~350 KB a query (script, wasm, metadata, one or two chunks) |
| claims listing page | 3.6 MB | 18 KB landing + 41 letter pages of ≤400 |
| log page | 6.3 MB rendered, 5.3 MB file | not on the site; `log.md` 3.0 MB (October only) |
| wiki-index / reverse-index | 11.6 / 9.2 MB | 10.9 / 6.5 MB, one record per line |
| MCP search, first query | stat of every page each query | ~0.1 s; warm ~8 ms |
| CLAUDE.md | 272 KB | 120 KB (history moved here, verbatim) |

- **Two tiers** (`docs_hooks/two_tier.py`, `scripts/build_longtail.py`, `scripts/build_site.sh`): mkdocs
  renders the curated kinds and the canonical elements and theories; the rest is rendered as light pages
  at the same URLs, the evidence-code legend shared rather than repeated (it was 5.7 KB of an 11.6 KB
  claim page). Every internal link in the built site resolves (333,699 checked; mkdocs' own 404 page
  uses absolute paths that resolve once deployed).
- **Search**: Pagefind over both tiers, filterable by kind; MCP search ranks canonical pages and
  well-linked pages first, with a title-only pass for long canonical pages BM25 ranked low.
- **Duplicates**: 158 strategies sharing a normalised title with another were folded
  (`merge_pages.py`, the one with more inbound links kept, the other an alias), and
  `write_design` reuses a programme's existing design page (two pairs folded).
- **Previews** run only for PRs that change the site build, or carry the `preview` label.
- **Still open**: only 17% of claims (1,812 of 10,549) are linked from a curated page; the
  rest are reached by search, listings and other claims. The near-duplicate title backlog
  (`find_title_duplicates.py`, ~943 pairs before these folds) is otherwise untouched. gh-pages keeps the old `search/search_index.json`
  and Material claim pages until overwritten, since the deploy uses `keep_files`.

## 2026-10-09 — batches 16–47 from the hub; elements and theories join the candidate ledger; stopped for scale

- **Batches 16–47 and a Campbell recovery** (PRs #174–#201 and the batch-47 PR) read the hub queue to 1,910 ingested of
  2,584 queued (507 not yet tried, 136 unfetchable). The AIED queue (1,477) is untouched. From batch 39 a batch is 100
  entries at concurrency 10 (about $0.45–0.80, long reports up to $2); one driver, never two batches at once.
- **New fetch routes**: `source_lists.py --campbell` (a Campbell review's DOI by title in Crossref, then its PMC copy, else
  ERIC: 18 of 51 recovered; Wiley 403s automated PDF downloads); `fetch_article` reads DSpace 7 items
  (`digitalpromise.dspacedirect.org`, ~280 hub entries) through the REST API's ORIGINAL bundle, since their pages are
  Angular shells. JavaScript-rendered pages (Campbell, some ESSA) still fail and go to `fetch-failed.ndjson`.
- **A container restart changes the proxy port, and processes started before it keep the old one**: every model call
  then fails. After a restart check `/proc/<pid>/environ` against `$HTTPS_PROXY`; stop, `git stash`, and `--resume`.
- **Elements and theories now go through the candidate ledger** (batches wrote ~0.7 element and ~0.4 theory pages an
  article, mostly products, programmes and one paper's framework). Settle decides them against a canonical index (pages
  no batch wrote, plus batch pages with 10+ inbound links: 387 elements, 208 theories) with a new outcome, **`artifact`**
  (a product, tool, dataset, instrument or one programme's framework: recorded, no page, until the maintainer decides
  on a kind), and resolves the links the article's own pages made to the candidate. Batch 47, the first run: 0 element
  and 0 theory pages (against ~65 and ~35 before); of 130 candidates, 88 artifact, 20 attach, 11 design, 9 drop, 1 new.
- **Stopped for scale (maintainer's scale test, 2026-10-09)**: ~18,800 pages; the published site (702 MB) passes the
  1 GB Pages limit at ~+5,000 articles; generated JSON and `log.md` grow every batch; only 13% of claims are reachable
  from a curated page. Do not restart batches until the site is split (static curated tier, dynamic long tail), search
  moves to Pagefind or the FTS server, generated files are split or rotated, and products/programmes have a kind.
- **Promotion clusters are mostly not independent**: of 17 reported, 9 pair one author or one report across years
  (maintainer: "a research agenda, not independence"). Tightening the rule waits for more clusters; research-methods
  candidates (Schochet, Gill, Kassler) stay open, not pages, until the lists are finished.

## 2026-10-07 (later) — curated lists come before topic search; batches 14 and 15 from the Learning Agency hub

- **Two curated lists come first** (maintainer): the Learning Agency's Renaissance AI and Education Resource Hub (3,927
  published entries) and the AI in Education Knowledge Base (`edtechdev/aied`, 1,647 papers, CC0). Before this the wiki
  had read 14 and 2 of them.
- **`scripts/eval/source_lists.py`** measures coverage (manifest id, DOI or title; or a wiki page citing the DOI or URL)
  and writes a priority queue to `eval/runs/queues/` (ignored). **The hub has no licence, so none of its data is
  committed**: the list is read at run time. Queue order:
  1. the hub's research domain, WWC, ESSA, Campbell, Mathematica, RELs and the two journals first;
  2. learning-engineering practice;
  3. policy;
  4. AIED.
- **robots.txt is checked up front.** It refuses 1,669 hub entries (WestEd, Learning Policy Institute, Education Trust,
  TNTP, some Brookings). **`--eric-fallback`** finds 489 of them in ERIC with full text, by exact title, and queues the
  ERIC copy. Hub queue: 2,584 entries. AIED: 1,477 (668 arXiv, 809 by DOI).
- **`fetch_article` has a `web` source**:
  - It follows a landing page to the work's own PDF. WWC intervention reports, RELs, JEDM, JLA, CREDO and UChicago
    return full reports.
  - ESSA, Mathematica and NWEA return their summary pages.
  - Campbell's pages are JavaScript-rendered and fail.
- **`run_scrape_batch.py --queue <files> --take N`** takes the next N unsettled entries before any `--pmc`/`--eric`
  search. A queue entry that cannot be fetched goes to `eval/runs/queues/fetch-failed.ndjson`, so the next batch moves on.
- **Batches 14 and 15** (100 hub entries, WWC first, all fetched): about 640 new pages each time. Mostly claims; the
  WWC-reviewed programmes were written as `designs/` by the candidate settle step (18 and 16). About $1.90 a batch.
  Generation was $0.20–0.33; evidence coding was most of the rest, because WWC reports are long.
- **Design pages from candidates now resolve their related links across folders**: four links pointed at elements the
  same article produced.

## 2026-10-07 — batches no longer write principle or pattern pages; a candidate ledger decides; batch 13

- **Ingest writes each extracted principle or pattern to `eval/candidates/candidates.ndjson`, not as a page**
  (`candidates_lib.py`; the README there has the process). Batches had written 430 principles and 232 patterns,
  one page per article in that article's words, and the conversion waves spent much of their effort folding them
  back in. **`settle_candidates.py --apply` runs in every batch** after linking. It does three things:
  - **Decides each candidate** against the whole canonical index (the triage's canonical pages plus every converted
    page), as `attach`, `join`, `new`, `design` or `drop`.
  - **Writes an `attach`'s claims** under the canonical page's `## Further evidence, not yet read against this
    model`. Only the claims `link_pages.py`'s verifier keeps are written, and markers are capped.
  - **Reports clusters for promotion**: two independent sources, or one synthesis at q3 or above. Promotion and
    model updates stay with agents, as in the waves, and every page they write must pass
    **`scripts/check_design_page.py`**, the waves' checks as a script.

  `--direct-pages` restores the old behaviour. **Do not re-enable it in the batch.**
- **Batch 13** (47 articles fetched): 44 ingested and 3 rejected, adding 309 pages and **no principle or pattern
  page**. Its 28 candidates settled as 17 attach, 8 new, 2 design and 1 drop. Only 4 of the 13 claims proposed for
  attachment passed the verifier: it refused null results tagged `+` and learning-style subgroups attached to
  cognitive-load management. **Backlog dry run** (`--backlog`, 277 non-canonical batch pages, writes nothing): 220
  would attach, 41 are new. Folding them is the maintainer's call.
- **`code_kind_rigour.py --new` re-coded the whole corpus in a fresh container**, resetting rigour to `r?` on about
  2,000 claims wherever it had no text of the study.
  - **Cause:** it read "has a kind" from a block `units()` had already stripped of its kind span, so every entry
    looked new. Only the ignored decision cache had hidden this.
  - **Fix:** it now reads the span from the page. The 2,485 entries were restored from the committed text, and the
    batch's 158 new entries were coded properly.
  - **A step whose correctness depends on an ignored cache is a bug.** Check a fresh-container batch's claim diff
    before committing.
- **ERIC discovery asks for 25 results per topic** and takes the topic's share. Asking for 2 per topic across 1,400
  wiki topics had cost about 290 queries for 45 articles.
- **The backlog was then folded** (maintainer's go-ahead).
  - **Folded:** 97 of the 220 pages, the ones two independent second reads agreed on (`--fold-backlog`,
    `eval/candidates/backlog-folds.ndjson`). The other 179 are open candidates in the ledger.
  - **Promoted** to canonical pages by agents: the stages-of-concern principle (Hall 1978 folded into Hall &
    Rutherford 1983) and the caregivers-as-self-regulation-coaches principle.
  - **Not promoted:** Bue (1979) with Chorianopoulos (2018), a loose pairing around style matching.
  - **Waiting for the maintainer:** two two-source clusters, industrial-arts career education with value education,
    and Rassaei (2011) with Adamson (1983).
  - **Cost:** batch 13 cost $3.53 all in. $2.00 of it was the kind/rigour bug, so it should have been about $1.53.
- **A fresh container needs `pip install -r requirements-eval.txt`** before a batch. Without pypdf, 45 of 50 PDFs
  failed to fetch.

## 2026-10-05 (late night) — conversion wave 7: the first wave below the core; "no claim here" is not "no research"

- **Fifteen principles converted** (`eval/page-triage/wave-7.md`), each with 3–5 inbound links: sequencing, social
  presence, procedural learning, positive self-talk, observation and shadowing, memory consolidation, explicit
  vocabulary instruction, classroom management plans, developing cultural awareness, criterion- and norm-referenced
  testing, flipped learning, flexible grouping, wise feedback across difference, supporting gifted students and
  text-to-speech. Two are partly tested (vocabulary, classroom management); thirteen keep a labelled default design.
  Seven frontmatter DOIs and one journal (Dudai 2004 is *Annual Review of Psychology*) corrected against Crossref.
- **Tested with 30 briefs (about $5.9): blind pairs 76–44** (sparse 43–17, complete 33–27), the weakest wave;
  accuracy 3.08 → 3.78, decision value 3.57 → 3.95. DeepSeek picked the first-shown answer 48 times in 60.
  Seven briefs lost 1–3; one row each (or one regeneration, for a garbled answer) took five to 3–1 or 4–0 and two to 2–2.
- **New lesson: answers turned "no claim in this wiki compares X" into "X has never been compared"**, and graders
  marked it inaccurate (flipped learning). **A page stating an absence of claims must say it is an absence in the
  wiki, not in the literature.** The other losses were wave 6's lesson again: the brief's own stages, assessment
  criteria and learner (a tutor being trained, not students) must be taken as given.
- Open: the agents' lists (about ten duplicate pairs, ten overstated titles, homepage citations, miscoded kinds, and
  ingest candidates such as Richardson et al. 2017 and Kraft et al. 2018) are in `wave-7.md`.

## 2026-10-05 (late night) — wave 6's claim findings settled

- **Six duplicate claims merged** (`merge_claims.py`): summarization with training into summarization; overjustification
  into `rewards-undermine-intrinsic-motivation`; the Johnson & Johnson digests (`johnson-meta-analysis-…`,
  `cooperative-learning-meta-analysis-…`) into `cooperative-learning-higher-achievement-than-competitive-individualistic`,
  now titled as three second-hand digests; both generative-learning claims into `generative-processing-improves-learning`,
  now titled as self-explanation (Bisra et al. 2018 is its only evidence). **Pages folded**: `elements/debriefing` into
  `elements/debrief`; the principles `multimedia-projects` and `multimedia-literacy-through-production` into
  `patterns/learning-by-producing-pattern` (across kinds, no alias). **Not merged**: the two Benner (2008) PBIS claims and
  the two autonomy claims (distinct findings), and `strategies/debriefing` (a strategy, not a duplicate element).
- **Claim corrections** (three agents, from the pages' own entries): 23 titles rewritten (link text on 162 links), among
  them laptop notes (the replication failed), math anxiety (a correlation), teacher expectations (one associational
  cohort), growth mindset (d = .11), four Miller (2015) TBL claims (two non-randomised cohorts), wait time (associations
  from abstracts), and five testimony or web-essay sources now named as such; stale text on about ten pages; `i` codes
  with no printed effect size set to `i?` on nine; q recodes where the entry shows the design (Blosser's digest q2,
  self-efficacy review q2, math-anxiety meta-analysis of correlations q3, Bangert-Drowns d = .22 → `i1` on both pages);
  bare markers with no claim removed (math anxiety, growth mindset, `strategies/functional-behavior-assessment`, whose
  wrong feedback-levels link is gone too).
- **Citations** (Crossref, DataCite or ERIC): Sturgill & Motley (2014) → `10.20343/teachlearninqu.2.1.81` on three
  pages; Van de Sande (2013) → DataCite `10.5281/zenodo.3554629` on seven; the authorless "Criterion Referenced
  Measurement in Reading (1974)" is Pikulski (1973), ERIC ED085660, on three; Freedle is 2003, `10.17763/haer.73.1.8465k88616hn4757`;
  a second Gaofeng & Yeyu (2007) page. **Rigour is still never re-judged from an entry**; the agents reported, not changed,
  differing `r` on Karpicke (2017), Cameron & Pierce (1994) and Okonofua (2016).
- **Still open**: Miller (2015) is `causal` on two survey claims and `associational` on two; the criterion-referenced
  claims code a non-peer-reviewed recommendation q2; `teacher-expectation-effects-on-achievement` keeps bare markers in
  its merged paragraphs; Sisk et al. (2018) q4 unconfirmed; Bangert-Drowns's d = .22 comes from an earlier full-text
  write-up the abstract cannot confirm.

## 2026-10-05 (late night) — conversion wave 6: the last of the conversion core; complete briefs barely moved

- **Fifteen pages converted** (`eval/page-triage/wave-6.md`): the principles journaling, gamification, debriefing,
  note-taking, functional behavior assessment, multiple methods of assessment, supporting students with intellectual
  disabilities, summative assessment, standardized test fairness and bias, motivation, knowledge organization and
  culturally responsive classroom norms, and the patterns professional development, learning by producing and
  experience with languaging activities. They are ranked by inbound links from content pages; index, log and
  revision links no longer count. **Folded first**: the self-determination-theory and reinforcement-theory principles
  into their theories (across kinds, no alias), and the stub patterns journaling, inquiry-based learning and summative
  assessment into their principles. After this wave, no unconverted canonical page has more than five such links,
  apart from the skipped source-framed stances.
- **Tested with 30 briefs (about $6.7): blind pairs 86–34** (sparse 49–11, **complete only 37–23**); accuracy
  3.18 → 3.80, decision value 3.72 → 3.97; fit up on sparse briefs, slightly down on complete ones. The graders split
  on level: Gemini scores NEW higher everywhere, DeepSeek lower on fit and decision value.
- **Every loss was a row that assumed a setting the brief did not have**: fill-in guided notes for nursing assistants
  who needed a reusable handover grid in their own categories; a memory check for older adults' take-home notes; a
  journal scaffold that ignored the brief's rubric and had the trainer read private entries; three methods crammed into
  two sessions; a whole-task ambulance exam split into paper items. One row each turned all six briefs to 3–1 or 4–0.
  **Rows should take the brief's own categories, routine and privacy terms as given.**
- **Check answer endings before reading a loss**: one answer stopped mid-sentence even with the 16,000-token limit.
- Open: the agents' lists (nine duplicate-claim pairs, about a dozen overstated titles, stale text, `i` codes without
  printed effect sizes, two fold candidates, Kraft et al. 2018 as an ingest candidate) are in `wave-6.md`.

## 2026-10-05 (late night) — wave 5's claim findings settled; the evidence parser stopped reading comments

- **Eleven duplicate claims merged** (`merge_claims.py`): judgments of learning into fluent illusions, teaching others
  into learning by teaching, SRSD writing into strategy instruction, SEL academic achievement into SEL behaviour and
  achievement, phonological into phonemic awareness, learner-centred relationships into teacher–student
  relationships, feedback use into feedback, retrieval-fails-without-encoding into pretesting (its title overstated:
  the studies show a failed attempt enhancing the encoding that follows), both expertise-reversal variants into
  `expertise-reversal-effect`, and the second pretraining claim into `pretraining-improves-transfer`.
  `principles/explicit-instruction-phonics` (adults) folded into `phonics`. **Not merged**: the Frydenberg (2007) and
  Honig (2021) pages, which are distinct findings of one study, not duplicates.
- **`okf_lib.parse_evidence_sources` now ignores HTML comments.** A merge keeps a differing write-up of a shared
  study in a `<!-- merged -->` comment, and the parser read it as a second entry, so six pages merged in #165 and
  this pass said "2 studies (3 entries)" and carried a duplicate `sources[]` item. Same rule as the reverse index.
- **Claim corrections** (three agents, each change from the page's own entries): 16 titles rewritten (slugs kept, old
  titles in comments, link text on 178 links); stale "no evidence" text on about 20 pages; `i` codes with no printed
  effect size set to `i?` (five pages, and two Slezak 2011 pages); `teacher-modeling-internalizes-reading-strategies`
  recoded qualitative q1; Furtak et al. (2012)'s .40 is now said to be the teacher-led minus student-led difference
  between studies; "reports the opposite" labels between claims measuring different outcomes relabelled.
- **Citations, checked against Crossref, DataCite or ERIC**: Sweet & Rupp (2012) → `10.5281/zenodo.3554649` on five
  pages (DataCite); Rupp et al. (2010) has no DOI, now its JTLA article page; the authorless "Relations between
  cognitive resources…" (2015, a Google Scholar link) is Miwa, Terai & Mizuno (2017), CELDA, ERIC ED579478, on five
  pages; "Marjorie Ceballos 2022" is Ceballos & Nutta (2022), ERIC EJ1380081, on six; the ZJNU community report is
  Gaofeng & Yeyu (2007), ERIC ED500172, on three; the primary-evidence links on the worked-examples and contingent
  scaffolding claims were unregistered DOIs, now Sweller & Cooper (1985) and Pratt & Savoy-Levine (1998); Gray et al.
  (2018) on phonics → `10.1007/s11145-017-9774-9`. Eight frontmatter titles with an unquoted `: ` (invalid YAML that
  only the lenient parser read) are quoted.
- **Rigour is not re-judged in a merge**: an agent lowered Cornelius-White (2007) r3 → r2 from the entry text and it
  was reverted, since rigour is coded from the article. Durlak et al. (2011) is still r2, r? and r3 on different pages.
- **Still open**: Van de Sande (2013) cites the JEDM homepage on five BKT claims (JEDM's Zenodo deposits probably carry
  DataCite DOIs); q codes on qualitative pages coded q2 (organization simulation, positioning students as sources) and
  a queue simulation coded `causal`; Ruan Gaofeng's name order; Bernard et al. (2009) and Castles et al. (2018) as
  ingest candidates; self-monitoring's sparse brief.

## 2026-10-05 (night) — conversion wave 5: 15 more pages; the biggest gain in fit so far

- **Fifteen pages converted** (`eval/page-triage/wave-5.md`): strengths-based approach, pre-reading questioning,
  instructor accessibility, feedback loops, validity/reliability/bias in classroom assessment, self-monitoring,
  process-based writing (which had absorbed three writing-response pages), modeling, holistic learning and phonics;
  the patterns fostering communities of learning, epistemic games, structured peer review, social-emotional learning
  and online course design. Only phonics has a claim testing its relationship; every page keeps a labelled default
  design with doses across sessions. Four more frontmatter DOIs corrected against Crossref.
- **Tested with 30 briefs (about $6.8): blind pairs 93–27 for the new pages** (complete 47–13, sparse 46–14);
  accuracy 3.27 → 4.17, decision value 3.72 → 4.53, **brief fit 4.07 → 4.60 and situation fit 3.83 → 4.57**, up on
  complete and sparse briefs alike. No answer was cut off (answer limit 16,000 tokens).
- **Losses came from one missing row, again: scarce facilitator time** (volunteers, busy shifts). Rows added to
  self-monitoring and feedback loops; feedback loops' sparse brief went 1–3 → 2–2 / 3–1. **Self-monitoring lost by
  overriding the brief**: asked for a "know / unsure / next move" pause, answers replaced it with the page's "tests, not
  feelings" rule. A row saying to keep a routine the brief names, with one check on its "know" line, took the complete
  brief 1–3 → 3–1 / 2–2. Its sparse brief still loses 1–3 (open). **When a brief names the routine it wants, a page
  must say how to run it well, not replace it.**
- Open: the agents' lists (13 duplicate-claim pairs, ~15 overstated titles, stale text, mis-coded impacts and kinds,
  two primary-evidence links that disagree with their citations) are in `wave-5.md`.

## 2026-10-05 (evening) — folds, merges and a claim cleanup before wave 5; merge_claims stopped dropping entries

- **Pages folded** (`merge_pages.py`, maintainer's go-ahead): `competency-based-learning-assessment` into
  `competency-based-assessment`; `creating-visual-representations` into `dual-coding`; three small writing-response
  principles (`involve-students-in-revision-process`, `avoid-appropriating-student-writing`, `respond-as-a-reader`)
  into `process-based-writing`; and across kinds `patterns/adaptive-learning` (a stub) into the principle,
  `patterns/reflective-practice` into `principles/reflection`, `principles/debate` and
  `principles/case-studiescase-based-learning` into their patterns, `principles/situated-learning` into the theory.
  Renamed (old slug an alias): `peer-feedbackpeer-review` → `peer-feedback`, `mentoringcoaching` →
  `mentoring-and-coaching`. **Not folded**: `scaffolding`/`scaffolding-and-fading` and
  `assessment-for-learning`/`formative-assessment`, each pair converted with a stated division of labour; and
  `patterns/game-based-mastery-learning`, which is misfiled rather than a duplicate.
- **Eleven duplicate claims merged** (`merge_claims.py`), among them the two dual-coding claims, the two seductive-details
  claims (now six studies), the cooperative free-rider claim into group rewards, the fiction/empathy claim into
  theory of mind, the two contrasting-cases claims, guided inquiry into guided discovery, and the second-hand
  deliberate-practice variance claim into its source's claim. Not merged: clear structure and signaling,
  inquiry and teacher-guided inquiry, the two autonomy claims (different propositions).
- **`merge_claims.py` dropped the folded page's write-up of a study both pages carried.** On nine entries across
  #163's and today's merges the write-ups differed (another finding, another quote): the tutor-background subgroup
  test vanished entirely. They are restored verbatim in `<!-- merged … restored verbatim -->` comments under the
  surviving entry, and the script now keeps a differing write-up that way itself.
- **Claim cleanup** (wave 4's list, three agents, each change grounded in the page's own entries): 27 titles
  rewritten to what their entries show (slugs unchanged, old titles in comments, link text on 500+ links), stale
  "no evidence yet" text on about 25 pages, recodes where the entry prints the statistic or the design (Macnamara
  2014's R² is not an effect size → `i?`, q4 → q3 as a meta-analysis of correlations; Alfieri 2011 is
  `quant-synthesis`; Chi et al. 2001 q2 on both pages; affiliation motive was blocked, not assigned → associational),
  and the CRAAP-checklist claim no longer cited as evidence that rubrics breed compliance.
- **Still open**: `cognitive-disequilibrium-motivates-conceptual-change` asserts a mechanism its own entry says it
  does not isolate (retitle); the germane-load claim's citation has no authors (a Google Scholar link); bare
  `[±]` markers after related-claim links in older claim Discussions; the sibling of
  `computer-based-no-better-than-individual-paper` still labels it "reports the opposite".

## 2026-10-05 (later) — conversion wave 4: 15 more pages; fit rose on sparse briefs for the first time

- **Fifteen pages converted** (`eval/page-triage/wave-4.md`). Principles: evaluating sources, ask experts, cultural
  and life experiences, universal design for learning, social interdependence, engagement, deliberate practice,
  graphic organizers, dual coding, digital learning and transfer of learning. Patterns: experiential learning cycle,
  authentic assessment, develop understanding and collaborative evaluation. No claim tests 11 of the 15 as a whole;
  every page keeps a labelled default design with doses across sessions. Stubs, duplicates and theory-like
  principles in the ranking were skipped for a fold. Six more frontmatter DOIs that disagreed with Key Sources were
  wrong and are corrected against Crossref.
- **Tested with 30 briefs ($6.85): blind pairs 86–34 for the new pages** (complete 40–20, sparse 46–14);
  accuracy 3.33 → 4.08, decision value 4.12 → 4.50, affordances 5.6 → 9.1 of 12. **Situation fit rose on sparse
  briefs (3.60 → 4.20), where waves 2 and 3 moved only complete ones.** The answer prompt now tells the answerer to
  write for a designer who has not seen the page. That fixes wave 3's "page, step 4" bias, but makes the numbers
  not strictly comparable with earlier waves.
- **Set the answerer's token limit high.** At 4,000 tokens the reasoning model cut off three NEW answers and no OLD
  one, because the new pages are longer. Each of those briefs went 0–4 until the answers were regenerated; the raw
  result was 81–39.
- **Two pages lost a complete brief 1–3, each for want of one situation row**: remote learners in a live expert
  consultation, and a product whose audience should not see the reasoning (split it from a decision memo). With the
  rows added: 3–1 and 2–2, and 3–1 and 4–0. **When a page loses, look first for the missing setting row.**
- Open: the agents' lists of overstated claim titles, stale "no evidence" text (including on the self-explanation
  claim #163 folded into), merge candidates and codes to recheck are in `wave-4.md`.

## 2026-10-05 — waves 1–3's open findings settled, before wave 4

- **Citations, Crossref-checked** (first author, year and title): the frontmatter `resource:` disagreed with Key
  Sources on ten converted pages, and the frontmatter side was wrong each time (another paper in the same issue, or
  no record): Jacobson & Spiro (both cognitive-flexibility pages), Numrich, Gellevij, Givens (and its year: 2019, not
  2020), Reigeluth (listed twice), Binder (`…12319` is an "Issue Information" record), Sachs, Hooley, and Vo & Morris,
  whose journal was invented (*Journal of Education for Business* 81(6) 315–320, not *J. Economic Education*).
  Setlhodi (2018)'s Key Sources DOI was a 2021 anthology reprint; it now carries the 2018 handbook chapter's own
  (`10.4018/978-1-5225-5085-3.ch010`). Kulik et al. (1990) has two registered DOIs (JSTOR and SAGE) for one paper;
  the last JSTOR one moved to SAGE's. `principles/social-presence`'s `https://example.org` placeholder link is gone.
- **Claim pages corrected from their own entries**: 16 overstated titles rewritten (slugs unchanged, old titles in
  `<!-- deprecated title -->` comments, link text on 155 pages; text inside comments left verbatim), stale "no
  evidence" text on 16 pages, `erroneous-examples-build-conceptual-knowledge` brought in line with its entry (grades
  4–5, no transfer), four recodes where the entry prints the statistic (community-partner conflict r ≈ −.4 → `q2 i3`,
  syllabus connection r = .569 → `i3`, refutational-text `i1` → `i?`, experimenter-underlining `i0` → `i?`), the
  parliamentary-debate survey `theoretical` → `associational r1`, and two wrong links. **Markers on design pages
  citing a retitled claim were not changed**: `fiction-reading-improves-empathy` now says the evidence is
  theory-of-mind, not empathy, and pages citing it `[+]` for empathy need a reading.
- **Eight duplicate claims folded** (`merge_claims.py`, each slug an alias): lateral reading into civic online
  reasoning; two interleaving pages into `interleaving-improves-inductive-learning` (which took the precise title);
  `self-explanation-prompts-…-worked-examples` and `self-explanation-improves-learning` into
  `self-explanation-improves-conceptual-understanding` (now four studies); `matching-instruction-to-styles-no-effect`
  into the learning-styles claim; `discussion-quality-drives-comprehension` and
  `structured-discussion-approaches-improve-comprehension` into `structured-discussion-methods-improve-comprehension`.
  **Not merged**: `goal-setting-improves-performance` and `specific-difficult-goals-…` (general against specific,
  different studies), and wave 1's principle pairs (`scaffolding`/`scaffolding-and-fading`,
  `assessment-for-learning`/`formative-assessment`), which are the maintainer's call.
- **Still open**: Brewer & Klein (2003)'s sibling claims still say "adult learners" (the entry says undergraduate
  business majors); Gentner et al. (2003) is `r3` on one claim and `r?` on two, which a read of the full article would
  settle; wave 2's Key Sources with no claim page (Patall et al. 2008, Reeve, Richland et al. 2007, Abedini et al.
  2021, Champion 2015); the strategy near-duplicates.

## 2026-10-03 — the four pages wave 3 skipped: two duplicates folded, two theories absorbed

- **`principles/self-regulation` folded into `self-regulated-learning`** (its slug an alias, beside `metacognition`).
- **`principles/explaining-their-thinking` renamed `principles/self-explanation`** (the old slug an alias), so the
  principle carries the name of its element, `elements/self-explanation`, as worked examples does. Its body is
  unchanged and still unconverted.
- **`principles/behaviorism` folded into `theories/behaviorism`, and `principles/social-learning` into
  `theories/sociocultural-theory`** (maintainer's decision): the page described learning through interaction and
  cited sociocultural perspectives, not Bandura's observational learning, so not `social-learning-theory`.
  Cross-kind, so links were repointed and no alias was kept; each body is in a `<!-- merged -->` block.
  `update_links_for_renames.py` stamped an `id:` and the old slug as an alias onto the sociocultural theory; both
  were removed, since theories carry no id and an alias cannot cross kinds.

## 2026-10-02 (late night) — conversion wave 3: a situation table on every page; fit barely moved

- **Fifteen more pages converted** (`eval/page-triage/wave-3.md`): the principles guided practice, error analysis,
  cognitive activation, goal setting and monitoring, cognitive flexibility, multimodal instruction, game-based
  learning, reflection, experiential learning and epistemic cognition, and the patterns blended learning, concept
  attainment, elaboration theory, constructive alignment and structured academic controversy. Behaviorism and
  social learning (theories in all but folder), explaining-their-thinking and self-regulation (duplicates) were skipped.
- **New in the brief: `## Fitting the design to a situation`**, the three facts that most change the decision and a
  `| If the brief says… | Then change… | Basis |` table, each row a claim link or marked untested (153 rows, 94 on a
  claim). Described in `principle-pattern-authoring.md`.
- **Tested with 30 briefs ($4.58): blind pairs 101–19 for the new pages**; accuracy 4.07 → 4.52, decision value
  4.05 → 4.52, affordances 5.8 → 8.8 of 12. **Situation fit rose only on complete briefs** (anchored 4.00 → 4.13,
  brief fit 3.90 → 4.07) and not on sparse ones. Gemini gives fit ≈ 5 to everything, and a pairwise "more fitted"
  question matched the overall pick 118 of 120 times, so **these graders cannot measure fit apart from quality**; a
  real test needs briefs that differ in one fact. **Guided practice lost both briefs 1–3** to the old page's concrete
  plans, the wave 1 lesson again: a default design less concrete than the old guidance loses, and a situation table
  does not make up for it.
- **Reworked the next day** (`wave-3.md`, "Rework"): both losing pages lacked **a dose and a progression across
  sessions**, which the winning old answers had. With those added, error analysis's complete brief went 1–3 → 3–1 and
  guided practice's 1–3 → 4–0 (sparse 1–3 → 2–2); guided practice also stopped deriving a success threshold from a
  retrieval-practice claim, which graders called an import. **Give a default design a multi-session arc, not only a
  lesson.** Answers that cite the page's structure ("page, step 4") are marked down; that is the answer prompt's
  doing, and it biases these tests towards the old pages.

## 2026-10-02 (late night) — conversion wave 2: 15 more pages, and no page lost

- **Fifteen more pages converted** (`eval/page-triage/wave-2.md`): the patterns collaborative learning, competency-
  based learning, Gagné's nine events, debate and anchored instruction; the principles community of inquiry,
  communities of practice, cognitive disequilibrium, community-based learning, inquiry-based learning, autonomy,
  analogical reasoning, adaptive learning, competency-based assessment and immediate feedback (30 to 83 inbound
  links). The brief now requires a **labelled default design** wherever no claim tests the page's relationship;
  13 of the 15 needed one.
- **Tested with 30 briefs ($4.67): blind pairs 113–7 for the new pages, every brief won**, unanimous on 23;
  accuracy 3.88 → 4.72, decision value 4.18 → 4.68, affordances 7.2 → 10.5 of 12. **Brief fit is flat** (3.75 →
  3.68): the format makes answers more accurate and decisive, not more fitted to the brief. Wave 2's open list
  (wrong-claim links on the old adaptive-learning page, overstated titles, stale text, three citation mismatches,
  merge candidates) is in `wave-2.md`.

## 2026-10-02 (late night) — before wave 2: four converted siblings absorb their duplicates

- **Folded** (maintainer's decision): `principles/spaced-practice` into `spaced-learning`, `cognitive-apprenticeship`
  into `scaffolding-and-fading`, `explicit-instruction` into `direct-instruction`, `metacognition` into
  `self-regulated-learning`; each slug an alias. `principles/audiobooks` folded into `elements/audiobooks` and
  `patterns/cognitive-load-theory` into `theories/cognitive-load-theory` (cross-kind: links repointed, no alias),
  and `patterns/cognitive-flexibility-theory` moved to `theories/`. `merge_pages.py` folds across kinds when the
  fold is given as `kind/slug`.

## 2026-10-02 (late night) — conversion wave 1: the 15 most-linked canonical pages

- **Fifteen single pages converted** to the conditional-model format (`eval/page-triage/wave-1.md`): thirteen
  principles (cognitive-load management, annotating, check-ins, chunking, assessment for learning, active
  learning, clear structure, collaborative learning, building empathy, accessible vocabulary, authentic
  audiences, activation, scaffolding) and two patterns (case-based learning, think-pair-share), 113 to 395
  inbound links each. One agent each from a single-page brief; where a converted sibling exists the page owns
  the more general relationship and places the sibling inside it. Checked by script as the pairs were, plus
  every quoted number found on a cited claim page.
- **Tested with 30 briefs ($4.46 with the rework): blind pairs 100–20 for the new pages** (complete 44–16,
  sparse 56–4); accuracy 3.95 → 4.78, decision value 4.15 → 4.78, affordances 7.5 → 10.7 of 12. DeepSeek's
  pairwise picks lean to the first answer shown. **Accessible vocabulary lost its complete brief 0–4** to the old
  page's concrete plan; a default-design section restoring that plan, each step labelled with its evidence,
  brought it to 2–2. **Where no claim tests a page's relationship, keep the old page's concrete design as a
  labelled proposal**: a rewrite that leaves only caveats loses, as PBL did.
- **Most of these pages have no claim that tests their own relationship**, and say so; the wave's list of
  overstated claim titles, stale claim text, two citation mismatches and merge candidates is in `wave-1.md`.

## 2026-10-02 (night) — every principle and pattern triaged; nothing moved yet

- **`eval/page-triage/triage.tsv`** (`scripts/triage_design_pages.py`, README beside it) classes all 837
  principle and pattern pages as canonical, duplicate, variant, design or misfiled, from two model runs
  (GPT 5.6 Luna and DeepSeek V4 Pro, $1.80), each page shown with its ten nearest same-kind pages. They agree
  on 64% of principles and 48% of patterns, systematically: DeepSeek calls single-setting designs "variants"
  and recommendation pages "canonical", GPT draws those lines where the settled rules do, so the verdict is
  agreement, else design-over-variant, else GPT with a review flag. **Writes no page; every move is a
  maintainer decision** (where designs live; merging duplicates; moving misfiled pages).
- **Results**: canonical 197 principles and 64 patterns (64% of inbound links each); 121 patterns are
  designs; 46 duplicates (20 point at a target with fewer inbound links, so direction is decided at merge);
  138 misfiled. **The conversion core is ~100 pages**: 106 canonical pages have 5+ inbound links, 15 already
  converted. **Seven converted pages are classed as variants or duplicates** (`principles/cognitive-load-theory`
  of `cognitive-load-management`, `scaffolding-and-fading`, `self-regulated-learning`, `cooperative-learning`,
  `direct-instruction`, `peer-discussion`, `patterns/team-based-learning`): fold their siblings into them or
  port the conversion before the next wave.

## 2026-10-02 (night) — a `designs/` kind

- **`designs/` is the tenth content kind** (maintainer's decision): a design for one setting, course,
  population or product, which the settled rule says is never a pattern. It carries `id:`, resolves in
  `wiki-index.json` as `design`, takes the Design template below, and Lazuli-generated design
  descriptions go there. Every kind list knows it, and `check_nav_coverage` passes. The triage's design
  pages move in a separate change, by `scripts/move_pages_kind.py`, which repoints their links (a move
  across kinds cannot be carried by an alias).
- **The README's page-count table is generated** (`build_indexes.py`, between `page-counts` markers; CI runs
  `build_indexes.py --check`). It was hand-written, so it listed no designs and carried September's counts. The
  dashboard's editable folders and the MCP search description now include designs (and, for the dashboard,
  processes and methods, which it had never allowed).
- **The triage was applied** (`eval/page-triage/README.md`): a third model settled 270 of the 305 flagged rows;
  188 pages moved to their kind (115 to `designs/`), and 22 duplicate principles and patterns were folded
  into 21 pages by `scripts/merge_pages.py`, each fold's slug an alias of its survivor and its body kept in a
  `<!-- merged -->` block. Not moved, on reading: five general patterns the models called designs, and six
  pages classed as claims.

## 2026-10-02 (evening) — batch 12 landed; the PBL pair reworked and re-tested

- **Batch 12** (`eval/deep-dive/principle-pattern-pairs/topics.txt`): re-run on a new key from the cached
  articles; 63 fetched, 57 ingested, 4 validation failures, 2 out of scope, $0.33 (v136). 276 claims, 852 new
  files. Verify stopped on three generated header lines (below); the post-verify steps were run by hand: 593
  claim links, 150 page links, kind/rigour and dimension cells for the new entries. **The load-bearing check's
  10 failures are settled, 0 open**: Metin (2022)'s prose t = 6.964 is the control SD in its own Table 5
  (t = 6.678), now said on the entry; Blosser (1993) reports Basili & Sanford's (1991) study second-hand;
  Ceballos & Nutta (2022) is a practice-to-theory article, not a review; Clinton et al. (2017)'s "did not
  affect" time is now "no reliable difference". Seven dismissed as judge errors, chiefly **a manuscript's
  "please cite as" line is not the registry**: Crossref records Clinton et al.'s chapter
  (10.4018/978-1-5225-1005-5.ch010) under the title the pages give.
- **#144's three claim pages had no citation or codes line in the body**, so every batch wrote "none recorded
  yet" on them, and `sync_evidence_codes` would have replaced their DOI resources with manuscript links. Each
  entry now opens with a Crossref-checked APA citation and a codes line matching its frontmatter. **An evidence
  entry must open with its citation line**: the tools take the first link in the entry as its resource.
- **The PBL pair is reworked** from batch 12's re-analysis of a PBL meta-analysis (Walker & Leary 2023; 353
  outcomes): as a curriculum format PBL's average effect is modest (g = 0.27), ranges from −1.26 to 1.91, may
  be inflated by publication bias (g = 0.103 after trim-and-fill), and is not predicted by tutor background;
  guidance for novices leads, and productive failure is a narrower configuration. **Re-tested on the same two
  briefs: it beats the old pages 7–1 and #149's version 8–0** (decision value 4.75 → 5.0, brief fit 4.25 →
  5.0, $0.33). Part of the gain is the new evidence rather than the rework: the shared reference now holds the
  Walker & Leary claims, which the earlier versions could not cite.

## 2026-10-02 (later) — the ten new pairs, tested with briefs: they help, except problem-based learning

- **Same design as the 2026-10-01 format study** (scratch only, briefs unseen by the page writers): 20 new
  briefs, one complete and one sparse per pair; Kimi K3 answered each from one version's two pages, with
  frontmatter and HTML comments stripped as a reader sees them (OLD = main before #149, NEW = after); Gemini 3.8
  Flash and DeepSeek V4 Pro graded against every claim either version cites, on the six affordances plus
  accuracy, decision value and brief fit, and blind in pairs, both orders. $4.31.
- **Result.** Affordances 6.8 → 11.1 of 12 (sparse briefs 3.7 → 10.5: the old pages gave nothing to elicit
  from); accuracy 4.30 → 4.80; decision value 4.53 → 4.95; brief fit 4.12 → 4.62, both graders agreeing in
  direction on every measure. **Blind pairs 68–12 for the new pages**, unanimous on 13 of 20 briefs; answers were
  of similar length (median 554 against 593 words), though the new pages are 1.4–6× longer.
- **Problem-based learning lost, 3–5.** The new pair builds its model on the productive-failure and
  minimal-guidance syntheses, and answers followed it into a problem-first design for novice pharmacy students
  and an engineering course; graders called that conflating PBL with productive-failure mathematics studies,
  and preferred the old pages' faded worked examples and explicit routines for novices. **The PBL pair needs
  rework**: lead with guidance for novices and say plainly that no claim here tests PBL curricula.
  Retrieval practice / team-based learning tied 4–4, every judgement favouring whichever answer came first:
  no signal either way.

## 2026-10-02 — ten more principle–pattern pairs in the conditional format; batch 12 blocked on an expired key

- **Ten pairs rewritten as conditional models** (`principle-pattern-authoring.md` lists them): cooperative
  learning, direct instruction, mastery learning, multimedia learning, problem-based learning, self-regulated
  learning, peer discussion / peer instruction, scaffolding and fading / cognitive apprenticeship, cognitive
  load / 4C/ID, retrieval practice / team-based learning. One agent per pair from a brief (scratch, not
  committed): 3–6 core claims read in full and described only from their claim pages, at least one limiting
  claim, markers under `strength_cap`, every claim either page cited kept (in the model or under Further
  evidence, labelled with its current load-bearing status), the old body verbatim in a `<!-- deprecated -->`
  block, and Design Decisions, Related, Examples and Key Sources kept. Checked by script against each old page:
  no old line lost, no frontmatter key changed but description/status/generated, no live claim dropped, no
  marker above cap, no broken link. Not yet tested with briefs as #144's three were; that is the next step.
- **What the agents found, open:** no claim tests 4C/ID, team-based learning or whole PBL curricula as a
  whole; `whole-task-performance-improves-transfer` is a design argument titled as an effect; the
  cooperative-learning free-rider and group-rewards claims share three entries and overstate them; the
  direct-instruction claim's opening still says "particularly for novices"; `self-regulated-learning-improves-
  achievement` pools performance, strategy use and motivation; several claims still say "no evidence yet"
  beside entries; Roediger & Karpicke 2006 is n=180 on one claim and n=300 on another; the #144 claim pages
  (`fading-and-principle-prompts-…`, `worked-example-problem-sequences`) have no parseable codes line, so their
  headers read "none recorded yet" and their cap is W.
- **Links inside HTML comments no longer count.** `build_reverse_index.py` and `check_evidence_markers.py`
  strip `<!-- -->` first, so text kept in a deprecated block is not a citation, an edge or an evidence-profile
  entry (11 edges dropped from two gap-fill pages that already had such blocks).
- **Batch 12** (`eval/deep-dive/principle-pattern-pairs/topics.txt`, 63 articles fetched) **produced nothing:
  the OpenRouter key in `/etc/eval-harness.env` has expired** (HTTP 401 on every call). Its writes were
  reverted. With a new key, re-run generation for `--label batch-12`; the articles are cached.

## 2026-10-01 (evening) — every batch codes its new evidence on the shared dimensions

- **`run_scrape_batch.py` now runs `code_evidence_axes.py --new --code` then `--contrasts`** after kind and
  rigour: each new evidence entry becomes up to four cells (learners, goal, conditions, the contrast, outcome,
  direction, design; `evidence-dimensions.json`), coded from the article the batch fetched, in a call
  separate from extraction (a study record in the same call cost GLM most of its passes). The store is
  `eval/runs/evidence-axes/cells.ndjson` (ignored; the pilot's run `a`, renamed), read by
  `render_evidence_map.py`. Writes no page; about $0.0025 an entry, $3 cap.
- **A cell's quote is checked against the whole article**, not the 30,000 characters the coder sees: the
  entry's own verbatim quote often sits in a Results section past that cut, and the coder reuses it. The cut
  check had failed 35 of the pilot's 528 cells, now 434 verified.
- **Prompt v137 (contrast and direction on every evidence entry) is benchmarked, not adopted; `CURRENT`
  is v136.** Same day, same flags (`eval/runs/bench-axes-v136`, `-v137`): validation 9/10 both, first-attempt
  passes 6 and 5, GPT judge 9/10 (4.28) against 10/10 (4.20), $0.0088 against $0.0095 a passed article,
  output JSON 5–10% longer, all within this benchmark's noise. 65 of 65 entries carry both fields and none
  trips the validator's warnings. Against GPT coding the same entries from the articles: the two agree on
  whether an entry has a contrast in 57 of 65 cases and on direction in 43 of the 57 where both name one. GLM
  wrote `0` never, and 12 of its 13 `ns` were `ns` for the reference too. Most of the 14 disagreements are
  omnibus or interaction results (`+` against `mixed`) or the same finding framed from the other side, not
  errors. The post-batch coder (above) records the same two fields with learners, goal, conditions and
  outcome as well, so v137 adds only having them in the extraction itself, for about $0.0007 an article.
  Adopt it only if they are to be written onto the claim page, which needs an ingest change and a decision
  on where on the page they go.
- **The docs site's search index is one entry per page** (`docs_hooks/search_trim.py`, #147): 91,222
  entries and 66 MB (12.8 MB gzipped) became 8,691 and 9.2 MB (1.7 MB). Section-level search is the MCP
  server's.

## 2026-10-01 (later) — one vocabulary for the evidence and design dimensions; the spec reads the new format

- **`evidence-dimensions.json`** (root, beside `evidence-scales.json`) defines once the dimensions three works
  had named separately: the evidence-axes coder's L, G, C, D and O, the impact comparison record
  (`methods/impact-evidence-comparison.md`, observations' `impact_context`) and the six principle–pattern
  affordances (`principle-pattern-authoring.md`). Nine dimensions (learner state, goal, valued goal,
  conditions, design variable, assignment, outcome, effect, diagnosis), each with its controlled values and its
  name in each work. `scripts/evidence_dimensions.py` is its only reader; `eval/evidence-axes/axes.json` is
  gone. "randomized" is canonical, "randomised" an alias, so cells coded before still read. `lint.py --type
  dimensions` fails on a value defined twice, an alias or crosswalk naming a value that does not exist, or a
  guide affordance no dimension maps (both verified by mutation). Two dimensions have **no evidence side**:
  the learner's valued goal and diagnosis are design-only, since studies rarely report either.
- **learning-design-spec reads the conditional-model format** (that repo's decision 0020, finding 0032):
  `planning-patterns` reads a principle or pattern page by the role of each section, either shape, and takes
  a page's observation-and-adaptation table into its phases. #144 merged after it, and #140–#142 are closed.

## 2026-10-01 — the conditional-model page format, tested independently: it helps, if the evidence stays

- **#144 rewrote three principle–pattern pairs** (worked examples, spaced learning, formative assessment) as
  conditional models (`principle-pattern-authoring.md`): observed response → uncertain state hypotheses →
  discriminating observation → next activity → response at a stated horizon, with the learner's valued goal kept
  apart from the designer's objective. Its own audits were the author scoring known cases. **An independent test**
  (scratch only, not committed, so the briefs stay unseen): 12 new briefs, 4 per topic, half complete and half
  sparse; Kimi K3 answered each from one version's two pages only; Gemini 3.8 Flash and DeepSeek V4 Pro graded
  blind against one shared reference (every claim either version cites), on #144's six affordances plus
  accuracy, decision value and brief fit, and in pairs, both orders. About $5.6 in all.
- **Result.** Affordances 7.0 → 12.0 of 12 (by construction, the rubric is the format's own); accuracy 3.71 →
  4.83; decision value 4.21 → 4.88; blind pairs **38–10 for the new format**, unanimous on worked examples and
  spacing. But it **lost formative assessment 7–9**, the page the rewrite cut from 17 claims to 1: graders called
  its answers abstract, and the old ones concrete and better evidenced.
- **So the removed claims are restored** (maintainer's decision), below each page's own evidence, markers capped,
  each labelled with how far its sources have been checked, and the formative-assessment pattern's Design
  Decisions are back. Re-tested as a third arm: it **beats the old pages 35–13 and wins formative assessment
  9–7**, ties the pruned version 25–23, and lifts brief fit 4.12 → 4.50. Restoring evidence did not dilute the model.
- **The format is the direction, and learning-design-spec must be updated to read it** (maintainer's rule: adopt
  it if it serves the theoretical goals better). These pages no longer carry `### Target Learners`,
  `### Target Learning Goals` or `#### Requirements`/`#### Constraints`, which the spec reads. Caveats: one
  answerer, two graders, 12 briefs; on worked examples part of the gain is #144's source corrections, not format.
  The cleanest format test, formative assessment, is the narrowest win.
## 2026-10-01 — evidence axes, a pilot: what the evidence can say for a given designer's learners

- **`eval/evidence-axes/`** codes evidence entries as **cells** on five axes, learners (L), goal properties
  (G), conditions (C), the design variable changed (D) and outcome (O), each with a result direction and
  design (then `axes.json`, now `evidence-dimensions.json`; ΔO = f(L, G, C, do(D))). `scripts/code_evidence_axes.py` codes from the study's text,
  with a verbatim-checked quote per cell; `--contrasts` names each cell's contrast canonically ("spaced vs
  massed", "longer vs shorter gaps") and flags cells coded the other way round. `scripts/render_evidence_map.py
  <page> --profile <designer>` renders one table per Design Decision: contrasts as rows, outcomes as columns,
  each cell keeping status (known / extrapolated / associational / hypothesized), directions, impact bin,
  experimental count and fit to the designer's learners apart, and **no score or ranking**, so the designer
  makes the outcome weighting and extrapolation calls. Nothing writes to a wiki page.
- **Pilot on the 10 Design Decision pages** (226 entries, 528 cells, $0.56): **learner expertise is not reported
  in 78% of results**, element interactivity in 80%, setting in 60%; only 2 cells are a powered null against
  34 inconclusive `ns`; the commonest outcome is pooled "general achievement". Against S1–S3's learners, 1, 12
  and 15 cells are known and about 300 extrapolated, mostly because the axes are unreported. Known limits:
  verbatim quotes that are not findings, misfiled design variables, fragmented contrast labels, no agreement
  check yet, not yet tried by a designer.
- **Three pieces of work now name the same dimensions**: this pilot's axes, #143's comparison record
  (`methods/impact-evidence-comparison.md`: learner state, assignment, activity and context, objective, outcome
  instrument, effect construction, horizon) and #144's page affordances (`principle-pattern-authoring.md`:
  initial state, transition, target, expectation, diagnosis, significance). **They should become one vocabulary**,
  held once as data like `evidence-scales.json`, before any of them is written into pages at scale.

## 2026-09-30 (late night) — design decisions on 10 canonical pages: more sound decisions, not yet more of them

- **`## Design Decisions`** (brief: `eval/design-decisions/BRIEF.md`) now sits on elements/feedback, practice,
  spaced-repetition, simulation, debrief, worked-examples, principles/retrieval-practice, gamification,
  patterns/direct-instruction and formative-assessment: about 64 decisions, each a designer's question with a
  Default, Changes when, Tested with and Not settled line, every choice citing a claim page, markers under
  `strength_cap`, cited claims added to the page's Claims list. **To extend it, give an agent the brief and
  a list of pages; do not write decisions a claim page does not state.**
- **Measured on S1–S3** (Italian A1, nurse onboarding, algebra), two wiki-only answers before and two after
  on a frozen pre-pilot checkout, one length-matched no-wiki baseline each, a GPT grader (anchored rubric
  ×3, plus a blind decisions-only test over three orders; $0.08; scratch files, not committed).
  Rubric mean before → after (baseline): S1 4.4 → 4.5 (4.33), S2 4.2 → 4.7 (4.33), S3 4.7 → 4.77 (4.4).
  Relevance S2 3.67 → 5; accuracy S2 4.17 → 5 (baseline 3 everywhere). **Share of decisions judged sound,
  blind: S1 77 → 86% (baseline 87), S2 92 → 96% (81), S3 87 → 92% (84).** But the baseline still ranks
  first blind in all three and leads decision value (4.33–5 against 4.0–4.33), because it makes 28–31
  decisions to the wiki's 19–21: **the pages made the wiki's decisions better, not more numerous.** Two
  runs a condition, so differences under ~0.3 are noise. What the after-answers still lacked was a way
  to **select patterns by learning goal and learner conditions**: agents searched by context ("mobile",
  "language", "algebra") and reported "no pattern for this course", while the one answer that did well (S2)
  took 4C/ID, a general pattern, and built the course from it. Domain claims were also missing (medication
  safety, EAL maths). The next measurement is dose: decision sections on ~40 canonical patterns and
  elements, with their Target Goals, Target Learners and Requirements/Constraints backed by claims so a
  pattern can be chosen for a goal, re-run on the same three scenarios. **Not** course- or context-level
  patterns: see the settled item on what a pattern is.
- **Cleanup in the same change.** Nine load-bearing failures fixed (0 open): D'Orazzi & Hajek 2022 is a
  student questionnaire study, not a teacher-and-learner one, so the Italian-motivation page's teacher clause
  is flagged as unconfirmed; Harkins et al. is **2020** (Crossref and ERIC), not 2021, on 9 pages, and a
  non-randomised q2 with `i?`; Ozturk (2023)'s link was the YouTube film it analyses, now its ERIC record;
  Gil's Table 10 contradicts its own prose; KOKU's focus group was staff; three titles retitled
  (Harkins, Ellis 1991, funds-of-knowledge labs). Fourteen other titles that overstated their evidence were
  rewritten in text (interleaving, seductive details, rewards, feedback use, structured peer assessment,
  and others; slugs unchanged, old titles in comments, link text updated). The three van Gog et al. (2011)
  pages now agree (n=96; problem–example pairs did not beat problems only); two unresolvable Gollwitzer &
  Sheeran DOIs in prose now point at the implementation-intentions claim; 17 bare evidence markers with no
  claim behind them were removed on the DragonBox, simulation-based medical training and after-action review
  pages; stale "no evidence yet" text on five claims describes what is recorded.

## 2026-09-30 (night) — named syntheses attached; S1 re-graded properly; where the wiki's value is and is not

- **Targeted pass** (`eval/deep-dive/adult-language-learning/SYNTHESES.md`): candidates from two signals,
  OpenAlex's citation-ranked meta-analyses per topic (`title_and_abstract.search:<topic>` plus a synthesis
  filter; free-text `search=` with a citation sort returns noise) and syntheses a model names (a recall aid
  only). Four agents attached **15 syntheses to 25 claims** (Norris & Ortega 2000, Spada & Tomita 2010, Goo et
  al. 2015, Lyster & Saito 2010, Li 2010, Lee, Jang & Plonsky 2015, Saito & Plonsky 2019, Ngo et al. 2024, Kim &
  Webb 2022, Webb et al. 2023, Uchihara et al. 2019, Nakata 2015, Boers & Lindstromberg 2012, Gollwitzer &
  Sheeran 2006, Kizilcec & Cohen 2017, Wong et al. 2019, Sailer & Homner 2020) and created four claims
  (corrective feedback overall, implementation intentions, gamification, formulaic sequences). Most were read
  as **abstracts only: publishers' robots.txt and 403s block their PDFs**, and the pipeline respects both;
  `fetch_article.py` gained an `oa` source for the open-access copies that are reachable. Five were dropped
  for having no readable text. Several syntheses **contradict or narrow** the claim they joined (ASR practice
  alone vs with peers; reading vs listening; explicit teaching for simple rules), and two titles were
  corrected in text. Uchihara et al. 2019 is q3 (a meta-analysis of correlational studies), not q4.
- **The first S1 grading was not sound, and the numbers above it should not be quoted.** Its "overall" was
  a holistic judgment the rubric never defined, the grader shared a model with the baseline, and the baseline
  answer was 387 words against ~1,050. Re-graded with a GPT grader, anchored criteria, overall as the mean of
  five, three repeats, and a **length-matched baseline** (`scratchpad` only, not committed):
  rubric mean — wiki before the deep dive 4.4, after it 4.6, after the syntheses 4.6, wiki + live search 4.2,
  no-wiki baseline 4.27. The baseline leads on relevance (5 against 4.3) and decision value (4.3 against 4.0);
  the wiki leads on accuracy (5 against 3) and traceability.
- **Blind, decisions only** (citations stripped, six plans, three orders): the length-matched baseline ranks
  first on breadth (30 decisions), but only **70% of its decisions are sound, against 84–89% for the wiki**
  plans, and the syntheses pass cut the wiki's questionable decisions to the fewest of any plan. **Checked
  against registries, the baseline's citations** exist (45 of 47) but 11 of the 29 checkable ones carry a
  detail the abstract lacks or contradicts, and 16 cannot be checked. A short baseline invented two.
- **So the wiki's value is precision and verification, and its gap is breadth of decisions.** The evidence
  exists; the design pages do not turn it into decisions: element/practice (915 inbound links) cites 6 claims,
  element/feedback 4, and no design page links the new syntheses. **Next: a design-decision layer on the
  canonical pattern and element pages**, built from the claims they should cite, and measured with the blind
  decision test. Live search at answer time did not beat the wiki alone (4.2); it is more useful as an
  ingest-queue generator, and its queue overlapped this pass.

## 2026-09-30 (later) — did the deep dive make the wiki more useful? Scenario S1 says: barely

Usage scenario S1 (Italian A1, adults, self-paced mobile) was re-run with the same brief after batches 10
and 11 and the nine hubs, and graded with the same rubric (scratch files, not committed). Overall
usefulness **3 → 3**, against the no-wiki baseline's 3.5; relevance 3 → 3.5; traceability 5, accuracy
4 and gap honesty 5 unchanged; every spot-checked statement matched its page. **The hubs changed no
design decision** (their "input first, then output" is what the baseline already says); two new claims
did (a realistic daily dose, 174 s against the 10 minutes asked; metalinguistic feedback better at once,
recasts more durable), each one study. The ~100 articles mostly added one-study `q2` claims on
mismatched populations (children, EFL cadets, undergraduates) and second-hand claims from reviews.
**What the baseline has and the wiki lacks is a handful of named syntheses** (Norris & Ortega on
explicit instruction, implementation-intention meta-analyses for dropout, ASR pronunciation feedback),
which an ERIC topic sweep does not reach: its open full text in this area is small classroom studies.
So depth by topic sweep adds volume, not decisions. The next test is a targeted pass on named
syntheses, attached to existing claims so they gain second studies. The first S1 run also found
**search ranked each hub below its fragments** (drafts are penalised); hubs now carry
`canonical: true`, rank first when the query names them, and fragments' results carry `canonical_page`.
Also fixed: the Frolli et al. (2023) subclaim still said articles were "disproportionately hard",
which the observation record had already shown the paper never measured.

## 2026-09-30 — the deep dive's theory layer: nine SLA hubs, batch 11, and a stale-verdict bug

- **Theory pages are framed one source at a time**, so the wiki had three fragments of Krashen, three
  of Swain and none that said what either theory claims. **Nine canonical hubs** now exist, each
  linking its source-framed variants (which stay) and the claims that test it, with markers under
  `strength_cap`: `krashen-input-hypothesis-monitor-model`, `swain-output-hypothesis`,
  `long-interaction-hypothesis`, `schmidt-noticing-hypothesis`, `skill-acquisition-theory-second-language`,
  `l2-motivational-self-system`, `willingness-to-communicate-in-l2`,
  `usage-based-second-language-acquisition`, `foreign-language-anxiety`. Descriptions are compiled
  **only from the fetched articles** that discuss each theory (listed in an HTML comment on the page),
  primary works are Crossref-verified but unread, and every hub is `status: draft` for that reason.
  The brief is `eval/deep-dive/adult-language-learning/HUBS.md`; use it for the next area's hubs.
  Variants that are rivals or descendants (Labov's monitor model, Wen's output-driven hypothesis,
  ACT*) are linked as neighbours, not called variants.
- **Batch 11** (`topics-gaps.txt`, ERIC 30): 24 generated, 23 ingested (182 pages), 1 validation
  failure, 14 first time, about $0.11. It supplied skill-acquisition, negotiation and focus-on-form
  sources batch 10 had not reached. **It stopped at verify, falsely**: the hubs had been committed
  mid-batch without their `> **Evidence** ·` lines, and the batch's profile step added them, which
  verify rightly refuses as non-citation edits. **Do not commit hand-written pages while a batch is
  running.** The post-verify steps were run by hand.
- **Adding the kind span in #134 made every load-bearing verdict stale**, so the check re-judged
  entries that had passed and spent its budget doing it. `check_load_bearing.units()` now strips the
  span before judging and hashing, and the earlier verdicts apply again. The re-judge's 9 failures
  were read anyway: 4 real and corrected (Kuhn & Crowell 2011's "do not develop on their own";
  Klahr & Nigam 2004 bears on guidance vs discovery, not guided inquiry; Cornelius-White 2007's
  correlational evidence, so the claim now reads "are associated with"; Wood et al. 1987's "in every
  set"), 5 the judge's (truncated author lists twice, an online-first year, two fair readings). **A
  field added to the codes line must be left out of every digest that keys a verdict.**

## 2026-09-29 (night) — every evidence entry carries a kind and a rigour; `q` is the design tier

- **Maintainer's decision, after the 38-entry pilot**: `q` ranked every study on the causal-design
  ladder and so called a careful qualitative study low quality. Each entry now also carries its
  **kind** (`causal`, `quant-synthesis`, `review`, `associational`, `qualitative`, `design`,
  `theoretical`) and its **rigour 1–3 judged by that kind's own criteria**
  (`eval/kind-rigor/RUBRIC.md`, `evidence-scales.json`), as a span on the codes line
  (`qualitative · r3`) mirrored to `sources[]` as `kind:`/`rigour:`. **`q` is unchanged and kept**,
  read as the design tier, because the design side and `strength_cap` read it.
- **`scripts/code_kind_rigour.py` coded all 3,806 entries, $6.92** (GPT, one pass, on the fetched
  article for 3,176, the abstract for 459, the entry alone for 171). **Rigour is never judged from
  the wiki's own paraphrase**: with no text of the study it is `r?`, and it is `r?` wherever the
  abstract cannot show the kind's criteria. Decisions are in `eval/runs/kind-rigor/coded.ndjson`
  (ignored), keyed by the entry's text, so an edited entry is re-coded and an unchanged one never
  paid for twice. Verified by parse: 3,036 claim pages, 0 source entries added or dropped, 0 other
  keys changed, and the body diff is only codes lines and header lines.
- **Of 1,070 distinct studies**: 37 qualitative studies are `r3` against 6 causal ones (few trials
  here are pre-registered and powered); `r?` is mostly meta-analyses (105 of 147) and trials (96 of
  233), which are known from abstracts. **Fetching those full texts is what would settle them.**
- Claim headers lead with kind and rigour (`1 study · qualitative r3 · q1 · n=10`; q goes bare
  beside kinds so "argument or single case" never sits next to "qualitative r3"), design pages'
  evidence lines count studies by kind, `evidence.md` has a kind × rigour table, and the docs
  legend explains both. **Batches code their new entries** after the verify step (`--new`, $2 cap).
  The extraction prompt does not ask for them: coding from the article afterwards is cheaper than a
  prompt change and a benchmark, and keeps GLM's job unchanged.

## 2026-09-29 (evening) — batch 10, the adult language-learning deep dive

- **75 ERIC articles from `eval/deep-dive/adult-language-learning/topics.txt`, all ingested** (541 pages,
  0 rejected), 55 of 75 first time, about $0.27 billed ($0.0037 an article on v136, Sail Research for
  71). Every source quote passes the grounding rule; 212 of 215 decimal statistics appear in their
  articles. The batch brought SLA theory pages the wiki lacked (output hypothesis, noticing, L2
  motivational self system, usage-based development, willingness to communicate), several in two or
  three near-duplicate versions; Long's interaction hypothesis and skill-acquisition theory are still
  missing. Next: consolidate those, link the design pages, and re-run usage scenario S1 (Italian A1).
- **The claim links of #132 made 434 claims load-bearing** (3+ design pages), so the batch's check
  judged older claims it had never read, and 15 failed. All are settled: 11 corrected (Adesope &
  Nesbit 2012 and Trypke et al. 2023 had been worded as the opposite of their abstracts on the
  redundancy pages; Kulik 1990's "requires added time"; five qualitative, survey or proposal studies
  titled as causal findings, retitled to what was observed with their scope, and recoded q1; two
  citations, Barber et al. (2007, not 2006) and Vongehr (2012, the arXiv paper, not the 2011 blog
  post), corrected on all 19 pages from those sources with DataCite DOIs), 4 dismissed (Alfieri's
  wrong OpenAlex abstract, twice; Furtak's and Williams's titles, which Crossref confirms). Link text
  on 49 pages now matches the retitled claims. A link's marker was not changed with its claim's title:
  one page cites the narrowed `redundancy-principle` `[+S]`, and whether that still fits is a reading.

## 2026-09-29 (later) — v136 is `CURRENT`; q4 errors fixed; design pages linked to claims; a kind-and-rigour pilot

- **`CURRENT` is v136** (maintainer's decision). No quantisation filter and no provider pin: 8-bit
  hosts are not used yet.
- **Ten evidence entries coded q4 were not preregistered trials or well-powered meta-analyses** and are
  recoded: seven narrative reviews and a book (Ryan & Deci 2000, Cowan 2001, Metcalfe 2017, Bandura
  1997, Pajares 1996, Locke & Latham 2002, Eccles & Wigfield 2002) to q2 narrative review; Watts,
  Duncan & Quan 2018 and Chi et al. 1989 (n=10) to q2 observational; Bierman et al. 2026 to q3 (an RCT
  not stated as preregistered). Across the claims, 33 subclaim q codes now equal their entry's, and 18
  subclaim i codes that exceeded their entry's were lowered to it.
- **Every element page has a `### Claims` section** (the template above has it too), and
  **`link_pages.py --claims-for elements patterns principles --verify`** fills them: GLM proposes up
  to 12 BM25 claim candidates for each page that cites no claim, and GPT keeps only links where the
  claim tests or bears directly on the page's own construct (`eval/runs/page-links/verified.ndjson`
  records each decision and its reason). GLM alone proposed 1,700; GPT kept 866 ($0.51), on 314
  pages. Rejections read right: "Cognitive Styles" was refused a Kolb learning-styles claim as a
  different construct. Design pages citing no claim: **671 → 357**. Markers are capped by the claim's
  recorded evidence (`strength_cap`), so most are `[+W]`. A page without a Claims heading gets one
  before its Related/Examples/Key Sources tail.
- **Four wrong-claim links from the usage simulation fixed**: `elements/debrief` →
  simulation-based deliberate practice, `principles/gamification`'s extrinsic-rewards line →
  `rewards-undermine-intrinsic-motivation`, `strategies/comparing_multiple_solution_methods` →
  `comparing-contrasting-cases-improves-learning`, and four timing lines on `strategies/timely_feedback`
  no longer cite the task/process-level feedback claim. A check that link text matches its target is
  still open.
- **Kind and rigour, a pilot, not adopted.** `q` ranks quantitative design, so a rigorous qualitative
  study is q1 or q2 however well done. `eval/kind-rigor/RUBRIC.md` codes an evidence KIND (causal,
  quant-synthesis, review, associational, qualitative, design, theoretical) and a rigour 1–3 judged
  within it; `scripts/kind_rigor_pilot.py` coded 38 stratified entries twice ($0.09): kind agreed
  37/38, rigour 33/38, and the judge said q misrepresents the study's value for 24 of 38 (Beittel
  1972, rigorous qualitative work, sits at q1 with bare design descriptions; Liang 2026's interviews
  score r3 at q2; Guzzetti 1993 is a q4 meta-analysis scoring r1 on its abstract). The whole wiki
  would cost about $4. **The scale is unchanged until the maintainer decides**; do not recode.
- **`--topics-file`** on `discover_articles.py` and `run_scrape_batch.py` replaces the built-in topic
  list. `eval/deep-dive/adult-language-learning/topics.txt` is the first: a deep dive testing whether
  depth in one area makes the wiki useful for a course build (usage simulation S1, Italian A1).

## 2026-09-29 — cost: write the citation once (v136); an output-price ceiling backfires; search and study counts fixed

- **Prompt v136 writes the source's citation once**, as `article.citation`; every `evidence[].citation`
  and `key_sources[]` entry is the token `L0b`, which `source_citation.expand_citation_token` (run inside
  `repair()`, so on every attempt) replaces before validation. Ingest and the validator see what they
  saw before. The repeated citation was a fifth of every output. **Benchmark** (10 articles, same
  routing, `eval/runs/bench-cost-b` v135 against `bench-cost-c` v136): median first-attempt output 5,308
  → 3,892 tokens, $0.0094 → $0.0068 an article billed, first-attempt passes 4 → 7, calls 19 → 15, GPT
  judge 4.10 both (9/10 → 10/10 pass); strict audit 0 non-verbatim quotes, 0 wrong DOIs, 1 missing
  statistic, as v135. `CURRENT` is still v135; moving it is the maintainer's call.
- **`OPENROUTER_MAX_COMPLETION_PRICE` / `OPENROUTER_QUANTIZATIONS` exist and must stay unset for
  batches.** A $0.45/M output ceiling with 4-bit hosts excluded routed most calls to Inceptron, whose
  input ($0.11/M) and cached input ($0.07/M) are dear, and cost rose 30% (bench-cost-a $0.0072, b
  $0.0094). A call here is ~27k tokens in (about half cached) and ~4k out, so input price matters as
  much as output; by list price the cheapest 8-bit host for that shape is GMICloud (~$0.0025 a call)
  and default routing sent it nothing. Routing also moves day to day: arm A, default routing, went to
  Inceptron too, and cost more than batch 9 ($0.0051).
- **Search** (`mcp_server` over `search_index`): when every word finds fewer than the limit, pages
  matching some words fill the rest, ranked by query words in title and description; titles that
  differ only in case or punctuation show once, with the others listed as `duplicates`. A brief-style
  query used to return nothing. Vocabulary is still a gap: "second language" does not find the "L2"
  claims.
- **Claim evidence lines count distinct studies**, with evidence_rollup's key, and show `(N entries)`
  when one study backs several entries: 398 pages said "2 studies" or more for one article.
- **Usage simulation** (six invented scenarios; wiki-only agents, a no-wiki baseline, a grader who
  fetched 18 cited statements; scratch files, not committed). Overall usefulness, wiki against
  baseline: Italian A1 3/3.5, nurse onboarding 3/3.5, algebra 3.5/3.5, retrieval lit review 4/4,
  funder priorities **4.5/3**, feedback-timing gap 3.5/4. The wiki wins traceability everywhere by 2–3
  points and honesty about gaps; the baseline wins relevance except for the funder, because it brings
  domain literature the wiki lacks (medication safety, adult mobile language learning, EAL maths).
  17 of 18 checked statements matched their page, so **where the wiki fails, the pages are why**.
  Ready: evidence audits of practice (`evidence.md`'s citation load against studies), checking a design
  rationale, stating gaps, a first pass at a core-topic lit review. Not ready: domain course builds,
  pattern and element pages as evidence (canonical ones are stubs citing no claims), effect-size
  comparison (most entries `i?`). About half of all searches found something useful. The grader's
  ranked fixes: (1) design-page links that point at the wrong claim — `strategy/timely_feedback`,
  `strategy/comparing_multiple_solution_methods`, `principle/gamification` (x3), `element/debrief`,
  all open, since choosing the right claim is a reading, and a check that link text matches its target;
  (2) study counts (done) and q4 codes on theoretical reviews, a book and Chi 1989 (n=10), open;
  (3) merge duplicate families (expertise reversal x3, spacing x6, `timely_feedback`/`timely-feedback`
  giving different advice) and let search favour claims. A subclaim coded `q4 i3` over its `q2 i?`
  entry and four pages still saying they had no evidence were corrected.

## 2026-09-28 (night) — batch 9, the droplet dress rehearsal

Run exactly as the droplet would: a venv built as `deploy/provision.sh` builds it, `deploy/dashboard_server.py`
on 127.0.0.1:8080, the batch launched from its `/launch-scrape` form (10 PMC, 70 ERIC, GLM, `CURRENT` = v135,
2 corrections, no provider pin), keys from `/etc/eval-harness.env`. 75 of 80 fetched; 67 ingested (501
pages), 6 rejected as out of scope, 3 failed validation after both retries (failed runs, still eligible).
50 of 76 passed first time; $0.386 billed ($0.0051 an article) over nine providers OpenRouter chose, Sail
Research 34 of them. Lint 0, verify clean, DOI problems 0, 0 impact codes without a statistic; strict audit
380 quotes (3 not verbatim, all on the failed record), 504 of 506 decimal statistics present (the 2 on it too).
What the rehearsal found, all fixed:

- **`provision.sh` cloned a dead branch** (`claude/research-scraper-test-setup-i4bh9m`); it clones `main` now.
  `/etc/eval-harness.env` also needs `EVAL_HARNESS_CONTACT_EMAIL`, which the dashboard passes to the batch.
- **An inverted author list cost a correct DOI eight times.** PMC's text prints authors surname first
  ("Husain Waqar"); GLM wrote "Waqar, Husain; ...", and the identity gate stripped `10.1002/brb3.71733` because
  "Waqar" is nowhere in the registry record. `source_citation.swapped_authors` rebuilds the list from the
  PubMed-format catalogue record when most first authors are swapped; the 8 pages carry Husain et al. (2026)
  with the DOI, Crossref-verified. 1 of 752 batch records had it.
- **GLM invents catalogue links.** Armbruster & Anderson (1982), fetched as ED218595, was linked to ED185595,
  which the article never prints. Across every batch, 30 records' source citations linked a neighbouring id,
  an old clearinghouse accession number (`BP006086`, `CE005601`) or an ERIC search URL. `repair` now replaces
  a link into the fetch catalogue that names another record; 458 citation lines and 229 `resource:` mirrors
  on 214+ pages were repointed to the record each source was fetched from, only on that source's own pages,
  and every rewritten `resource:` matches its page's body citation.
- **The gate left a stripped DOI in the `title:` mirror** on pages `sync_evidence_codes` does not rebuild
  (theories, strategies). `enrich.verify_page_citations` strips it there too. Ilhan & Guler (2018)'s
  `10.14689/ejer.2018.75.6` was stripped from all seven pages because Crossref holds only its Turkish title.
  **Restored on the maintainer's decision**, and the check now handles the case:
  `resolve_doi_conflicts.translated_record` verifies a DOI whose registry title is in another language
  (`foreign_title`) only when first author and year agree (the identity check), the registry journal is
  named in the citation, and its volume, issue or first page is printed there. The ingest gate passes the
  citation line (`cited_line=`) and `doi_resolver.check_all` applies the same rule. It was 1 of 2,644 cached
  records here, but ERIC indexes many Turkish, Spanish and Portuguese journals registered that way.
- **The load-bearing check missed the batch's own load-bearing claims**: `--top 200` stopped above the 13 new
  claims three pages from one source cite. `--min-designs 3` adds every claim at the threshold, and the batch
  passes it; only unjudged entries cost anything. One real failure: Armbruster's "most frame-slot questions
  went unanswered" (6 of 12 were), corrected from the article's tables. Load-bearing: 0 open, 0 never judged.

## 2026-09-28 (later) — batch 8 on the default prompt; recorded costs were list prices; providers differ 3×

- **Batch 8, the first on `CURRENT` = v135** (PMC 10, ERIC 70): 76 fetched, 67 ingested, 9 rejected as
  out of scope, every record on v135. Strict audit: 316/316 quotes verbatim, 318/318 decimal
  statistics in their articles, 0 impact codes without a printed statistic, lint 0. Three errors
  corrected by hand: Ebadi (2016) cited as 2014 on seven pages (a year from another Ebadi paper in the
  reference list, which also kept `source_citation.repair` from matching the source); Bautista (2015)
  as "Bautsta" on nine pages, from PDF text that lost its "ti" and "ff" ligatures (the DOI was right);
  a course case study coded as a review.
- **Every cost this pipeline recorded before 2026-09-28 was an estimate, not a bill.**
  `cost_source: list_pricing` means the generation-stats lookup had not settled and the model's
  headline price was applied whatever provider served the call: batch 7 recorded $0.0023 a call where
  Sail Research billed $0.0029, batch 8 $0.0030 where InferenceNet billed $0.0012. GLM's price did not
  double; the estimate moved with the headline listing. `openrouter_client` now records `usage.cost`
  from the response itself (`cost_source: usage`), the billed amount. To audit an older run, look up
  each `generation_id` at `/api/v1/generation`.
- **What an article costs depends on the provider OpenRouter picks**: 33 serve GLM 5.3 Flash, $0.14 to
  $1.00 per million output tokens. Batches 7–8: Sail Research 91 articles, 74% first-attempt pass,
  $0.0034 billed; InferenceNet (4-bit) 38, 71%, $0.0012. The 10-article benchmark pinned to
  InferenceNet: 9/10 validation (one quote still not verbatim after both retries), judge 9/9 and mean
  score 4.28 against 4.22, $0.0017 billed per article against $0.0050 on default routing. InferenceNet
  also caches the 15k-token system prompt ($0.010/M against $0.045/M). `OPENROUTER_PROVIDER_ORDER`
  (comma-separated) sets a preference and `OPENROUTER_ALLOW_FALLBACKS=0` pins it; unset, OpenRouter
  chooses. **The maintainer decided (2026-09-28) not to pin a provider**: a cheaper quantised host
  and upstream rate limits (DeepInfra returned 429s for GLM in testing) were judged not worth the cost
  difference. The batch leaves it unset; the variable applies only to models under
  `OPENROUTER_PROVIDER_ORDER_MODEL` (default `z-ai/glm`), so the GPT judge is never pinned by it.
- **OpenRouter's `:batch` models are unusable here**: the Batch API retains submitted data, which the
  account's zero-data-retention setting refuses (422). At the listed batch prices a first attempt would
  cost about 17% less, not 50%, and retries could not use it.
- **Lean correction retries do not pay** (`--lean-retries`, off by default). A retry is sent without
  the article only when every error is fixable from the output alone; on the 19 batch-8 articles that
  needed corrections, 1 of 13 retries qualified, because retries are driven by quotes that are not
  verbatim and impact codes with no printed statistic, both of which need the article. The system
  prompt alone is ~16k tokens, so even that retry saved under half its input. Records now carry
  `attempts`: each attempt's error fields, tokens and billed cost.

## 2026-09-28 — prompt v135: the extractor stops writing impact codes it cannot back

- **Prompt v135** (from v133) fixes the code table that still read "0 = negligible/unclear/null/
  marginal", requires any `i1`–`i3` to state the printed statistic with its value in the evidence
  description, lists what is not an effect size (p, t/F/χ², raw means, unstandardised β, R²,
  AUC, "large"), and gives bins for r (≥ .37 / .20 / .10) and η² (≥ .14 / .04 / .01) as well as d.
  v134 had only d bins, and GLM nulled printed correlations rather than bin them.
- **The validator enforces it** (`validator.EFFECT_SIZE_RE`, `expected_impact`): a non-zero impact
  with no printed effect size in the description or quote is an error, and so is one whose bin
  disagrees with the statistic it prints, or a "β" above 1 (a raw contrast estimate, not a
  standardised one). Errors go back through the correction retry, so the article fixes the code.
- **Benchmark (10 articles, GLM, same flags as bench-gate)**: v133 10/10 validation and judge, with
  13 of 31 non-zero codes printing no effect size and 17 mis-binned; **v135 10/10 and 10/10, 0 and 0,
  $0.028 against $0.029.** Runs: `eval/runs/bench-v134`, `bench-v135`, `bench-v135b`, `bench-v135c`.
  Two pattern bugs were found on the way and fixed: "SD = 2.56" read as a d, and "η2-values of
  .059" not read at all (it failed an article in v135b).
- **`CURRENT` is v135** (maintainer's decision, 2026-09-27), so a batch launched without
  `--prompt-version`, from the command line or the dashboard, runs on it. It was v99 until then, and
  batches 1–7 were given v133 by flag. Batch 8 was the first run on the default.

## 2026-09-27 (late night) — every `i` code now rests on a printed magnitude: 455 entries recoded

- **`scripts/recode_impact.py`** takes each entry `health_evidence.py` flags (an `i1`–`i3` with no
  effect size or test statistic in the entry), has GPT read the study's text (the fetched article,
  else the OpenAlex abstract) and quote any effect size printed for that finding, and keeps a code
  only when the quote is verbatim in the text **and names its statistic** (a bare ".166" beside
  "variance explained" was offered as η²). The bin is computed from the value, never taken from the
  model; r, η² and odds ratios go through the standard conversions for the bin only, and the page
  shows the statistic as printed. Everything else becomes `i?` with a note saying what was read.
  Subclaims resting on the entry follow it, including through accent-folded anchors.
- **Result, $0.82: 441 of 455 became `i?`, 14 kept a verified statistic** (9 `i2`, 3 `i3`, 2 `i1`).
  Of the `i?`: 311 on full text that prints none for the finding, 77 on abstracts (the note says the
  full text may), 53 with no source text on this machine. Verified by parse: 379 pages, 440
  frontmatter `i` values changed, no source entry added or dropped, no other key touched; all 537
  subclaims on recoded entries agree with their entry. The health report's count is now 0.
- **The extractor produced these** because prompt v133's code table read "0 =
  negligible/unclear/null/marginal"; v135 (above) fixes it. A batch still on v133 needs
  `recode_impact.py --check` then `--apply` afterwards; the health report counts what is left.

## 2026-09-27 (night) — one health report covers evidence and links; the DOI check's 61 problems were 3

- **`python3 scripts/wiki_health_check.py` is the general health report.** Beside lint, citation
  conflicts, DOIs, duplicates and the TODO backlog (now naming the TODO pages), it carries
  `scripts/health_evidence.py`'s section: load-bearing claims (3+ design pages) by what the judge
  has on them at their current text (checked / an abstract could not settle it / not checkable /
  never judged / open failure), how many rest on one study, abstract-only entries, `i1`–`i3` codes
  with no effect size or test statistic in the entry, unmarked claim citations, and pages with no
  link in or out. Offline and model-free (it reads only cached abstracts); every run appends to
  `eval/health/history.ndjson`. Run on its own: `python3 scripts/health_evidence.py`.
- **"DOI resolution problems: 61" was 3.** `doi_resolver.check_all` compared the registry title
  with `check_citations`' 160-character excerpt, which a long author list ends before the title:
  58 "resolves to a different paper" findings, 0 real. It reads `full_line` now, and accepts a
  title that is the other's prefix (Crossref's "Two Strikes" for the page's full title), never
  containment elsewhere, so the Bandura case is still refused. Of the other three, two were
  parser bugs: `check_citations.DOI_RE` stopped at `[` in a SICI DOI, and `resolve_doi` put an
  unencoded `#` into the Crossref URL. One was real: `10.1123/jpah.2017-0457` has no doi.org
  handle; the Brusseau citation now carries Crossref's record, `10.1123/jpah.2016-0028`.
- **The count of `i` codes with nothing behind them is 455, not 250**: the first figure matched
  any stray letter. Raw means with no SD, "significant" with no number and a model's
  "substantially" are what the rule means by an impact with no printed magnitude.

## 2026-09-27 (evening) — the load-bearing check has a runbook and runs in every batch

- **`eval/load-bearing/README.md` is the procedure**: when to run `check_load_bearing.py`, how to
  read each verdict, the judge's known errors, how to fix an entry and what regenerates after, and
  how to dismiss. **Read it before acting on a failure.** `run_scrape_batch.py` runs the check
  (top 200, $0.25 cap) after linking, so a batch reports on the claims it made load-bearing; only
  changed or newly ranked entries are judged, so a routine run costs cents.
- **Every open failure is settled: 0 open.** Across both runs, 30 entries failed or named another
  work; 25 were real and are corrected, 2 were judge errors and 3 were wrong OpenAlex abstracts.
  **`--dismiss` records a checked failure** in `eval/load-bearing/reviewed.ndjson` (committed),
  tied to the entry's text, so any later edit re-opens it. `--claims <slug>` re-judges a fixed page.
- **Five batch-claim titles overstated their source and were corrected in text only; the slugs
  are unchanged**, so every link and design reference still resolves: the LoA "all 20
  technologies", the LVN and STRP cases, the C/I-cycle classes and the BRT course-schedule
  proposal. One `link_claims.py` link joined that proposal to Behavioral Relaxation Training on the
  acronym "BRT" alone and was removed. Acronym collisions are a known risk of BM25 candidates.
- **Fixed the same night (see above): 455 evidence entries coded `i1`–`i3` with
  no effect size or test statistic in the entry** (first counted as 250 with a looser match), and 621 carry a bare `q2 · i1` codes line. Most come from
  batches. The extraction prompt contradicts itself: v133 says `null` when no effect size is
  printed, and its code table two sections later still reads "0 = negligible/unclear/null/marginal".
  Recoding needs each source read, not a regex, and the prompt fix needs a benchmark run.

## 2026-09-27 (later) — every kind is linked; the judge is spent where the wiki leans

- **`scripts/link_pages.py`** does for theories, principles, patterns, elements and strategies what
  `link_claims.py` did for claims: each page outside the main component gets its source's other pages
  (from the manifest) and its BM25 neighbours of any kind, and GLM says `related` (same kind, both
  `## Related <Kind>`), `applies` / `applied_by` (the more abstract page's `## Examples`) or
  `evidence` (a claim, into `### Claims` with a marker). A marker is never stronger than the
  claim's recorded evidence: S needs two studies and a q3, M one study at q2 (`strength_cap`). No
  claim link goes onto a strategy or element, whose claims sit in prose sections. 1,256 pages,
  $0.12: **isolated pages 718 → 90, main component 82% → 96%.** 267 pages got no link because no
  candidate fitted, and were left alone. The batch runs it after `link_claims.py`.
- **The batch runs with no gating judge; `scripts/check_load_bearing.py` is where the judge goes
  instead.** It ranks claims by the design pages citing them and judges each evidence entry against
  its study's text: the cached article when the claim came from a batch, otherwise the OpenAlex
  abstract for its DOI. On an abstract, absence is `unverifiable`, never a failure. It writes nothing
  to any page. **The claims the wiki leans on are not the GLM batches' claims**: of the 137 claims
  three or more design pages cite, 3 came from a batch, so the extractor's ~13% misstatement rate
  sits mostly on pages little rests on. First run, top 200 claims plus their re-ranked neighbours, $0.54:
  366 entries, 168 pass, 178 unverifiable, 19 fail. Ten of the failures were real and are corrected
  (Trypke et al. 2023 and Lively et al. 2023 each read as the opposite of their abstracts' findings;
  Stefanou et al. 2004 is a framework paper cited as an evidence review; van Merriënboer et al. 2006
  is a design argument coded as a q4 experiment with a large effect; Sinha & Kapur's productive-failure
  range; Deci et al. 2001's "modest"; Bowers et al.'s "particular benefit for younger students";
  Sweller & Cooper's same-structure limit; Stokamer's r; Orr's own table). **Read the judge's failures before acting**:
  three were its mistakes (a nine-author list OpenAlex truncates; two online-first years), and
  `claims/loa-pilot-self-reported-increase-all-20-technologies` now contradicts its own title, which
  is the maintainer's call to rename.
- **OpenAlex attaches the wrong abstract to some classics**, under the right DOI and title: a Spanish
  thesis's for Wood, Bruner & Ross (1976) and Deci (1971), an English action-research study's for
  Alfieri et al. (2011). `abstract_usable()` refuses a non-English abstract; `--report` lists a
  `not-this-study` on an abstract as a registry problem, not a page problem.

## 2026-09-27 — claims are linked and merged; search runs on an index

- **`scripts/search_index.py`**: SQLite FTS5 over every content page, in `.cache/` (ignored), rebuilt
  when the content folders change. `mcp_server.py`'s `search` uses it (`"engine": "fts5"`) and falls
  back to the scan when it cannot.
- **`scripts/link_claims.py`**: each claim's eight nearest claims (BM25), labelled by GLM as `same`,
  `general`, `specific`, `contradicts` or `related`, written with `--apply` into BOTH pages'
  `## Related Claims` with the label after the link. Decisions go to `eval/runs/claim-links/` first.
  It moves no evidence. The whole corpus cost $0.14 (2,248 claims); 4,089 pairs were linked on
  2,147 pages. **Claim pages with no link in or out went 1,226 → 10**; pages in the main component
  56% → 82% (718 isolated pages remain, none of them claims: theories, elements, strategies).
- **`scripts/merge_claims.py <keep> <fold>`** moves `<fold>`'s evidence entries (skipping a study
  `<keep>` already carries), subclaims, discussion and related links onto `<keep>`, deletes `<fold>`,
  and runs `update_links_for_renames.py` so every link is repointed and `<fold>` becomes an alias.
  **84 duplicates were merged** (2,248 → 2,164 claims; `eval/runs/claim-links/merges-applied.tsv`).
  GLM proposed 369 `same` pairs and is too loose to trust alone: a merge needed GLM `same` from both
  sides, GPT confirming with both pages' findings and studies in view (219 of 369), and a person's
  read, which dropped 11 of the 95 (broader-vs-narrower pairs such as manipulatives vs hands-on
  learning). Distinct studies stayed 860; 158 evidence entries were the same study on both pages.
  The single-study share rose to 91%, because duplicates mostly shared their one study: **new
  multi-study claims come from new articles attaching to existing claims, not from merging.**
- **Immutable research files keep the old slugs**, and aliases resolve them: `check_research.py --why`
  now follows an alias, and the four `observations/` records naming merged claims were repointed.
- **`run_scrape_batch.py` links each batch's new claims after the verify step** (`--new --apply`)
  and rebuilds the indexes. `same` pairs are listed, never merged automatically.

## 2026-09-26 (late night) — the batch runs without a gating judge; what merging and scale will need

**The unattended batch no longer gates on a judge.** On batch 7 GLM cost $0.0027 an article and the
GPT judge $0.0047 more, which a full ERIC run (170,647 peer-reviewed full-text records) cannot carry.
`run_scrape_batch.py` now passes `--judge-sample 0.05`: a hash-chosen 5% is judged as a spot check
(`record["judge_sample"]`), never read at ingest. `--judge-gate gpt` still exists for a run that can
afford it. The cost is known: GPT failed 9 of 71 validated extractions (13%) for misstatements the
validator cannot see. **No cheap judge replaces it** (71 extractions, GPT with the catalogue-URL note
as reference): GLM 5.3 Flash, Gemma 4 31B and DeepSeek V4 Flash passed nearly everything and caught 0
of 9; gpt-oss-120b caught 3 of 9 with 5 false alarms; GPT shown only the quoted passages caught 6 of
9 with 9 false alarms and saved a third. A regex for null-as-no-effect wording flagged 4 passes and 0
fails. Qwen 3.7 Flash is excluded by the account's zero-data-retention setting.

**Merging, measured.** A replay of batch 7's 313 new claims against the 1,934 before it (TF-IDF top 5,
GLM classifying, $0.011): 2 same proposition, 19 a specific instance of a general claim, 3
contradicting one, 126 related, 163 new. Retrieval is the weak part (median top similarity 0.07–0.08),
so these are floors. Separately, **27% of content pages (1,934) have no link in or out**, 1,226 of them
claims, mostly from batches: extraction writes claims nothing cites. Title near-duplicates at cosine ≥
0.6: 128 claims.

**Scale, measured.** 7.5 pages per source, ~7 KB each; `claims/index.md` is already 654 KB (~160k
tokens, too large for an agent to read), `wiki-index.json` ~520 B and `reverse-index.json` ~340 B per
page, and the MCP server loads both and scans linearly. At ERIC's peer-reviewed size without merging
(~1.3M pages) the flat indexes pass GitHub's 100 MB file limit and the docs site passes Pages' 1 GB.
Search itself scales: SQLite FTS5 over title and body answered in 0.9 ms at 7,024 pages and 14.7 ms
at 140,480 (a 20× synthetic copy, 687 MB), so agents can navigate by search at full size once the
server uses an index rather than a scan.

## 2026-09-26 (night) — the evidence layer: per-page profiles and `evidence.md`

Every page that cites claims (principles, elements, patterns, strategies, processes, methods,
theories, learner variables) now carries a second banner line, like a claim's:

    > **Evidence** · 12 claims (9 for, 2 mixed, 1 against) · 19 studies, `q2`–`q4` · 9 of 19 report an effect size · 3 claims rest on one study

and `evidence.md` (in the nav as *State of the Evidence*) rolls the corpus up: studies by tier,
the studies the most claims rest on, citation load against evidence base, claims cited both for
and against, coverage by kind, and how far `observations/` is from a first pooled estimate.
`scripts/evidence_rollup.py` computes both; `add_evidence_profile.py` writes the lines and
`build_evidence_report.py` the page (regenerated by `build_indexes.py`, `--check` in CI). Both
run in the batch chain. Rules, and why:

- **Count distinct studies, never claims.** One source yields many claims: Karpicke (2017), a
  review chapter from the pre-extractor test's Opus arm, stands behind 34 claims and is the only
  study under every one of them. Entries are one study when they share a DOI or a year and the
  first six title words (union-find); on the corpus that merges 868 keys to 790 with no group
  holding two DOIs.
- **A study's tier is the one most of its entries give, ties to the lower.** The minimum let one
  stray q1 outvote 78 q2 codes on Karpicke.
- **No verdicts, no league table, no averaged `i`.** Ranges and counts only. `i` is a bin and
  `i?` is not 0, so pooling waits for `observations/`, and the page says how far away that is.
- **87% of claims rest on one study, and that is mostly the pipeline**: an extraction makes
  claims from one article, so a claim gains a second study only when a later article is merged
  into it. Merging evidence into existing claims is the growth path this number measures.
## 2026-09-26 (night) — batch 7, the first under the judge gate

77 of 80 fetched; 71 ingested (532 pages), 6 rejected as E2, $0.55 all in. 53 passed validation
first time, 71 after correction; the GPT judge failed 14 of the 71, one revision fixed 6. **Five of
the remaining 8 failures were the judge's mistake**: it saw the ERIC URL `source_citation.repair()`
adds, found it nowhere in the article, and called it fabricated. `run_judges(..., source_url=)` now
tells the judge where that link comes from; re-run as `batch-7b`, all 8 passed (4 after a revision)
and were ingested, each with a later `ingested` manifest line after its `judge-failed` one. Strict
audit: 380/380 quotes verbatim, 714/714 decimal statistics present (a Swedish "7, 5" and an OCR
".4e3" read as .463 aside), 16/17 DOIs right paper; the 17th, PME-NA 2020's proceedings-volume DOI
`10.51272/pmena.42.2020`, was stripped by the gate from 6 pages. **Read a judge's failures before
trusting them**: the judge is a model and can be wrong about the pipeline it sits in.

## 2026-09-26 (evening) — the extractor benchmark is 10/10, and a judge now gates the batch

GLM on v133 through the full new chain (`bench-gate`): **10/10 pass validation, 10/10 pass the GPT
judge**; strict audit: 7/7 DOIs right paper (author and year included), 68/68 quotes verbatim, 192/192
decimal statistics present in the article (one, 76.71, printed "76 .71" by the PDF). About $0.008 per
article with the judge. What changed, and why:

- **`pmc-5932263` left the benchmark**: PMC no longer marks it open access, so it could never pass.
  Replaced by `pmc-11473304` (Huang et al. 2024). Do not scrape the HTML page to get it back.
- **The source's own citation gets its link from the pipeline** (`scripts/eval/source_citation.py`):
  a citation naming the article with no link gets the catalogue URL it was fetched from, and a bare
  homepage standing in for one (GLM wrote `https://www.aera.net`) is replaced. Validator demands for a
  "DOI/URL" on reports with none were 23 of v133's 25 citation errors, and each retry asked for an
  invented DOI.
- **A failed quote's retry is shown the closest article passage** (`ground_truth.nearest_passage`), or
  told none resembles it.
- **A reply that hits max_tokens and does not parse is resampled**, up to twice. All 12 of GLM's
  unusable outputs to date stopped exactly at the cap; one recurred in this benchmark and the
  resample recovered it. `generation.finish_reason` and `runaway_resamples` are recorded.
- **The Gemini judge scored every extraction 5/5 and is not a signal.** The GPT judge, now routed
  through OpenRouter when no OpenAI key is set, found real misstatements the validator cannot see:
  non-significance reported as "no effect", an ANOVA's df read as n, correlations worded as causes.
- **`--judge-gate gpt`**: a validated extraction the judge fails gets one revision with the judge's
  issues, kept only if it re-validates and the judge no longer fails it. 3 of 10 failed; all 3 were
  fixed. Ingest skips a record the gate still fails, as `judge-failed` (a failed run: the article
  stays eligible).
- **`run_scrape_batch.py` now runs generation with `--require-source-quotes --ground-truth
  --judge-gate gpt`.** Before, quotes were checked only at ingest, where a bad one could only be
  dropped (80 entries in batch 2); now the retry fixes it from the article.

## 2026-09-26 (later) — a citation pass checked against author and year

Every DOI-bearing citation was compared with its full Crossref record, **first author and year
included**. The existing tools compare title and journal coordinates only, and that is not enough:
a similar title passed `classify_doi` for Pronovost (2006) on a 2008 AJIC paper, and a first-author
match alone produced hybrids (Mayer & Fiorella cited under Mayer's single-author chapter). The pass
removed 67 DOIs of other works, rewrote about 290 invented or shortened titles, and moved conflicts
33 → 22 and invented-title DOIs 109 → 31. What it could not settle (reprint and edition DOIs,
partial titles with no coordinates) was reported, not written.

- **Who and when are now checked, in code.** `citation_identity.identity_mismatch(key, record)`
  compares the citation's author-year key with the registry's first author, year and record type,
  and `classify_doi(..., key=)` applies it, so the ingest gate, `standardize_citations.py` and
  `resolve_citation_metadata.py` all refuse a DOI of another work however well its title matches:
  a 2008 paper for Pronovost (2006), Bloch's review of *Situated learning* for the book, a PsycEXTRA
  dataset record for the journal article. Author order wrong on the right paper (Dweck 1998 for
  Mueller & Dweck 1998) passes, because the year agrees. On the corpus it rejected 2 of 9,560
  citations the pass judged correct, both PsycEXTRA records. `coauthor_mismatch` is report-only: it
  blocks a title rewrite and a fill, never removes a DOI, since most of its hits were right DOIs
  with invented co-authors.
- **A fill needs more than a plausible title.** `standardize_citations.fill_refusal` requires a
  close title, agreeing co-authors, and no multi-author citation matched to a one-author record;
  the loose test had re-added Mayer's single-author chapter to three Mayer & Fiorella citations.
- **`resolve_doi_conflicts.py --apply` refuses to run** without `--allow-cluster-rewrite`, and its
  Crossref search fallback is off without `--allow-search`. Even with search off it rewrites whole
  author-year clusters without checking each page's own citation.
- **The ingest gate edits only the citation line it checked**, strips bare-URL DOIs
  (`https://doi.org/X`, `doi:X`) as well as linked ones, removes that entry's frontmatter
  `resource:` mirror, and reports prose DOI links it cannot vouch for (unregistered, or just
  removed from the citation) without editing them. It used to replace the link form anywhere on
  the page and could not touch a bare URL, which is why batch 5's manifest records two removals
  that never happened (Harkins et al. 2021's wrong `…0026.203`, since corrected to `…0026.202`; and
  Shvidko 2020's `10.26077/936a-72f7`, which was right).
- **`run_scrape_batch.py` runs `resolve_citation_metadata.py --apply --titles`**, so a title
  corroborated by journal, volume and first page (and by the authors) is corrected in the batch.

## 2026-09-26 — a Crossref 404 now asks DataCite before a DOI is stripped

Batch 5's ingest gate stripped `10.26077/936a-72f7` from eight pages as `not_found`. DataCite
registers it to exactly the cited article (Shvidko 2020, Utah State's digitalcommons); Crossref
simply does not index DataCite. `doi_resolver.resolve_doi()` now falls back to
`resolve_datacite()` on a Crossref 404, so `classify_doi` title-checks a DataCite DOI like any
other, and a wrong DataCite DOI is still `wrong_paper`. **DataCite supplies the title only**:
journal, volume, issue and pages stay `None`, so repository-supplied metadata never rewrites a
page's coordinates. A cached unresolved entry without a `registry` key predates the fallback
and is re-resolved.

## 2026-09-25 (night) — the gap queue is empty: every claim page carries evidence

The gap queue (`priority_worklist.py --queue gap`) went from 304 to 0 across #105–#108. Each
claim was filled by one agent working from `scripts/eval/gapfill/TASK.md`, or, for a
near-duplicate, from a sibling's verified draft after checking the sibling's evidence tests the
duplicate's claim. The process and its lessons are in that folder's README. **Do not re-run
the gap-fill over these pages;** further work is deepening them (full text for abstract-only
entries, more studies), not filling them.

- **Read each agent's report before applying its draft.** The corrections reviewers made
  most often (invented subtitles, rounded or computed numbers, numbers taken from another
  paper's summary, overlap statistics coded as d, one study coded differently on two pages)
  are now rules in `TASK.md`.
- **About a dozen pages now contradict their own titles** (laptop notes, structured peer
  assessment, self-affirmation, learner-built organizers, handwriting-intervention
  equivalence and others): each says so in its Discussion, and renaming is the maintainer's
  call.
- **Abstract-only evidence is admitted as weak evidence with a conditional note** (maintainer
  decision): `(abstract only)` in the codes line and a sentence saying what the abstract could
  not establish. Most entries from this pass rest on abstracts. See
  `eval/abstract-only/PLAN.md`, where the status-cap question is still open.
- **Two pages had bodies about the wrong subject** (peer-assisted learning carried the
  worked-examples claim; self-determination instruction was framed as SDT needs theory). They
  were corrected to match their slug and inbound links, with the old text kept in a
  `<!-- deprecated -->` block. When a page's text and its inbound links disagree, the links say
  what the page is cited for.

## 2026-09-25 (later) — batch 4, a bad provider, and a DOI sweep that nearly deleted good DOIs

- **OpenRouter routed 51 of batch 4's 78 GLM calls to OpenInference, and all 51 failed** (22 said "no
  article text was supplied" to a 28k-token prompt carrying the article). `openrouter_client` now sends
  `provider.ignore` (`OPENROUTER_IGNORE_PROVIDERS`, default `OpenInference`) and every record stores
  `generation.provider`. Check pass rate by provider before blaming a prompt. After the fix: 73/78 pass.
- **ERIC discovery filters on `e_fulltextauth:1`**, ERIC's own "we host the full text" flag: 58/60 fetched,
  against 32/125 under the old ED-prefix rule. **arXiv works without Kaggle credentials**:
  `kagglehub.dataset_download('Cornell-University/arxiv')` downloads anonymously (5.5 GB, cached).
- `run_scrape_batch.py` gained `--resume` (skip discover/fetch, regenerate only missing records) and
  `--concurrency` (default 6; sequential GLM took ~5 min per article).
- **A DOI with no doi.org handle does not exist anywhere**, and `resolve_citation_metadata.py` now removes
  it (`doi_resolver.handle_registered`; a failed lookup is `None` and changes nothing). `--all` extends
  the run to DOIs no divergence check flagged. **Its first version removed correct DOIs from 49
  citations** (Hattie's *Visible Learning* on 16 pages), because `check_citations` stores each citation
  line cut to 160 characters, so a long author list pushes the title past the cut and the title test
  compares against a fragment. Records now carry `full_line`, title reads use it, a title-based removal
  needs the registry title to be mostly absent from the whole line, and title-mismatch removal is never
  done without journal coordinates. On DOIs no other check flagged, metadata and title changes are
  reported, not written. **Audit a removal pass by checking each removed DOI's registry title against the
  full line**, as the second pass did: 161 removals, 0 of them wrong. `check_citations`'s own title-
  divergence check still reads the 160-character excerpt.
- **Evidence-less claims can be filled by in-session agents** from Crossref-verified sources they read;
  five of the most-cited stubs were (active learning, feedback levels, assessment for learning, belonging,
  cognitive overload). Most sources were abstract-only, which the entries say, and three of the five
  qualify rather than simply support their claim.

## 2026-09-25 — the first two in-session GLM batches, and what they changed for the droplet

Two batches through `run_scrape_batch.py` with GLM on **v133 and 2 correction attempts**: 96 articles
ingested, 12 rejected as E2, 3 failed, about $0.45 in generation. Claims with coded evidence 274 → 597
(47% → 66%), lint 0. Four things the droplet needs before it runs another batch:

- **A correction retry used to carry no article.** GLM, asked to fix quotes it could not see, answered
  "no article text was supplied" and rejected the source: 22 of batch 2's 51. It did so even once the
  article was included. `eval_harness` now puts the article back in the retry **and accepts a rejection
  only from the first attempt**; a retry that rejects is discarded. A re-check of batch 1's eight
  rejections confirmed seven and overturned one (`pmc-13600062`, which now has a later `ingested` line).
- **`verify_citation_edits.py` skips folder `index.md` files.** It stopped every batch that added pages,
  so lint, `check_citations` and the health check never ran after one.
- **The quote gate is doing real work.** It dropped 15 evidence entries in batch 1 and 80 in batch 2
  (76 claims with them). Most fail within their first quarter, so they are paraphrases, not OCR noise;
  the rest start verbatim and stitch on text the article does not contain. The decimal statistics on
  the surviving claims check out against the article text, apart from OCR readings of scanned reports
  (`F454=5:17` read as 5.17).
- **Batch 3 (v133, retry fix in place)**: 32 of 125 discovered articles fetched (ERIC PDF 404s), 30 passed
  (23 first attempt), 2 retry rejections discarded by the new guard, 1 correct E2 reject, 1 failure, $0.12.
  The quote gate dropped 8 entries (6 claims), against batch 2's 80; all 91 decimal statistics on the new
  claims appear in their articles. `verify_citation_edits.py` now also accepts the frontmatter
  `resource:`/`title:` mirror lines, so a Crossref-verified DOI fill no longer stops the batch.
- **PMC discovery is mostly off-topic**: 8 of batch 1's 10 PMC hits, and rejected correctly. Keep its
  share small.

## 2026-09-24 — in-session extraction, and what the pre-extractor test found

`eval/pre-extractor-test/` runs one article set through five extractors and scores them with one
scorer. **GLM on v124 ties Opus on quality at about 1/150th of the cost.** GLM's ~10% pass rate
belongs to the v99 lineage, which CURRENT pointed to until 2026-09-27 and v130 descends from. So do not read v130's
collapse as "GLM cannot follow the new criteria". The droplet's next step is porting v128–v130
onto v124, **without the `study_record`**: the ablations (v131–v133, `eval/pre-extractor-test/README.md`) show the small rules are free, the inclusion rule costs a few passes, and asking GLM for a study record in the same call drops it from 16/17 to 7/17. **17 articles were ingested from the Opus-agent arm** (237 pages, 10 study records):
the first batch written by in-session subagents. `scripts/eval/agent_arm.py` is that path's
harness, and the subagent contract is its `TASK.md`. Two ingest bugs it exposed are fixed: the
citation gate matched the frontmatter `resource:` line and called correct DOIs `wrong_paper`,
and typeless `related` slugs were linked into the wrong folder. The manifest lines for this
batch were corrected before commit. **`run_scrape_batch.py` never ran `sync_evidence_codes`, `add_evidence_summary` or `fix_dead_anchors`**, whatever this file said elsewhere, so every batch landed claims whose codes lived only in the body. They are in the chain now. And `okf_lib.parse_evidence_sources` read a DOI only from a `(link)`, so sync would have stripped the resource from the 267 entries whose citation carries a bare URL; it reads that form too now. `scripts/health_scorecard.py` measures any set of commits with today's checkers, and `eval/scorecard.md` is this session's. Run `fix_dead_anchors.py --apply` after an ingest: an
accented author name (Göktürk, Bellhäuser) still produces an anchor that does not match its
heading.

## 2026-09-24 — what a source needs to get in: `INCLUSION.md`

**The default is to include.** Every paradigm is eligible, including theoretical, philosophical and
qualitative small-n work. Evidence may be logical rather than empirical, one argument is enough, and
studies of the design process are in. **Domain or setting is never a reason to exclude**: a narrow
population is a scope qualifier on the claim. There are four exclusions, one per verdict code: E1
`opinion-piece`, E2 `out-of-scope` (not about learning at all), E3 `no-ingestable-content`, E4
`already-covered`. **An opinion cited by five or more wiki pages is ingested, not rejected**, coded
`q1` with an evidence entry saying no evidence or argument was offered, so that citing it visibly
justifies nothing. The `q` scale is unchanged; the maintainer declined a `q0`. Prompt v130 carries
the extraction side, with a claim floor of one and a rule that a reasoned argument is evidence.
`CURRENT` stayed at v99 then (v135 since 2026-09-27). **A research-methods paper is in only when it helps design** (a design
process, a way of building or iterating an intervention, or how one was made). The five earlier
rejections the criteria overturned were re-reviewed and ingested the same day, each with a later
`ingested` manifest line rather than an edit: Osguthorpe et al. (moral dimensions), Christensen &
West (design-based research), Dousay (ID models), Svihla (design thinking and agile) and Ellsworth
(educational change models). The
chapters are JavaScript-rendered, so a plain fetch returns an empty shell; render them with the
preinstalled Chromium (`--headless=new --dump-dom`, through `$HTTPS_PROXY`), not by guessing at
their content.

## 2026-09-24 — the evidence sync tools were half right, and a DOI with a `(` in it was half a DOI

`sync_evidence_codes.py --apply` then `add_evidence_summary.py --apply` looked destructive on nine
claim pages. Parsing the frontmatter before and after showed that **it dropped no entry**. What it did:

- **Renamed 10 hand-written ids** (`adesope-2017`) to the evidence heading's slug
  (`adesope-et-al-2017`). The tool was right here: `parse_evidence_sources` makes the id the heading
  slug on purpose, so it equals the `#anchor` the subclaims link to, and none of the old ids matched
  any anchor.
- **Re-synced the Rey (2012) title** left stale by #95.
- **Truncated two DOIs at their first `)`.** `[^\s)]+` read `10.1016/0010-0285(74)90015-2` as
  `…0285(74`. Two more pages (`contingent-scaffolding`, `part-task-practice`) already carried
  truncated resources on `main`. `okf_lib.LINK_URL` now accepts balanced `(...)` and `<...>`, which
  also covers the Wiley SICI form. It is used by `CITATION_LINE_RE`, `parse_evidence_sources` and
  `ingest_extractions._URL_RE`. No truncated `resource:` remains in the wiki.
- **Overwrote curated headers.** `add_evidence_summary.py` now replaces only a line in its own
  grammar (`generated_re()`) and keeps any other line, flagging a kept line whose study count
  disagrees with the entries. Ten are kept.

Verified by parse: 11 pages, 0 entries dropped or added, 0 other keys, 0 body changes. **A second
run of both tools changes nothing.** The lesson here is the reverse of the usual one. A line-count
summary of the first diff read the renamed `- id:` lines as deletions, and the "damage" report
repeated that. Parse the frontmatter before calling a tool destructive, as well as before trusting it.

## 2026-09-24 — the extraction priority list is generated, never kept

`scripts/priority_worklist.py` answers "what should the next extraction run read". It prints three
queues. `record`: articles the wiki cites with no `observations/` record, SMD-reporting first, then
by reuse. `hub`: WWC/ESSA pages from `smd_worklist.py`. `gap`: claims with no coded evidence, by how
many pages cite them. **Do not replace it with a hand-maintained list.** Every row is derived at run
time from `observations/`, `sources/manifest.ndjson` and the claim pages, so a row drops out on the
next run once its work lands. Work in progress shows up by being pushed: a branch ahead of main that
adds an evidence heading to a claim, or a DOI to `observations/`, marks that row `in-flight`. Nothing
it prints is committed, because the hub queue carries data from a repo with no licence.

## 2026-09-24 — a loose title match cannot rewrite a journal

`resolve_citation_metadata.py --apply` proposed 101 metadata corrections, and **99 of them were one
wrong DOI**. `10.1111/medu.12141` (Larsen, Butler & Roediger 2013, *Medical Education*) sat on 99
citations of Roediger & Karpicke (2006), whose *Psychological Science* 17(3) 249 was correct. The two
titles share "test-enhanced learning ... long-term retention", which clears `_same_paper`'s 0.35
overlap, so `decide()` treated the DOI as right and set out to rewrite every page into the other
paper. **`decide()` now returns `conflict` when the registry contradicts both journal and first page and
the titles are not the same title** (equal, or one a prefix of the other). A `conflict` is reported,
never written. It is the mirror of the `fix_title` rule: three coordinates can outvote a title, and a
word overlap cannot outvote three coordinates. The 99 pages now carry the Crossref-verified
`10.1111/j.1467-9280.2006.01693.x`. Read what `--check` proposes before running `--apply`: a
fix that repeats on 99 pages is one decision, not 99.

## 2026-09-15 — `consent.basis` gained a uniformity condition

`basis` holds one value; a protocol may govern sources held under several. Raised by
`learning-graph-structure` 1.0.0 in learning-engine-ai-frontend, whose three sources sit
under a CC-BY-NC licence, a bilateral undertaking that is none of the four enum values,
and nothing at all. `sources_uniformly_governed` is now **required wherever `basis` is
set**, `additional_bases` is required and non-empty when it is false, and `true` is the
fifth condition of the licence relaxation. Nothing was removed — the guard gained a
condition rather than losing one, and all six fixture mutations were verified to break
the benchmark release. Two protocols in learning-engine-ai-frontend were migrated in the
same change.

## State as of 2026-08-31 — the stack is collapsed

All three open PRs were merged into `main` in dependency order (#21, then #19, then #20).
`main` now carries the link repairs, the citation gates, the corrupted-page repairs *and*
the refilled content for them, the 135-slug normalisation, and the near-duplicate detector.
`lint.py` reports 0 and `mkdocs build --strict` exits 0 on that tree.

These three branches are **fully merged and dead** — do not resume a session onto them, do
not push to them, do not reopen a PR from them:

- `claude/research-scraper-test-setup-i4bh9m`
- `claude/fix-no-h1-pages-240eb2`
- `claude/normalize-slugs-forward-port`

Ten other remote branches are also fully merged into `main` and equally dead:
`brand/top-bar-lazuli-colors`, `claude/edtech-theories-principles-v2ezw5`,
`claude/jls-open-access-scraper-b45d3c`, `claude/learning-wiki-okf-conversion-6t5pjn`,
`claude/open-source-license-strategy-6q4gjc`, `content/merge-headings-and-highlight`,
`docs/scale-index-pages`, `feature/source-manifest`, `fix/log-md-formatting`,
`fix/pages-build-colon-filenames`.

Only four branches still hold unmerged commits — **this table was wrong when it was
written and is wronger now; see the 2026-09-11 audit below before acting on it**:

| Branch | Unmerged | Collision risk |
|---|---|---|
| `claude/standards-design-process-homes-q9qky1` | 4 commits, 54 files | **None** — works entirely in a new `goals/` folder, plus `log.md`, `sources/manifest.ndjson`, and one new script |
| `ci/detect-orphaned-pages-v2` | 1 commit, 2 files | Low — `docs.yml` + a new script |
| `ci/pr-preview-deploys` | contains the above | Low |
| `docs/material-theme-polish` | 1 commit, 6 files | **High and stale** — 3 days old, edits `build_indexes.py` and four `index.md` files that have since been regenerated many times. Re-derive the `mkdocs.yml`/`build_indexes.py` change on a fresh branch rather than merging this one |

## State as of 2026-09-11 — the research layer landed, and the branch table was wrong

`main` carries the research layer, the first real protocol, and #76's three hard observation
designs. **PRs #75, #76 and #77 are merged**, in that order, and `main` at `41427124` is green:
`lint.py` 0, `check_observations` 11 studies / 39 observations 0 issues, `check_research` 0,
`--crosswalk` 0 gaps, both index `--check`s current, `mkdocs build --strict` exit 0.

**All three `Deploy Docs` runs succeeded — checked rather than assumed**, because this file
documents four occasions where a merged change was simply absent from the published site while
`main` said it shipped. The `concurrency` group did its job: the three drained in order.

These three branches are **fully merged and dead** — do not resume a session onto them, do not
push to them, do not reopen a PR from them:

- `fix/logic-model-warrant-and-methods-folder-criterion` (#75)
- `feat/observations-cluster-network-singlecase` (#76)
- `claude/epic-hopper-kxb1a5` (#77)

**The "Only four branches" table above is wrong in both directions, and a hand-maintained
branch table is why.** Three of the four branches it names **no longer exist**
(`ci/detect-orphaned-pages-v2`, `ci/pr-preview-deploys`, `docs/material-theme-polish`), and it
misses six that do. Audited 2026-09-11 by comparing every remote ref against `main`:

```bash
for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin); do
  echo "$(git rev-list --count origin/main..$b) $b"; done | sort -rn
```

That takes seconds and settles it. **Do not trust a prose branch list — run the command.**

What actually holds unmerged commits, and what each one is:

| Branch | State |
|---|---|
| `claude/standards-design-process-homes-q9qky1` | **Genuinely pending.** 4 commits, 54 files, 24,929 insertions and **0 deletions** — all new `goals/` content. No collision risk, as the older table said. |
| `enrich/droplet-batch-0831` | **Do not merge as-is.** 115 files, and `claims/acute-exercise-timing-memory.md` carries *committed* conflict markers (`<<<<<<< Updated upstream` / `>>>>>>> Stashed changes`) from an unresolved `git stash pop`. It cannot land silently — `lint.py --type merge_markers` catches it, verified on a trial merge — but the markers must be resolved before anyone tries. |
| `feat/citation-authorities`, `feat/doi-variant-families`, `fix/strip-doi-case-insensitive`, `fix/crossref-strip-and-metadata`, `fix/verify-each-page-before-filling` | **Superseded, almost certainly.** `main` already carries every artifact each one introduces — `authorities.py`, `apply_authorities.py`, `citation_worklist.py`, `log_authority.py`, `authorities.ndjson`, `check_citations.py --variants`, `proven_fabrications()`, case-insensitive DOI stripping. Each still shows a diff because `main`'s implementation differs, and **nobody has confirmed line-by-line equivalence** — so this says "superseded", not "identical". Re-derive on a fresh branch if something turns out to be missing; do not resume onto one. |

## State as of 2026-09-13 — the extraction target changes: depth in one scale, not coverage

Measured from `learning-engine-ai-frontend/experiments/research-evidence/wiki_trajectory.py`, which
reads `observations/` at any ref and is meant to be re-run rather than believed.

`main` holds **9 real studies, 36 observations, 9 measure types** (the two `example-*` records
declare themselves synthetic and are not studies — anything counting 11 is counting fixtures).

**The corpus is no longer diverging, and the old reason for pessimism was wrong.** Earlier notes
reasoned that each new study tends to open a new measure type, so adding studies would never build
depth. That treats a small-sample regime as a property of the corpus. There are only so many ways to
report an effect, and the pool can be estimated rather than assumed: a Chao1 estimate from
singletons and doubletons gives **13.2 against the 9 types already seen**. The measure-type pool is
bounded and nearly enumerated. New studies will start deepening existing families instead of opening
new ones.

**A measure type names an ESTIMATOR. A measure family needs a shared SCALE. These came apart here,
and it inverts the obvious recommendation.** `regression_coefficient` is the deepest label family at
3 studies and is **not poolable at all**:

- `zingaretti-2026` — β = 17.17 **words**, β = 13.33 **accuracy points**
- `rosario-2019` — β = 5.168, three-level growth-curve model, class-level Helmert contrast
- `jemr-lexical-elaboration-2026` — β = −0.17, unitless

Three studies, three incompatible scales. Counting labels overstates the corpus. Counting *scales*
also **understates** it in the other direction: **5 of the 9 studies already sit on a common
standardised-mean-difference axis** once the standard conversions are applied (Borenstein et al.,
ch. 7) — `guo-2026` and `martinengo-2024` are already d, `mantovani-2026` is r → d,
`jemr-lexical-elaboration-2026` is log OR → d, `frolli-2023` is η² → d.

#### What to extract next

**Prefer studies that report — or permit conversion to — a standardised mean difference.** Concrete
ordering when choosing what to ingest:

1. `standardized_mean_difference` / `cohens_d` / `hedges_g` — already on the axis. **2 studies now;
   the target is 30.**
2. `correlation`, `odds_ratio`, `risk_ratio`, `partial_eta_squared` — convertible. Record the
   ingredients a conversion needs (group sizes, baseline risk, df) or it cannot be made later.
3. Everything else — still worth recording as evidence beside a claim, but it does **not** build the
   family, so do not count it as progress toward depth.

Do not target `regression_coefficient` merely because it is currently deepest. An unstandardised β
adds a row and no comparability. A study reporting a **standardised** β does belong in tier 1 — note
which it is, because the schema's `measure_type` alone cannot tell them apart. That ambiguity is
itself worth fixing in `observations/SCHEMA.md` when someone next touches it.

**Why this axis and not another.** It is the metric every external corpus this programme can reach
already uses — What Works Clearinghouse (6,631 independent findings), `metadat`'s education subset
(303), Ma et al. 2014 on intelligent tutoring (107). Depth in standardised mean difference buys
comparability *outward* to those, not only statistical power *inward*.

**Where to find candidates: `scripts/smd_worklist.py`.** It ranks the WWC intervention reports and
Evidence for ESSA program pages that the Renaissance AI and Education Resource Hub catalogues (347
SMD-format pages and 30 practice guides as of 2026-09-24). It ranks by URLs the wiki already cites,
then by whether both publishers reviewed the programme, then by name mentions. It reads the hub's
published `data.json` at run time and **commits nothing from it**: that repo has no licence yet, so
its data stays out of this one until the maintainer says otherwise. It also copies no hub
description, and some of those quote effect sizes from model-written summaries. Take the numbers
from the WWC or ESSA page itself.

**The size of the prize.** Reaching 30 studies in one family at the corpus's current extraction
habit takes roughly **90 studies** (95% CI 45–270, wide because it rests on a 3-study family — read
the order of magnitude, not the point estimate). Extracting deliberately at one scale takes **28
more**. Same target, roughly a third of the work, and the difference is a choice about *what* to
extract rather than *how much*.

Re-measure rather than trusting this paragraph:

```bash
python3 experiments/research-evidence/wiki_trajectory.py --wiki /path/to/learning-wiki
```

## The health dashboard refreshes itself

`eval/runs/health.html` used to regenerate only on an enrichment batch, a scraper ingest,
the nightly timer, or a service restart — and a `git pull` is none of those. So the board
showed numbers from the last pipeline event while its own "last scanned" timestamp said a
minute ago, which makes a stale page look current. That cost a real debugging session.

`dashboard_server.py` now compares a cheap tree fingerprint (file count + newest mtime over
the content folders and `scripts/`, ~13ms) against the one stamped when the page was
written, and rescans (~6s) only when they differ. Pull, reload, correct numbers — no
restart. The fingerprint is deliberately **not** a git revision: the droplet's working tree
routinely holds real uncommitted work, and keying on HEAD would call all of it invisible.

## State as of 2026-09-02 — the design-spec `realizes:` targets exist

learning-design-spec's profiles and methods carry `realizes: <wiki-slug>`, with the kind
fixed by what carries the field: a profile realizes a **pattern**, a method realizes a
**strategy**. Eleven of them named nothing. These are the slugs they now resolve to:

| spec object | kind | slug |
|---|---|---|
| `dschool-design-thinking` | process | `design-thinking` |
| `gagne-systematic` | process | `systematic-instructional-design` |
| `sam-agile` | process | `successive-approximation-model` |
| `continuous-improvement` | process | `continuous-improvement-of-learning-materials` |
| `lxd-user-centred` | process | `learner-experience-design` |
| `faculty-course-design` | process | `faculty-course-design` |
| `goals/standards-crosswalk` | method | `standards-crosswalk` |
| `goals/cognitive-task-analysis` | method | `cognitive-task-analysis` |
| `personas/activity-system` | method | `activity-system-personas` |

**The kinds in that table were `pattern` and `strategy` for one day.** See *Two kinds for
the designer's side* below: design work is not instruction, and it now has its own two
kinds. A profile resolves in `process`, a method in `method`.

**Design thinking was two objects under one name.** `strategies/design-thinking.md`
describes learners running the cycle; a profile realizing it needs the *designer's*
process. That process is now `processes/design-thinking.md`, and the strategy page is
restored to `review` — the deprecation existed only because the process briefly needed
the `pattern` namespace, and it no longer does. Ids are unique *per kind*, which is what
makes the same slug in two folders safe.

**Two duplicate pattern pairs are collapsed, canonical page keeping the substance:**
`patterns/4cid.md` (1.2 KB stub) folded into `4cid-four-component-instructional-design`
(73 inbound links), and `gagnés-9-events.md` into the of-instruction page. Both stubs were
pure subsets — the long pages already carried every claim link, element and source. The
retired slugs are recorded as `aliases:`, so `realizes: 4cid` — which the spec and two
pattern plans already write — still resolves.

**Gagné's page is now ASCII: `patterns/gagnes-9-events-of-instruction.md`.** A non-ASCII
`id:` is an NFC/NFD normalisation trap for a repo that resolves it by string equality, and
untypeable besides; `é` survives in the title, the H1 and the author field, where it
belongs. Both former spellings are aliases. 62 inbound links were repointed by
`update_links_for_renames.py --map`, which also stamped the aliases.

**`deprecated` is now its own index bucket.** It used to fall through to `draft` in
`build_indexes.py`, and `strategies/` omits drafts from its listing — so the wiki's first
deprecated page was counted as a draft and then hidden. The two statuses mean opposite
things (draft: nobody has reviewed this; deprecated: reviewed and superseded), and a
superseded page has to stay findable, since being findable by an old reference is the
entire reason for keeping it. Deprecated entries are always listed, never elided.

**`learner-variables/` was invisible for weeks, and nothing could have caught it.**
`build_indexes.py`'s `PAGE_TYPES` never had an entry for the folder, and a folder absent
from that table is simply not iterated — so its `index.md` kept whatever it was last
written with (**"1 entries"**, beside twelve pages) and `ROOT_INDEX_TYPES` left the type
off the front page entirely, while the mkdocs sidebar listed it. Every check passed the
whole time, because every check reads *pages* and the defect was in which pages a
generator visited. `lint.py`'s `check_nav_coverage` now compares the three lists —
`mkdocs.yml`'s nav, the root hub's Knowledge Types, and `build_indexes.PAGE_TYPES` —
against the content folders on disk. `--type`'s choices are also derived from the check
registry now rather than repeated beside it; the hand-written copy had already fallen
behind and was missing `competing`.

**The nine new pages are `status: review`, not `draft`.** Draft means "skeleton or stub;
content not reviewed" and these are complete pages, so `draft` was simply the wrong value —
and it had a visible cost: `strategies/index.md` omits drafts, so all three new strategies
were absent from their own index. Status describes whether the content is written. Whether
anyone has checked it is the `verified` axis, and whether its citations resolve is recorded
in the manifest and in the per-page comments — not in `status`.

**Four `realizes:` fields are unset on purpose — do not write pages for them.**
`lightweight-default`, `elicited-default`, `personas/edge-coverage` and
`context/author-brief` are that repo's own baselines and named null cases. A wiki page for
them would be inventing a literature.

**`competency-based` stays unset, and a page for it is warranted but not writable yet.**
`patterns/competency-based-learning` is a pedagogical pattern; the profile is programme
governance — unbundling credit from seat time, assessment on demand, a competency
framework as the transcript. That is a distinct object at `grain_size: programme`, not a
rename of the existing page. It needs a source before anyone writes it; this sandbox has
no network for one, and guessing at a literature is the failure mode this whole file is
about.

**The nine new pages cite only what could be established.** This sandbox's egress proxy
blocks `edtechbooks.org` and `colorado.edu`, so none of the commissioning brief's sources
could be read. Their `## Key Sources` therefore carry exactly what the brief stated —
surnames, chapter number, book, URL — plus primary works already in this corpus, copied
verbatim. **No initials, chapter titles, years, journals, volumes or pages were inferred**,
including where inference felt safe: a chapter title read off a URL slug is a guess wearing
a citation's clothes. Each affected page carries an HTML comment saying which fields are
absent and why. They are `status: draft` and belong in `citation_worklist.py`'s book
backlog — a person with the chapters in hand can complete them in minutes, and nothing
automated ever will.

## State as of 2026-09-03 — Crossref is reachable from the sandbox, and the wiki has SLA claims

**This file said in four places that this sandbox cannot reach Crossref. As of 2026-09-03 it can.**
`api.crossref.org` answers, and so do `pmc.ncbi.nlm.nih.gov`, its ID converter, and the publisher
sites. Seven DOIs were resolved and put through `resolve_doi_conflicts.classify_doi` with the
cluster's own title words — the same call the pipeline makes — and all seven returned `verified`.

That unblocks work this file has been deferring to the droplet for days: the 97/64 citation
conflicts, the 21 DOI collisions, the 317 metadata disagreements, the 120 invented titles, the 15
variant families, and `proven_fabrications()`. **Check before assuming, in either direction** — an
allowlist can change back, and `classify_doi`'s `error` status still means "the lookup failed", not
"the DOI is wrong". Call it once at the start of a citation task and act on what it says.

**The wiki now has second-language-acquisition claims: six of them**, converted from drafts written
by a Lazuli Studio session against an Italian A1–B1 course. They are the first pages in this repo
whose citations were **Crossref-verified at authoring time** rather than written and deferred.

Their slugs are cited already by six course documents in that repo, so **do not rename them**:
`l1-predicts-l2-phoneme-perception-more-than-proficiency`,
`italian-l2-motivation-is-ideal-self-not-instrumental`,
`strategy-use-correlates-with-l2-proficiency-in-adolescents`,
`italian-gender-stays-incomplete-for-l2-and-heritage-speakers`,
`l2-fluency-gains-persist-weeks-without-practice`,
`game-based-practice-outperforms-traditional-l2-vocabulary-instruction`.

**The handoff said "no SLA coverage at all"; that was overstated and worth correcting**, because a
new page that believes it has no neighbours lands isolated. `heritage-language-preservation-supports-english-acquisition`,
`bilingual-fluency-enhances-metalinguistic-awareness`, `incidental-vocabulary-exposure-limited`,
`learning-strategy-instruction-contextualized-more-effective`,
`conversational-turns-predict-language-development` and
`phoneme-awareness-stronger-predictor-than-rhyme` were all already here, and the six new pages link
into them. Three also join a learner variable's `## Claims`: L1 background and heritage/L2 gender to
`reading-and-language`, strategy use to `self-regulation`, motivation to `motivation`.

**One citation in the handoff named the wrong journal**, and the resolution caught it: the
game-based study was given as "Frontiers / PMC10443373". PMC's own ID converter maps that id to
`10.3390/pediatric15030046` — *Pediatric Reports* 15(3), 502–511, **2023**, Frolli et al. Exactly the
invented-journal shape this file documents at length, stopped before it landed because the DOI was
resolved rather than the URL copied.

**`yaml_escape` did not quote a leading `?`, so a `q?`/`i?` code could never reach frontmatter.**
`dump_frontmatter`'s comment claimed it did. In value position YAML reads a bare `?` as the
complex-mapping-key indicator, so `i: ?` raises *"mapping keys are not allowed here"*, and
`sync_evidence_codes`' write gate correctly refused three of these six pages rather than shipping
broken YAML. The corpus had no `?` codes before now, so nothing was ever silently lost — but the
schema is explicit that `q?` means "somebody looked and could not establish it" and must be
preserved, which made this a bug waiting for its first page. Fixed in `okf_lib.yaml_escape`; a `?`
anywhere but the first character still stays bare.

**Evidence codes on the six are readings of the reported design, not of the authors' ratings.** The
handoff's `evidence_strength` values are kept as it set them — the field is vestigial and the design
side does not read it — while `q`/`i`/`n` come from what each paper actually did. Where a study
reports a composition or a correlation and no effect size, the code is `i?` rather than a number
invented to fill the slot.

## State as of 2026-09-03 (later) — two frontmatter bugs that masked each other are fixed

Running the ordinary ingest pipeline over a new source turned up a **duplicate-key defect on 86
claim pages**, and then a second bug that had been hiding it.

`sync_evidence_codes.SOURCES_BLOCK_RE` required a trailing newline on every line of the `sources:`
block. `okf_lib.FRONTMATTER_RE` captures frontmatter as `(.*?)\n---`, so the block's **last** line
arrives without one — and on a claim page `sources:` is normally the last key. The match therefore
stopped one line short, and `sub` replaced everything up to there while leaving that final line
standing: the rendered block, plus an orphaned copy of its own last key. `n: 157` twice. Valid YAML,
last-one-wins, `lint.py` reporting zero the whole time. **Visible only in a diff** — the same shape
as `strip_doi_from_line`, `apply_authorities` and `fix_title` before it, and the fourth time this
repo has shipped "a tool edited a line it had no business editing".

`okf_lib._derive_id_and_author` did `citation[:year].strip().rstrip(".")`. In APA the period before
`(2022)` usually belongs to the final initial, so **every author list ending in an initial was
recorded one character short** — `& Freeman, S` for `& Freeman, S.` It had been that way long enough
that nobody could see it, because the orphaned duplicate happened to carry the *correct* spelling
and won the last-key race. The corpus read correctly while both bugs were live.

**That is why they had to be fixed together.** Repairing only the regex removes the orphan and
promotes the truncated spelling — a silent rewrite of `author` on 70 pages, dressed as a cleanup.
Both fixed, 115 pages rewritten, and the result verified by parsing each page's frontmatter before
and after: 0 source entries added or dropped, 0 keys other than `author` changed, 0 lines touched
outside frontmatter. **Verify a repair pass this way rather than by reading the diff** — 115 files is
past the point where reading works, and "the parsed value is unchanged except where I intended it to
change" is checkable.

`scripts/log_source_review.py` also gained `--citations`. `okf_lib.append_manifest_entry` has
accepted it since Gate 3 landed, but the CLI never exposed it — so **every manually ingested source
wrote a bare `ingested`**, which this file is explicit must not be read as "the citations were
checked". The automated path calls the library directly and was never affected, which is exactly why
the gap survived unnoticed.

**The wiki now covers game mechanics as a design object.** `elements/learning-mechanic`,
`elements/assessment-mechanic`, `principles/learning-embedded-in-the-core-mechanic` and
`methods/evidence-centered-design`, from the G4LI white paper (Plass et al., 2011). No claim pages
were written from it: it is a conceptual argument that borrows its empirical support, and writing
claims from studies nobody here has read is the failure mode this file is largely about. ECD is
`status: draft` on purpose — it is described from the white paper's summary of Mislevy, Steinberg &
Almond (2003), not from the 60-page primary, and its page says so.

## Known open work

- **Held for the maintainer (2026-10-14), from the gap-paper review.** Two borderline descriptive-context
  claims, kept until the maintainer reads them: `claims/pl-student-choice-limited-teacher-driven` (Pane et al.
  2015: student choice did not happen without deliberate support) and
  `claims/covariates-associated-latent-class-membership` (Bradshaw et al. 2015: demographic predictors of a
  teacher-rated risk class). Also: Bradshaw 2015's `lpa-four-baseline-risk-classes` and
  `covariates-associated-latent-class-membership` are coded `causal` but are descriptive or associational
  analyses (kind not changed by a cleanup). The clear case, `pl-all-schools-individual-support-time`, was
  removed (`eval/removed/pages.ndjson`).

- **Sweep existing pages onto the current conventions and schemas.** Most of the ~3,900
  content pages predate some of: `INCLUSION.md`'s q1 coding for argument and opinion, `i: null`
  (not `i0`) for "no effect size reported", the evidence header line, per-citation `[±~][SMW]`
  markers, `observations/` records for the studies they cite, the processes/methods split, and
  `id:`/`aliases:`. Start from `priority_worklist.py` and `check_evidence_markers.py`, which
  already rank most of it. Batch by page type, one PR each, merged the same day. Verify each
  batch by parsing frontmatter before and after, not by reading the diff. Queued 2026-09-24,
  not started.

- **`scripts/resolve_citation_metadata.py` settles the three citation backlogs against
  Crossref.** Run it from a machine with network — the harness droplet, and as of 2026-09-03 this
  sandbox too (see the state note above; verify, do not assume):
  `--check` to report, `--apply` to write. It corrects a journal/volume/issue/page to the
  registry's values and strips a DOI whose registry title matches no citation of it. It
  never invents or searches for a replacement DOI, never touches anything when the lookup
  fails (an outage is not a verdict), and never fills a field Crossref left empty — absent
  means "the registry did not say", not "the wiki is wrong". The decision function
  `decide()` is pure and unit-tested offline, including the containment trap that put a
  Springer chapter's DOI on 69 pages.
- **64 of the 97 citation conflicts are one agreed DOI plus pages that omit it** — 211
  citations to fill in. `scripts/standardize_citations.py` writes the DOI onto the pages
  missing it, **but only where Crossref confirms it resolves to the paper being cited**.
  Never fill these in by consensus: the same shape covers `bandura-1977`, where exactly ONE
  of 68 citations asserts `10.1037/12256-000` and 67 assert nothing, so copying the majority
  would propagate a single unverified DOI onto 67 pages — which is how the 69-page Bandura
  error happened. The direction of the majority is the only thing separating that case from
  `collins-1989` (22 assert, 1 omits), and direction is not evidence.
- **A DOI asserted on only one page is invisible to the divergence checks.** Metadata,
  title and collision detection all need two *variants* of something to compare, so a lone
  wrong DOI disagrees with nothing and is flagged by nothing — the `bandura-1977` shape,
  where one page carries `10.1037/12256-000` and 67 carry none.
  `resolve_citation_metadata.py` therefore also pulls in every DOI named in a citation
  conflict, which covers 142 DOIs the three checks cannot reach.
- **A title mismatch does not say which side is wrong.** When the registry's title differs
  but journal, volume **and first page** all agree, the DOI is right and the *title* is the
  fabrication — `strategies/student-shadowing-...` cites Cook-Sather (2006) as "Sound,
  presence, and silence in education" at exactly the Curriculum Inquiry 36(4) 359 the
  registry gives for "Sound, Presence, and Power". Stripping there deletes a correct DOI
  and keeps the invented title. **Two of three is not enough** — the pair that satisfies it
  is almost always journal + volume, and two articles in one volume of one journal is the
  normal case, not evidence. At 2/3 the check proposed rewriting "Reading aloud improves
  memory" to "Why are background telephone conversations distracting?". The first page is
  what identifies an article within a volume. And a registry title that is merely a
  *prefix* of the page's is a truncated record, not a correction — Crossref gives Okonofua
  & Eberhardt (2015) as just "Two Strikes" while the page carries the full "Two strikes:
  Race and the disciplining of young students". The registry is not automatically the
  fuller source. `resolve_citation_metadata.py` fixes the title in that case
  and strips only when nothing corroborates the DOI.
- **Crossref returns HTML-escaped strings** — `Youth &amp; Society`. `doi_resolver` unescapes
  once at the boundary; writing the raw value puts the entity on the page.
- **A Crossref 404 is not proof a DOI is fabricated.** Crossref indexes only DOIs
  registered through Crossref, so a DataCite dataset, mEDRA or JaLC registration is
  legitimately absent. `resolve_citation_metadata.py` never strips on a 404; it reports
  them, ranked by whether the *prefix's* other DOIs resolve. A 404 on a prefix that
  otherwise resolves fine means that registrant IS in Crossref and the absence is about
  this DOI — that is the strong case. A 404 on a prefix with no resolving siblings is
  probably just coverage.
- **21 DOI collisions are open — one DOI asserted for two different papers.** Both
  directions are now detected: `check_citations.py` for one paper with two DOIs (97 open),
  and `check_citations.py --collisions` for one DOI on two papers (21 open). The second is
  the Bandura direction, and it is reported rather than auto-fixed on purpose — deciding
  which side of a pair is wrong needs Crossref, and picking blind is how the wrong one
  becomes canonical. Worst live case: `10.1177/001440290707300301` is on Konrad et al.
  (2007) self-determination *and* Bellini & Akullian (2007) video modelling, two unrelated
  papers. Resolve these from a machine that can reach Crossref — check whether this one does.
- **The 13 refilled strategy pages assert DOIs written before the Crossref gate existed.**
  `#19` states it corroborated DOIs against existing repo usage rather than against Crossref,
  because that worktree had no network. Re-run `scripts/check_citations.py` over
  `strategies/{classroom-design-for-engagement,contrasting-cases,formative-assessment-cycles,
  formative-feedback,multisensory-phonics-instruction,sketchnoting,teaching-as-learning}.md`
  and the six underscore-named siblings from a machine that can reach Crossref — check whether
  this one does before deferring it.
- **317 citations carry journal metadata that disagrees with their DOI.** The enrichment
  model copies a title and DOI reliably and then invents the journal, volume and pages
  around them — Graham & Perin (2007) accumulated seven different journals under one DOI.
  `check_citations.py --metadata` reports them; `fix_citation_metadata.py --apply` repairs
  only the ones the DOI itself settles (its suffix encodes volume/issue/page) and defers
  the rest. Do not "fix" the deferred ones by majority vote — where the DOI is opaque,
  picking the popular journal is the same guess as picking a DOI.
- **On 12 of those, the *majority* reading is the fabrication.** `10.17763/haer.81.4...`
  is cited 32 times as *Journal of Educational Research* 104(6) and never once as what its
  own DOI says — Harvard Educational Review 81(4), which is how the other five `haer` DOIs
  are cited. Never resolve a metadata conflict by making the stragglers match the majority
  without checking `leading_contradicted()` first; on these it converts the last correct
  citations into copies of the error. `check_citations.py --metadata` ranks them first as
  `contra`, and both the repair script and the enrichment gate refuse to act on them.
- **120 DOIs are cited with an invented title.** The same defect one layer deeper: the
  model reproduces the DOI and the title's stem, then makes up whatever follows the colon.
  `10.37016/mr-2020-56` carries ten different subtitles across 37 citations. Neither
  title-overlap clustering nor the metadata check can see it — a shared stem carries every
  variant past any similarity threshold. `check_citations.py --titles` reports them; a
  further 105 are mere truncations (one variant is a prefix of another), reported
  separately. **Never repaired automatically** — a subtitle is exactly the kind of
  plausible detail that is worth nothing unless it came from the registry, and the majority
  spelling is evidence, not proof. Resolve from a machine that can reach Crossref — check whether
  this one does before deferring it.
- **15 papers are cited with a *family* of near-identical DOIs** — same registrant,
  suffixes a few characters apart: 43 distinct DOIs over 90 citations, so at least 28 of
  them are wrong, since at most one spelling of a suffix can be the article. Worst is
  `okonofua-2016` with **nine** `10.1177/1745691615*` variants (alongside 27 pages citing
  `10.1073/pnas.1523698113`, a different registrant and almost certainly the real one);
  then `rosenshine-2012` with four `10.1080/00098655.2012.*`. `check_citations.py
  --variants` reports them. This is the fourth defect shape and the other three checks are
  structurally blind to it — `find_conflicts` says only "this paper carries N DOIs" and
  treats nine digit-permutations of one suffix exactly like two unrelated publishers.
- **A variant family is a signal, not a verdict — never strip on family membership alone.**
  `ehri-2001` carries `10.1598/rrq.36.3.2` and `10.1598/rrq.36.3.3`: one character apart
  and *both real*, consecutive articles in the same Reading Research Quarterly issue.
  Nothing in the shape of a suffix separates that from a fabricated neighbour.
- **The family does make one case actionable, and it is the case a bare 404 could not
  settle.** When Crossref resolves one member of a family to the paper being cited and has
  no record of another, the second is not "a registrar Crossref does not index" — its own
  sibling proves the article *is* in Crossref, under a different suffix.
  `resolve_citation_metadata.proven_fabrications()` (pure, tested offline) is the only
  place that upgrades a 404 to a removal, and it requires the near-identical sibling
  specifically: a preprint and its published version legitimately carry two DOIs from two
  registrants, one of which may sit outside Crossref, so "some other DOI for this paper
  resolves" is *not* sufficient. Run it wherever Crossref answers — the droplet, and as of
  2026-09-03 this sandbox as well.
- **Run `scripts/verify_citation_edits.py` after any citation tool writes, before you
  commit.** Every data-corruption bug this pipeline has had was the same shape — a script
  matching a *DOI* instead of a *citation*, and editing whatever line the DOI happened to
  appear on. It has now happened three times: `strip_doi_from_line` removed a correct DOI
  from a page that cited two works under one DOI; `apply_authorities` did the same
  file-wide; and `fix_title` overwrote a frontmatter YAML key with a paper's title
  (leaving a `sources` entry keyed `DeFT` and no `resource` field) and replaced a whole
  prose paragraph on `strategies/explicit_instruction-spelling.md` with a registry title,
  taking the sentence and the opening of a markdown link with it. **All three shipped, and
  `lint.py` reported zero on all three** — the results are valid YAML, valid markdown and
  plausible prose. The damage is only visible as "this edit landed somewhere an edit had
  no business landing", which is a property of the *diff*, so no page-level check can see
  it. `verify_citation_edits.py` reports every changed line that is not a citation line
  and exits 1. It is a guard for tool runs, not a lint check — editing prose by hand will
  and should trip it.
- **Never branch a droplet run off whatever branch happens to be checked out.** A run on
  `fix/fill-agreed-dois` was branched from `fix/crossref-citation-corrections` rather than
  `main`, so every script executed at its pre-#45 version: no case-insensitive DOI
  stripping, `have[0]` sampling instead of majority-title, and no `log_authority.py` at
  all. The results looked plausible and the PR diff looked clean, because the missing
  commits were already merged into `main` and so did not appear in a three-dot diff.
  `git checkout main && git pull` first, every time, and check `git merge-base` if a run's
  numbers look unexpectedly small.
- **`run_scrape_batch.py` is the one command for a whole batch — launchable from
  `/scrape.html`.** With `--model` it chains discover → prefetch → generate → ingest →
  rebuild indexes and banners → fill agreed DOIs → resolve against Crossref → apply
  human authorities → **verify** → lint → check_citations → health check. Started and
  left alone, it takes hours; progress and the live console render at `/scrape.html`.
  arXiv comes from the Kaggle snapshot (`export.arxiv.org` disallows automated access,
  so `--arxiv > 0` needs `KAGGLE_USERNAME`/`KAGGLE_KEY` or `--arxiv-snapshot`); **PMC
  and ERIC are live APIs** — NCBI E-utilities and the IES API — not Kaggle.
- **A failing `verify_citation_edits.py` marks the whole batch `error`, deliberately.**
  It is the only step in the chain that stops the run. Every corruption this pipeline
  has shipped passed `lint.py`, because the damage is a property of the diff rather than
  of any page, and an unattended batch is exactly where that gets committed and
  forgotten. The working tree is left untouched so the offending lines can be read.
  A lint failure, by contrast, is reported and not fatal — lint findings are the normal
  state of a fresh batch.
- **`ingest_extractions.py --model` takes the DIRECTORY name, not the slug.**
  `safe_model_dirname` maps `/` to `__`, so `z-ai/glm-5.3-flash` is
  `z-ai__glm-5.3-flash`. `run_scrape_batch.py` passed the raw slug, which made
  ingest look in `eval/runs/<label>/z-ai/glm-5.3-flash` — a path that never exists — so
  every dashboard scrape launched *with* a model completed discover, fetch and generate,
  paid for the generation, and then failed at ingest. Only a slug containing no `/`
  would have worked, and OpenRouter slugs all contain one.
- **`Deploy Docs` is serialized with a `concurrency` group, because it raced itself four
  times.** Two merges close together each start a deploy, each builds from its own commit,
  and both push to `gh-pages`; the loser is rejected with *"the remote contains work that
  you do not have locally"*. The site then stays on whichever build won, so a merged change
  is simply **absent from the published site while `main` says it shipped** — and the PR is
  green, because the failure is in the deploy run, not the PR's checks. Runs 37, 39, 45 and
  60 all died this way; #60 (the page-metadata panel) merged at 02:57:40, eighteen seconds
  after #59, and its deploy lost. `cancel-in-progress: false`: the newest run is built from
  the newest commit and supersedes the older one, so draining the queue in order publishes
  the same final tree without throwing away a build most of the way through mkdocs.
  **If something merged and the site does not show it, check the `Deploy Docs` run before
  suspecting the change.**
- **All twelve learner dimensions now resolve.** `spec/learners.md` requires every dimension
  slug to be a `learner-variables/` slug, and eleven of the twelve resolved to nothing — an
  agent writing for a course varying on `belonging` had this repo's own table and no
  interventions. The eleven are written, at `status: draft`, in the shape
  `prior-knowledge` established.
- **The granularity question in `findings/0007` is settled: twelve pages, one per
  dimension** — not the ~34 LVN factors with the twelve as a grouping layer. A dimension
  resolves to exactly one page, which is what `spec/learners.md`'s join rule already assumes
  (`belonging → learner-variables/belonging.md → ## Examples`), and no change is needed in
  the spec repo. The cost is real and worth knowing: `reading-and-language` bundles five LVN
  factors whose evidence bases differ, so its `## Claims` mixes them and a decision keyed on
  vocabulary alone cannot select just that. Splitting later is cheap now that `aliases:`
  exists — the factor name becomes an alias until it earns its own page.
- **Every link on those pages was verified to exist before it was written.** 99 candidate
  slugs checked against disk, 0 missing; all 49 claim citations carry a `[±~][SMW]` marker,
  so `check_evidence_markers.py` is unchanged at 244. **Their `## Key Sources` deliberately
  carry no new citations** — the evidence sits on the linked claim pages, which have been
  through the Crossref pipeline. Adding eleven pages' worth of fresh unverified references
  to a corpus this session spent days cleaning would have been the wrong trade, and this
  sandbox could not reach Crossref to check them at the time. It can now, so that trade is
  reversible: the eleven pages could take citations that verify.
- **Third-party Actions are pinned to commit SHAs, with the tag in a trailing comment.**
  A tag is mutable — whoever owns that repo can repoint `@v4` at anything — and `docs.yml`
  runs with `contents: write` on every push to `main`. When bumping one, resolve the new
  tag with `git ls-remote https://github.com/<owner>/<repo> refs/tags/<tag>` and paste the
  SHA it prints. Do not write a SHA from memory or from a changelog.
- **Gate 3 is built.** `sources/manifest.ndjson` entries now carry a `citations` object —
  `{checked, crossref_reachable, removed, flagged}` — so `ingested` no longer means only
  "structurally valid", which was the weakest of the three gates and the one least likely
  to catch what actually goes wrong. `crossref_reachable: false` is recorded separately
  from `flagged` on purpose: an outage is not a finding, and conflating them would both
  fill the manifest with noise during a blip and make a clean ingest during an outage
  indistinguishable from a dirty one.


