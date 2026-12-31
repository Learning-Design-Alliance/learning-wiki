# Learning Design Wiki — Agent Operating Guide

This is a **persistent, LLM-maintained knowledge base** for learning design. The wiki compiles design principles, instructional patterns, elements, strategies, theories, learner variables, and empirical claims into a structured, cross-linked reference.

**You never write the wiki yourself.** The LLM reads sources, ingests new content, cross-links pages, and keeps schemas consistent. You source materials and ask questions.

The wiki is a bundle in the [Open Knowledge Format (OKF) v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md): every content page is markdown with YAML frontmatter carrying `type`, `title`, `description`, `status`, `generated`, and (where applicable) `sources`; cross-links are plain bundle-relative markdown links, not Obsidian wikilinks; `index.md` and `log.md` are OKF's reserved directory-listing and change-log filenames.

---

## Working alongside other sessions — read this before starting

This repo has one human maintainer and many Claude Code sessions — nine open at the time
of writing, each in its own worktree. A session that has been idle for a day still holds
its old plan and its old view of `main`, and resuming it will happily redo work that has
already landed. Sessions cannot message each other (an idle one is disconnected), so
**this file is the coordination channel** — it is loaded into every session's context
automatically. Anything a future session must not undo belongs here.

**Keep the number of live sessions small.** Most of the duplication below came from
parallel sessions, not from parallel people. One session per open task, closed when the
task merges.

**Branch from `main`, merge to `main` the same day, never stack.** A wiki-wide fix is a
wiki-wide diff: a typical task here changes 200+ files. Two branches living longer than a
day *will* collide on hundreds of them. This is not hypothetical — on 2026-08-31 three
branches were open at once, each changing ~200 of the same files, arranged in a stack
(`normalize-slugs` → `fix-no-h1-pages` → `research-scraper-test-setup`) whose base kept
moving. Two sessions independently fixed the same 13 corrupted pages, independently wrote
a link-repair tool, and independently shipped the *same* `[^)\s]+` parenthesis bug in it.
One merge cost 41 conflict resolutions. Do not open a PR whose base is another feature
branch.

**Before starting any wiki-wide pass, check whether it is already done.** Run
`python3 scripts/lint.py` and `python3 scripts/wiki_health_check.py --skip-doi` first, and
`git log --oneline -20 origin/main` to see what landed recently. A count of zero means the
work is done, not that the check is broken.

**Things that are settled — do not re-litigate or revert:**

- **Never assert a DOI that has not been resolved against Crossref**, or, after a Crossref
  404, against DataCite, with the same title check (added 2026-09-26). A DOI that resolves
  to the *wrong* paper is worse than none, because it reads as verified. `10.1007/978-1-4684-7562-3_3`
  ("Model of Causality in Social Learning Theory") was auto-applied to 69 pages as Bandura
  (1977); it took a manual audit to catch. `cc.titles_align()` guards the containment case
  that let it through, and `enrich.verify_page_citations()` gates every newly written page.
  A DOI registered with another agency (mEDRA, for one) counts when its record passes the same
  title, first-author and year check (maintainer, 2026-11-22); `https://doi.org/ra/<doi>` names the
  agency. A record with no authors cannot pass the first-author check, so its DOI is not asserted.
- **`classify_doi`'s `error` status is not `wrong_paper`.** A failed lookup means Crossref
  was unreachable. Stripping on `error` deletes good DOIs from every page touched during an
  outage.
- **No content page is `status: draft` any more** (maintainer, 2026-10-15: "we've moved past that stage").
  Every page was promoted to `review`, and ingest, settling and enrichment now write `review`. `draft`
  is kept only for a genuine skeleton that a CSV import or `enrich.py` stub has not yet filled. `review`
  means model-written and not checked by a person; `stable` still needs a `verified:` entry. Lint's DOI
  check skips drafts, so with no drafts left it applies to every claim.
- **Links to filenames containing parentheses need the `<...>` form.** A bare destination
  closes at the first `)`. `scripts/fix_links.py --apply` repairs them; lint's
  `link_needs_angle_brackets` catches new ones.
- **`consent.basis: licence` must keep its five conditions, and condition 4 above
  all.** A licence basis satisfies the research layer's AI-processing check in
  place of a participant disclosure, which is correct for secondary data — but
  it is the only value in that schema that relaxes a check, so it is the only
  one that can be abused. It requires a named licence with its grantor, a
  non-empty `secondary_use_caveats`, `ai_processing_disclosed: not-applicable`,
  **`data.identifiability.collected` of `deidentified` or `aggregate`**, and (added
  2026-09-15) **`sources_uniformly_governed: true`**. The fourth is what stops it
  becoming a one-line escape hatch: it is why
  `lazuli-platform-telemetry` cannot reach the path however its consent block is
  written. Simplifying these conditions away would silently re-open the check the
  layer exists to enforce. The fifth stops one licensed corpus buying the
  relaxation for every other source in a protocol that governs several — declaring
  `sources_uniformly_governed: false` is honest and costs the relaxation, which is
  the intended outcome, and the fix for a protocol needing both is to split it.
  Reasoning in `research/SCHEMA.md` ("Secondary data" and "One value, several
  instruments"), mutation list — now six, all of which must break the benchmark
  release — in the fixture header at
  `research/protocols/example-open-corpus-secondary-use/1.0.0.yaml`.
- **`published_group_results` on a dataset also relaxes the AI-processing check, and stays as
  narrow as it is** (maintainer, 2026-12-30): results of groups from published articles, each row with its article and
  place, and the release says a model read them. Never results of single persons, never on a protocol.
- **`scripts/find_title_duplicates.py` lists only pairs no judge has decided** (2026-10-20). A pair
  two models judged different (`eval/duplicates/<kind>.ndjson`, `eval/claim-merges/decisions.ndjson`, both committed)
  is not listed again; `--include-judged` shows them. Every batch judges its new pairs, so the
  count stays near zero. It is reported, not lint-failing, on purpose.

- **Two things of the simulator may enter the wiki: a discovery with no page of its own, written as a
  principle flagged as a hypothesis, and one labelled line on an existing page** (maintainer, 2026-11-27;
  changed 2026-12-23). The rule of 2026-11-27 allowed the hypothesis page "and nothing else of the simulator
  does". On 2026-12-23 the maintainer added the line: "Yes, allow the labeled simulator line on wiki pages".
  This wiki is the one place design guidance is kept; the simulator's site links here and gives none of its own.
  The learning-graph simulator (LearnerSim, the `learnersim` repository, formerly `learning-simulator`) keeps its
  simulation index, configurations and ensemble results in its own repository.
  **The labelled line** says what the simulator predicts on a page that already exists, whether or not it
  agrees with the page:
  `> **Simulator prediction** · agrees with this page · LearnerSim [X.Y.Z](https://github.com/Learning-Design-Alliance/LearnerSim/tree/vX.Y.Z) predicts that <direction only>, in NN% of its plausible settings. A model's prediction, not evidence: it changes no marker or rating on this page.`
  or `disagrees with this page`; a disagreement is written, never left out. NN% is the share of the simulator's plausible
  settings that give that prediction, as printed in a tagged release whose research release is public; a
  prediction read at the default settings alone gets no line. **It is never counted as evidence and never moves a
  marker or a rating.** It cites no claim, DOI or effect size, is a paragraph of its own outside the sections that
  hold evidence, and there is at most one a page, on principles, patterns, elements and strategies only.
  `scripts/simulator_line_lib.py` defines it (`line()` writes it), `lint.py --type simulator_lines` refuses any
  other form or any other mention of the simulator on those pages, and `scripts/test_simulator_line.py` (in CI) runs the
  evidence tools with and without it and fails if any output differs. A tool that hands a page to a model
  to read its evidence calls `strip()` first.
  **The hypothesis page**: a pattern the simulator finds that no page covers is written here as a
  principle page carrying `hypothesis: simulated`, `hypothesis_status` (open / under-test / supported /
  refuted), `simulated_by: <repo>@<version>` (the simulator tag anyone can check out) and `proposed_study` (the simulator's `experiment` issue,
  or `pending`), with a second banner line saying it is a model prediction. The study that would test it
  is filed in the simulator repository, not here. A hypothesis is never evidence: it cites no claim with a
  `[+]` marker, is never `canonical: true`, and is never folded, auto-linked or searched for evidence by the
  batch tools. `scripts/hypothesis_lib.py` defines the flag and every consumer calls `is_hypothesis()`;
  `lint.py --type hypotheses` fails an incomplete flag; `ingest_simulator_hypothesis.py` writes the page from
  the simulator's discovery record, after resolving every id. When a study settles one, its status changes and
  a person decides whether a research-based principle is written; the flag is never removed silently.
  **The record format was agreed with the card owner on 2026-11-28** (Learning-engineering-research,
  `studies/simulation/whole-model/out/audit/wiki-discovery-record-format-response-2026-11-28.md`; the format is in
  the script's docstring). Only a tagged simulator release whose research release is public emits one; V1 emits
  none. A `discovery_id` is never reused, so a later record with the same id updates the existing page. A settled
  status arrives as a record carrying `decided_by: human:<id>`, and the script refuses any other.

- **Embargoed research never enters this repository, on any branch.** learning-wiki is
  **public**: a pushed branch or an opened PR is visible to anyone, merged or not, so
  "keep it in an unmerged PR" does not keep anything private. Embargoed work lives in
  the private `Learning-engineering-research` repo until the embargo lifts, and only then
  is it written here. The private repo stamps embargoed files with the marker
  `LDA-EMBARGO`. `scripts/check_embargo.py` refuses to let it out, **before the push**
  (CI runs too late, since the branch is already public by then): a PreToolUse hook in
  `.claude/settings.json` blocks `git push` and the GitHub MCP write tools in every
  Claude Code session here. `git config core.hooksPath scripts/hooks` does the same for
  a person pushing by hand, and `lint.py --type embargo` is the CI backstop. A marker
  catches copying, not prose retyped from memory, so an agent with the private repo
  attached must still treat anything it read there as embargoed unless told otherwise.

- **No LDA research may be drafted here; published releases are cited as sources.**
  Published LDA releases (`ai-grader-reliability-2026` and `learning-graph-budget-2026`, PR #441,
  2026-10-31; `checklist-grading-2026` 1.0.1, DOI 10.5281/zenodo.24023968, PR #523, 2026-11-20)
  live in learning-research-reports with their protocols, code and audits. The wiki carries their
  claims and `observations/lazuli-*` records, citing each release by DOI, `source_type:
  platform-experiment`. Their governance files are not in this repo's `research/`, which still
  holds synthetic scaffolding only. The one real governance file,
  `lazuli-platform-telemetry` (which forbids publication), **moved on 2026-09-24** to the
  private repo's transplant tree, `Learning-engineering-research:research/wiki/research/
  protocols/lazuli-platform-telemetry/1.0.0.yaml`, byte-for-byte; the mentions of it below
  still describe it correctly, but it is not in this repo. A finding arrives only once
  it is public, by the route in `research/PUBLISHING.md`: a protocol permitting
  publication, a plan that predates the release, and a DOI **reserved before the release
  file is frozen** (`scripts/mint_release_doi.py --reserve`). Only a `human:` actor
  may `--publish`, which is irreversible. `release.doi` is refused on any non-`research`
  release, because a DOI is exactly the badge that makes a simulation read as a finding.

- **The repo root is public-facing: nothing but the wiki's own files lives there.** On
  2026-09-25 it carried 22 run logs and one-off reports (`glm-*.log`, `doi-report-*.md`,
  `health-final.md`, `health-truly-final.md`), the first thing a visitor saw on GitHub.
  They were removed (git history keeps them) and `.gitignore` now refuses them. Write run
  output to `eval/runs/`, which is ignored; never commit a log or a scratch report at the root.

- **A pattern is a reusable, research-based design, general across domains and contexts** (maintainer,
  2026-09-30). A course for a particular setting, such as a self-paced mobile language course or a clinical
  onboarding programme, is a *design* that uses the patterns whose evidence fits its learning goals and
  learners. It is never a pattern page. Context (mobile, no teacher, 10 minutes a day) is a requirement or
  constraint a pattern's page speaks to, and a design scenario is at most an entry under that pattern's
  `## Examples`. Do not create context- or domain-specific patterns, and do not report "no pattern for
  this course" as a gap. Some `patterns/` pages were designs in this sense (the Duolingo pages,
  `kindergarten-balance-scale-equal-sign-lesson-sequence`, `tutor-led-strategies-adult-language-lessons`,
  `elderly-refugee-programs-beyond-language-learning`, among others, now in `designs/`). **Designs live in `designs/`**
  (maintainer, 2026-10-02), a kind of their own, with `id:` like the other identified kinds: the
  triaged ones move there from `patterns/`, and Lazuli-generated design descriptions are added there.
  A design page says which patterns it uses and for what (`## Patterns Used`); the evidence stays on
  the patterns and claims it links.

- **Products and programmes live in `products/`, and education research methods in `research-methods/`**
  (maintainer, 2026-10-10). A **product** is a named thing others adopt or use: software or a platform, a
  curriculum or programme package, an assessment or measurement instrument, a dataset, a branded
  intervention or initiative. One programme's own frameworks, indicators, tools and theories of change are
  listed on its page under `## Components`, not written as theories or elements. A **design** is one
  setting's design (a course, a lesson sequence, one site's implementation); a branded programme many
  sites adopt is a product. A **research method** is a method for studying learning or evaluating
  education that is specific to education or especially useful there (cluster-randomised trials of
  schools, evidence standards, knowledge tracing, growth and value-added models).
  **General social-science methods are not pages** (maintainer: "regular old social science research
  methods are not that useful in a database like this"). `methods/` stays the *design* methods.
  **Design-based research is a design process** (`processes/design-based-research`), not a research method
  (maintainer, 2026-10-20). `research-methods/` is secondary and may eventually go away, so where a page
  could sit in either, it belongs with the design side.
  **A review's or meta-analysis's set of included studies is not a product** ("corpus of 36 studies",
  "meta-analytic dataset"): its findings are claims. A named dataset others reuse is. `lint.py`'s
  `misfiled_kind` fails on either kind of misfiling, and `settle_candidates.py` refuses both (2026-10-21).

**When you finish something wiki-wide, add a dated entry at the top of
[`history/agent-log.md`](https://github.com/Learning-Design-Alliance/learning-wiki/blob/main/history/agent-log.md)**, newest first, as every session before you
did; that file is how the next session finds out what happened and why. If the work changes
a standing rule, change it below too. This file holds the rules; the history holds the
reasons and the numbers (moved there 2026-10-09, when this file had reached 272 KB).

### Standing rules from the history (read the dated entry before changing one)

**The site and the generated files** (2026-10-09):

- **The docs site has two tiers.** mkdocs renders principles, patterns, processes,
  methods, learner variables and the elements and theories marked `canonical: true`;
  `scripts/build_longtail.py` renders claims, strategies, products, research methods, designs (since
  2026-12-16, when they were 215 MB of a 1,070 MB site) and the other elements and theories as light
  pages at the same URLs, with letter-paged listings.
  **The repo is for agent retrieval and the site for human navigation** (maintainer, 2026-10-31):
  shrink the site by changing how pages render, never by taking a page or field out of the repo. Pagefind indexes both.
  `scripts/build_site.sh` is the one build, used by all three workflows; `docs_hooks/two_tier.py`
  says which page is in which tier. PR previews run only for PRs that change the site build
  (or carry the `preview` label).
- **`questions/` holds plain-language answers for people who are not researchers** (2026-12-24): a way in, not a kind of evidence. No `type:`, no index entry, and nothing may cite one. `check_questions.py`
  (in lint) holds the form: fixed sections, 420 words, no codes or research terms, a link behind every statement. `docs_hooks/questions.py` puts them on the site.
- **Page embeddings live in Lazuli, with their own scheduled update** (maintainer, 2026-12-24). Do not store or refresh them here.
- **The search index is built in parts** (`scripts/build_search_index.py`, 2026-12-16). One Pagefind
  run over the whole site passed 13.6 GB at 140,000 pages and was killed on GitHub's 16 GB runner, so
  every deploy from 2026-12-02 to 2026-12-16 failed and the site stayed on its 2026-12-01 build. Pages
  are split into parts of at most 20,000 (about 3.5 GB each, run one after another), the search page
  merges them in the browser (`mergeIndex`, listed in `pagefind/parts.json`), and the build fails if
  any page is in no part. **A failed deploy opens a "Deploy Docs is failing" issue**
  (`.github/workflows/deploy-watch.yml`, on its own runner, since a killed runner reports nothing), and
  the deploy stops with a reason at 1,000 MB.
- **Pagefind is pinned at 1.5.2 with its binary** (`pagefind-bin-extended`): 1.3.0 silently
  dropped results for any word at an index-chunk boundary. The search page lists **Main pages**
  (canonical, then other curated pages, `tier` filter, re-ranked by title and alias coverage)
  above the full results, turns off Pagefind's long-page penalty, and every page has a header
  search box.
- **Long-tail claims are indexed lean** (2026-12-17, `build_longtail.lean_index`): Pagefind indexes a claim's
  title, header lines and subclaims, not its evidence entries, discussion or related claims, which stay on the
  page. It cut the index from 347 MB to 193 MB. Size budget and the pruning order: `scripts/sweep/README.md`.
- **The long tail is published compressed** (maintainer, 2026-11-03). With `COMPRESS_LONGTAIL=1` (set in
  docs.yml and pr-preview.yml) each long-tail page is a ~1.9 KB stub (title, description, a GitHub link) and its
  article is stored in gzipped JSON shards the browser renders (`build_longtail.py --compress`,
  `assets/javascripts/lt-page.js`); Pagefind indexes the full pages first, so search is unchanged. Measured
  745 MB -> 481 MB. A reader without JavaScript, and a crawler that runs none, sees only the stub. The repo is
  untouched by it: the rule above (shrink by rendering, never by removing) still holds.
- **Deploys replace the published tree** (`scripts/publish_site.sh`, never an action that checks gh-pages out: it took 80 minutes, 2026-12-24), carrying open PR previews over,
  so renamed and deleted pages do not accumulate. Measured in bytes on 2026-10-27, the site was 625 MB
  at 44,700 pages (long tail 371 MB, Pagefind 113 MB; about 12 KB a long-tail page), so the 1 GB
  Pages limit is roughly 30,000 pages away. The 2026-10-12 figure (21 KB a page, 48,000 pages) read
  disk blocks, not bytes. The deploy warns past 850 MB; then the long tail moves off GitHub Pages or
  is stored compressed and rendered in the browser. On 2026-10-31 a full build measured 713 MB at
  48,940 content pages; moving products and research methods to the long tail, sharing the long
  tail's style and script, and trimming its metadata panel brought it to 587 MB. The source sweep's
  driver holds at a content-page limit set from such a measured build.
- **`log.md` holds the current month**; `okf_lib.rotate_log()` moves earlier months to
  `log/YYYY-MM.md`. The log is not on the site.
- **`wiki-index.json` and `reverse-index.json` are written one record per line**
  (`okf_lib.dump_json_records`). Change their shape only additively. **No copy of the index lives
  anywhere else** (checked 2026-10-20: not in the Lazuli app, not in learning-design-spec, whose
  docs describe a platform copy that was never committed). Its readers read this repo directly:
  Learning-engineering-research's `wiki_agent.py` reads the page records from a local checkout, and the
  spec's `check-wiki-links.py` checks page URLs (it never read the index). So there is nothing to keep in sync.
- **The page records live in `wiki-index/<kind>/<xx>.ndjson`, not in `wiki-index.json`** (first two
  characters of the id, one record per line; sharded 2026-11-07, `pages` dropped 2026-11-09, maintainer).
  `wiki-index.json` had passed GitHub's 50 MB warning on its way to the 100 MB limit, 41 MB of it `pages`; it
  now holds only `resolve`, `moved`, `kinds` and `counts` (9.4 MB). Its readers moved first: `wiki_agent.py`
  (Learning-engineering-research#35) and `mcp_server.py` read the shards, falling back to `pages` for an
  older checkout. `build_wiki_index.py --check` checks both. Do not put `pages` back: the shards are the
  record, and a second copy is a second place to drift.
- **`canonical: true`** marks the pages the candidate ledger settles against
  (`settle_candidates.py --mark-canonical`), and every learner-variable page. Search ranks them
  first when a query names them.
- **`situation-index.json` is generated** from every `## Fitting the design to a situation`
  table (`build_situation_index.py`, run by `build_indexes.py`, `--check` in CI). It feeds the
  MCP `situations` tool and the site's "Design for a Situation" pages. Write a row's situation
  with the `evidence-dimensions.json` tags (`` `novice` ``, `` `online-self-paced` ``,
  `` `procedure` ``) where one fits: a row named only in words is found by a few conservative
  patterns or not at all.
- **`python3 scripts/eval_search.py`** scores search against `eval/search/designer-queries.json`;
  run it before and after a ranking change, and add the query a change is meant to fix.

**Batches** (`scripts/run_scrape_batch.py`):

- **Curated lists come first** (maintainer, 2026-10-07): the Learning Agency hub queue, then
  the AIED knowledge base (`scripts/eval/source_lists.py` writes both to `eval/runs/queues/`,
  ignored; the hub has no licence, so none of its data is committed). Run
  `--queue <files> --take N --pmc 0 --eric 0 --arxiv 0`. Unfetchable entries go to
  `eval/runs/queues/fetch-failed.ndjson`. Campbell reviews are fetched by their PMC copy
  (`--campbell`), DSpace repositories through their REST API.
- **Batches write no principle, pattern, element or theory page.** Ingest puts each in
  the candidate ledger (`eval/candidates/candidates/<xx>.ndjson`, decisions in `eval/candidates/decisions/`,
  sharded by slug prefix since 2026-11-07 and read only through `candidates_lib`), and `settle_candidates.py --apply` (run in every batch)
  attaches it to a canonical page, joins it to another candidate, writes a design page,
  writes it to its product's page (`product`, grouped by name: a programme's tools and
  frameworks become components of one page) or a research-method page, or drops it. The old
  `artifact` outcome is no longer given, and its candidates are asked again. Promotion to a new canonical page is
  an agent's job, checked by `scripts/check_design_page.py`. **Do not re-enable
  `--direct-pages`.** A cluster promotes on two **independent** sources: different articles
  with no author in common and not published by the same organisation (maintainer,
  2026-10-10: one author or organisation across years is a research agenda, not
  confirmation; `settle_candidates.independent`), or on one synthesis at q3 or above.
- **Pages from before the two kinds were re-filed once** (`scripts/sweep_kinds.py`, 2026-10-10):
  1,323 to products, 222 to research methods, each move confirmed by a second model. Its 390 plain
  folds into canonical pages are in `eval/candidates/sweep-kinds.ndjson` and were **not** applied
  (too many loose matches); apply them only after review, never with a bare `--from ... --apply`.
- **A claim needs a DOI, a report whose own text shows sound research, or a design page that leans on it** (maintainer,
  2026-10-15: "quality over quantity"; 2026-12-24: "based on quality of research not the organization's reputation so you
  don't have to ask me each time"). A claim whose evidence has no DOI after a Crossref and DataCite search rests on how its
  report's study was done, judged by `scripts/report_quality.py`, or on a principle, pattern or 10+ design pages that cite it
  (then it carries a `> **Evidence quality** ·` line saying what it rests on). **No organisation's name counts for or against
  a report, and nobody is asked about one:** there is no list to add to. Do not bring one back; the old list let through pages
  that report no study and threw out 351 claims from randomised school trials whose publisher had been forgotten.
  - **How it decides.** Two models answer a fixed checklist on the report's text with evaluators' names masked. A yes
    must carry an exact quotation, which code finds in the text. The verdict is worked out by rule for the kind of study: causal,
    synthesis, associational, descriptive, qualitative or instrument. Guides, opinions and accounts of a programme with no
    comparison never pass. A null result passes like any other. Records, with the quotations, are in `sources/reports.ndjson`
    (append-only, last one stands). Tested against agents who read 60 reports it had not been tuned on: 52 agreed. Over the
    1,476 reports then read in full, readers trusted 82% of those it passed and overruled a third of those it failed, so its
    pass lets a claim stand and its fail only asks for a reading.
  - **A report it could not read is not judged, and nothing is removed for that.** A claim is removed only when every report
    behind it failed, an agent then read each in full and agreed (`--failing --unread` lists them, `--record` stores the
    reader's verdict, which stands over the models'), and nothing depends on it (it exempts what `prune_tier_b.py` exempts).
  - Every batch judges its new reports (`--new`). Lint *warns* (`claim_url_only`, not counted, maintainer, 2026-11-22: "just
    warn") on a claim with no DOI whose report failed or has not been judged.
  New sources come from syntheses and from `chase_citations.py`, not from ERIC or arXiv topic search.
- **A claim is kept when a design decision could change because of it** (maintainer, 2026-10-13).
  That covers evidence about a design choice, the reliability of a component a design relies on
  (knowledge-tracing accuracy for an adaptive course, essay-scoring or AI-detector accuracy), and
  context that informs a design (needs, learner populations, baselines for reading an effect size).
  1,959 context claims removed on a misreading of the maintainer were restored the same day; claims
  are re-sorted on this test (`eval/claim-sort/`, `sort_claims.py --all`). **Research-practice claims are
  removed** where both models agree (maintainer, 2026-10-16: "we don't need research methods studies that
  don't directly impact design decisions"); a disputed sort stays. Local, dated context still goes to the
  maintainer as removal candidates. `scripts/remove_pages.py` does a removal.
- **Only things related to learning are kept** (maintainer, 2026-11-16, after half the first arXiv batch was
  physics written "for teaching": derivations, apparatus, history). The claim sort has an `out-of-scope`
  category, and `remove_research_practice.py` removes those claims where both models agree, in every
  batch. A claim about what learners know, do or achieve, or about how something is taught, is never
  out of scope; being written for a classroom does not bring a physics result in. The arXiv universe was
  rescreened on the subject alone (`screen_sources.py --rescope`); a split vote keeps a source.
- **A methods paper from outside learning is ingested only if it sets a formula or configuration in the
  simulator** (maintainer, 2026-11-24). The learning-graph simulator (LearnerSim) cites
  ecology, geophysics, network-science and machine-learning methods papers in its literature notes and
  theory pages. Such a paper comes into the wiki only when the simulator's code or configuration
  (`mechanisms.yaml`, a `.py` module, a target table) takes a formula or setting from it, as MacKay (1992)
  and Bedny & Harris (2005) do. Otherwise it stays out, whatever the scope screen says. Papers about
  learning, teaching or educational measurement are judged on scope as usual.
- **An arXiv preprint and its published version are one study** (maintainer, 2026-11-16). At every arXiv
  hold, `scripts/sweep/dedupe_preprints.py --apply` records each unread preprint whose published version
  is already in the wiki (by the snapshot's published DOI, or by title against every non-arXiv source)
  as `already-covered`, and lists the read ones for `judge_claim_merges.py --pairs`.
  `scripts/sweep/arxiv_dois.py --label <batch> --apply` gives each arXiv-read evidence entry its DOI,
  entry by entry, preferring the published version's (Crossref, title and first author aligned, year
  within one) over the preprint's DataCite DOI, so one study carries one DOI wherever it is cited;
  `--upgrade` moves entries already citing a preprint DOI. A cited year that is not the paper's is
  corrected to the record's. An earlier one is kept as "Originally published YYYY" only when the
  article's own front matter ties that year to a publication (maintainer, 2026-11-22: check the source
  first); a year ending a data range, a template's placeholder date, a meeting's dates, a study's name
  ("Snowmass 2021") or a "submitted to" / "to appear" notice does not count.
- **Text extracted from a PDF that is glyph codes is never extracted from** (maintainer, 2026-11-22).
  `fetch_article.py` decodes hex glyph codes (`/G4A/G65` is "Je") and refuses text still made of codes,
  such as old TeX font codes (`/CW/CT`), fetched or cached: decoding those loses "c" and the ligatures,
  and a quotation taken from that text is not the article's.
- **Every new design is linked to the patterns it uses, both ways** (`scripts/link_design_patterns.py --new` in every
  batch, after settling; 2026-12-15). One model proposes from the design's nearest patterns, a second confirms, and only
  a link both agree on is written to the design's `## Patterns Used` and the pattern's `## Examples`. Each new design
  also gets a `## Sequence` of phases, each quoted from the page and naming the element it uses where two models agree,
  and `## Principles Applied` where the page says so (`scripts/sequence_designs.py --new`). Audited 2026-12-15: element
  links 98/100 correct, pattern links 86/100 (`eval/design-links-audit/`). A pattern mined
  from designs (`mine_patterns.py`, `write_mined_patterns.py`) names a wiki element per phase under `## Phases and
  elements`, never a Lazuli pack. Strategies link to the patterns whose phase they carry out (`link_design_patterns.py --strategies`, two
  models agreeing; written to the strategy's `## Related Patterns` only, 2026-12-15). Design-pattern links only a third model
  accepted were pruned (audit 14/19 correct); a settling model's link is not written.
- **Claims about a learner characteristic link into its `learner-variables/` page and back**
  (`scripts/link_learner_variables.py`, `--new` in every batch): learning-design-spec's learner
  dimensions reach the research only through those pages. The model names the role (predictor,
  moderator, outcome) and a marker capped at the claim's evidence; the claim gets a
  `## Learner Variables` section.
- **Group categories are never written as causes** (maintainer, 2026-10-16: "race is not a contributor to
  learning outcomes but does correlate with other factors"). On `race-and-ethnicity`, `gender` and
  `socioeconomic-status`, a claim is linked as "outcomes differ by group: a gap reflecting circumstances and
  treatment, not a cause" (`link_learner_variables.ROLE_TEXT_BY_VARIABLE`), and each page opens with a
  *How to read this page* statement saying so. Learning-variable headers count "show a difference / mixed /
  no difference", never "for / against" (`evidence_rollup.POLARITY_LABELS`). `learning-style-preferences`
  opens with its bottom line: matching instruction to style is not supported; single studies listed there
  are not tests of matching.
- **The coded evidence cells are committed** (`eval/runs/evidence-axes/cells/` and
  `cells-contrasts.json`; maintainer, 2026-10-13), the one folder under `eval/runs/` that is: every
  evidence map and report reads them, and the ignored store vanished with each container.
  `code_evidence_axes.py` refuses structurally broken replies, so a bad cell is retried, not stored.
  **The store is sharded by the first two characters of the claim slug** (`cells/sp.ndjson`;
  maintainer, 2026-10-24: "easiest to search and maintain as it grows"), read and written only through
  `scripts/evidence_cells.py`. Do not gzip it or rejoin it into one file: the single file reached 53 MB
  against GitHub's 100 MB limit, and a compressed file is a whole new blob in history on every batch.
- **A fresh container needs `pip install -r requirements-eval.txt`** (without pypdf most PDFs fail).
- **After a container restart the proxy port changes**; a process started before it keeps the
  old `HTTPS_PROXY` and every request fails. Compare `/proc/<pid>/environ` with the current
  value, kill and `--resume`.
- **Every batch cleans up after itself** (2026-10-20, after an overnight wiki-wide cleanup the maintainer
  did not want to repeat). `run_scrape_batch.py` now, for the batch's own pages: links its new claims into
  concept pages (`link_pages.py --orphan-claims --only`, verified); merges claim pairs two models judge the
  same finding (`judge_claim_merges.py --judge --titles`, then `--apply`); judges new same-folder title pairs
  (`judge_duplicates.py`, only pairs no judge has decided); links inline author-year citations
  (`link_inline_citations.py`); re-renders the study tables; and judges every claim three or more design
  pages cite (`check_load_bearing.py --top 5000`, only changed entries are paid for); and sorts its new claims (`sort_claims.py --all`, added 2026-10-30, when 9,862 claims were found never sorted), right after ingest, then removes those both sort models file as research practice (`remove_research_practice.py`, 2026-10-31) before linking, coding and judging them. Claims whose every causal study is a single-group pre-post design are reworded to what was observed (`retitle_causal_prepost.py`, after the study-validity judge, 2026-11-04); a second model checks each rewording, and self-report wording needs the evidence cells to agree. What a model cannot
  settle stops the run for a person or agent: a load-bearing failure, a new citation problem, an unmarked
  claim citation, an `i1`–`i3` with no printed statistic, an unjudged cross-folder collision. Each of those
  health counts was taken to zero on 2026-10-20 and must stay there.
- **Do not commit hand-written pages while a batch is running**, and check a fresh-container
  batch's claim diff before committing: a step whose correctness depends on an ignored cache is a bug.
- **A batch that stopped part-way is finished with `run_scrape_batch.py --post-only`** (2026-11-01),
  with its own arguments: it runs exactly the steps after ingest, regenerating nothing and writing no
  second manifest entry; add `--verified` when the edits `verify_citation_edits.py` flags have been
  read and found legitimate. Its new pages must be untracked. Never a hand-kept copy of the steps:
  two such scripts had drifted, missing every step added since they were written.
- **`CURRENT` is prompt v136.** No provider pin; leave `OPENROUTER_MAX_COMPLETION_PRICE` and
  `OPENROUTER_QUANTIZATIONS` unset. `:batch` models are refused by the account's
  zero-data-retention setting. Costs recorded before 2026-09-28 are list-price estimates.
- **New publications come in through a monthly refresh** (maintainer, 2026-12-17; `scripts/sweep/refresh.sh`,
  runbook in `scripts/sweep/README.md`). A universe stays frozen; `screen_sources.py --refresh` writes a dated
  addition (`eval/screening/<universe>--<date>.ndjson`) holding only sources no earlier file of it has, with the
  query it ran in its header. PubMed Central by date added to PubMed, ERIC by re-running to this year, OpenAlex
  this year and last with no citation minimum, arXiv from DataCite (export.arxiv.org's robots.txt refuses
  automated clients) with the subject-only rescreen. Never widen a frozen universe's query in place. A month
  reads the whole refresh queue, syntheses first (`order_refresh.py`), with no batch cap, stops at 850 MB of site, and
  **ends with Tier B pruning** (maintainer, 2026-12-23; `prune_tier_b.py`).
- **New claims are checked against the full article before the paid judges see them** (2026-12-23). Read by agents, about one new
  claim in three needed a correction and one in six had to go, and the batch's own judges had passed most of them.
  `scripts/check_claims_with_agents.py` (export, apply, import) runs between ingest and `--post-only`; its docstring has the order.
- **Batches may run side by side in git worktrees**, one branch each, merged with `scripts/merge_batches.py` (2026-12-23). Never
  prune, or read `reverse-index.json`, on the merged tree before `build_indexes.py` has run: until then a claim a new page cites
  looks unused.
- **`remove_pages.py` drops the whole bullet that opened with a removed page** (2026-12-23). It used to keep the words after the link,
  and 40,737 bullets on 24,047 pages still stated removed claims. A sentence or table row on a principle or pattern page that rested
  on a removed claim is read and reworded, never left standing without its evidence.
- **Interface and interaction design is in when it bears on learning** (maintainer, 2026-12-21; `INCLUSION.md`).
  No separate folder: such sources settle into principles, elements, strategies and theories through the ledger,
  and their results are coded `usability` or `accessibility` (outcome values) where that is what was measured, never
  as learning. They come in through the `openalex-hci-learning` universe (`screen_sources.py`; HCI papers naming
  learners or education, and education papers whose title names an interface concept; open access only, since
  seven of the ten hand-picked pilot syntheses were paywalled), screened by both models with the interface rule in
  the prompt, swept by `drive.sh` after the OpenAlex queue and refreshed monthly (`refresh.sh hci`). **A source that only
  evaluates one product, or only studies a measuring method, is turned away** (maintainer, 2026-12-23, after four batches):
  `scripts/sweep/rank_hci.py --drop` applies it to the queue and to each refresh, and leaves a source that could not be fetched.
- **Topic search** (`--pmc`, `--eric`, `--topics-file`) adds volume, not decisions; prefer
  named syntheses and the curated lists.

- **Sources are checked for whether they can be believed, not only for what they say** (maintainer,
  2026-10-25, after an audit of AI-in-education meta-analyses (O'Neill, preprint) named a study behind ten
  claims that reports an eta squared of 1.374 and cites ChatGPT papers dated 2017-2020).
  `check_source_validity.py` reads every cached source for impossible statistics, broken ANOVA rows,
  p values their own statistics contradict and references dated before the tool they name; resolves the
  reference DOIs of AI-era sources; and looks up every cited DOI for a retraction, withdrawal or
  expression of concern, and for DOIs no registry knows. `judge_study_validity.py` asks of each causal
  entry whether the study measured what the claim says (performance, not self-report), what it compared
  against, whether the intervention was isolated, and whether students were counted where classes were
  assigned. From an abstract alone only the outcome check counts: an abstract's silence about
  random assignment or a comparison group is not evidence there was none. Both run in every batch on the batch's sources; an undecided high-severity finding stops it.
  A confirmed finding removes the source's claims, or retitles a claim to what was measured; a decision
  is recorded (`--review`, `--dismiss`) with its reason. `retracted.ndjson` is the ratchet: lint fails on
  a page citing a recorded retraction unless the page says it is retracted. `checks.md` publishes what
  every check has reached; it is generated, never edited.

**Evidence on claim pages:**

- Every entry carries `q` (design tier), `i` (impact), `n`, and a **kind with its rigour**
  (`qualitative · r3`), judged within the kind (`eval/kind-rigor/RUBRIC.md`) and never from the
  wiki's own paraphrase. `code_kind_rigour.py --new` runs in every batch.
- **An `i1`–`i3` must rest on a printed effect size** for that finding; otherwise `i?`
  (`recode_impact.py`). `i?` is never 0.
- **An evidence entry opens with its citation line**; the tools take its first link as the resource.
- **Count distinct studies, never claims**; no verdicts or averaged `i` in roll-ups.
- **A field added to the codes line must be left out of every digest that keys a verdict**
  (`check_load_bearing.units()`).
- **Rigour is never re-judged in a merge or cleanup** from the entry text.
- **The wiki pools no effect sizes itself; `pooled-estimates.md` sets published ones side by side** (maintainer,
  2026-12-23). `scripts/build_pooled_estimates.py` lists each meta-analysis's main results by teaching approach, as printed,
  never averaged or converted: the wiki's studies are not a systematic sample, and reviews overlap. Two models label which of a review's numbers are main results
  (`eval/pooled/labels.ndjson`, `--code` in every batch); the page is generated by `build_indexes.py`, `--check` in CI.
- **To place an unused claim, use the graph** (`graph_links.py --out`, then `link_pages.py --orphan-claims --candidates`; 2026-12-24): links and text together find a claim's page far more often than text alone
  (73% against 54% in the first three). It proposes only; two models must agree before a link is written. Search is a different question, and there following links did not help: do not re-run that.
- **A study table is judged blind before it is trusted** (2026-12-24). One reader groups claims under a general claim (`install_synthesis_specs.py`); a second, not shown the title or the
  directions, writes what the general claim's evidence shows and codes each member. Out goes a member the second says is off the question; a disagreement on direction is `~`. Titles that say more than
  the evidence are changed. Records: `eval/readback/hubs.ndjson`, with a digest, so a claim edited since counts as not read back. `scripts/page_standard.py` works out which design pages meet the
  checking standard; never declare one finished. `disagreements.md` is generated from the tables; its counts are not votes.
- **The load-bearing check** (`check_load_bearing.py`, runbook `eval/load-bearing/README.md`)
  runs in every batch; read a judge's failure before acting on it, and `--dismiss` a checked one.
- Markers are capped by the claim's recorded evidence (`strength_cap`). `scripts/cap_evidence_markers.py --apply`
  lowers a marker whose claim has since lost the evidence for it (486 on 2026-12-19); it never raises one or changes
  its direction.
- **Contract views are projections, never sources of truth** (issue #715, 2026-12-19). `eval/contracts/<id>.yaml`
  types one page's brief slots, guards, evidence scope, exits and rival explanations for agent reasoning, quoting the
  page for every slot; `scripts/contract_view.py` validates them against the live page and returns decision records
  (`refuse`, `excluded`, `elicit`, `untested-default`, `extrapolated`, `evidence-supported-in-scope`). Nothing from a
  contract is written into frontmatter, and a page edit that removes a quoted passage fails
  `test_contract_view.py`: update the fixture, not the page, unless the page was wrong. **Beyond the three pilots
  every converted principle and pattern page gets one** (maintainer, 2026-12-19: no pilot review, no human review):
  `scripts/draft_contracts.py` drafts each with one model and keeps it only when it passes the fixture tests and a
  second model finds every item faithful to the passage it quotes; a page that fails gets none and is listed in
  `eval/contracts/drafting.ndjson`. All are `review.status: unreviewed` and name their models under `drafted_by`.
  Re-draft one whose page changed with `--pages <kind/slug> --redo`; never a pilot. **Issue #717 (2026-12-19)** added,
  as optional fields: slot premise kinds and brief provenance (an unobserved value never settles a guard on an
  observation slot), minimal sufficient premises with a counterexample, activity roles and reactive reads, claim
  transport in composition kept apart from the workflow check, `menu()`, `consequences()` and stop kinds
  (`eval/contracts/REVIEW-717.md` says what the pages still leave open).
- **Each claim's evidence scope is an index, never frontmatter** (`claim-index/<xx>.ndjson`, 2026-12-19; CLAUDE.md
  proposals 1 and 3, applied at the maintainer's request). `scripts/build_claim_index.py` (run by `build_indexes.py`,
  `--check` in CI) writes, per claim, one row per coded study result: variable, outcome, timing, direction, design,
  setting, duration, age, expertise, knowledge type, population band and the effect sizes the cell prints, as
  printed (`claim-index/SCHEMA.json`). Values are the evidence cells', `?` kept; `population_band` is derived by
  rule from the coded age and the entry's own words (`unknown` where they do not say). A cell counts for an entry
  whose text has changed only if it was read from the full article under the same anchor or from the abstract of
  the DOI the entry still cites (`build_claim_index.current`), and `code_evidence_axes.py` does not pay to re-code
  those. Each new cell record names its coder (`coder: {model, prompt}`). The MCP `search` takes `scope` (claims
  with one coded result matching every field) and `fetch` returns a claim's scope. It is a model's coding, for
  finding and filtering, never a citation: agreement per field between two models is in
  `eval/claim-index/AGREEMENT.md` (`claim_index_agreement.py`, `check_population_band.py`). No human-coded sample
  is planned (maintainer, 2026-12-19: "don't worry about the human review").
- **A claim states how current it is** (maintainer, 2026-10-24, after the wiki's first outside feedback:
  "there is no expiry for research but agents need to know how stale it is"). `scripts/add_currency.py`
  writes `newest_evidence` (year of the newest study cited), `source_checked` (the latest date the
  load-bearing judge found every entry faithful to its source; absent while any entry is unchecked) and,
  only for fast-ageing kinds from the claim sort (`component`, `context-local`, `context-general`),
  `recheck_by` (newest study's year plus 3, 3 or 5), and a `> **Currency** ·` header line saying the same
  and that no person has reviewed the page. **Never give a design finding a recheck date or an expiry**:
  research does not expire on a calendar. Past `recheck_by` the line says overdue; it never hides the
  claim. It runs in every batch after the load-bearing judge; `--overdue` lists the claims past due. The
  judge's verdicts are not committed, so the script only sets `source_checked` from verdicts that still
  match the page and leaves a page alone when it cannot tell: the field on the page is the record.

**Principle and pattern pages** (conditional-model format, `principle-pattern-authoring.md`;
waves 1–7 in `eval/page-triage/`):

- **Every principle and pattern page is brought up in one loop** (maintainer, 2026-10-14; they are what a
  course design names). `scripts/upgrade_worklist.py` gives each page its step: **search** (a canonical
  page on two studies or fewer: unlinked wiki claims via `link_pages.py --pages ... --claims-only --verify`,
  then `find_page_syntheses.py`, which names published work and keeps only what Crossref confirms, and a
  batch on its queue), **fold** (still thin after the search: into the parent `choose_fold_parent.py`
  finds, two models agreeing or a third settling, with `merge_pages.py`; maintainer: placeholders "that
  haven't really held up to the research"), **convert** (three studies or more: the conditional format
  below), **fragment** (not canonical: folds into its canonical page) and **reread** (converted, with more
  than ten unread further-evidence bullets). Do not convert a thin page instead of folding it.
- Where no claim tests the page's relationship, keep a **labelled default design** with doses
  and a progression across sessions; a rewrite that leaves only caveats loses.
- `## Fitting the design to a situation` rows: take the brief's own categories, routine and
  privacy terms as given; when a page loses a test, look first for the missing setting row.
- A page stating an absence of claims says it is an absence **in the wiki**, not in the literature.
- Keep every claim the old page cited; keep the old body in a `<!-- deprecated -->` block.
  Links inside HTML comments count for nothing.
- Folds and merges: `merge_pages.py` (across kinds with `kind/slug`, no alias) and
  `merge_claims.py` (keeps a differing write-up of a shared study in a `<!-- merged -->` comment).
  After merging claims run `dedupe_claim_bullets.py --apply`: a page that cited both lists the kept
  claim twice in a section, under the two old titles (`judge_claim_merges.py` runs it itself).
  Which page survives is the maintainer's call when it is not obvious.

- **A theory page made from a founding work states the argument whole** (2026-12-31): the authors' steps in their own terms, then `## What it rests on` and `## Objections and limits` (only criticism that was read), and each Key Sources line says whether
  the full text or a summary was read. It is not graded as a trial and is not evidence that a method works. **Works of Indigenous knowledge on the maintainer's reading list are named and linked, not summarized** (maintainer, 2026-12-31): each has a theory page with `named_only: true` that says nothing is taken from it and why.
  Never add a claim, summary or advice to one, and never ingest the work; `okf_lib.is_named_only()` keeps the linker off them.

**Citations:**

- Crossref (and DataCite after a Crossref 404) is reachable from this sandbox; check once
  per task. Identity is checked on first author and year as well as title
  (`citation_identity.identity_mismatch`); a foreign-language registry title passes only with
  author, year, journal and a coordinate (`translated_record`).
- Never fill a DOI by majority; `resolve_doi_conflicts.py --apply` needs
  `--allow-cluster-rewrite`. Run `verify_citation_edits.py` after any citation tool writes.
- Never branch a run off whatever branch is checked out: `git checkout main && git pull` first.

**Housekeeping:**

- **Merge main with `python3 scripts/merge_main.py`, never by hand** (2026-11-02). Every PR commits the
  same generated files and appends to the same logs, so two branches that each add pages conflict on
  a dozen files whose content never touched. The script keeps both sides of the append-only logs,
  rebuilds the generated files from the merged tree, merges README.md around its count block, and
  stops on anything else, which is a real content conflict for whoever reads both sides. Run it
  before opening a PR and again before merging one if `main` has moved. `.gitattributes` marks the
  logs `merge=union` for plain local merges.
- **Branch lists in prose go stale; run the command.** Every remote ref against `main`:
  `for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin); do echo "$(git rev-list --count origin/main..$b) $b"; done | sort -rn`
- If something merged and the site does not show it, check the `Deploy Docs` run first.
- Third-party Actions are pinned to commit SHAs; resolve a new tag with `git ls-remote`.
- `python3 scripts/wiki_health_check.py` is the general health report;
  `scripts/health_evidence.py` its evidence section.

### Known open work

Kept in [`history/agent-log.md`](https://github.com/Learning-Design-Alliance/learning-wiki/blob/main/history/agent-log.md#known-open-work) with the state notes it
refers to. The parts still open as of 2026-10-09: the sweep of older pages onto current
conventions (`priority_worklist.py`, `check_evidence_markers.py`), the citation backlogs
(`check_citations.py` and its `--collisions`, `--metadata`, `--titles`, `--variants` modes;
`citation_worklist.py` for the book backlog), and the maintainer decisions listed in the
2026-10-09 history entry; the kinds and the independence rule were settled 2026-10-10.

### Proposed (not applied): structure for searching evidence

Proposals only, from building `scripts/graph_search.py` (2026-11-13), for the maintainer to decide.
None is applied, and none should be without the maintainer. Each names a search the wiki's structure
cannot answer today, so the tool falls back to keywords, markers or regexes there:

1. **Expose the evidence cells per claim**, in frontmatter or a compact index, recording the coder
   (model and prompt version) and an agreement check against a human-coded sample. Today the cells are
   a model's labels with no reference, so they can find candidates but cannot be cited as evidence.
   **Applied 2026-12-19 as `claim-index/`** (see the standing rule under *Evidence on claim pages*), with a
   two-model agreement check in place of a human-coded sample (maintainer's decision).
2. **A per-claim effect field**: design variable, direction, outcome and timing.
3. **A structured population field** that can say post-secondary, workplace or MOOC. The cells code
   `L.age`, which says only `adult`; `evidence-dimensions.json` defines `population_band`, but no cell
   codes it, and the claim's `n:` is free text and usually empty. **Applied 2026-12-19** as a rule-derived
   `population_band` in `claim-index/`, checked against a model on samples it was not tuned on.
4. **A `moderated_by` edge**, so a boundary condition ("for novices only") is not found only in prose.
5. **Same-study backlinks** between claims split from one study, so a practice decrement and a retention
   gain from the same experiment are linked by more than a shared source entry.
6. **Hub element pages** for interleaving, chunking and prerequisite sequencing (interleaving, chunking
   and sequencing exist as principles, not elements), and **design→element links**: only 27 of 3,860
   designs link to an element.
7. **A mechanism or construct field on elements.**
8. **Retire free-text `evidence_strength`** in favour of a level computed per claim from its sources.
   This reverses the standing rule "Do not clean up `evidence_strength:`" (under *Evidence markers are
   the evidence layer*), so it needs the maintainer.
9. **Fix slugs that contradict their titles** (a claim whose slug states the opposite of its finding).
10. **Semantic search** (from `eval/search/signals/`, 2026-12-13). On 73 held-out designer queries, page embeddings
    (`qwen/qwen3-embedding-8b`) beat today's keyword search: nDCG@10 0.827 against 0.593, Δ +0.235 [0.187, 0.286],
    with the largest gain on indirect-hop queries. Wiring it in needs page vectors kept current by each batch. The
    graphon term this study was built to test, a block model on the link graph, was **not kept**: tuned weight 0,
    test Δ 0.000. Do not re-run it as it stands. A new design (larger k, block co-membership in place of density)
    is a new pre-registered study with new queries.
11. **Filter search by the kind a question asks for, and link designs to patterns** (from `eval/search/graph-tasks/`,
    2026-12-14). Keeping only the kinds a designer's question asks for took exemplar search from 0.04 to 0.53 nDCG@10
    and recommendation from 0.44 to 0.58 (exploratory; needs a confirmatory test on fresh queries). Typed graph
    expansion helped evidence questions (+0.095 balanced recall@50 [0.020, 0.162]) but missed the Holm threshold, and
    did nothing for recommend and exemplar questions because only 18 of 6,889 designs link one of the 54 patterns.
    The maintainer's order (2026-12-14): mine patterns from designs and strategies and link designs to them before
    any re-run. **Done 2026-12-15:** 76 mined patterns written (`write_mined_patterns.py`) and 873 designs linked
    (`link_design_patterns.py`). The pre-registered re-test on fresh queries (`eval/search/graph-relinked/`)
    **confirmed the kind filter** (exemplars +0.50 nDCG@10, recommendations +0.10, routed by one model call that was
    99% right) and **again found no gain from graph expansion**, even with the links in place and used. **Applied
    2026-12-15 (maintainer):** `mcp_server.py` search takes `intent` (recommend / evidence / explain / exemplar / any)
    or `kinds`, and by default routes the question with `route_intent`'s rules (234 of the study's 240 queries;
    topic phrases stay unfiltered) and says which intent it used. Graph expansion stays out of ranking. **Closed 2026-12-15:** a third pre-registered test on 60 fresh evidence
    questions (`eval/search/graph-evidence/`) found G2-route − S −0.001 [−0.012, +0.009]; by its fixed rule graph expansion
    is dropped from the search roadmap. Do not re-run it. The
    embedding half lives in Lazuli, not here.

---

## Research observations — the structured record beside a claim

A claim page argues something. `observations/<study-key>.yaml` records the configuration
that argument rests on, so a study can eventually be represented as

```
intervention/configuration + population + context + comparison + measurement + time
    → observed outcome/effect
```

and so that `d = .78` stays **one measurement of one configuration** rather than becoming a
weight between two concepts. Two studies of "retrieval practice" with different learners,
implementations, outcomes or horizons are two records and must stay two records.

`observations/SCHEMA.md` is the field reference; `scripts/observation_lib.py` carries the
rationale. What belongs here:

**The schema is at version 2, and the change was forced by evidence rather than foreseen.**
v1 had two levels — a `study` whose `population`/`context`/`intervention` were assumed
SINGULAR, and observations under it. That middle assumption is a *primary-study*
assumption, and it broke in nine places the moment a meta-analysis and a three-arm trial
were put through it: 23 studies and 3371 participants had one integer slot between them;
`k` differed per pooled estimate (9 for knowledge, 2 for surgical skills, from a corpus of
23) so it could not live on the study; three arms had one `intervention:` field; and a
comprehension ANOVA on 62 of 67 randomised had no home for its own analysed n. So there
are three levels now — **source**, **evidence base**, **observations** — and the middle
one carries `arms`.

**The governing rule, which explains every placement in the schema:** *put information at
the lowest level at which it actually varies, and preserve observations at the grain at
which the source actually reports them.* Total corpus N varies per study; analysed N per
result; `k` per pooled estimate; arms and comparisons per contrast. And a pooled estimate
over heterogeneous comparators stays ONE observation, because that is the grain the source
reports — the heterogeneity is recorded structurally, never normalised into effects nobody
measured.

**Arms + comparisons is the abstraction that makes one schema fit both shapes.** A
three-arm trial's "unenhanced vs baseline" and a meta-analysis's "spaced online vs massed
online" are the same object: a contrast between two named configurations. The synthesis
pools it across studies; the trial measures it once. Nothing about a meta-analysis needed
a parallel set of fields — it needed the middle layer to stop assuming one group of
people. **An arm carries no `role`.** The first draft gave it one and it was removed on evidence:
nothing read it, and it is not a property of an arm — in the three-arm fixture
`unenhanced-elaboration` is declared `intervention` and is the *reference* side of
`enhanced-vs-unenhanced`, so the role varies by comparison, which is where
`index_arm`/`reference_arm` already say it. Nor does an arm need a type to mark a
synthesis: the source already says `design.family: meta-analysis` and the arm's own
`size: {value: 17, unit: studies}` says it is studies rather than people. What replaced
`role` is the invariant it was standing in for without enforcing — **every arm must be
named by at least one comparison**, because an arm nothing is contrasted with is
unreachable from any observation. A single-group study has one arm; a survey has
`arms: []`.

**Either side of a comparison may name more than one arm**, which is the whole
representation of a heterogeneous comparator. Martinengo et al. pool three studies against
two different controls and report one estimate, so it stays one observation; the compiler
emits `reference_is_heterogeneous: true` beside the resolved arms. Per-study contribution
counts are deliberately not recorded — the source reports them, but no use case needs that
grain yet, and a field nobody reads goes stale.

**A cluster design needed four fields and no new level, which is the strongest evidence so
far that the abstraction holds.** `evidence_base.allocation` records the unit RANDOMISED
where it differs from the unit analysed — 20 classes against 370 students, with every group
contrast carrying df = 16 rather than 369, so reading `size` as the effective sample
overstates precision by the design effect. `result.clustering` holds the ICCs and design
effects, as a list with a required `level`, and deliberately NOT folded into
`heterogeneity`: I² is between-*study* variation of effects, an ICC is within-study
correlation among observations sharing a cluster, and pooling the two would be pooling
nonsense. `result.power` records reported power with `kind` required, because a post-hoc
0.44 is what separates "no effect" from "no detection". And `comparisons[].contrast` carries
weights where contrasts are not pairwise — Helmert H1 sets control against the *mean of
three arms*, which the arm lists already handled.

**A network meta-analysis broke the one rule that had held through every other shape:
`comparison_ref` was required on every observation.** A SUCRA ranks one model within a
network and rests on no contrast, so an observation now names **exactly one** of
`comparison_ref` or `arm_ref`. With it came `result.interval_type` (a Bayesian credible
interval is not a confidence interval, and unlabelled bounds say nothing about which),
`comparisons[].evidence_route` (in a network an estimate may rest on no head-to-head study
at all), and `result.publication_bias` — an assessment RUN AND FOUND, as distinct from
`attempted_but_precluded`, which is one that could not be run. And the schema caught itself:
`result.k` was required on every pooled effect until an NMA put per-contrast counts in a
figure, leaving only "invent a k" or "break the schema". `observability.pooled_k` restores
the absent-versus-unreported distinction to the rule that had forgotten it.

**A single-case design needed the SUBJECT to have a name.** In a group design the people
are a sample and only their count matters; in a multiple baseline each participant is a
separate replication, the findings differ by person, and "three of the four maintained" is
unreadable without knowing which one did not — it was Serena. `evidence_base.subjects` and
`observations[].subject_ref`, symmetric with arms, absent for every group design. With it:
`tau_u` (single-case designs use non-overlap statistics, and its siblings are not added
until something needs one) and `result.estimate_range` with a required `over` — Spencer &
Kirby report a Tau-U range of 0.64–1.06 across four participants and no pooled estimate
anywhere, so the alternatives were to invent a midpoint or drop the effect. **The phases
are the arms**: baseline, intervention-with-icons and icons-removed are three named
configurations and a phase change is a within-subject contrast.

**All three predicted-hard shapes now encode, and arms + comparisons never moved.** Nine
studies, 36 observations: four second-language primary studies, a meta-analysis, a
three-arm trial, a four-arm cluster-randomised trial, a Bayesian network meta-analysis and
a multiple-baseline single-case design. Every addition across the three sat at the level
the thing actually varies at, which is the governing rule doing its job rather than being
quoted at one.

**Every count carries its unit, and the corpus proved that necessary before either fixture
was written.** Its evidence entries already carry `n=18`, `n=30 studies`, `n=66 articles`,
`n=N/A` and `n=large (aggregated)` — one field doing four jobs, so nothing can read it.
A count here is `{value, unit}` with `unit` required.

**There are four epistemic states, not two.** Absent (nobody looked); `unreported`
(somebody read the source and it does not say); **attempted and precluded** (the authors
tried the analysis and could not finish it, with the reason); and measured-as-null.
Martinengo et al. attempted subgroup analyses and publication-bias assessment and were
precluded by the number of studies and their heterogeneity — `unreported` would lose the
reason and absent would lose the attempt, so `study.synthesis.attempted_but_precluded`
holds it.

**`appears_in` is optional in v2.** Requiring it made the evidence layer depend on the
argument layer: a structured record of a real study is valid evidence whether or not
anyone has yet written a claim that appeals to it. The ratchet stays — a *listed* claim
and anchor must still resolve — and `check_observations.py --summary` counts records
nothing cites rather than letting orphans go unnoticed.

**The record is NOT in the claim's frontmatter, and that was decided by reading the code.**
`sources[]` is *derived*: `sync_evidence_codes.py --apply` rebuilds the whole block from the
body's `## Evidence` through `dump_frontmatter`, which emits exactly
`id/resource/title/author/q/i/n` — so anything else nested there is destroyed on the next
run of a script that is already in `run_scrape_batch.py`'s unattended chain. And
`check_source_entry_keys` holds a closed key set at four-space indent precisely so a
rewrite landing on a YAML key is caught; a new key there is indistinguishable from that
damage. Third reason, from the data: a study is cited by many claims, so a per-claim copy
is the drift shape this repo has already lost weeks to on DOIs.

**No existing claim page changed.** The join runs from the record: `appears_in` names the
claim slug and the `### Author Year` anchor, and `lint.py --type observations` fails if
either stops resolving. A rename breaks loudly instead of orphaning the record silently.

**Three distinctions the schema exists to hold, and none of them may be collapsed:**

- **Absent ≠ unreported ≠ zero.** An omitted field means "not established";
  `observability.<field>: unreported` means "somebody read the source and it does not say".
  A consumer reading a missing effect size as zero drags every pooled estimate toward
  nothing. Same discipline as `crossref_reachable: false` vs `flagged`, `"doi": null` vs an
  absent `doi`, and `classify_doi`'s `error` vs `wrong_paper`.
- **A capability is not a valued outcome.** `outcome.role` records which a dependent
  variable appears to be and `outcome.role_basis` records whether the source said so or you
  inferred it; `outcome.source_language` keeps the author's wording regardless.
  `outcome.valued_by` is populated **only where the source identifies who values an
  outcome** — a researcher measuring graduation does not establish that anybody values it.
- **A research observation is not a design hypothesis.** A logic model says "Goal A is
  intended to contribute to Outcome B"; a record here says "Study S observed relationship R
  between configuration A and Outcome B under population/context C". There is deliberately
  no field in which to write that one becomes the other, and every compiled record carries
  `kind: research_observation` and `provenance.source_type` so a published finding stays
  distinguishable from runtime learner data, a synthetic simulation, an LLM-proposed
  relationship, or a later platform experiment.

**Never infer a stronger design than the source states.** `quasi-experimental` is what "the
sample was divided into two groups" means; an article calling for randomised trials as
future work has not run one. `moderators.reported` requires its own `source_quote` — a
plausible explanation goes in `candidate`, and promoting one is the same act as inventing
a DOI.

**Never convert a metric during ingestion.** A partial η² stays a partial η²; turning
β = 17.17 words into a *d* needs a pooled SD, and inventing one to make records comparable
is how a store fills with confident untraceable numbers. `compile_observations.py`
therefore does no pooling, no averaging and no conversion — comparability is a separate
analytical step run explicitly downstream. **A prediction interval is not a confidence
interval** and must never be derived from one: the CI is about the mean effect, the PI
about the next study, so `result.prediction_interval.source` is required and a computed
one can never be read as a reported one.

**A calculated value is allowed, labelled, in the record's `derived:` list** (maintainer,
2026-12-16: "add the calculations we made to fill in missing data to the wiki and explain that
it was calculated from the reports data"). Converting at ingestion stays forbidden: nothing
calculated is ever written into a `result`. A figure the source does not print but its printed
figures give (a *d* from arm means and SDs, a ratio of two means) goes in `derived:` beside
`observations:`, with `source: computed` (the only value), the method (named as the
simulator's derivation kinds), its inputs as references to reported fields in the same record,
`computed_by`, and the note "Calculated from the data reported in <source>; not reported by the
source." `check_observations.py` recomputes every one from its inputs and refuses a mismatch,
and the compiler emits them as their own `derived_value` lines (`observations/SCHEMA.md`,
"Derived values").

```bash
python3 scripts/check_observations.py                 # validate; exit 1 on any problem
python3 scripts/check_observations.py --summary       # what is in the store, by shape
python3 scripts/check_observations.py --stub <claim>  # skeleton for a claim, TODOs and all
python3 scripts/compile_observations.py               # research_observation NDJSON
python3 scripts/compile_observations.py --explain <study-key>/<obs-id>
```

`--explain` is the acceptance test run as a command: *what exactly was done, to whom,
compared with what, in what context, measured how, at what time, with what result and
uncertainty, and what important information was not reported* — answered from the record
alone, with no narrative prose read.

**Migration is deliberately not a batch job, and nothing has been migrated.** Six studies
are recorded as fixtures — four second-language primary studies, one meta-analysis
(`martinengo-2024`) and one three-arm randomised experiment
(`jemr-lexical-elaboration-2026`), 21 observations in all. 424 claim pages have no record
and are not broken by that, because an absent record is a legal state and
`check_observations` only validates the files that exist. It starts and stays **green**,
so the property this file leans on — that a count of zero means the work is done rather
than the check being broken — survives.

**The four v1 fixtures were converted to v2 and the conversion was verified, not eyeballed:**
every page's `observations`, `study` and `appears_in` block parses byte-identical before
and after, and `population`/`context` are preserved with only `n` moved into
`evidence_base.size`. That is the same discipline the 115-page frontmatter repair used —
"the parsed value is unchanged except where I intended it to change" is checkable, and
reading a diff at that size is not.

The route for the rest, when the structure has proved itself:

1. `--stub <claim-slug>` fills in what is genuinely mechanical (citation, DOI, the
   claim/anchor join, an ASCII-folded study key) and marks everything else `TODO`. The
   validator refuses the file until the TODOs are gone, so the cheap half is automated and
   the half that needs the article is blocked rather than guessed.
2. **Rank by reuse, not by slug order.** A study cited by 30 claims repays a record 30
   times; `citation_worklist.py` already ranks by exactly that and is the right reading end.
3. **Prefer the source over the page.** Two of the four fixtures were built from publisher
   full text, one from an abstract, one only from the wiki's own evidence entry — and
   `provenance.extraction_method` says which, per file, because the three are not equally
   good. Building a record from a paraphrase of a paraphrase is how the fabrications this
   file catalogues got in.
4. **Automated extraction is built end to end, and not switched on.**
   `prompt_versions/v129.txt` asks for one v2-shaped `study_record` per article (arms,
   comparisons, observations, each observation linked to its claim's evidence entry with
   a `bearing`), plus `arms[].delivery` and `design.preregistration`.
   `ingest_extractions.build_study_record` turns it into `observations/<key>.yaml` only
   if `observation_lib.validate_record` passes against the live claim index. It never
   overwrites an existing record and never defaults a `bearing`, and it sets an anchor
   only on a claim page the same run wrote. The extraction validator reports a bad
   record as **warnings**, so a flawed record never costs an article its claims but does
   show in the tuning signal. `v127` (a v1-shaped block that nothing ingested) is
   superseded. **`CURRENT` pointed at `v99` until 2026-09-27 and is now `v135`.** Moving it is the eval ratchet's call,
   not a side effect: tune from `v128` (the null-impact rule only) or `v129` (plus the
   record), and let `optimize` decide.

**One fixture corrected the claim page it came from, which is the point of doing this.**
`claims/game-based-practice-outperforms-traditional-l2-vocabulary-instruction.md` renders
Frolli et al. as finding Italian articles "disproportionately hard for this group". The
paper reports articles as an *instructional accommodation* — one example ("for instance") of
complex topics taught with occasional Russian, because articles are absent from Russian and
Ukrainian grammar — and
measured no article-specific outcome at all. The observation file records it as an
implementation note and a `candidate` moderator, never a reported one. Structuring a study
is a re-read of it, and a re-read finds things.

---

## The research layer — where knowledge came from

`research/` records **what happened and how it can be interrogated**; the wiki's
kinds record **what we currently believe**. Full field reference in
`research/SCHEMA.md`; rationale in `scripts/research_lib.py`.

```
Protocol ──> Study ──> Research Release ──> Evidence ──> Claim
                                               ^
                                      Review ──┴── Issue
```

**There is no `evidence/` folder, and that is the main decision.** `observations/`
already *is* the evidence layer — its `study:` block is "the SOURCE", its
observations are the individual results with their arms, comparisons, samples and
`observability`. A second Evidence object would hold the same fields about the same
results, which is the drift shape this repo has lost weeks to on DOIs. So a release
**names** its findings (`evidence: [{ref: <study-key>/<observation-id>}]`) and each
record names the release back (`study.release: {ref, version}`). **Both halves are
required to agree**: a half-written edge reads as a working link from whichever side
you arrive on, and only a reader who checks the other side ever finds out.

**Three additive fields in `observations/`, and one that became required.**
`study.release` (replacing `citation` when the source is ours — a release already
carries title, authors, version and date), `observations[].analysis_ref` (which
declared analysis produced this result), and `appears_in[].bearing` —
`supports` / `contradicts` / `qualifies`, **required and never defaulted**, because
the direction is a property of the *edge*: one result supports one claim and
qualifies another. The four existing records were updated; the schema stays at
version 2, so an older file fails loudly on the missing `bearing` rather than being
read wrongly.

**`appears_in[].anchor` is now optional, and that is the separation between the two
layers.** A record may name the proposition it bears on before anyone has written it
into that claim's argument. Promoting evidence into a claim's `## Evidence` section
is an editorial act and stays one — **do not automate epistemic promotion.** An
anchor, when given, is still ratcheted: a rename fails lint rather than orphaning
the record silently.

**Immutability is structural, not a promise.** A version is a *file* —
`research/releases/<id>/<version>.yaml` — so publishing 1.1.0 writes a new file and
cannot touch 1.0.0. Which version is current is **derived** (highest semver present)
and never stated, because stating it would mean editing an older file to say it is
no longer current. The cost is real: 1.1.0 repeats almost everything from 1.0.0,
because a version has to stand alone to be citable on its own.

**A protocol is a configuration file, not a checkbox — and it records governance, it
does not constitute it.** `external_review.status` is a five-value vocabulary
(`approved` / `exempt` / `not-required` / `not-determined` / `pending`) because
"an authority determined it exempt" and "we reasoned none applies" are different
claims by different parties. It is deliberately not spelled yes/no: **YAML 1.1 reads
a bare `yes` as the boolean `True`**, which broke the first draft of the fixture.

**Three enforcement checks are implemented, narrowly, to prove the arrow
`machine-readable protocol → automated checking` is real:** a dataset may not be
more identifiable than its protocol permits at its access class; an analysis
declaring `ai_processing: true` requires `consent.ai_processing_disclosed: true`
(`unspecified` fails as well as `false` — silence is not permission); and a
release requires `permitted_uses['research-publication'] == permitted` on its
protocol, because a release IS a publication. All three were verified by mutating
the fixture until they fired.

**`consent.permitted_uses` is a mapping of closed classes, not a list of
sentences**, and the first real protocol forced that on day one: platform
telemetry collected under terms of service, with no research consent step, may
legitimately validate a pipeline and may **not** be published as research. As
prose that line is unenforceable; as classes it is a release being refused. An
absent class means `unspecified`, so absence is safe and growing the vocabulary
cannot invalidate a frozen protocol file. `secondary_research_use` was a separate
flag and is now **refused by name** — it is
`permitted_uses: {secondary-research-by-others: ...}` said twice.

**Review is a structured contribution, not a comment, and never evidence.**
`assertion` and `rationale` are required and the target must resolve, so a bare
"interesting study" or an insult with no assertion **never becomes an object** —
which is what makes open review expensive to spam without gating it. No
institution, rank or degree is required, requested, or able to gate whether a
contribution exists. What differs between contributions is `author.basis` — *what
grounds this contribution*, a property of the contribution and not of the person.

**The schema refuses `positive`, `approved`, `helpful_votes`, `votes`, `score`,
`reputation`, `credentials` and `bearing` by name**, each with its reason, enforced
rather than requested. A review carrying `bearing:` is rejected because
supports/contradicts/qualifies already exists on the evidence→claim edge; a review
may *introduce* evidence, it is not evidence. `assessment:` records checkable
properties of **form** (specific, reasoned, evidence supplied, independently
reproduced, duplicate-of) — form is what automation may judge, and truth is not.

**Moderation is conduct, never correctness.** `moderation:` is a list (a history
that can be overwritten is not a record), and the reason codes are a closed set of
conduct categories with **no code meaning "wrong" or "disagrees with the authors"** —
so burying a critique on the merits requires inventing a code the schema does not
have, and fails. `withheld` changes prominence, never existence.

**`Issue` is the sixth object, and it earns its place.** Without it, eighteen people
independently noticing one defect produce eighteen unlinked reviews: nothing can
tell they are one problem, prominence has to be computed from volume, and the first
person to say it is indistinguishable from the seventeenth. `raised_by` is ordered by
first appearance and append-only. A resolved issue keeps every review that raised it
*and* every review that disputed it; `resolution.decided_by` is required because a
resolution is a position held by somebody, not a verdict issued by a platform.

**A contributor's history must stay derivable and must never be stored.** "Eleven
concerns later confirmed, two not supported" is a traversal of
`author.id → reviews → issues → resolution`. That is why `reputation` is a refused
field.

**The first real protocol exists, and its central statement is a refusal.** (It now lives in
the private `Learning-engineering-research` repo, not here; see the settled items above.)
`lazuli-platform-telemetry/1.0.0.yaml` records the governance
of Lazuli platform learning telemetry as it stands: learners accepted terms of
service, nobody asked them to consent to research use, so the data may build and
validate the observation pipeline and may **not** be published as research —
`permitted_uses: {research-publication: prohibited}`. Naming it from a release
fails validation, verified. Every field was established by reading
`learning-engine-ai-frontend` (`schema.ts`, `learning-graph/compile/runtime.py`,
`report/gate.py`, `sdk/capture-consent.ts`) and every field nobody has checked
says `unspecified` or `NOT ESTABLISHED` — retention, the storage controls, the
jurisdiction, the deidentification key holder. **Do not fill those in by
assumption**; each is a question for a person with access to the hosting
configuration, and a guess there reads as verified. A protocol permitting
publication is a separate future protocol needing a consent mechanism that does
not exist, **not a version bump of this one**.

**Two schema changes were forced by writing it, both the same shape as
`permitted_uses`.** `data.storage`'s three controls are now **tri-state** — a
bare boolean gave an author who had not checked the hosting config only "claim
`true`" or "claim `false`", and both assert something about an unexamined system.
And `participants.age_assurance.{method, jurisdiction}` is now required: an
inclusion criterion of "18+" does not say whether anyone checked, and
`jurisdiction` rides with it because the operative consent age is set per member
state, so a band without one decides nothing.

**The pipeline reached the same rule independently, at row grain.**
`experiments/learning-graph/report/gate.py` in `learning-engine-ai-frontend`
refuses publication from the compiled rows; this layer refuses a release from the
protocol. **Both are needed** — a protocol can permit what the rows cannot
support, and vice versa.

**The two vocabulary mismatches are settled, and only one of them was a
collision.** `pseudonymised` was: one concept, two spellings, a join that breaks
silently. **This layer moved to the pipeline's spelling** — ~21 occurrences in
unmerged files here against 16 across six files there including a published JSON
schema, eight test assertions and compiled Parquet, and GDPR's own term of art is
"pseudonymisation" (Art 4(5)). Conceding on your own side is not the same act as
changing the other repo by fiat. **Do not rename it back.**

**The two `source_type` fields were never a collision, and this file said
otherwise for an hour.** They answer different questions: the pipeline's says what
produced a **row** (`human`/`synthetic`/`research`/`reconstructed`), this layer's
says what **kind of record** it is
(`research`/`runtime-learner-data`/`synthetic-simulation`/`llm-proposed`/`platform-experiment`).
Only `research` is shared, and `human` maps to *either* `runtime-learner-data` or
`platform-experiment` depending on whether the release assigned conditions —
which a row cannot know, because that is a property of the investigation.
**Renaming either side would destroy information.** The identifiability scales
only partly overlap for the same reason: `identifiable` (could be) is not
`identified` (is), and `anonymous` is not `deidentified`.

**So the crosswalk is code.** `python3 scripts/check_research.py --crosswalk`
prints it and **exits 1 the moment the other side grows a value nothing maps** —
a crosswalk in prose rots. Where the scales differ the mapping is deliberately
conservative, resolving toward the more identifiable reading, because it feeds a
publication ceiling and the safe error is refusing a release that could have been
allowed; `None` means *the row does not determine this* rather than a guess.

**One synthetic fixture, marked at every level** (`source_type:
synthetic-simulation`, `SYNTHETIC` in every title and header comment): a protocol,
two release versions, two evidence records, five reviews, one issue —
and **`claims/spaced-practice-improves-long-term-retention.md` is unchanged** (it has since been merged into
`spaced-practice-improves-retention`, which answers to the old slug as an alias). The
evidence names it with a `bearing` and no `anchor`, so the edge exists and nothing
fabricated appears in a real claim's `## Evidence` section.

```bash
python3 scripts/check_research.py                     # validate; exit 1 on a problem
python3 scripts/check_research.py --summary           # what is in the layer
python3 scripts/check_research.py --issues            # issues, state and provenance
python3 scripts/check_research.py --why <claim-slug>  # the traversal
python3 scripts/lint.py --type research               # the same checks, in CI
```

### The study plan is the fifth object, and it is what a reviewer reads

`research/studies/<id>/<version>.yaml` sits between the protocol and the release:
**Protocol → Study → Release → Evidence → Claim.**

**It is not a release, and that was forced rather than chosen.** A release IS a
publication — the layer refuses one whose protocol lacks
`permitted_uses['research-publication'] == permitted`. A plan is not. Folding them
together would either make it impossible to plan a study under a protocol that forbids
publishing (exactly the internal pipeline-validation case `lazuli-platform-telemetry`
describes) or weaken the publication gate. It is also the object an IRB actually
reviews: they review a plan, not a paper.

**That reasoning was tested, not assumed, and a parallel branch was rebuilt onto it.**
Another session had put pre-registration on the release as a `stage: preregistration`
field. Planning an internal validation study under `lazuli-platform-telemetry` fails —
*"this release publishes findings, but its protocol's consent records
permitted_uses['research-publication'] as 'prohibited'"* — so the study is unplannable,
and the message asserts it publishes findings about a file containing none. **Do not
reintroduce a `stage:` on the release.** The two objects are not interchangeable and the
publication gate is what the layer exists to enforce.

**A `primary` endpoint requires `prespecified_prediction: {prediction,
disconfirming_result}`.** `measure` says what is measured and `analysis_plan.tests` says
how it is analysed; neither says what result would count AGAINST the hypothesis, and
without that any outcome can be narrated afterwards as a success. Optional on `secondary`
and `safety`; **refused on `exploratory`** — an endpoint with a prediction is not
exploratory, and carrying both is how an exploratory result is reported later as though it
had been predicted. **There is deliberately no `mode: confirmatory | exploratory` field**:
`role` already draws that line, and a second field saying the same thing is the drift shape
this repo has lost weeks to on DOIs.

**A release names the study it reports** — `study: {ref, version}`, or
`no_study_reason:` for a secondary analysis that genuinely had no plan of ours. The
docstring claimed this edge from the start and nothing implemented it, so a plan and its
report were two unconnected files. The plan's `effective_from` is checked against the
release's `released_at`: a plan written after its own findings plans nothing, and only the
dates reveal it.

**`analyses[].prespecified` is required and never defaulted**, and `false` is an ordinary
honest value — a reviewer's question answered after the fact is good practice; what would
not be is that analysis appearing with nothing to say it arrived late.

**`analyses[].endpoint_refs` is declared, never inferred, and is a LIST.** The first draft
of `--deviations` matched endpoint names against analysis titles by word overlap and
immediately reported an endpoint as unreported on a release that reports it — a fuzzy join
that is wrong is worse than none, because the output looks like a finding. Where no
analysis declares one, `--deviations` says endpoint coverage is *not checkable* rather than
guessing. A list because one analysis routinely answers several endpoints.

```bash
python3 scripts/check_research.py --deviations <study-id>   # plan vs report
python3 scripts/check_research.py --stub-study <study-id>   # a plan skeleton
```

**`--deviations` reports rather than judges.** The spaced-review fixture's 1.1.0 adds
`time-on-task-model` to answer a reviewer's issue, and that is what should happen.

**A `TODO` anywhere in an `observations/` or `research/` file now fails validation, comments
included.** `--stub` promised this and delivered two-thirds: a marker in an enum or a date
failed on its own shape, but one in **free text validated clean** — verified by injecting one
into `outcome.source_language` and watching the whole store report zero. On a plan, free text
is where `disconfirming_result` lives; a skeleton committable with its prediction still
unwritten looks registered and is not.

**Dates are validated as dates**, after a draft protocol with `effective_from: "NOT
ESTABLISHED"` validated clean. And PyYAML's timestamp constructor raises a bare `ValueError`
on an impossible date, which crashed both checkers with a traceback instead of reporting one
file; both loaders now catch it.

**The study's own `enrolment.special_populations` was never shape-checked** — only the
protocol's — so a scalar there crashed `check_study_against_protocol` with an
`AttributeError`. Found by typing `special_populations: none`, which reads as a perfectly
reasonable thing to write. It is a mapping per class, because the protocol ceiling is checked
per class and "which ones" is what a scalar cannot answer.

**What lives on the study is what varies per study** — the governing rule `observations/`
established. A protocol has no single question, no enrolment target and no endpoint,
because it governs a family. So `question`, `background`, `design`, `setting`,
`resources`, `enrolment`, `timelines`, `procedures`, `endpoints`, `analysis_plan`,
`benefits`, `participant_burden`, `results_sharing` and `community_involvement` are the
study's. Counts are `{value, unit}`: in a cluster design the number randomised and the
number analysed are different numbers of different things.

**A declared endpoint is not a measured one.** `endpoints[]` says what the study set out
to test; `observations/` records what was measured. The difference between the two lists
is what preregistration exists to police, and it is only visible because they are
separate records. At least one endpoint must be `role: primary`.

**`conformance` is machine-authored; `determination` is not, and they are separate
blocks.** A machine may compute that a plan satisfies a ruleset — naming the ruleset and
version, or the result cannot be re-checked or superseded. A machine may **never** record
that an IRB determined anything: `determined_by` must be `human:<id>` or `org:<id>`, the
same discipline that makes `append_authority()` refuse a non-human verifier. And
`conformance.result` must agree with its own checks — a `conforming` stamped over a
failing check fails validation, because that summary is exactly what a reviewer would
rely on.

**`status` changes are version bumps**, because the file is immutable. That is the
feature: a material change writes a new version, which invalidates the conformance result
computed against the old one. That is the escalation mechanism, not a workaround.

**Three enforcement checks, protocol as ceiling and study as actual**, each verified by
mutating the fixture until it fired: a study may not enrol a special population its
protocol does not permit (`not-addressed` is not permission); consent required by the
protocol cannot be documented as `none` without a recorded waiver; and a study enrolling
minors requires the protocol's `consent.minors` block.

**Everything added to `protocol` is OPTIONAL, and that is forced by immutability** — a
newly required field would retroactively invalidate every frozen protocol. New:
`participants.special_populations`, `consent.process`, `consent.waiver` (the five
regulatory criteria as separate checkable fields), `consent.minors`,
`consent.withdrawal.investigator_initiated`, `data.subject_privacy`, per-risk
`probability`/`magnitude`/`duration`/`reversibility`, and `sites`.

**What optionality buys is expressibility, not enforcement.** Before these fields,
"nobody established this" could not be *said* — the question had no home. The three
pre-existing protocols went from 13–14 unanswerable sections to 0–1 **without a single
frozen file being touched**; their gaps became `unspecified` rather than `no-field`.

**`data.subject_privacy` is the one most easily got wrong.** A reviewer's template is
explicit that it is not storage: it is intrusiveness — how subjects are approached, how
they are put at ease, and how the team is entitled to reach any source of information
about them. Answering it from the storage and access fields answers a different question
convincingly, which is worse than not answering it.

**The synthetic fixture pair exercises the minors cluster on purpose**, because minors are
the population an automated review pathway is least likely to be able to cover:
`protocols/example-classroom-consented-study/1.0.0.yaml` and
`studies/example-retrieval-practice-classroom/1.0.0.yaml`, marked `synthetic-simulation`
and `SYNTHETIC` throughout. Together they render every section of a reviewer's template:
26 filled, 4 not-applicable, **0 gaps**.

**Two YAML traps bit while writing them, both the same shape.** A list item reading
`- Primary: arm coefficient…` is a *mapping*, not a string, because of the `: `. The
validator caught both (`must be a non-empty string`) — but a schema that accepted free
-form values would have stored a dict where a sentence belonged and nothing would have
said so.

### Rendering a protocol as somebody else's form

`scripts/render_brany_protocol.py` renders a protocol (optionally with a release) as
BRANY's SBER protocol template — the 26-section document an independent IRB would expect.
It exists to answer one question checkably: **which of an IRB's questions can this schema
already answer, and which can it not?**

```bash
python3 scripts/render_brany_protocol.py <protocol-id> [--release <id>] # the document
python3 scripts/render_brany_protocol.py <protocol-id> --coverage       # status per section
python3 scripts/render_brany_protocol.py <protocol-id> --gaps           # just what it cannot answer
```

**A section the schema cannot answer renders as a loud marker, never as prose**, and that
is the whole discipline: a governance document filled in by inference reads as verified,
which is the failure this file catalogues at length on DOIs. Five statuses, and the
distinctions carry the meaning — `unspecified` (the schema has the field; this protocol
has not established it) is not `no-field` (the schema has nowhere to put it), exactly as
`crossref_reachable: false` is not `flagged`.

**Some "not applicable" determinations are made by the record rather than by the author.**
BRANY requires a safety-monitoring plan and injury-compensation terms only above minimal
risk, so `risks.classification` decides sections 16 and 23 — and `not-determined` correctly
yields neither answer, because an undetermined classification decides nothing. That is a
small worked example of the larger argument: a machine-readable protocol lets a reviewer's
own rule run against the configuration.

**Those gaps are closed, and the measurement is the record of it.** When this was first
run, 13 of 30 sections could not be answered at all (14 where risk classification was
undetermined). The study object and the optional protocol fields above close every one:
a protocol and a study plan together render **26 filled, 4 not-applicable, 0 gaps**. The
three frozen protocols, untouched, went from 13–14 unanswerable to 0–1 — their gaps are
now `unspecified`, which is a statement, where before there was no field to leave empty.

**Re-measure rather than trusting that paragraph:**

```bash
python3 scripts/render_brany_protocol.py example-classroom-consented-study \
    --study example-retrieval-practice-classroom --coverage
```

**The one section that still reported `no-field` did so correctly**: section 23 on
`lazuli-platform-telemetry` (now in the private repo), whose `risks.classification` is `not-determined`, so the rule
that would make it inapplicable cannot fire. That is the record refusing to decide, not a
missing field.

`--why` is the acceptance test run as a command: *why does the wiki believe claim X*,
answered by walking claim ← evidence ← analysis ← dataset ← release ← protocol from
the records alone, printing what is contested at every level, and naming any record
whose `source_type` is not `research` loudly — so a simulation, runtime telemetry or
a model's proposal is never mistaken for a published finding.

**These are not wiki pages**, deliberately: no `type:` frontmatter, no banner, no
entry in `wiki-index.json`, the mkdocs nav or `okf_lib.CONTENT_FOLDERS`. Unattended
batch tools iterate the content folders and rewrite what they find, and an immutable
versioned object must not live where a batch job rewrites things. How a release is
*rendered* is a separate problem and out of scope.

`research/SCHEMA.md` ends with the questions left deliberately unresolved — whether
`Analysis` and `Dataset` become first-class objects, where `deviations:` belongs,
whether `ModerationDecision` earns its own file, and the review-type vocabulary.
**Do not resolve them by guessing; resolve them when there are real releases.**

---

## Page identity — `id:` and `aliases:`

The [learning-design-spec](https://github.com/Learning-Design-Alliance/learning-design-spec)
pipeline resolves design documents against this wiki: a pattern plan names
`element: <slug>`, a principle names `Realizes: <principle-slug>`, a design section cites
`research:<claim-slug>`, and `spec/learners.md` requires every learner dimension to be a
`learner-variables/` slug. Its contract (that repo's `findings/0008`) opens with **every
page's id is stable and unique within its kind** — because a rename breaks a course that
has already shipped, silently, outside this repo.

So the six kinds a design document can point at carry `id:` equal to their filename:
**elements, principles, patterns, claims, learner-variables, strategies**, and since then every
content kind. A page type gains an id when something *outside* the wiki depends on pointing at it.
**Theories gained theirs on 2026-11-23** (1,326 stamped, no collisions): the simulator in
Learning-engineering-research keeps its parameter store and its mechanism and rival cards in
its own repo, and points each one at the wiki pages it rests on (maintainer: "the parameter
store lives in the simulator. It just references each line to its source in the wiki"; theories,
elements and patterns "feed one way to the mechanism and rival cards"). So the wiki's job for the
simulator is stable addresses, every referenced source present, and each study's configuration in
`observations/`; the model, its parameters and their filter are not written here.

**Strategies were nearly left out, and that would have been wrong.** `findings/0008`'s
contract names only claim, pattern, element and principle slugs, and the reverse index
reaches strategies without anyone naming them — so the first cut excluded all 2,557.
`spec/patterns.md` then makes a phase name one outright:

```yaml
phases:
  - phase: Read the case
    element: case-based-learning
    strategy: chunked-reading-with-embedded-questions   # a learning-wiki strategy slug
```

whose `### Instructions` become that phase's authored brief. So a strategy rename breaks a
shipped course exactly the way an element rename does.

- `python3 scripts/page_identity.py --check` — report; `--apply` — stamp missing ids
- `python3 scripts/lint.py --type identity` — id present, equal to the slug, and unique
  across ids **and** aliases within a kind

**The claims `id:` was repurposed, deliberately.** CLAUDE.md used to document it as a short
programmatic code (`we-4`, `fi-2`). Measured before the change: present on all 422 pages and
useless as identity — 56 blank, only 183 of the 366 non-empty equal to the slug, and six
values shared by two pages each. `enrich.py` stamped an empty `id: ` into every new claim,
which is where the blanks came from. The short code was referenced nowhere in the wiki's
12,893 citations while the design spec addresses claims by slug throughout, so it was
vestigial.

**`aliases:` is what makes a rename non-breaking, and it is never stamped empty.** It
appears when a page is actually renamed: `update_links_for_renames.py` sets `id:` to the new
slug and records the old one in `aliases:`, so a course document written against the old
name still resolves. Empty fields on a thousand pages train a reader to skip the block.

Ids and aliases share one namespace per kind. A document saying `element: foo` cannot tell
whether `foo` is a current slug or a retired one, so two pages answering to it is ambiguous
however that came about — which is the case lint catches that filename-uniqueness never
could, filenames being unique by construction.

**A page moved to another kind keeps its old id through `moved_from:`** (2026-10-20). Aliases live
inside one kind, so a page folded or re-filed into another kind (a programme filed as a strategy,
now a product) left `strategy: good-behavior-game` resolving to nothing. The page it went to lists
the old kind-qualified ids, `moved_from: [strategy/good-behavior-game]`; `build_wiki_index.py`
publishes them as a separate `moved` map in `wiki-index.json` (`{old kind: {old slug: "new kind/new
slug"}}`, additive, so `resolve` keeps its shape), and the MCP `resolve` tool follows it.
`merge_pages.py` writes it on every cross-kind fold. 1,570 retired ids were backfilled from git
history and the merged-from comments; a page deliberately removed is never given a redirect.

Both YAML spellings are read (`aliases: [a, b]` and the block form), because both are
written here — `page_identity.py` edits raw frontmatter text inline, while
`ingest_extractions.py` builds pages through `okf_lib.dump_frontmatter`, which emits a
block. A reader understanding only one would see no aliases on half the pages that have
them: the rename would look recorded and still not resolve.

**The spec reads exactly two things from wiki frontmatter: `id` and `type:`.** Everything
else it resolves is a *body section* — `### Instructions` for a phase's brief,
`### Target Learners` and `### Target Learning Goals` for matching personas and goals,
`#### Requirements`/`#### Constraints` as the applicability filter, `## Claims` with their
inline markers, `## Examples` on a learner-variable. Those are at 100% and ~99.8% already,
and `findings/0008` is explicit that they must stay prose: structuring them into YAML would
lose the qualifications that make them useful. So there is no further frontmatter work for
the pattern-building process — a `pattern` doc's `pedagogy:` block and a `pack`'s
`elements:` live in those documents, not here.

**Note:** `verify_citation_edits.py` will trip on an id/alias pass — those are frontmatter
edits, not citation edits, and it is a guard for citation tool runs only.

---

## The reverse index

`reverse-index.json` answers "which pages point at this one". It is generated by
`scripts/build_reverse_index.py` and regenerated by `build_indexes.py`, so anything that
adds or relinks a page already refreshes it; `--check` fails when the committed copy is
stale.

It exists because **the forward links from a principle are thin and the reverse links to it
are not**:

| edge | forward | reverse |
|---|---|---|
| principle ↔ strategy | 43 / 198 (22%) | **1752 / 2557 (69%)** |
| element ↔ strategy | — | **2390 / 2557 (93%)** |
| claim ↔ strategy | — | **2324 / 2557 (91%)** |

Three times the coverage, and the more trustworthy direction: the author of a strategy knew
which principle they were applying, while the author of a principle page is guessing at
which strategies might exemplify it. **So do not hand-populate `## Examples` on 198
principle pages** — one pass over the corpus gets more, and gets it right.

Claim edges carry the citation's `polarity` and `strength` from the inline marker, which is
what lets the design side weight evidence per citation rather than per claim.

It is committed on purpose. CI on the design-spec side has no wiki checkout, so an index
that only exists after someone runs a script is an index that side cannot use.

---

## The wiki index

`wiki-index.json` is the table the [learning-design-spec](https://github.com/Learning-Design-Alliance/learning-design-spec)
side resolves against: one record per content page — `id`, `type`, `title`,
`description`, `path`, `status`, `aliases`, and `grain_size` where a page carries one —
plus a precomputed `resolve` map per kind. `scripts/build_wiki_index.py` writes it and
`build_indexes.py` regenerates it alongside the reverse index; `--check` fails when the
committed copy is stale, and CI runs that check on every PR.

It exists because that repo shape-checks `realizes:` and cannot resolve it. A profile
carries `realizes: <pattern-slug>` and a method `realizes: <strategy-slug>`, with the kind
fixed by what carries the field; the same repo also resolves `element:`, `research:<claim-slug>`
and `spec/learners.md`'s learner-variable slugs. Its CI has no wiki checkout — that is a
deliberate constraint on that side, not an oversight — so **a typo'd slug passes CI, ships,
and fails in front of a course author.** A committed table is what closes that, the same
arrangement and the same reason as `reverse-index.json`.

**Aliases are the half a naive dump would omit and the half that matters.** A rename is
non-breaking only if the retired slug still resolves, and this file is where the spec side
learns that `4cid` means `4cid-four-component-instructional-design`. Ship an index of
current slugs only and every rename becomes a silent break one repo over — the exact
failure `aliases:` exists to prevent, reintroduced at the boundary.

**The `resolve` map is derivable and is emitted anyway.** Ids and aliases share one
namespace *per kind*, which is a rule a second implementation can get wrong; emitting the
resolution once means every consumer resolves identically, and a collision is caught at
build time by the side that can fix it. `build_wiki_index.py` refuses to write a table
that resolves one slug two ways rather than letting a consumer pick whichever it saw last.

Both halves come out of one pass, so they cannot drift from each other. Theories are
included even though nothing in the spec addresses one: a consumer filters on `type` for
free, and a kind left out is a kind nobody can point at until somebody notices.


## The MCP server — the same data, as tools

`scripts/mcp_server.py` serves the wiki over the Model Context Protocol, so an agent can query it
without knowing how to read the index files. It has six read-only tools. `search` and `fetch` are
in the shape deep-research clients expect, and ids are `<kind>/<slug>`. `resolve` handles current
and retired slugs, and returns every kind a slug lives in. `backlinks` comes from the reverse index
and carries each claim citation's `[±~][SMW]` marker. `why` is `check_research.why()` with its
output captured, so the tool and the command cannot disagree. `search` keeps only the kinds a question asks
for (`intent`, or rules when the caller gives none; `eval_search.py` checks the routing). `situations` answers a learner and
context analysis: given tags from `evidence-dimensions.json` (`novice`, `online-self-paced`,
`procedure`, ...) or words, it returns the rows of every page's `## Fitting the design to a
situation` table that speak to them, each with its basis, from `situation-index.json`
(`scripts/build_situation_index.py`, regenerated by `build_indexes.py`, `--check` in CI).

```bash
python3 scripts/mcp_server.py                         # stdio
python3 scripts/mcp_server.py --http 8765             # stateless HTTP, 127.0.0.1:8765/mcp
python3 scripts/mcp_server.py --call search '{"query": "retrieval practice"}'
claude mcp add learning-wiki -- python3 /path/to/learning-wiki/scripts/mcp_server.py
```

It depends on the standard library and PyYAML only. Both transports were tested against the
official MCP Python SDK's client (2.2.0). **Every page result carries `status` and `trust_tier`,
and the server's instructions say the wiki is model-written.** No page has a `verified:` entry, so
an outside agent would otherwise take a fluent page for a checked one. The shape is borrowed from the
Renaissance AI and Education Resource Hub's worker; no code was copied, because that repo has no
licence yet. **It is not hosted anywhere.** It runs from a checkout, and nothing in it is newer than
that checkout. Hosting it is a separate decision: GitHub Pages cannot run it.

---

## Two kinds for the designer's side: `processes/` and `methods/`

Every other kind in this wiki describes **instruction a learner meets**. A pattern is a
reusable design at lesson or unit level; a strategy is a concrete activity recipe. Design
work is a different object entirely — what somebody does *to produce* the instruction —
and it had been filed among them: ADDIE and design thinking sat in `patterns/` beside
cooperative learning, and task analysis sat in `strategies/` beside think-pair-share,
which advertises a designer's elicitation method as a teaching activity.

- **`processes/`** — whole design processes a designer works through: ADDIE and the
  Dick & Carey systems approach, SAM, design thinking, LXD, Understanding by Design,
  continuous improvement, faculty course design, Data Wise, humanizing co-design.
- **`methods/`** — the practices a process is made of: needs analysis, learner and
  context analysis, task analysis, learning-hierarchy task analysis, cognitive task
  analysis, learner personas, activity-system personas, backward design, standards
  crosswalk, family-interview assessment task design, making power dynamics visible.

**The two levels are not cosmetic — they mirror the spec's own split.** In
learning-design-spec a **profile** realizes a whole process and a **method** realizes a
practice, and the kind is fixed by what carries the field. One combined folder would have
resolved both against one namespace, and nothing would catch a profile that named a
crosswalk. Two kinds keep that error catchable.

**`realizes:` therefore resolves against `process` and `method` now, not `pattern` and
`strategy`.** That is a change to the spec repo's `decisions/0012`, and it is not
alias-able: aliases live inside one kind, so a retired *kind* cannot be aliased. Both
sides have to move together, and `wiki-index.json` carries the `resolve` map for both new
kinds so the spec side can do it in one edit.

**The same slug in two kinds is fine and now happens on purpose.** `design-thinking` is a
`process` (the designer's cycle) and a `strategy` (students running the cycle on an
authentic problem) — two genuinely different objects that share a name. Ids are unique
*per kind*, so each resolves in its own namespace. The strategy page was briefly
deprecated when the process needed the `pattern` namespace; it is restored.

**The criterion is function inside learning design, not the discipline a method came from.**
Settled when `stakeholder-mapping`, `logic-model` and `theory-of-change` landed: all three were
developed outside instructional design — in strategic management and in programme evaluation — and
all three belong here, because a `method` is defined by the job it does in a design process, and each
of them produces a named design artifact that a process profile requires. "Was it invented for
instructional design" is the wrong question and would have excluded backward design's own ancestry.
Note the asymmetry that keeps this from swallowing everything: the test is what the method *produces
in a design*, so a general technique that produces nothing a design carries is still out.

**What stayed put, and why, because these are the judgement calls:**

- `strategies/task_analysis.md` (underscore) is *learners* breaking an assignment into
  sub-tasks — a different practice from `methods/task-analysis.md`, not a duplicate of it,
  despite near-identical titles.
- `patterns/online-course-design.md`, `storyline-science-curriculum-design` and
  `interdisciplinary-course-based-research-experience` describe the **shape of the
  resulting course**, not the steps to produce one. Patterns.
- `patterns/professional-development.md` is instruction whose learners are teachers.
- `strategies/exemplar-analysis.md` is learners studying worked examples.

**Three are genuinely unresolved — flagged rather than moved:**

- `strategies/formative-evaluation.md` is classroom formative assessment, but instructional
  design uses the same words for *testing draft materials with learners* (one-to-one, small
  group, field trial). The process pages needed the second sense and four links were
  quietly asserting it; they were removed rather than left pointing at a page that says
  something else. **`methods/formative-evaluation-of-materials` is a real gap.**
- The **student-shadowing family** (~10 near-identical pages) is educator-as-investigator
  work and belongs in `methods/`, but moving one of ten fragments the set. It is part of
  the near-duplicate backlog and should move as a group once deduplicated.
- `cede-power-student-voice` and `student_feedback_on_the_class` sit on the line between a
  design stance and a teaching practice. Left as strategies.

**Adding a kind touched fourteen lists, which is thirteen too many.** Not a figure of
speech: the folder list was hard-coded in fourteen places, and `lint.py`'s own copy had
never contained `learner-variables` — so for as long as that folder has existed **no page
in it was checked for a broken link**, and the "N pages indexed" line was quietly twelve
short. It reported OK because it never looked. The copies that mean "every content folder"
now derive from `okf_lib.CONTENT_FOLDERS`; the ones carrying per-kind data (labels,
singulars, index config) must stay hand-written, so `check_nav_coverage` fails when a
content folder is missing from any of them, naming the specific consequence.

**Page templates:** a `process` uses the Pattern template (it has a Sequence, Requirements
and Constraints, a grain size) and a `method` uses the Strategy template (it has
Instructions). Those section names are deliberately unchanged — `### Instructions`,
`### Target Learners`, `### Target Learning Goals`, `#### Requirements`/`#### Constraints`
are what the spec reads out of the body, and renaming them to suit the new folder would
break the thing the new folder exists to serve. Only `## Related Patterns` /
`## Related Strategies` become `## Related Processes` / `## Related Methods`, which
nothing reads.


## Evidence markers are the evidence layer

The `[±~][SMW]` marker beside a claim link is the one field the design-spec pipeline reads
for evidence quality. It beats the frontmatter `evidence_strength:` in a way worth naming:
strength attaches to the **citation**, not the claim, so a claim cited `[+S]` on one page
and `[~W]` on another records a disagreement one number per claim would flatten. Polarity
carries as much as strength — a principle citing `[-S]` cites strong evidence *against*,
which is a constraint on the principle, not support for it.

`python3 scripts/check_evidence_markers.py` reports citations without one: **244 across 196
pages**, out of 11,697 outside `claims/` — 97.9% already carry one. Links from `claims/` are
excluded, because a claim linking a claim is a `## Related Claims` relation rather than a
citation (247 of the 491 raw unmarked links are that).

**It is a script, not a lint check, and deliberately so.** Adding it to `lint.py` would take
it from 0 to permanently red, destroying the property this file leans on — that a count of
zero means the work is done rather than the check being broken. `find_title_duplicates.py`
sets the precedent. And the backlog cannot be cleared mechanically: a marker asserts a
polarity and a strength about how *this page* uses *this claim*, so deriving it from the
claim's frontmatter, or copying the majority marker other pages used, would manufacture
exactly the kind of plausible unverified detail this repo already lost weeks to on DOIs.

**Do not clean up `evidence_strength:`.** 19 distinct values across 422 claims, 117 blank,
nine of them spellings of "not yet". The inline notation supersedes it and the design side
does not read it.

---

## Three core operations

### 1. Ingest
Process a new source (paper, book chapter, CSV batch, worked example) into wiki pages.

Steps:
1. Identify the page type(s) the source contributes to (principle, element, pattern, strategy, theory, learner-variable, claim). `learner-variable` is schema-ready but not yet part of the automated single-pass extraction prompt (deliberately deferred to a dedicated future sweep, so the extraction agent isn't juggling a fourth job on top of claims/omission/fabrication) — for now, factor a learner-variable page out by hand when a claim reports a finding about a learner characteristic (e.g. "X predicts/moderates Y outcome"), rather than leaving it as a bare, unlinked claim.
2. Check if a page already exists (`index.md` or `grep` by name)
3. If new: create a page in the correct folder using the template below
4. If existing: merge new content into the right sections; append to `## Key Sources` (or `## Evidence` for claims); log the change
5. Cross-link: add markdown links like `[Example Page](../principles/example-page.md)` to related pages already in the wiki
6. Update `index.md` — run `python3 scripts/build_indexes.py` to regenerate it and every per-folder index from disk state
7. Append an entry to `log.md` under today's `## YYYY-MM-DD` heading: `* **Ingest**: [page](folder/page.md) — [source]` (or run `python3 scripts/log_revision.py <page> --by <actor> --type ingest --desc "..."`, which updates the page's `generated` field, its revision card, and `log.md` in one step)

### 2. Query
Answer a question by reading the wiki.

Steps:
1. Search `index.md` for relevant pages
2. Read those pages; follow the markdown links (`slug.md` / `../folder/slug.md`) as needed
3. Synthesize across pages; cite page names and claim IDs
4. Flag gaps: if the answer requires a page that doesn't exist, note it

### 3. Lint
Health-check the wiki: `python3 scripts/lint.py [--fix]`.

Checks:
- Broken cross-links (`slug.md` / `../folder/slug.md` link target not found)
- Pages with `status: draft` and no description
- Claim pages missing an evidence strength rating
- Principles missing at least one claim link
- Claim evidence entries missing a DOI or URL

---

## Evidence tags

Used inline in principle, pattern, element, and strategy pages when citing claims. The tag describes the **direction of the claim's effect on the page's topic**, not just evidence strength.

| Tag | Meaning |
|-----|---------|
| **[+S]** | Supports — strong (consistent experimental/meta-analytic) |
| **[+M]** | Supports — moderate |
| **[+W]** | Supports — weak / emerging |
| **[~S]**, **[~M]**, **[~W]** | Contextual / mixed — effect depends on conditions (e.g. expertise reversal: works for novices, not experts) |
| **[-S]**, **[-M]**, **[-W]** | Contradicts or reduces effectiveness — strength varies |
| **[X]** | Contradicted / discredited |

**Rule:** Claims cited in a Constraints section should use `[-]` (negative effect) or `[~]` (contextual/mixed), never `[+]`. A constraint describes a condition where the approach fails or causes harm — the tag should reflect that direction, even if the underlying claim is phrased positively (e.g., "practice improves transfer" cited as evidence that *lack of practice* hurts outcomes → `[-S]`).

Always link the tag to a claim page: `[Claim statement](../claims/example-claim.md) [+M]`

---

## Relation symbols (cross-link annotations)

- `+` supports / reinforces
- `~` contextual / mixed / depends on conditions
- `–` contradicts / undermines

---

## Status values

| Status | Meaning |
|--------|---------|
| `draft` | Skeleton or stub; content not reviewed |
| `review` | Content present; needs expert review |
| `stable` | Reviewed and considered reliable |
| `deprecated` | Superseded or discredited; kept for history |

---

## Frontmatter fields

Every content page (principle, element, pattern, design, product, strategy, process, method, research method, theory, learner-variable, claim) carries this OKF-conformant frontmatter:

| Field | Required | Meaning |
|-------|----------|---------|
| `type` | Yes | `principle` \| `element` \| `pattern` \| `design` \| `product` \| `strategy` \| `process` \| `method` \| `research-method` \| `theory` \| `learner-variable` \| `claim` |
| `title` | Recommended | Display name — normally matches the page's `# H1` |
| `description` | Recommended | One-sentence summary, used in index listings |
| `status` | Recommended | See Status values above |
| `generated` | Recommended | `{ by: <actor>, at: <date> }` — who/what last wrote the page and when, replacing the old `last_edited`/`edited_by` pair |
| `sources` | When applicable | List of `{ id, resource, title, author, q, i, n }` entries parsed from `## Key Sources` (or `## Evidence` for claims) — a structured mirror of the citations already in the body, not a replacement for them |
| `verified` | Optional | List of `{ by: <actor>, at: <date> }` confirmation events — see Trust tiers below. Absent on every page until someone explicitly reviews it; never set this yourself just because a page looks complete |
| `id` | On identified kinds | Equal to the filename slug, on elements/principles/patterns/claims/learner-variables — the stable name design documents resolve by (see Page identity below) |
| `aliases` | After a rename | Every former slug of this page, retained forever, so a document naming the old one still resolves |
| `newest_evidence`, `source_checked`, `recheck_by` | Claims | How current the claim is: newest study's year, last automated check against sources, and a recheck year for fast-ageing kinds only (`scripts/add_currency.py`; see Evidence on claim pages) |
| `evidence_strength`, `author`, `grain_size` | Type-specific | Extra scalar fields kept as-is per page type (see templates below); OKF tolerates extra frontmatter keys |

**Actor convention** for `generated.by` (and any other identity field): `<tool>/unspecified` for an agent/tool (e.g. `claude/unspecified`, `codex/unspecified`), `human:<id>` for a person, `process:<id>` for an unattended batch job (e.g. `process:wiki-ingest`). Never invent a specific model version you're not certain of — `unspecified` is fine.

---

## Trust tiers (`verified`)

`verified` is a **different axis from `evidence_strength`**, and the two should never be conflated:

- `evidence_strength` (and the per-study `q`/`i` codes in a claim's `## Evidence` section) describe how strong the *underlying research* is — is this a meta-analysis or a single case study.
- `verified` describes whether a **human has actually checked that this wiki page** faithfully represents that research — a claim can have `evidence_strength: strong` and still be completely unverified, because the LLM that wrote the page could have paraphrased a finding wrong, mistagged an effect's direction, or introduced a citation error that nothing has caught yet.

OKF derives three trust tiers from the `verified` field:

| Tier | Condition |
|------|-----------|
| **unverified** | No `verified` key present (the default for every freshly ingested or LLM-edited page) |
| **machine-confirmed** | `verified` present, but only by non-`human:` actors (e.g. a lint pass) |
| **human-reviewed** | `verified` present with at least one `human:<id>` actor |

Format (a list, so repeated reviews over time each add an entry — OKF also tolerates a bare single mapping):

```yaml
verified:
  - by: human:david
    at: 2026-08-22
```

Add a `verified` entry when a human substantively reviews a page's content for accuracy — not on every procedural PR approval. The easiest way is:

```bash
python3 scripts/log_revision.py <page> --by human:<id> --type status --desc "Reviewed for accuracy" --verify
```

which appends the `verified` entry alongside its normal `generated`/log-update work. Never add a `verified` entry yourself (as an agent) just because a page looks complete or well-sourced — that defeats the point of the tier. `python3 scripts/lint.py` flags any `status: stable` page that has no `verified` entry, since "stable" should mean someone actually checked it, not just that it looks finished.

---

## Page-type banner

Every content page carries a one-line banner directly under its `# H1`, naming
the page's type and linking back to its section index:

```markdown
# Cooperative Learning

> **Principle** · [All principles](index.md)
```

This exists because 73 slugs live in more than one type folder — `cooperative-learning`
and `direct-instruction` each exist in **all four** of principles/elements/patterns/strategies,
with near-identical titles. Frontmatter carries `type`, but mkdocs strips frontmatter out
of the rendered page entirely, so on the docs site, in GitHub's file view, in the dashboard's
edit box, and in whatever an agent reads during an ingest, the folder in the URL was the only
thing distinguishing them. A blockquote renders as a visible callout in both GitHub and
mkdocs-material.

The banner's label follows the **folder the page is in**, which is what actually determines
its section — so where frontmatter `type` and the folder disagree, that's a real data bug
(the page is either misfiled or mislabelled) and a human decides which. `lint.py`'s
`check_type_banner` verifies all three agree — banner present, label matches folder, and
frontmatter `type` matches folder — on every health run.

Run `python3 scripts/add_type_banner.py --apply` after any batch that creates pages; it's
idempotent (updates an existing banner in place rather than stacking a second one), so it's
safe to re-run at any time. `--check` reports without writing.

Yes, this duplicates `type:` from frontmatter into the body — the same tradeoff this schema
already accepts for `sources:` mirroring the citations in `## Key Sources`: a structured field
and a human-readable rendering of the same fact, kept in sync by a lint check rather than by
dropping one.

### Seeing the rest of the frontmatter

The banner covers one field. `docs_hooks/page_metadata.py` — a native mkdocs hook, so no
new dependency — appends a collapsed **Page metadata** panel to every content page with the
whole block: `type`, `id`, `aliases`, `status`, who generated it and when, the `sources`
count and ids, and anything else the page carries, including fields added to the schema
later.

It also renders the **trust tier** that CLAUDE.md derives from `verified` but nothing has
ever displayed — unverified / machine-confirmed / human-reviewed. That turned out to matter
immediately: **no page in the wiki carries a `verified:` entry.** The only match in the repo
is the example in this file. Every one of the 3,721 content pages reads "unverified — no one
has confirmed this page's content", which is accurate and was previously invisible.

Index pages, `log.md` and this file are skipped, and so is any page without a `type:` —
those are OKF-reserved or not content.

---

## Renaming a page

Renaming a page is two jobs, and `git mv` only does the first. Nothing else in
the wiki updates the pages that link to the one you moved, so a rename lands as
a set of silently broken cross-links.

The dangerous version is a rename that is correct in its own tree and breaks
links only when merged forward, because the branch was cut before the linking
pages existed. That has already happened once here: merging the scraper branch
orphaned 17 links to `a_finder's_guide_to_facts.md`, renamed there to
`a_finders_guide_to_facts.md`.

After renaming, always run:

```bash
python3 scripts/update_links_for_renames.py --from-git --dry-run
python3 scripts/update_links_for_renames.py --from-git --apply
```

It reads the renames staged in git (so `git mv` first, or `git add` the rename),
and re-points every inbound link — same-folder, `../folder/`, bundle-absolute,
and the percent-encoded spellings models emit for slugs containing `'`, `"`, `?`,
`,`, `(`, `)`, `&`, `+`. Every rewrite is checked to resolve on disk before it is
kept, so the pass cannot turn a working link into a broken one. Pass `--map
<file>` instead of `--from-git` to drive it from an explicit `old<TAB>new` list.

Then confirm with `python3 scripts/lint.py --type broken_links` and regenerate
indexes with `python3 scripts/build_indexes.py`.

---

## Cross-link conventions

- Cross-links are standard markdown links, relative to the linking page: `slug.md` for another page in the same folder, `../folder/slug.md` for a page in a different folder (every content folder sits exactly one level under the wiki root, so `../folder/` always resolves correctly regardless of which folder you're linking from)
- OKF also permits absolute bundle-relative paths (`/folder/slug.md`) — this wiki uses the relative form instead because it works with plain `mkdocs` (the docs site's builder) with no extra plugin, whereas an absolute path renders as a literal domain-root URL once the site is hosted under a subpath
- Slugs are lowercase, hyphen-separated: `worked-examples`, `cognitive-load-theory`
- Always include the folder in a cross-folder link so the target is unambiguous: `[Worked examples reduce novice search](../claims/worked-examples-reduce-novice-search.md)`
- Claims use semantic slugs: `../claims/worked-examples-reduce-novice-load.md`, and `id:` in frontmatter equals that slug (see Page identity)
- A link to a page that doesn't exist yet is tolerated (OKF requires consumers to tolerate broken links) — write the link anyway rather than leaving a bare TODO if you know the target slug, but don't invent slugs you haven't verified exist or are about to create

---

## Folder map

```
ld-wiki/
  CLAUDE.md          ← this file (schema + operating guide)
  index.md           ← OKF bundle-root index; carries okf_version in frontmatter
  reverse-index.json ← generated: which pages point AT each page (see The reverse index below)
  wiki-index.json    ← generated: id + kind + title per page, for the design-spec side (see The wiki index below)
  wiki-index/        ← generated: the same page records, sharded as <kind>/<xx>.ndjson (see the standing rules)
  claim-index/       ← generated: each claim's coded evidence scope and printed effect sizes, per study result
  evidence-scales.json ← what q3 / i2 / n= mean, as data (read by agents and by the docs hook)
  evidence-dimensions.json ← the shared dimensions of evidence and design (learner state, goal, outcome, ...)
  evidence.md        ← generated: the state of the wiki's evidence (build_evidence_report.py)
  checks.md          ← generated: how claims are checked, and how far (build_check_report.py)
  disagreements.md   ← generated: the questions on which studies point different ways (build_disagreements.py)
  questions/         ← plain-language answers to common questions, for the public site (check_questions.py)
  pooled-estimates.md ← generated: published meta-analyses' pooled effects, side by side (build_pooled_estimates.py)
  log.md             ← reserved OKF filename: append-only, date-grouped change log (current month)
  log/               ← earlier months of log.md, one file each (okf_lib.rotate_log)
  history/agent-log.md ← dated entries: what each wiki-wide change did and why (newest first)
  principles/        ← design principles (what to do and why)
  elements/          ← instructional components (building blocks)
  patterns/          ← instructional patterns (reusable designs at lesson/unit level)
  designs/           ← designs for one setting, course or population, using patterns
  products/          ← named products and programmes others adopt, with their own frameworks and evidence
  strategies/        ← teaching strategies (concrete activity recipes)
  processes/         ← design processes: how a course gets made (ADDIE, SAM, design thinking, UbD)
  methods/           ← design methods: the practices a process is made of (task analysis, personas, crosswalks)
  research-methods/  ← methods for studying learning and evaluating education (education-specific only)
  theories/          ← learning theories (explanatory frameworks)
  learner-variables/ ← canonical learner characteristics (prior knowledge, self-efficacy, ...) claims link into
  claims/            ← empirical claims with evidence
  observations/      ← structured record of what each study actually did (see above)
  research/          ← the research layer: where knowledge came from (see above)
    protocols/<id>/<version>.yaml   ← versioned, immutable governance configuration
    studies/<id>/<version>.yaml     ← versioned, immutable STUDY PLANS (see below)
    releases/<id>/<version>.yaml    ← versioned, immutable investigations
    reviews/<review-id>.yaml        ← structured contributions interrogating any of it
    issues/<issue-id>.yaml          ← one problem, however many people found it
  sources/           ← bibliographic source pages (optional; most citations live inline in Key Sources / Evidence)
    manifest.ndjson    ← append-only log of every source reviewed, ingested or rejected (see Source Manifest below)
    reports.ndjson     ← append-only verdicts on reports with no DOI, with quotations (scripts/report_quality.py)
    authorities.ndjson ← append-only log of citations a HUMAN verified against the real source (see Citation Authorities below)
  scripts/
    okf_lib.py         ← shared OKF helpers (frontmatter parse/dump, link conversion, actor formatting)
    ingest.py          ← CSV → wiki pages batch ingest
    enrich.py          ← LLM-based stub enrichment (Claude/Gemini)
    build_indexes.py   ← regenerates index.md and every per-folder index from disk state
    log_revision.py    ← records a revision card + updates a page's `generated` field + appends to log.md
    log_source_review.py ← appends one entry to sources/manifest.ndjson (see Source Manifest below)
    add_type_banner.py ← inserts/refreshes the page-type banner under each page's H1 (see below)
    add_evidence_summary.py ← the `> **Evidence** ·` header line on claim pages (see below)
    update_links_for_renames.py ← after pages are renamed, re-points every inbound cross-link (see below)
    page_identity.py   ← stable `id:`/`aliases:` for the kinds design docs point at (see below)
    build_reverse_index.py ← who points at this page, as shippable data (see below)
    build_wiki_index.py ← the resolution table learning-design-spec reads (see below)
    build_claim_index.py ← claim-index/: each claim's coded scope and printed effects (see Evidence on claim pages)
    check_evidence_markers.py ← claim citations carrying no [±~][SMW] marker (see below)
    evidence_rollup.py ← distinct-study roll-ups behind the evidence profiles and evidence.md
    add_evidence_profile.py ← the `> **Evidence** ·` line on pages that cite claims
    add_currency.py    ← the `> **Currency** ·` line and currency fields on claims: newest study, source check, recheck year
    build_evidence_report.py ← evidence.md, the state of the wiki's evidence (generated)
    build_check_report.py ← checks.md, how claims are checked and how far each check reaches (generated)
    build_pooled_estimates.py ← pooled-estimates.md, published pooled effects by approach; --code labels new ones
    check_source_validity.py ← impossible statistics, invented references, retractions, dead DOIs in sources
    stat_checks.py     ← the statistical and reference patterns check_source_validity.py reads with
    report_quality.py  ← does a report with no DOI show sound research? No names count (sources/reports.ndjson)
    judge_study_validity.py ← does a causal claim's study measure what it says, against what, isolated?
    repair_dead_dois.py ← replace a DOI no registry knows with the verified one, or take it off
    search_index.py    ← SQLite FTS5 index of the wiki in .cache/, used by search and linking
    link_claims.py     ← labels and writes Related Claims links between claims
    merge_claims.py    ← folds a duplicate claim into its canonical page, keeping an alias
    link_pages.py      ← links theories, principles, patterns, elements, strategies into the graph
    check_load_bearing.py ← judges the most-cited claims' evidence against their sources; writes nothing
    health_evidence.py ← the evidence and link section of the health report (load-bearing, single-study, i codes)
    recode_impact.py   ← recodes an i code to what the source prints, verified verbatim, else i?
    smd_worklist.py    ← WWC/ESSA review pages to extract next, for the SMD family (see above)
    priority_worklist.py ← what to extract next: cited-but-unrecorded, hub, and evidence-less claims (see above)
    mcp_server.py      ← the wiki as MCP tools: search, fetch, resolve, backlinks, why (see above)
    graph_search.py    ← candidate claims by design variable: evidence, nulls, boundaries, crossovers (reads only)
    observation_lib.py ← the evidence layer's schema and validator (see above)
    research_lib.py    ← the research layer's schemas, validators and joins (see above)
    check_research.py  ← validate the research layer; --why traverses claim -> protocol
    lint.py            ← health-check (see Lint above)
    verify_citation_edits.py ← after a citation tool writes: did it edit only citations? (see above)
    check_embargo.py   ← refuses to push embargoed research into this PUBLIC repo (see settled items)
    mint_release_doi.py ← reserve, then publish, a Zenodo DOI for a research release (research/PUBLISHING.md)
    build_site.sh      ← the docs site: mkdocs (curated tier), build_longtail.py (the rest), Pagefind
    build_longtail.py  ← renders claims, strategies and non-canonical elements/theories as light pages
  docs_hooks/        ← mkdocs hooks: page_metadata.py (metadata panel), two_tier.py (which tier a page is in)
```

Each folder's `index.md` is itself a reserved OKF filename: no frontmatter (except the bundle-root's `okf_version`), and a plain `* [Title](slug.md) - description` bullet listing grouped by status. Regenerate these with `python3 scripts/build_indexes.py` rather than hand-editing them.

---

## Source Manifest

`sources/manifest.ndjson` is an append-only record of every source article the ingest pipeline has *reviewed* — whether it contributed pages or was rejected as out of scope. It exists so anyone (including people outside this project) can check whether a specific article has already been covered, or audit the whole scan, at a scale (eventually tens of thousands of articles) where a rendered list or one page per source stops being practical. It is not meant to be human-browsed — it's a data file, not a wiki page.

**Format:** one JSON object per line (NDJSON), never rewritten or reordered — only appended to.

```json
{"id": "eric-ed265520", "title": "The Effects of High and Low Relevant Text Underlining on Test Performance.", "doi": null, "reviewed_at": "2026-08-27", "status": "ingested", "pages": ["elements/text-underlining-and-annotating.md", "theories/von-restorff-effect-text-marking.md"]}
{"id": "eric-ed616622", "title": "A Bibliography of Cognitive Information Processing Theory, Research, and Practice", "doi": null, "reviewed_at": "2026-08-27", "status": "rejected", "reason": "matched the search topic on keyword overlap only, but the source is a career/vocational-counseling bibliography, not a learning-science theory; out of scope for this wiki"}
```

Fields: `id` (source identifier — the ERIC/PMC/arXiv id from the automated pipeline, or `doi:<doi>` / a URL for manually-ingested articles), `title`, `doi` (nullable), `reviewed_at` (ISO date), `status` (`"ingested"` or `"rejected"`), and either `pages` (bundle-relative paths the source contributed to, for `"ingested"`) or `reason` (why it didn't contribute, for `"rejected"`).

`"rejected"` entries also carry `reason_code`, one of a closed set in `okf_lib.REJECTION_CODES`: `opinion-piece`, `out-of-scope`, `no-ingestable-content` and `already-covered` are verdicts about the source, and map one-to-one onto the exclusions E1–E4 in `INCLUSION.md` (approved by the maintainer 2026-09-24). Every research paradigm is eligible there, and domain or setting is never a reason to exclude; `parse-error`, `validation-error` and `no-contributions-extracted` are failed runs that say nothing about it. The code is what makes rejections countable, and it is what discovery reads: `discover_articles.load_excluded_ids()` now skips every source the manifest has settled, which it did not before. It used to skip only the ten benchmark articles and the ids in `eval/corpus/processed_articles.json`, and that registry is not committed. So a discovery run on any other machine re-surfaced, and paid to re-extract, sources already ingested or rejected. A failed run stays eligible, so the registry's bounded retry still decides it. The 27 rejections written before 2026-09-24 have no code and are **not** being backfilled, because the file is append-only. They are treated as verdicts, except the three exact strings `ingest_extractions.py` wrote for its machine failures, which are recognised by that wording. `log_source_review.py` requires `--reason-code` with `--reason`, and prints any earlier entry for the same id or DOI before writing. A second review is still written, because a re-review is legitimate, but it has to be a choice. `lint.py` fails on a code outside the set.

`"ingested"` entries also carry `citations`: `{checked, crossref_reachable, removed, flagged}` — what the citation gate found on the pages that source wrote. `removed` lists DOIs stripped because they resolved to the wrong paper; `flagged` lists findings left for a human (a DOI on two papers, invented journal metadata, an invented title). `crossref_reachable: false` means the network check could not run, so that line is an *unverified* ingest rather than a clean one — never read a bare `"ingested"` as "citations were checked".

**Always append via the helper, never hand-edit the file:**

```bash
python3 scripts/log_source_review.py --id "doi:10.1234/example" --title "Article Title" \
  --status ingested --pages claims/foo.md elements/bar.md

python3 scripts/log_source_review.py --id "doi:10.1234/other" --title "Other Article" \
  --status rejected --reason-code out-of-scope --reason "not learning-science, out of scope"
```

(`scripts/ingest_extractions.py`, the automated eval-pipeline ingest path, calls `okf_lib.append_manifest_entry()` directly instead of shelling out to this script — same effect.)

**Looking something up** (no need for a script — it's just NDJSON):

```bash
grep '"id": "eric-ed265520"' sources/manifest.ndjson
grep -i '"title":.*underlining' sources/manifest.ndjson
python3 -c "import json,sys; [print(l) for l in map(json.loads, open('sources/manifest.ndjson')) if l['status']=='rejected']"
```

Known gap: the CSV batch-import path (`scripts/ingest.py`, reading external `~/research_briefs/*.csv` files) doesn't write to the manifest — those rows have no natural per-article identity to key an entry on.

---

## Citation Authorities — the human's side of the record

`sources/authorities.ndjson` is where a **person** records what they checked against
the real source: the publisher's page, the book in hand, the article's own PDF. It is
append-only NDJSON like `manifest.ndjson`, keyed by the same author-year key
`check_citations.py` uses.

It exists because every automated check in this repo verifies against Crossref, and
Crossref can only see what it indexes. **2,493 of the wiki's 12,893 citations — 1,232
distinct author-year keys — carry no DOI and no journal metadata at all.** They are
books, and all five checks are structurally blind to them: every one needs two variants
of something to compare, and a book citation offers nothing to compare. Nothing has ever
verified that Ambrose et al. (2010) is *How Learning Works*, Jossey-Bass,
ISBN 978-0-470-61760-1. No lookup would say so. A person can.

```bash
python3 scripts/log_authority.py --key ambrose-2010 --by human:david \
  --title "How Learning Works: Seven Research-Based Principles for Smart Teaching" \
  --publisher "Jossey-Bass" --isbn 978-0-470-61760-1 --url https://www.wiley.com/... \
  --note "Verified against the Wiley product page."

python3 scripts/apply_authorities.py --check     # then --apply
python3 scripts/citation_worklist.py             # what to look at next, ranked
```

Four things about it that are deliberate:

- **An agent must never author one.** `append_authority()` refuses any `verified.by` that
  is not `human:<id>`, for the same reason CLAUDE.md forbids an agent adding a page's
  `verified:` entry because the page looks complete. A machine-written "authority" is
  just another unverified assertion wearing a badge that says otherwise.
- **`"doi": null` is a verdict; an absent `doi` field is not.** The first says a human
  established that no DOI is registered, which makes any DOI a later batch invents for
  that key provably wrong and strippable without a lookup. The second says only "not
  established", and nothing may act on it. Same discipline as `crossref_reachable: false`
  vs `flagged`, and as `error` vs `wrong_paper`.
- **It ratchets.** `lint.py`'s `check_authority_conflicts` fails on any citation that
  contradicts a recorded verdict, so a settled decision survives the next enrichment
  batch. Repairing the pages alone does not: the model that invented a DOI for a book
  once will invent one again, and nothing in the corpus remembers otherwise.
- **Only the no-DOI verdict is auto-repaired.** `apply_authorities.py` reports a wrong
  ISBN, a differing DOI or a mismatched title rather than rewriting it — the page may be
  citing a different edition, a chapter rather than the book, or a reprint, and only the
  person who checked can say which. The tooling has been confidently wrong about exactly
  this kind of "obvious" correction before (the Cook-Sather title case above).

`scripts/citation_worklist.py` is the reading end. It collapses all five checks onto the
author-year key — so several report lines about one source appear once — ranks by how
many citations ride on it, ranks the book backlog separately (different work: a person
and a publisher page, not a lookup), and drops keys already settled, so the list shrinks
as you work.

---

## Page templates

### Principle

```markdown
---
type: principle
id: [principle-slug]      # equal to the filename
title: [Principle Name]
description: [One-sentence summary of the recommendation]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
---

# [Principle Name]

> **Principle** · [All principles](index.md)

## Description
[What this principle is and what it recommends.]

## Implications

### Context
#### Requirements
- 
#### Constraints
- 

### Target Learners
- 

### Target Learning Objectives
- 

### Theory
#### Supporting
- 
#### Contradicting / Qualifying
- 

### Claims
<!-- Link claims with evidence tags: [Claim statement](../claims/claim-slug.md) [+M] -->
- 

## Related Principles
- 

## Examples
<!-- Links to elements or patterns that apply this principle -->
- 

## Key Sources
- 
```

---

### Element

```markdown
---
type: element
id: [element-slug]      # equal to the filename
title: [Element Name]
description: [One-sentence summary of what this element is]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
---

# [Element Name]

> **Element** · [All elements](index.md)

## Description
[What this instructional element is; how it functions.]

## Design Implications

### Context
#### Requirements
- 
#### Constraints
- 

### Target Learners
<!-- Link to sub-claims: [Claim statement](../claims/claim-slug.md) -->
- 

### Target Learning Goals
<!-- Link to sub-claims: [Claim statement](../claims/claim-slug.md) -->
- 

### Affordances
<!-- Link to principles applied: [Principle Name](../principles/principle-slug.md) -->
- 

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- 

## Related Elements
- 

## Examples
<!-- Links to strategies that use this element, with ratings -->
- 

## Key Sources
- 
```

---

### Pattern

```markdown
---
type: pattern
id: [pattern-slug]      # equal to the filename
title: [Pattern Name]
description: [One-sentence summary of what this pattern is]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
author: 
grain_size: 
---

# [Pattern Name]

> **Pattern** · [All patterns](index.md)

## Description
[What this pattern is; how it works; what problem it solves.]

## Implications

### Context
#### Requirements
- 
#### Constraints
- 
#### Grain Size
[program / course / unit / lesson]

### Target Goals
<!-- Link to claims: [Claim statement](../claims/claim-slug.md) -->
- 

### Target Learners
<!-- Link to claims: [Claim statement](../claims/claim-slug.md) -->
- 

### Theory
#### Supporting
- 
#### Contradicting / Qualifying
- 

### Claims
<!-- Link claims with evidence tags -->
#### Supporting
- 
#### Contradicting
- 

## Design

### Sequence
<!-- Steps with links to elements: [Element Name](../elements/element-slug.md) -->
1. 

### Affordances
<!-- Links to principles applied: [Principle Name](../principles/principle-slug.md) -->
- 

### Personalization
<!-- How to adapt for non-target learners -->
- 

## Related Patterns
- 

## Examples
<!-- Links to products / lessons / courses with ratings -->
- 

## Key Sources
- 
```

---

### Design

A design for one setting, course, population or product: a self-paced mobile Italian A1 course, a
clinical onboarding programme, one study's lesson sequence. It is never general (that is a pattern);
it says what it uses the general patterns for, given its learners, goals and constraints.

```markdown
---
type: design
id: [design-slug]      # equal to the filename
title: [Design Name]
description: [One sentence: for whom, in what setting, to what end]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
author:
grain_size:            # program / course / unit / lesson
---

# [Design Name]

> **Design** · [All designs](index.md)

## Description
[What the design is, who it is for and where it runs.]

## Context
### Learners
- 
### Learning Goals
- 
#### Requirements
- 
#### Constraints
- 

## Patterns Used
<!-- Each pattern the design applies, and what for: [Pattern Name](../patterns/pattern-slug.md): ... -->
- 

## Sequence
<!-- Steps with links to elements and strategies -->
1. 

### Claims
<!-- Claims bearing on this design's choices, with evidence tags -->
- 

## Related Designs
- 

## Key Sources
- 
```

---

### Product or Programme

A named product or programme others adopt or use. `product_kind` is one of `software`, `curriculum`,
`assessment`, `dataset`, `programme`, `framework`. Its own frameworks, tools and indicators are components
on this page, not pages of their own.

```markdown
---
type: product
id: [product-slug]      # equal to the filename
title: [Name, as its maker names it]
description: [One sentence: what it is and who makes or runs it]
product_kind: programme
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
---

# [Name]

> **Product or Programme** · [All products and programmes](index.md)

## Description
[What it is, who makes or runs it, who it is for, what it is meant to achieve.]

## Components
<!-- Its own frameworks, tools, indicators and instruments, as its sources describe them -->
- 

### Claims
<!-- Claims about it or tested with it, with evidence tags -->
- 

## Related Products and Programmes
- 

## Key Sources
- 
```

---

### Research Method

A method for studying learning or evaluating education that is specific to education or especially useful
there. A general social-science method is not a page.

```markdown
---
type: research-method
id: [method-slug]      # equal to the filename
title: [Method Name]
description: [One sentence: what question it answers and how]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
---

# [Method Name]

> **Research Method** · [All research methods](index.md)

## Description
[What the method is, what question it answers, what data it needs, and its known limits.]

## Accounts
<!-- How each source describes or uses the method -->
- 

### Claims
- 

## Related Research Methods
- 

## Key Sources
- 
```

---

### Strategy

```markdown
---
type: strategy
id: [strategy-slug]      # equal to the filename
title: [Strategy Name]
description: [One-sentence summary of what this strategy is]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
---

# [Strategy Name]

> **Strategy** · [All strategies](index.md)

## Description
[What this strategy is and how it is carried out.]

## Design Implications

### Context
#### Requirements
- 
#### Constraints
- 
#### Implementation Variability
- 

### Target Learners
<!-- Link to sub-claims: [Claim statement](../claims/claim-slug.md) -->
- 

### Target Learning Goals
<!-- Link to sub-claims: [Claim statement](../claims/claim-slug.md) -->
- 

### Instructions
<!-- Steps with links to elements: [Element Name](../elements/element-slug.md) -->
1. 

## Related Strategies
- 

## Examples
<!-- Links to products with ratings -->
- 

## Key Sources
- 
```

---

### Theory

```markdown
---
type: theory
id: [theory-slug]      # equal to the filename
title: [Theory Name]
description: [One-sentence summary of what this theory proposes]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
---

# [Theory Name]

> **Theory** · [All theories](index.md)

## Description
[What this theory proposes; its core mechanism or claim.]

## Implications

### Context
- 

### Target Learners
- 

### Target Learning Objectives
- 

## Claims
<!-- Claims that derive from or test this theory: [Claim statement](../claims/claim-slug.md) [+M] -->
- 

## Related Theories
- 

## Examples
<!-- Links to patterns and principles that apply this theory -->
- 

## Key Sources
- 
```

---

### Learner Variable

A canonical page per distinct learner characteristic/variable (prior knowledge, self-efficacy,
working memory capacity, spatial ability, ...). Claims that report a finding about the variable
link *into* it, the same way claims link into theories — this keeps "prior knowledge," "prior
domain knowledge," and "background knowledge" from three different articles as one page instead
of three fragmented, undiscoverable mentions. Schema-ready but not yet part of the automated
single-pass extraction prompt — see the Ingest section above for why, and factor these out by
hand for now when a claim clearly reports a learner-characteristic finding.

```markdown
---
type: learner-variable
id: [variable-slug]   # equal to the filename
title: [Variable Name]
description: [One-sentence definition of this learner characteristic]
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
---

# [Variable Name]

> **Learner Variable** · [All learner variables](index.md)

## Description
[What this learner variable is; how it's typically measured or operationalized.]

## Implications

### Context
- 

### Target Learners
- 

### Target Learning Objectives
<!-- Learning outcomes this variable has been shown to affect -->
- 

## Claims
<!-- Claims reporting findings about this variable, with evidence tags: [Claim statement](../claims/claim-slug.md) [+M] -->
- 

## Related Learner Variables
- 

## Examples
<!-- Links to principles/elements/patterns/strategies that account for this variable -->
- 

## Key Sources
- 
```

---

### Claim

```markdown
---
type: claim
title: [Claim statement — one sentence, present tense]
id: [claim-slug]     # equal to the filename — what a design doc cites
status: draft
generated:
  by: <actor>
  at: YYYY-MM-DD
evidence_strength:   # strong / moderate / weak / mixed
---

# [Claim statement — one sentence, present tense]

> **Claim** · [All claims](index.md)

[Optional 1–2 sentence clarification of scope or mechanism.]

## Subclaims
<!-- Each subclaim is a 1-sentence lit-review summary.
     Prefix with quality and impact scores drawn from the supporting evidence.
     Link to the evidence anchor using standard markdown: [→ Author Year](#author-year) -->

`q? i?` [One-sentence summary of the finding and scope.] [→ Author Year](#author-year)

## Evidence
<!-- One entry per study. Heading slug becomes the anchor target for subclaim links,
     and (via scripts/migrate_to_okf.py's parser) the `id` of the matching entry in
     the frontmatter `sources:` list.
     Show full APA citation with DOI as a hyperlink.
     Then: quality · impact · n codes with plain-language explanations.
     Then: 2–4 sentence plain-language description. Link instructional elements to wiki pages.
     Avoid unexplained abbreviations or jargon. -->

### Author Year

Author, A., & Author, B. (Year). Title. *Journal, vol*(issue), pages. [doi:...](https://doi.org/...)

`q? · [e.g. peer-reviewed RCT / quasi-experiment / meta-analysis]` · `i? · [e.g. large effect, d=0.9]` · `n=?` · `[kind] · r?`

[2–4 sentences: study design, participants (who, how many, what context), conditions or intervention, and findings in plain language. Link any instructional elements used to their wiki pages, for example `[worked examples](../elements/demonstration.md)` and `[practice tasks](../elements/practice.md)`.]

## Discussion
<!-- Prose section covering: contradictions, moderators, boundary conditions, open questions.
     Link to related claim pages where relevant. -->

## Related Claims
- 
```

**Evidence kind and rigour.** Every entry's codes line ends with a span naming what sort of
evidence the study is and how well it does what that kind can do, e.g. `qualitative · r3`. Kinds:
`causal`, `quant-synthesis`, `review`, `associational`, `qualitative`, `design`, `theoretical`.
Rigour 1–3 is judged against the kind's own criteria (`eval/kind-rigor/RUBRIC.md`), never another
kind's, so a careful interview study is `r3` and a confounded trial `r1`; `r?` means the text
available could not show it, and an entry with no text of its study is always `r?`. Both are
mirrored into `sources[]` as `kind:` and `rigour:`. `scripts/code_kind_rigour.py` writes them,
from the article or abstract, never from the wiki's own paraphrase. **`q` stays, and is now read as
the design tier**: where a study sits on the causal-design ladder, which answers "how good is this as
evidence of a cause" and not "how well was this done".

**Design tiers (q):**
| q | Criteria |
|---|----------|
| 4 | Pre-registered RCT or well-powered meta-analysis |
| 3 | Peer-reviewed experiment (not pre-registered) or systematic review |
| 2 | Quasi-experiment, observational with controls, or narrative review |
| 1 | Case study, expert opinion, or theoretical argument |

**The codes live in three places, from one source.** `evidence-scales.json` at the bundle
root is the definition — as data, said once. `docs_hooks/page_metadata.py` loads it to
render the human-facing panel, and each claim's frontmatter `sources[]` entries carry the
per-study `q`/`i`/`n` mirrored out of the body by `scripts/sync_evidence_codes.py`. So an
agent reads a tier and its meaning without parsing prose, and the reader's tables cannot
drift from the agent's, because there is only one copy.

```yaml
sources:
  - id: haak-et-al-2011
    resource: "https://doi.org/10.1126/science.1204820"
    title: "Haak, D. C., … (2011). Increased structure and active learning…"
    q: 3
    i: 2
    n: large (multiple course sections at a research university)
    kind: causal
    rigour: 2
```

Subclaim prefixes are deliberately not mirrored: a subclaim's `q3 i2` is a *reading* of the
evidence entry it links to, and that entry already carries the codes — a second copy would
be a second place for them to disagree with no way to tell which was right. `q?` is
preserved rather than dropped, because "somebody looked and could not establish it" is a
different statement from an absent field.

These two tables are also rendered *on every claim page*, as a collapsed "Reading the
evidence codes" panel inserted directly under `## Subclaims` — see
`docs_hooks/page_metadata.py`. An evidence entry spells its codes out beside them
(`q3 · quasi-experimental study · i2 · large effect · n=large`), but a subclaim prefix is
bare `q3 i2`, and across the claims corpus there are 465 quality codes and 443 impact codes
with nothing next to them saying what the numbers mean. The tables were always here and
this file is in the nav as *Schema & Guide*, so it was a proximity problem, not a missing
docs one. Not tooltips: the codes sit inside code spans, and neither `abbr` nor Material's
tooltips reach inside a `<code>` element.

**A claim's header states its weight.** `scripts/add_evidence_summary.py` puts a second
banner line directly under the type banner, so an agent resolving `research:<claim-slug>`
and a reader landing on the page both see what the claim rests on without scrolling:

```markdown
> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · `q3` peer-reviewed experiment · `i2` medium · n=48
```

It reads the same `sources[]` codes, so the header cannot disagree with the entries it
summarises. It **never collapses them into a verdict** — a claim resting on studies coded
q2 and q4 reports `q2`–`q4`, not "moderate". That is what `evidence_strength:` tried and
why it produced nineteen spellings; the range is derived, a verdict would be invented. And
a claim with no coded evidence says `> **Evidence** · none recorded yet` rather than
carrying no line: 313 of 422 claim pages are stubs, and "no line" cannot be told from "the
script never ran here".

**The codes line is written two ways, and the parser must read both.**

```markdown
`q3 · peer-reviewed experiment · i2 · medium effect · n=48`        one span
`q3 · peer-reviewed experiment` · `i2 · medium effect` · `n=48`    three spans
```

The three-span form is **dominant — 108 entries against 22** — and the first version of
`parse_evidence_codes` required a single span, so it captured `q` from both and `i`/`n`
from only the 22, silently. It had been written from one example page without checking
which spelling the corpus used. Fixed: it takes every backtick span on the codes line and
looks for each code independently, recovering `i` and `n` on 121 entries. Coverage went
from 143/22/22 to 149/149/143.

**Impact magnitude (i):** until 2026-09-24 `i0` meant "negligible *or unclear*", and the extraction prompt wrote `i0` whenever an article printed no effect size. Prompt v128 and the validator now write `null` for that case, rendered `i?`. An older `i0` may still mean either, so read its evidence text; the 11 claim pages coding `i: 0` have not been recoded.
| i | Rough effect size |
|---|-------------------|
| 3 | Large (d ≥ 0.8 or equivalent) |
| 2 | Medium (d 0.4–0.79) |
| 1 | Small (d 0.2–0.39) |
| 0 | Negligible: an effect size is reported and it is below d 0.2 |
| ? | No effect size reported: someone looked and the source does not say. Never read as 0 |

---

## Ingest notes for agents

- When a CSV field lists multiple items separated by commas or semicolons, expand each into a list item
- When a field references another page by name (e.g., "Cognitive Load Theory"), convert it to a markdown link using the slugified name: `[Cognitive Load Theory](../theories/cognitive-load-theory.md)`
- When research support / impact fields contain citations, extract them into `## Key Sources` (and, once parsed, the frontmatter `sources:` list) and create or link `sources/` pages
- Mark pages `status: review` on ingest (no page stays draft since 2026-10-15); only a person's `verified:` entry makes a page `stable`
- Never delete content on update — move superseded content to a `<!-- deprecated -->` comment block
- Never write a raw, un-slugified name straight into a file path — a name containing `/` (e.g. "Stand Up / Sit Down") will be interpreted as a subdirectory separator. Always pass names through `slugify()` before joining them into a path.
