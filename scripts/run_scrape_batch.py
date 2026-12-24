#!/usr/bin/env python3
"""
run_scrape_batch.py — Orchestrates one full "scrape" batch: discover_articles.py
then fetch_article.py's prefetch-verify, as a single long-running process so the
web dashboard can launch/monitor/stop it exactly like it already does for
auto-optimize (eval_harness.py's cmd_auto_optimize) — one subprocess, one pid to
kill, one console log tailed live, one JSON state file that
scripts/eval/scrape_report.py renders into eval/runs/scrape.html.

Usage:
    python3 scripts/run_scrape_batch.py --pmc 200 --eric 700 --arxiv 0 \
        [--arxiv-snapshot PATH] --out eval/corpus/manifest_real.json [--label NAME]

Discovery runs in-process (calling discover_articles.py's own functions
directly, not as a subprocess) so this stays one pid with one continuous
console log. Prefetch-verify is reimplemented here as a per-entry loop
(rather than shelling out to fetch_article.py's own main()) purely so
progress can be recorded after every article instead of only at the end —
it calls the exact same fetch_article.fetch_article_text() every other
caller in this project uses, nothing source-specific is duplicated.
"""

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

WIKI_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(WIKI_ROOT))

from scripts.eval import discover_articles, fetch_article, scrape_report
sys.path.insert(0, str(WIKI_ROOT / "scripts"))
import okf_lib  # noqa: E402


def eval_harness_safe_model_dirname(model: str) -> str:
    """eval_harness.safe_model_dirname, imported lazily.

    A module-level import of eval_harness would pull its whole dependency tree
    (and its API clients) into a process that mostly does not need them — see
    the _ConsoleTee note above for the same reasoning."""
    from scripts.eval_harness import safe_model_dirname
    return safe_model_dirname(model)

RUNS_DIR = WIKI_ROOT / "eval" / "runs"
SCRAPE_STATE_PATH = RUNS_DIR / ".scrape_state.json"
SCRAPE_HISTORY_PATH = RUNS_DIR / ".scrape_history.json"
SCRAPE_CONSOLE_LOG_PATH = RUNS_DIR / ".scrape_console.log"
QUEUE_FAILED = RUNS_DIR / "queues" / "fetch-failed.ndjson"   # queue entries no fetch could read


def _proxy_down(e: Exception) -> bool:
    """Whether a fetch failed because the local proxy could not be reached at all, which says
    nothing about the article. fetch_article folds the cause into its message, so test the text.
    "Unable to connect to proxy" alone is not enough: a remote host dropping its tunnel reads the
    same (RemoteDisconnected), and stopping the sweep for one bad repository is wrong. A proxy that
    is down or has moved refuses the connection."""
    s = str(e)
    return "ProxyError" in s and ("Connection refused" in s or "Errno 111" in s or "NewConnectionError" in s)
SCRAPE_REPORT_PATH = RUNS_DIR / "scrape.html"
MAX_HISTORY = 20

# entry["source"] values differ from the CLI/config vocabulary for PMC only
# (search_pmc() sets "pubmed", to match the existing benchmark manifest.json
# convention) — see discover_articles.py.
_SOURCE_KEY_TO_ENTRY_SOURCE = {"pmc": "pubmed", "eric": "eric", "arxiv": "arxiv"}


class _ConsoleTee:
    """Same pattern as eval_harness.py's _ConsoleTee (see its docstring) —
    duplicated rather than imported so this script stays runnable standalone
    without pulling in eval_harness.py's much larger module. Duplicates
    every write to the real stream AND a fixed log file
    (SCRAPE_CONSOLE_LOG_PATH), so the dashboard can show live console
    output regardless of how this was launched (the web button, a bare CLI
    invocation, ...)."""

    def __init__(self, stream, log_file):
        self._stream = stream
        self._log_file = log_file

    def write(self, s):
        self._stream.write(s)
        self._log_file.write(s)
        self._log_file.flush()

    def flush(self):
        self._stream.flush()
        self._log_file.flush()

    def isatty(self):
        return False


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load_history() -> list:
    if not SCRAPE_HISTORY_PATH.exists():
        return []
    try:
        return json.loads(SCRAPE_HISTORY_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def _trim_state_for_history(state: dict) -> dict:
    """Drops the per-article fetch.results list (can be hundreds of entries)
    before archiving — a past run's aggregate ok/fail counts are what a
    history table needs, not the full per-article detail, which would make
    .scrape_history.json grow unboundedly."""
    trimmed = dict(state)
    fetch = dict(trimmed.get("fetch") or {})
    fetch.pop("results", None)
    trimmed["fetch"] = fetch
    trimmed.pop("pid", None)
    return trimmed


def _archive_current_state_if_any() -> None:
    """Called once, before a new batch's first _save_state() overwrites
    .scrape_state.json — .scrape_state.json is a singleton (today's whole
    "previous runs" gap: there was no history at all, just whatever the
    last batch left behind), so this is the one hook point that preserves
    it: whatever the previous batch's last-recorded state was (completed,
    errored, or killed mid-run and never updated again) gets appended to
    .scrape_history.json right before it would otherwise be lost."""
    if not SCRAPE_STATE_PATH.exists():
        return
    try:
        prev_state = json.loads(SCRAPE_STATE_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return
    history = _load_history()
    history.append(_trim_state_for_history(prev_state))
    history = history[-MAX_HISTORY:]
    SCRAPE_HISTORY_PATH.write_text(json.dumps(history, indent=2), encoding="utf-8")


def _save_state(state: dict) -> None:
    state["updated_at"] = _now()
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    SCRAPE_STATE_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8")
    SCRAPE_REPORT_PATH.write_text(scrape_report.render_html(state, history=_load_history()), encoding="utf-8")


def _run_chained_step(cmd: list, log_path: Path) -> int:
    """Runs a generation/ingestion step as a real subprocess (not an
    in-process import of eval_harness.py/ingest_extractions.py — both are
    large modules with their own sys.path and secrets-loading side effects
    better kept isolated), writing its stdout/stderr straight into the same
    console log file _ConsoleTee already tees this process's own output
    into, so the dashboard's live console shows generation/ingestion
    progress with no extra plumbing. Returns the subprocess's exit code."""
    with open(log_path, "a", encoding="utf-8") as f:
        proc = subprocess.run(cmd, cwd=str(WIKI_ROOT), stdout=f, stderr=subprocess.STDOUT)
    return proc.returncode


def run(args) -> None:
    _archive_current_state_if_any()

    config = {
        "pmc": args.pmc, "eric": args.eric, "arxiv": args.arxiv,
        "arxiv_snapshot": args.arxiv_snapshot, "out": args.out,
        "model": args.model, "prompt_version": args.prompt_version,
        "max_correction_attempts": args.max_correction_attempts,
    }
    state = {
        "label": args.label,
        "status": "discovering",
        "config": config,
        "discover": {"by_source": {}, "topics_seeded": 0, "done": False},
        "fetch": {"total": 0, "ok": 0, "fail": 0, "done": False, "results": []},
        "pid": os.getpid(),
        "started_at": _now(),
        "finished_at": None,
        "error_detail": None,
    }
    _save_state(state)

    if args.resume:
        # Discovery and fetch already ran for this label: reuse its manifest
        # (fetch_article caches each text), and generate only what has no
        # record yet. Delete a record to have it regenerated.
        print(f"=== scrape batch {args.label!r} resuming from {args.out} ===", flush=True)
    else:
        print(f"=== scrape batch {args.label!r} starting: pmc={args.pmc} eric={args.eric} "
              f"arxiv={args.arxiv} out={args.out} ===", flush=True)

        existing_ids = discover_articles.load_excluded_ids()
        if args.rereview:
            # A settled verdict can rest on a bad fetch: Noetel et al. (2021) was rejected as out of
            # scope on a Word file cached as zip bytes. Naming the id is the explicit choice the
            # append-only manifest asks for; the new review is appended beside the old one.
            existing_ids -= {i.strip().lower() for i in args.rereview}
        print(f"Excluding {len(existing_ids)} already-known article id(s) "
              f"(benchmark manifest + processed-articles registry).", flush=True)

        topics = (discover_articles.topics_from_file(args.topics_file) if args.topics_file
                  else discover_articles.topics_from_wiki())
        state["discover"]["topics_seeded"] = len(topics)
        _save_state(state)

        targets = {}
        if args.pmc > 0:
            targets["pmc"] = args.pmc
        if args.eric > 0:
            targets["eric"] = args.eric

        manifest = []
        if args.queue:
            # A curated list goes before any topic search (scripts/eval/source_lists.py):
            # the next --take entries of the queue that nothing has settled yet.
            failed = set()
            if QUEUE_FAILED.exists():
                failed = {json.loads(l)["id"] for l in QUEUE_FAILED.read_text(encoding="utf-8").splitlines() if l.strip()}
            for qfile in args.queue:
                for line in Path(qfile).read_text(encoding="utf-8").splitlines():
                    if len(manifest) >= args.take:
                        break
                    e = json.loads(line)
                    if e["id"] not in existing_ids and e["id"] not in failed and e["id"] not in {m["id"] for m in manifest}:
                        manifest.append(e)
            state["discover"]["by_source"]["queue"] = {"found": len(manifest), "target": args.take}
            _save_state(state)
            print(f"Took {len(manifest)} entries from {', '.join(args.queue)}.", flush=True)
        if targets:
            manifest += discover_articles.build_manifest(targets, topics, existing_ids | {m["id"] for m in manifest},
                                                          use_cache=not args.refresh_cache)
            for source, target in targets.items():
                entry_source = _SOURCE_KEY_TO_ENTRY_SOURCE[source]
                found = sum(1 for e in manifest if e["source"] == entry_source)
                state["discover"]["by_source"][source] = {"found": found, "target": target}
            _save_state(state)

        if args.arxiv > 0:
            # Always resolved to a local snapshot file — either the explicit
            # --arxiv-snapshot path, or an on-demand kagglehub download/cache
            # hit — never the live API; see discover_articles.resolve_arxiv_snapshot().
            print(f"Resolving arXiv snapshot (explicit path: {args.arxiv_snapshot or '(none — using kagglehub)'})...",
                  flush=True)
            snapshot_path = discover_articles.resolve_arxiv_snapshot(args.arxiv_snapshot)
            print(f"Using arXiv snapshot: {snapshot_path}", flush=True)
            arxiv_entries = discover_articles.build_arxiv_manifest_from_snapshot(
                snapshot_path, topics, args.arxiv,
                existing_ids | {e["id"] for e in manifest},
            )
            manifest.extend(arxiv_entries)
            state["discover"]["by_source"]["arxiv"] = {"found": len(arxiv_entries), "target": args.arxiv}
            _save_state(state)

        state["discover"]["done"] = True
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps({"articles": manifest}, indent=2), encoding="utf-8")
        print(f"Wrote {len(manifest)} candidate(s) to {out_path}.", flush=True)

        state["status"] = "fetching"
        state["fetch"]["total"] = len(manifest)
        _save_state(state)

        for entry in manifest:
            try:
                text = fetch_article.fetch_article_text(entry)
                state["fetch"]["ok"] += 1
                state["fetch"]["results"].append({"id": entry["id"], "ok": True,
                                                   "chars_or_detail": f"{len(text):,} chars"})
                print(f"[OK]   {entry['id']:20s} {len(text):>8,} chars — {entry['title'][:60]}", flush=True)
            except Exception as e:  # noqa: BLE001 - one bad article must not abort the whole batch
                if _proxy_down(e):
                    # Not this article's failure: the sandbox proxy moved (a container restart
                    # changes its port) or is down. Recording it would retire the entry for good,
                    # as 361 Educational Psychology Review articles were on 2026-10-21.
                    print(f"PROXY UNREACHABLE at {entry['id']}: {str(e)[:200]}", flush=True)
                    sys.exit(3)
                state["fetch"]["fail"] += 1
                state["fetch"]["results"].append({"id": entry["id"], "ok": False, "chars_or_detail": str(e)})
                if entry.get("list_key") or args.queue:
                    # A queue entry that cannot be fetched (robots, paywall, a JavaScript page)
                    # is recorded, so the next batch takes the next entry rather than this one.
                    # Screened-queue entries carry no list_key, so until 2026-11-03 a dead one was
                    # taken again by every batch: the ERIC queue ended in batches of 15, 3 and 1
                    # (j-screric-29..31), the last a scanned PDF with no text layer.
                    QUEUE_FAILED.parent.mkdir(parents=True, exist_ok=True)
                    with QUEUE_FAILED.open("a", encoding="utf-8") as fh:
                        fh.write(json.dumps({"id": entry["id"], "error": str(e)[:300]}) + "\n")
                print(f"[FAIL] {entry['id']:20s} {e}", flush=True)
            _save_state(state)

        state["fetch"]["done"] = True
        print(f"=== scrape batch {args.label!r} done: {state['fetch']['ok']}/{state['fetch']['total']} "
              f"fetched successfully ===", flush=True)

    if args.model:
        # --post-only (2026-11-01): a batch whose ingest wrote its pages but stopped before
        # the steps below (j-scrsyn-8: build_wiki_index refused a slug collision at the end of
        # ingest) gets those steps exactly as written here, instead of a hand-kept copy of
        # them that drifts out of date. Generation and ingest are skipped, so no record is
        # regenerated and no manifest entry is written twice.
        if args.post_only:
            print(f"\n=== post-ingest steps only for {args.label!r} ===", flush=True)
        else:
            state["status"] = "generating"
            _save_state(state)
            print(f"\n=== generating with {args.model} (prompt version: "
                  f"{args.prompt_version or 'CURRENT'}) ===", flush=True)
            gen_cmd = [sys.executable, "-u", "scripts/eval_harness.py", "run",
                       "--models", args.model, "--run-id", args.label,
                       "--manifest", args.out, "--max-tokens", "24000",
                       "--judges", "--concurrency", str(args.concurrency),
                       # Quotes and citations are checked inside the correction loop, so a
                       # paraphrased quote is fixed from the article (the retry is shown the
                       # closest passage) rather than dropped at ingest, and a DOI of another
                       # work is caught before anything is written. The GPT judge does not
                       # gate: it cost 1.7x the extraction on batch 7 ($0.0047 vs $0.0027 an
                       # article), which a full ERIC run cannot carry. It spot-checks a 5%
                       # sample instead, and --judge-gate gpt restores gating for a run that
                       # can afford it.
                       "--require-source-quotes", "--ground-truth",
                       "--judge-sample", "0.05", "--judge-sample-with", "gpt",
                       "--max-correction-attempts", str(args.max_correction_attempts)]
            if not args.resume:
                gen_cmd.append("--overwrite")
            if args.prompt_version:
                gen_cmd += ["--prompt-version", args.prompt_version]
            gen_rc = _run_chained_step(gen_cmd, SCRAPE_CONSOLE_LOG_PATH)
            if gen_rc != 0:
                state["status"] = "error"
                state["error_detail"] = f"Generation step exited {gen_rc} — see console log."
                state["finished_at"] = _now()
                _save_state(state)
                print(f"=== scrape batch {args.label!r} stopped: generation failed (exit {gen_rc}) ===", flush=True)
                return

            state["status"] = "ingesting"
            _save_state(state)
            print(f"\n=== ingesting {args.label!r} results into wiki pages ===", flush=True)
            # safe_model_dirname, not the raw slug. eval_harness writes results to
            # eval/runs/<label>/<model with "/" -> "__">/, and ingest_extractions
            # takes that DIRECTORY name. Passing "z-ai/glm-5.3-flash" made it look
            # in eval/runs/<label>/z-ai/glm-5.3-flash — a path that never exists —
            # so every dashboard scrape launched WITH a model got through discover,
            # fetch and generate and then failed at ingest, having paid for the
            # generation. Only a model slug with no "/" in it would have worked,
            # and OpenRouter slugs all have one.
            ingest_cmd = [sys.executable, "-u", "scripts/ingest_extractions.py",
                          "--run-id", args.label,
                          "--model", eval_harness_safe_model_dirname(args.model),
                          "--by", "process:wiki-ingest"]
            ingest_rc = _run_chained_step(ingest_cmd, SCRAPE_CONSOLE_LOG_PATH)
            if ingest_rc != 0:
                state["status"] = "error"
                state["error_detail"] = f"Ingest step exited {ingest_rc} — see console log."
                state["finished_at"] = _now()
                _save_state(state)
                print(f"=== scrape batch {args.label!r} stopped: ingest failed (exit {ingest_rc}) ===", flush=True)
                return

        # --skip-doi here: Crossref resolution is cached, but a batch with
        # many freshly-cited DOIs would still pay full per-DOI latency on
        # its first run. The nightly systemd timer (see
        # deploy/wiki-health-check.service) runs the full check including
        # DOI resolution independent of scraper activity, so nothing here
        # goes unchecked for more than a day.
        # --- Post-ingest passes -------------------------------------------
        # Fresh pages arrive with the citation defects this repo has spent
        # weeks characterising: invented journal metadata, invented subtitles,
        # families of near-identical DOIs, and DOIs belonging to another paper
        # entirely. Leaving those to a manual pass means every batch lands
        # dirty and someone has to remember. They run here.
        #
        # Order is not arbitrary. standardize fills a DOI only where Crossref
        # confirms it resolves to the citation being edited; resolve then
        # judges each page's own title and strips what belongs elsewhere;
        # authorities applies verdicts a human already recorded, which outrank
        # both. Running resolve before standardize leaves wrong DOIs on disk
        # looking verified.
        state["status"] = "validating"
        _save_state(state)
        for label, cmd in (
            ("rebuilding indexes", ["scripts/build_indexes.py"]),
            ("page-type banners", ["scripts/add_type_banner.py", "--apply"]),
            ("page ids for new pages", ["scripts/page_identity.py", "--apply"]),
            # These three were missing, so every batch landed claim pages whose
            # q/i/n existed only in the body: no frontmatter codes, no
            # `> **Evidence** ·` header, and anchors broken by accented author
            # names. Found by health_scorecard.py on 2026-09-24 (144 of 144
            # new claim pages counted as having no coded evidence).
            ("evidence codes into frontmatter", ["scripts/sync_evidence_codes.py", "--apply"]),
            ("evidence header lines", ["scripts/add_evidence_summary.py", "--apply"]),
            ("evidence profiles on citing pages", ["scripts/add_evidence_profile.py", "--apply"]),
            ("repairing dead anchors", ["scripts/fix_dead_anchors.py", "--apply"]),
            ("filling agreed DOIs", ["scripts/standardize_citations.py", "--apply"]),
            ("resolving against Crossref", ["scripts/resolve_citation_metadata.py", "--apply", "--titles"]),
            ("applying human authorities", ["scripts/apply_authorities.py", "--apply"]),
            # Last, because the codes and citations above change what it counts.
            ("state of the evidence", ["scripts/build_evidence_report.py"]),
        ):
            print(f"\n=== {label} ===", flush=True)
            rc = _run_chained_step([sys.executable, "-u", *cmd], SCRAPE_CONSOLE_LOG_PATH)
            if rc != 0:
                print(f"=== {label} exited {rc} — continuing; the verify step below "
                      f"decides whether the tree is safe ===", flush=True)

        # The hard stop. Every data-corruption bug this pipeline has shipped
        # was a citation script matching a DOI instead of a citation and
        # rewriting whatever line the DOI sat on — a frontmatter YAML key, a
        # prose paragraph. All of it passed lint.py, because the results are
        # valid YAML and plausible prose; the damage is a property of the DIFF,
        # so no page-level check can see it. An unattended batch is precisely
        # where that gets committed and forgotten, so this failing marks the
        # whole batch as an error rather than letting it report "completed".
        print(f"\n=== verifying every edit landed on a citation line ===", flush=True)
        verify_rc = _run_chained_step(
            [sys.executable, "-u", "scripts/verify_citation_edits.py"],
            SCRAPE_CONSOLE_LOG_PATH)
        if verify_rc != 0 and args.verified:
            # --verified: a person or agent has read the flagged edits (hand fixes in the tree,
            # a merge's new evidence entry) and found them legitimate. The batch carries on with
            # every step below, as written here; the old hand-kept postverify.sh had drifted and
            # skipped the sort, removal, merges and validity checks added since.
            print("=== flagged edits off citation lines were checked by hand (--verified); "
                  "continuing ===", flush=True)
        elif verify_rc != 0:
            state["status"] = "error"
            state["error_detail"] = (
                "A citation pass edited a line that is not a citation — see the console "
                "log for which. The working tree is left as it is; nothing was reverted. "
                "Inspect those lines before committing anything from this batch.")
            state["finished_at"] = _now()
            _save_state(state)
            print(f"=== scrape batch {args.label!r} STOPPED: edits landed off citation "
                  f"lines (exit {verify_rc}) ===", flush=True)
            return

        # Sort the batch's new claims first, and drop the ones both sort models file as
        # research practice (maintainer rule, 2026-10-16), before the steps below link, merge,
        # code and judge them. Until 2026-10-31 the sort ran near the end and triage removed
        # them by hand: 224, 62 and 53 claims in three synthesis batches, 45% of one batch's
        # new claims, each already linked, coded and judged. The sort near the end stays, for
        # anything a later step writes; it asks only about claims not yet sorted.
        print(f"\n=== sorting new claims ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/sort_claims.py", "--all"],
                          SCRAPE_CONSOLE_LOG_PATH)
        print(f"\n=== removing research-practice claims both sort models agree on ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/remove_research_practice.py", "--apply"],
                          SCRAPE_CONSOLE_LOG_PATH)

        # A new claim with no DOI stands on how its report's study was done, not on who published it
        # (maintainer, 2026-12-24). The batch's reports are judged here; `--failing --new` lists the
        # claims resting only on reports that failed, for remove_pages.py.
        print(f"\n=== judging the reports behind new claims with no DOI ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/report_quality.py", "--new", "--budget", "5"],
                          SCRAPE_CONSOLE_LOG_PATH)

        # After verify, deliberately: these are Related Claims links, not citation edits,
        # and verify_citation_edits.py is right to refuse them. Without this step every
        # batch's claims land as orphans (1,226 of 2,248 claim pages had no link in or
        # out on 2026-09-26). "same" pairs are proposed only; merge_claims.py merges.
        print(f"\n=== linking this batch's new claims to existing ones ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/link_claims.py", "--new", "--apply",
                           "--out", f"eval/runs/claim-links/{args.label}.ndjson"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # The batch's theories, principles, patterns, elements and strategies land
        # unlinked the same way: 718 pages had no link in or out on 2026-09-27.
        # link_pages.py links each to its source's other pages and to neighbours of
        # any kind; a claim it cites changes that page's evidence profile.
        print(f"\n=== linking this batch's other new pages ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/link_pages.py", "--new", "--apply",
                           "--out", f"eval/runs/page-links/{args.label}.ndjson"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # The overnight cleanup of 2026-10-20 did by hand, wiki-wide, what each batch should do
        # for its own pages; these keep it from accruing again. Claims: link the batch's new
        # claims into the concept pages that should cite them (a second model verifies each
        # link), and fold a new claim into an existing one only when two models agree it states
        # the same finding (link_claims labels candidates above; title near-duplicates too).
        # Pages: judge new same-folder title pairs (only pairs no judge has decided are asked),
        # give inline author-year citations their link where the wiki says which work it is,
        # and re-render the study tables, whose members a merge may have just folded.
        new_files = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                                   cwd=WIKI_ROOT, capture_output=True, text=True).stdout.splitlines()
        new_claims = [l[3:-3].split("/", 1)[1] for l in new_files
                      if l.startswith("??") and l[3:].startswith("claims/") and l.endswith(".md")
                      and not l.endswith("/index.md")]
        if new_claims:
            keys = WIKI_ROOT / "eval" / "runs" / "page-links" / f"{args.label}-new-claims.txt"
            keys.parent.mkdir(parents=True, exist_ok=True)
            keys.write_text("\n".join(new_claims) + "\n", encoding="utf-8")
            print(f"\n=== linking the batch's new claims into concept pages ===", flush=True)
            _run_chained_step([sys.executable, "-u", "scripts/link_pages.py", "--orphan-claims",
                               "--only", str(keys), "--verify", "--apply",
                               "--out", f"eval/runs/page-links/orphans-{args.label}.ndjson"],
                              SCRAPE_CONSOLE_LOG_PATH)
        print(f"\n=== merging claims two models judge the same finding ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/judge_claim_merges.py", "--judge", "--titles"],
                          SCRAPE_CONSOLE_LOG_PATH)
        _run_chained_step([sys.executable, "-u", "scripts/judge_claim_merges.py", "--apply"],
                          SCRAPE_CONSOLE_LOG_PATH)
        print(f"\n=== linking inline author-year citations ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/link_inline_citations.py", "--apply"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # The plain-language question pages link claims a merge may have folded: re-point those links.
        _run_chained_step([sys.executable, "-u", "scripts/check_questions.py", "--fix"], SCRAPE_CONSOLE_LOG_PATH)
        print(f"\n=== re-rendering study tables ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/synthesize_claim.py", "--tidy"], SCRAPE_CONSOLE_LOG_PATH)
        for spec in sorted((WIKI_ROOT / "eval" / "synthesis").glob("*.json")):
            if _run_chained_step([sys.executable, "-u", "scripts/synthesize_claim.py", "--apply", str(spec)],
                                 SCRAPE_CONSOLE_LOG_PATH):
                print(f"=== study table {spec.name} did not render: a member was probably merged; "
                      f"edit the spec ===", flush=True)
        # A claim reporting a finding about a learner characteristic (prior knowledge,
        # working memory, ...) links into its learner-variables/ page and back, the join
        # learning-design-spec's learner dimensions reach the research through. Without
        # it 5 of the 12 pages had no inbound link (2026-10-10). About $0.0025 a group of 15.
        print(f"\n=== linking new claims to learner variables ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/link_learner_variables.py", "--new", "--apply",
                           "--out", f"eval/runs/learner-links/{args.label}.ndjson"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # Principles and patterns are no longer written as pages by ingest: each is a
        # candidate in eval/candidates/ (candidates_lib.py). Settle them now that the
        # batch's claims exist: a candidate restating a canonical page attaches its
        # claims there, a design for one setting goes to designs/, and a new general
        # idea waits for a second source. About $0.001 a candidate. Promoted clusters
        # and pages whose attached claims test their model are reported, for an agent.
        print(f"\n=== settling principle and pattern candidates ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/settle_candidates.py", "--apply"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # The design pages settling just wrote: each is linked to the patterns it uses, both ways,
        # where two models agree (2026-12-15: 18 of 6,889 designs linked a pattern, which left
        # the graph no route from a pattern to the courses that run it). About $0.001 a design.
        print(f"\n=== linking new designs to the patterns they use ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/link_design_patterns.py", "--new"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # ...and given a `## Sequence` of phases, each naming the element it uses where two
        # models agree (2026-12-15: 27 of 6,889 designs linked any element). About $0.003 a design.
        print(f"\n=== writing new designs' element sequences ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/sequence_designs.py", "--new"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # After settling, which writes the design and product pages a batch adds: run before
        # it, the pairs those pages form were left for triage (j-screric-1 to -3).
        print(f"\n=== judging new near-duplicate pages ===", flush=True)
        for kind in okf_lib.CONTENT_FOLDERS:
            if kind != "claims":
                _run_chained_step([sys.executable, "-u", "scripts/judge_duplicates.py", "--type", kind, "--apply"],
                                  SCRAPE_CONSOLE_LOG_PATH)
        # Evidence kind and rigour for the batch's new entries (evidence-scales.json),
        # judged against the article the entry came from. After verify, like the
        # links: it edits codes lines, which verify_citation_edits.py would refuse.
        # About $0.0006 an entry; the budget stops a runaway, not a normal batch.
        print(f"\n=== coding evidence kind and rigour for new entries ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/code_kind_rigour.py", "--code", "--apply",
                           "--new", "--budget", "8", "--concurrency", "16"], SCRAPE_CONSOLE_LOG_PATH)
        # The dimensions each new entry reports (learners, goal, conditions, the
        # contrast, outcome, direction, design; evidence-dimensions.json), coded
        # from the same article as cells, then each new contrast named. A separate
        # call, not the extraction prompt: asking GLM for structure in the same call
        # cost it most of its passes. Writes no page; render_evidence_map.py reads
        # eval/runs/evidence-axes/cells/ (evidence_cells.py). About $0.0025 an entry.
        print(f"\n=== coding the dimensions of new evidence entries ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/code_evidence_axes.py", "--new", "--code",
                           "--budget", "12", "--workers", "16"], SCRAPE_CONSOLE_LOG_PATH)
        _run_chained_step([sys.executable, "-u", "scripts/code_evidence_axes.py", "--contrasts"],
                          SCRAPE_CONSOLE_LOG_PATH)
        for step in (["scripts/sync_evidence_codes.py", "--apply"],
                     ["scripts/add_evidence_summary.py", "--apply"]):
            _run_chained_step([sys.executable, "-u", *step], SCRAPE_CONSOLE_LOG_PATH)
        _run_chained_step([sys.executable, "-u", "scripts/add_evidence_profile.py", "--apply"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # Which of a new meta-analysis's printed effects are its main results, for pooled-estimates.md.
        print(f"\n=== labelling new pooled estimates ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/build_pooled_estimates.py", "--code", "--budget", "3"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # A page this batch edited can leave its contract view quoting a passage or a marker it no longer
        # has (eval/contracts/, issue #715): re-draft those, or remove one that cannot be, so CI stays green.
        _run_chained_step([sys.executable, "-u", "scripts/draft_contracts.py", "--stale", "--budget", "2"],
                          SCRAPE_CONSOLE_LOG_PATH)
        _run_chained_step([sys.executable, "-u", "scripts/build_indexes.py"], SCRAPE_CONSOLE_LOG_PATH)

        # The judge the batch no longer gates on is spent here, on every claim three or
        # more design pages cite (eval/load-bearing/README.md), not only the top 200: a
        # batch's new pages can make a claim load-bearing far down the ranking. Only entries
        # whose page or source text changed are judged, so this costs cents. It writes to no
        # page and cannot fail the batch: its failures are for a person.
        # The budgets are ceilings against a runaway, not a cap on coverage: a step that stops at
        # one leaves the rest of the batch's entries unread, and --new never returns to them once
        # the pages are committed (2026-12-23: the study-validity judge was stopping at $1).
        print(f"\n=== judging the most-cited claims' evidence ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/check_load_bearing.py",
                           "--top", "5000", "--min-designs", "3", "--budget", "8",
                           "--concurrency", "16"], SCRAPE_CONSOLE_LOG_PATH)
        _run_chained_step([sys.executable, "-u", "scripts/check_load_bearing.py", "--report"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # Can the batch's sources be believed, and do its causal claims rest on studies
        # that measure what the claims say (check_source_validity.py,
        # judge_study_validity.py; added 2026-10-25 after a primary study with an eta
        # squared of 1.374 and invented ChatGPT references was found behind ten claims).
        # Neither edits a page; an undecided finding stops the run through the health
        # report below, for a person or agent to read.
        print(f"\n=== source validity: statistics, references, retractions ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/check_source_validity.py",
                           "--stats", "--refs", "--retractions", "--new"], SCRAPE_CONSOLE_LOG_PATH)
        _run_chained_step([sys.executable, "-u", "scripts/check_source_validity.py", "--report"],
                          SCRAPE_CONSOLE_LOG_PATH)
        print(f"\n=== study validity of the batch's causal claims ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/judge_study_validity.py", "--new",
                           "--budget", "12", "--concurrency", "16"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # Limits both judges agree on (no comparison group, a bundled intervention, students
        # analysed where classes were assigned) are stated on the claim; a claim whose outcome
        # or design the page itself misstates stays open for a person or agent.
        _run_chained_step([sys.executable, "-u", "scripts/judge_study_validity.py", "--annotate", "--apply"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # Claims whose every causal study measured one group before and after are reworded
        # to what was observed (retitle_causal_prepost.py; asked for by the maintainer
        # 2026-11-04, after most load-bearing failures on PubMed batches turned out to be
        # causal titles on uncontrolled designs). A second model checks each rewording and
        # only an accepted, validated one is written; self-report wording needs the coded
        # evidence cells to agree. Link text on citing pages follows. After the study-validity
        # judge, whose verdicts it reads; the indexes are rebuilt by the steps below.
        print(f"\n=== rewording causal titles on pre-post claims ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/retitle_causal_prepost.py",
                           "--apply", "--new", "--budget", "4", "--concurrency", "16"], SCRAPE_CONSOLE_LOG_PATH)
        # Sort the batch's new claims by how a design decision could depend on them
        # (sort_claims.py --all asks only about claims not yet sorted). Nothing here did
        # until 2026-10-30, when 9,862 claims were found unsorted: the research-practice
        # rule never reached them, and add_currency.py below reads the sort for its
        # recheck years. Research-practice claims are removed earlier, right after the
        # first sort; this pass only sorts what a later step wrote.
        print(f"\n=== sorting claims written since the first sort ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/sort_claims.py", "--all"],
                          SCRAPE_CONSOLE_LOG_PATH)
        # How current each claim is: its newest study, when the judge just above last
        # found its entries faithful to their sources, and a recheck year for the kinds
        # that age quickly (add_currency.py). After the judge, so its verdicts land on the
        # pages; then the indexes again, because wiki-index.json carries the three fields.
        print(f"\n=== claim currency ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/add_currency.py", "--apply"],
                          SCRAPE_CONSOLE_LOG_PATH)
        _run_chained_step([sys.executable, "-u", "scripts/build_indexes.py"], SCRAPE_CONSOLE_LOG_PATH)

        print(f"\n=== lint ===", flush=True)
        lint_rc = _run_chained_step([sys.executable, "-u", "scripts/lint.py"],
                                     SCRAPE_CONSOLE_LOG_PATH)
        if lint_rc != 0:
            print(f"=== lint flagged issues (exit {lint_rc}) — see console log; not "
                  f"treated as a batch failure ===", flush=True)

        print(f"\n=== claim citations with no evidence marker ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/check_evidence_markers.py"],
                          SCRAPE_CONSOLE_LOG_PATH)

        print(f"\n=== citation conflicts after this batch ===", flush=True)
        _run_chained_step([sys.executable, "-u", "scripts/check_citations.py"],
                          SCRAPE_CONSOLE_LOG_PATH)

        print(f"\n=== health check on {args.label!r}'s new pages ===", flush=True)
        health_cmd = [sys.executable, "-u", "scripts/wiki_health_check.py", "--skip-doi"]
        health_rc = _run_chained_step(health_cmd, SCRAPE_CONSOLE_LOG_PATH)
        if health_rc != 0:
            print(f"=== health check flagged issues (exit {health_rc}) — see console log; "
                  f"not treated as a batch failure ===", flush=True)

    state["status"] = "completed"
    state["finished_at"] = _now()
    _save_state(state)
    print(f"=== scrape batch {args.label!r} fully complete "
          f"({'discover+fetch+generate+ingest+validate' if args.model else 'discover+fetch'} "
          f"done) ===", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pmc", type=int, default=discover_articles.DEFAULT_TARGETS["pmc"])
    parser.add_argument("--eric", type=int, default=discover_articles.DEFAULT_TARGETS["eric"])
    parser.add_argument("--arxiv", type=int, default=discover_articles.DEFAULT_TARGETS["arxiv"])
    parser.add_argument("--arxiv-snapshot", default=None)
    parser.add_argument("--topics-file", default=None,
                        help="search these topics (one per line) instead of the wiki's own theory/principle titles")
    parser.add_argument("--out", default=str(discover_articles.EVAL_ROOT / "corpus" / "manifest_bulk.json"))
    parser.add_argument("--label", default=None)
    parser.add_argument("--model", default=None,
                         help="OpenRouter model slug — if given, chains generation (--judges none, "
                              "--max-tokens 24000, --overwrite) and then ingest_extractions.py "
                              "straight after a successful discover+fetch, all under this same batch's "
                              "label as the run-id. Omit to keep this a discover+fetch-only batch, "
                              "same as before this option existed.")
    parser.add_argument("--prompt-version", default=None,
                         help="Only meaningful with --model. Omit to use whatever CURRENT is at run time.")
    parser.add_argument("--max-correction-attempts", type=int, default=2,
                         help="Only meaningful with --model. eval_harness.py's own default is 0 — "
                              "deliberately, since run/optimize/auto-optimize measure a model's FIRST-attempt "
                              "quality for benchmark purposes. A real ingest batch has no such purity to "
                              "protect; the goal is just the best final wiki content, so this defaults to 2 "
                              "here instead — a validator failure gets shown back to the model for a bounded "
                              "number of fix-it attempts before the article is given up on. Pass 0 to opt "
                              "back into single-shot behavior.")
    parser.add_argument("--rereview", nargs="+", metavar="ID", default=[],
                         help="Let these already-settled source ids through again (a verdict resting "
                              "on a fetch that has since been fixed).")
    parser.add_argument("--refresh-cache", action="store_true",
                         help="Ignore eval/corpus/.discovery_cache.json's cached PMC/ERIC search results "
                              "and re-query live instead — needed to actually exercise a change to "
                              "search_pmc()/search_eric() (e.g. a new filter), since a cache hit skips "
                              "calling them at all. Off by default so repeat batches stay fast/cheap.")
    parser.add_argument("--concurrency", type=int, default=6,
                         help="Articles generated in parallel. The harness default is 1, and with GLM's "
                              "providers taking 4-8 minutes per article a 78-article batch then takes "
                              "most of a day.")
    parser.add_argument("--queue", nargs="+", default=None,
                        help="one or more queue files from scripts/eval/source_lists.py; the batch takes its "
                             "first --take unsettled entries before any --pmc/--eric/--arxiv discovery")
    parser.add_argument("--take", type=int, default=50, help="how many queue entries a batch takes")
    parser.add_argument("--resume", action="store_true",
                         help="Skip discover and fetch, reuse the manifest at --out, and generate only "
                              "articles with no record under this --label; then ingest and validate as "
                              "usual. For a batch stopped after fetch, or one whose bad records were "
                              "deleted to be regenerated.")
    parser.add_argument("--post-only", action="store_true",
                         help="Run only the steps after ingest, for a batch whose ingest wrote its pages "
                              "and stopped (needs --label and --model; implies --resume). The batch's "
                              "new pages must be untracked, as the --new steps find them in the tree.")
    parser.add_argument("--verified", action="store_true",
                         help="The edits verify_citation_edits.py flags have been read and found legitimate: "
                              "continue past that gate instead of stopping (with --post-only, to finish a "
                              "batch that stopped there).")
    args = parser.parse_args()
    if args.post_only:
        args.resume = True
    if args.resume and not (args.label and args.model):
        parser.error("--resume needs the --label and --model of the batch being resumed")
    if not args.label:
        args.label = f"scrape-{int(time.time())}"

    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    console_log_file = open(SCRAPE_CONSOLE_LOG_PATH, "w", encoding="utf-8")
    orig_stdout, orig_stderr = sys.stdout, sys.stderr
    sys.stdout = _ConsoleTee(orig_stdout, console_log_file)
    sys.stderr = _ConsoleTee(orig_stderr, console_log_file)
    try:
        run(args)
    except Exception as e:
        state = {}
        if SCRAPE_STATE_PATH.exists():
            try:
                state = json.loads(SCRAPE_STATE_PATH.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                state = {}
        state["status"] = "error"
        state["error_detail"] = f"{type(e).__name__}: {e}"
        state["finished_at"] = _now()
        _save_state(state)
        raise
    finally:
        sys.stdout, sys.stderr = orig_stdout, orig_stderr
        console_log_file.close()


if __name__ == "__main__":
    main()
