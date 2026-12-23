# The source sweep driver

The sweep reads every article the screening passed (`eval/screening/`, see
`scripts/screen_sources.py`) in batches of 120 (`SWEEP_TAKE` overrides; 80 until 2026-11-07, raised so the whole-wiki steps run once per 120 articles), through `scripts/run_scrape_batch.py`. These scripts
run it one batch at a time and stop after each batch for triage. They were committed on 2026-11-04,
after a container reset wiped the scratch copies along with the ignored queues and caches.

| File | What it does |
|---|---|
| `rebuild_queues.py` | Writes `eval/runs/queues/sweep-*.ndjson` from committed data: universe members, both models' screening votes, and the manifest. Run it on a fresh container. |
| `rank_hci.py` | Orders the HCI queue by what each source's abstract reports (two models, votes in `eval/screening/openalex-hci-learning-kinds.ndjson`): learning studies and syntheses first, single-product usability evaluations last. `--drop` turns away single-product evaluations and measuring-method studies (maintainer, 2026-12-23). Run it after every `rebuild_queues.py`, and on `sweep-refresh.ndjson` in a monthly refresh; it only pays for unclassified sources. |
| `drive.sh` | Runs the next batch from the first queue with unsettled entries (PubMed Central, arXiv, ERIC, then split votes), writes `ATTENTION` and waits until it is removed. |
| `start.sh` | Starts `drive.sh` detached from the shell. |
| `watch.sh` | Exits with a `HOLD` line when `ATTENTION` appears, so a waiting agent session is woken. |

State lives in `$SWEEP_DIR` (default `eval/runs/sweep/`, ignored): `drive.log`, one log per batch,
`ATTENTION`, the per-tranche batch counters and `PAUSE`.

| `refresh.sh` | The monthly refresh: a dated addition of new sources per universe, screened and recorded, then the queues rebuilt. |
| `order_refresh.py` | Orders the refresh queue: syntheses, then trials, newest first. Run by `refresh.sh`; run it again after `rebuild_queues.py`, which writes the queue in universe order. |

## The monthly refresh

A universe is a frozen list, so new publications come in as dated additions
(`eval/screening/<universe>--<YYYY-MM-DD>.ndjson`, from `screen_sources.py --refresh`). Each holds only
sources no earlier file of that universe has. PubMed Central asks for records PubMed added since the
universe's last file; ERIC re-runs its query to this year; OpenAlex reads this year and last with no
citation minimum, since a new paper has had no time to be cited. arXiv is read from DataCite (arXiv's
own interfaces refuse automated clients), from 45 days before its last file, through the snapshot's
filter and then the subject-only rescreen. At an arXiv batch's hold, run
`scripts/sweep/dedupe_preprints.py --apply` and `scripts/sweep/arxiv_dois.py --label <batch> --apply`
(CLAUDE.md, preprints). An addition's passes go to `sweep-refresh.ndjson` and its split votes to
`sweep-refresh-split.ndjson`, read before the old queues, in batches labelled `j-ref<YYYYMM>-<n>` and
`j-refsplit<YYYYMM>-<n>`.

```bash
git checkout main && git pull && git checkout -b claude/source-refresh-$(date +%Y%m)
python3 -m pip install -r requirements-eval.txt
bash scripts/sweep/refresh.sh                      # or: refresh.sh pmc
git add eval/screening sources/manifest.ndjson && git commit   # the additions, votes and rejections
SWEEP_ONLY="ref refsplit" bash scripts/sweep/start.sh
```

A fresh container has none of the ignored caches, so the first batch's load-bearing judge looks up
the full text of every load-bearing claim's sources again (about 4,800 lookups, several hours, on
2026-12-17). Later batches in the same container reuse them. A batch stopped there is finished with
`run_scrape_batch.py --post-only` (add `--verified` once the flagged edits are read).

Then triage each batch at its hold, as below. A run that does not finish carries over: the queues are
rebuilt from committed data, so the next month's run reads what is left before its own additions.

### Running batches in parallel (2026-12-23)

    git worktree add ../lw-c -b refresh-c && cp -r eval/corpus/cache ../lw-c/eval/corpus/   # or symlink the cache
    # in each worktree: a batch with its own label and its own slice of the queue, then the agents' check, then --post-only
    # settle its failures, run lint, commit on its branch (never pushed)
    python3 scripts/merge_batches.py refresh-c refresh-d refresh-e                          # in the main tree, clean
    # then the header lines and build_indexes.py, find_title_duplicates.py, judge_claim_merges.py --judge --titles, lint, the tests

Agents share the reading: about 15 studies each, one packet per study (`check_claims_with_agents.py export`), and one agent per
worktree to settle load-bearing failures. Three or four batches at once is what one container's memory and the proxy carry. After a
container restart compare each batch's `HTTPS_PROXY` with the shell's: on 2026-12-23 the port moved and three batches failed every
model call for half an hour while reporting progress.

## Size budget and pruning (2026-12-17)

GitHub Pages fails a site over 1 GB; the deploy warns at 850 MB and fails at 1,000 MB
(`site-size.json` on `gh-pages`). The published site was 876 MB on 2026-12-16: 140,232 pages, of
which Pagefind's index was 347 MB. A long-tail page costs about 5-7 KB published, most of it its
share of the index.

**Expected growth.** A batch article yields about 6.6 pages (December's PubMed refresh: 209 articles,
1,373 pages). The first OpenAlex refresh passed 1,298 papers; at the 60% fetch rate the earlier OpenAlex
sweep saw, about 800 will be read, about 5,300 pages and 30 MB. A month
has no batch cap (maintainer, 2026-12-23; the six-batch limit was an agent's precaution): it reads the whole
refresh queue, stops ingesting if the site reaches 850 MB, and then prunes (Tier B, below).

**In order, cheapest loss first:**

1. **A lean index for long-tail claims (applied 2026-12-17).** `build_longtail.py` keeps a claim's
   evidence entries, discussion and related claims out of Pagefind's index; its title, header lines and
   subclaims stay searchable, and the page itself is unchanged. On a 3,000-claim sample the index fell
   from 3.0 KB to 1.2 KB a claim. A full build the same day measured 728 MB (from 876 MB on 2026-12-16,
   December's PubMed pages included) with Pagefind at 193 MB (from 347 MB). A search now matches a claim
   on its title, header and subclaims, not on words only its evidence text uses ("retrieval practice":
   2,383 results, from 4,354). The repository, the MCP server and
   `search_index.py` are untouched (the maintainer's rule: shrink the site by rendering, never by taking
   a page out of the repo).
2. **Tier B pruning, after every monthly update** (maintainer, 2026-12-23: "we can always prune after a monthly
   update to make sure we only have the most important and high quality studies"), and before ingesting when a run
   starts with `site-size.json` at 850 MB or more: claims resting on one study coded `q2` or below that no principle, element,
   pattern, design, strategy, theory or product cites (21,713 on 2026-12-17; 11,375 sorted
   `design-choice`, 2,734 `context-general`, 2,328 `component`, 563 `context-local`, 4,868 with a split
   sort) are asked, by two models, the 2026-10-13 test: could a design decision change because of this
   claim? Both answering no removes it (`remove_pages.py`, logged in `eval/removed/pages.ndjson`), at
   most 3,000 a month, oldest first. Exempt, as in Tier A: sources a person or the simulator asked for
   (`drive*`, `sim*`, `gap*`, `reg-`, `regd-` manifest ids), claims an `observations/` record names, and
   claims Learning-engineering-research references (the tool cannot read that private repository, so
   check its list before `--apply`). A split vote keeps the claim. It is a quality rule
   that also saves space. `scripts/prune_tier_b.py` does it (`--judge`, `--report`, `--apply`; decisions
   in `eval/prune/tier-b.ndjson`). A 300-claim pilot on 2026-12-17 had both models remove 65 of 299 (22%):
   one-place statistics, procedure restatements, baseline-equivalence checks, neuroscience facts with no
   teaching consequence. Across all candidates that is about 4,500 claims and 27 MB.
3. **Above 950 MB after both, stop ingesting** and tell the maintainer: the long tail then has to move
   off GitHub Pages (another static host, or object storage behind the same URLs). That is a hosting
   decision, not an agent's.

## On a fresh container

```bash
python3 -m pip install -r requirements-eval.txt
python3 scripts/sweep/rebuild_queues.py
bash scripts/sweep/start.sh
```

Set `counter-<tranche>` in `$SWEEP_DIR` to the last batch number used, or labels restart at 1.

## At a hold

`ATTENTION` names the batch and its log, and adds `batch-failed` or `short-batch`. A short batch is
one that generated from under 90% of the articles it took, usually because the proxy moved
mid-batch. Triage follows CLAUDE.md (the batch's own health and attention lines, the regen chain,
lint 0). Then commit, merge main with `scripts/merge_main.py`, push, remove `ATTENTION`, and open
the PR. The driver does not commit. Touch `$SWEEP_DIR/PAUSE` to stop it after the current batch.

After a container restart the proxy port changes, and a running driver keeps the old one. Compare
`/proc/<pid>/environ` with `$HTTPS_PROXY`, kill the driver tree by pid (never `pkill -f`) and
`start.sh` again. Finish a batch interrupted after ingest with `run_scrape_batch.py --post-only`;
never run ingest again.
