#!/usr/bin/env python3
"""Draft a contract view (eval/contracts/<id>.yaml) for each converted principle and pattern page.

The three pilot fixtures (worked examples, mastery learning, formative assessment) were written by hand from
their pages. This drafts the rest with a model, from the page alone, and keeps a draft only when it passes
every check the pilots pass (`gate()`) and a second model finds every item faithful to the passage it quotes
(`verify()`): contract_view.validate against the live page (every quotation on the
page under its heading, controlled values, every cited claim cited on this page with that marker under that
heading, causal contrasts resting on causal evidence, every guard able to fail and to succeed), at least three
briefs including `withheld-brief`, a next observation on every action, and every brief's expected decisions
equal to what contract_view.decide returns. A failing draft goes back to the model with the errors, up to
--rounds times; one that still fails is written nowhere and listed in eval/contracts/drafting.ndjson.

A drafted contract is a projection of its page, `review.status: unreviewed`, with `drafted_by` naming the model.
Its briefs are invented test cases. Nothing is written to any page or its frontmatter.

    python3 scripts/draft_contracts.py --pages pattern/spaced-learning            # one page
    python3 scripts/draft_contracts.py --all --workers 8 --budget 60              # every converted page
    python3 scripts/draft_contracts.py --all --check                              # what would be drafted
    python3 scripts/draft_contracts.py --stale --budget 2                         # in every batch
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import os
import re
import sys
import threading
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent))
import contract_view as CV  # noqa: E402

ROOT = CV.WIKI_ROOT
LOG = CV.CONTRACTS / "drafting.ndjson"
PILOTS = ("worked-examples", "mastery-learning", "formative-assessment")
SYSTEM = ("You write contract views for a learning-design wiki: typed, read-only projections of one page for agent "
          "reasoning. Every slot, action, constraint and diagnosis quotes the page exactly. You never invent "
          "evidence, citations, doses or thresholds the page does not state. Reply with one YAML document only.")


def converted_pages() -> list:
    out = []
    for kind, folder in (("principle", "principles"), ("pattern", "patterns")):
        for p in sorted((ROOT / folder).glob("*.md")):
            if p.stem != "index" and re.search(r"^## Fitting the design to a situation", p.read_text(encoding="utf-8"), re.M):
                out.append(f"{kind}/{p.stem}")
    return out


def contract_id(view: str) -> str:
    kind, slug = view.split("/", 1)
    # the pilots are patterns and keep their names; a principle that shares a pattern's slug is told apart
    return slug if kind == "pattern" else f"principle--{slug}"


def vocabulary() -> str:
    dims = json.loads((ROOT / "evidence-dimensions.json").read_text(encoding="utf-8"))["dimensions"]
    lines = []
    for d in dims:
        for f, vals in (d.get("fields") or {}).items():
            if isinstance(vals, dict):
                lines.append(f"{d['id']}.{f}: {', '.join(vals)}")
            else:
                lines.append(f"{d['id']}.{f}: (no controlled values: a slot on it must say local: true)")
    return "\n".join(lines)


def cited_claims(text: str) -> str:
    secs = CV.sections(text)
    rows = []
    for head, body in secs.items():
        for slug, marker in re.findall(r"\(\.\./claims/([^)\s]+)\.md\)\s*\[([+~\-][SMW])\]", body):
            kinds = sorted(CV.claim_kinds(slug, ROOT)) or ["uncoded"]
            rows.append(f"- {slug} [{marker}] under {head!r}; evidence kinds: {', '.join(kinds)}")
    return "\n".join(dict.fromkeys(rows)) or "(none)"


PROMPT = """Write the contract view for the wiki page below, in exactly the format of the example contracts.

THE FORMAT (from eval/contracts/README.md):
{readme}

VALIDATION RULES the draft must pass:
- Every `source` is {{anchor: <a heading on THIS page, its text without the #s>, quote: <words copied exactly from
  under that heading, a short phrase or sentence>}}, or {{state: unfilled|assumption|not-elicited, note: ...}}.
- Slot `dimension` and `field` come from the vocabulary below. Use the controlled values as the domain when the
  page's distinction is one of them; otherwise give the slot `local: true` and name the values (a local decision
  parameter the projection names). Every domain has at least two values.
- An action has `status: evidence-supported` only when the page cites a claim for it; `evidence` then lists claims
  from CLAIMS CITED ON THIS PAGE with exactly that marker and that heading as `anchor`. `contrast: causal` only when
  the claim's evidence kinds include causal or quant-synthesis; otherwise `descriptive`. A claim with a ~ or -
  marker needs the action to have a guard. Branches the page labels untested, proposed or a default are `status:
  untested` with no evidence. Every action has a `guard`, a `source` and a `next_observation`.
- Every guard must be able both to fail and to succeed over its slots' domains.
- Exits: kinds from continue, met_local_criterion, alternate_route, time_or_attempt_limit, decline, unknown. Only a
  met_local_criterion exit may say asserts_criterion: true. If the page describes a loop with no stop rule, write
  `loop: {{nontermination_possible: true, note: ...}}`; if it states a limit, name it as the budget slot.
- Each diagnosis names at least two rivals and quotes the page.
- `gaps:` lists what the page leaves unstated (a dose, a threshold, a stop rule) rather than inventing it.
- Briefs: at least three, ids including `full-brief`, an opposing brief, and `withheld-brief` (values: {{}}). Each
  label begins "Invented" and says it is a test case. `expect` gives each action's decision category, one of
  refuse, excluded, elicit, untested-default, extrapolated, evidence-supported-in-scope, as the semantics define:
  a guard false -> excluded; a guard unknown (a slot it reads is missing) -> elicit; eligible and status untested
  -> untested-default; eligible, evidence-supported, and every evidence scope predicate true for the brief ->
  evidence-supported-in-scope; eligible but no evidence scope covers the brief -> extrapolated.
- Issue #717 fields, as in the examples. Give every slot a `premise`: constraint (a hard normative or feasibility
  condition), context (an empirical or contextual premise), observation (something observed of the learner) or
  choice (a local designer or learner choice). Give every action `roles` from instructional, informational,
  evidential. Where an action reads a response, add `observation: {{reads: [slots], when: before|during|after,
  reactive: true|false, source: ...}}`, reactive true for a retrieval attempt or another read that changes later
  performance. Mark `history_dependent: true` on a branch that depends on the learner's earlier responses. Where
  the page states why a loop stops, list `loop.stops` with kinds no-decision-change, sufficient-evidence,
  budget-or-consent or advance-with-gap, each quoting the page; never invent one. Where the page names what a
  criterion is checked against, add `criterion: {{match: [fields], source: ...}}`.
- Do not write `revision`, `review` or `drafted_by`; they are added for you. Write `contract: {cid}`, `view: {view}`,
  and `role: {role}`.

VOCABULARY (evidence-dimensions.json, dimension.field: values):
{vocab}

CLAIMS CITED ON THIS PAGE (slug [marker] under heading; evidence kinds):
{claims}

EXAMPLE CONTRACT 1:
{ex1}

EXAMPLE CONTRACT 2:
{ex2}

THE PAGE ({view}):
{page}
"""


def gate(c: dict) -> list:
    """Every check a committed fixture must pass (the pilots' tests), as a list of errors."""
    errs, _ = CV.validate(c)
    if errs:
        return errs
    acts = c.get("actions") or {}
    if not acts:
        errs.append("no actions")
    for aid, a in acts.items():
        if not (isinstance(a.get("source"), dict) and a["source"].get("quote")):
            errs.append(f"actions.{aid}: an action must quote the page that proposes it; drop it if the page does not")
        if not a.get("next_observation"):
            errs.append(f"actions.{aid}: names no next_observation")
        if a.get("status") == "evidence-supported" and not a.get("evidence"):
            errs.append(f"actions.{aid}: evidence-supported with no evidence; make it untested or cite the claim")
    ids = [b.get("id") for b in c.get("briefs") or []]
    if len(ids) < 3 or "withheld-brief" not in ids:
        errs.append("needs at least three briefs, one of them withheld-brief")
    for b in c.get("briefs") or []:
        try:
            got = {k: v["category"] for k, v in CV.decide(c, b)["actions"].items()}
        except Exception as e:  # noqa: BLE001
            errs.append(f"briefs.{b.get('id')}: decide failed: {e}")
            continue
        for k, want in (b.get("expect") or {}).items():
            if k not in got:
                errs.append(f"briefs.{b.get('id')}.expect: no action {k!r}")
            elif got[k] != want:
                errs.append(f"briefs.{b.get('id')}.expect.{k}: you expected {want}, the semantics give {got[k]} "
                            f"(fix the expectation or the contract, whichever misreads the page)")
        if not b.get("expect"):
            errs.append(f"briefs.{b.get('id')}: no expect")
    return errs


VERIFY = """Below is a page from a learning-design wiki and a contract view drafted from it. Each item of the
contract (a slot with its domain, an action with its guard, a constraint, a diagnosis) quotes the page as its
source. Check each item against its quote and the page: does the quoted passage actually say what the item
asserts (that this is a variable the page asks about with these values; that this action is taken under this
guard; that these are rival explanations)? A quote that is on the page but about something else does not support
the item. Do not judge the evidence or the pedagogy, only faithfulness to the page.

Reply as JSON: {{"unsupported": [{{"item": "<slots.x | actions.y | constraints.z | diagnoses[i]>", "why": "<one
sentence>"}}]}}, an empty list when every item is faithful.

CONTRACT:
{contract}

PAGE:
{page}"""


def verify(c: dict, page: str, model: str, key: str) -> tuple:
    """(problems, cost): items a second model finds unsupported by their quotes."""
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    body = {k: c.get(k) for k in ("slots", "constraints", "actions", "diagnoses") if c.get(k)}
    # an item that says it is an assumption or unfilled quotes nothing, so there is nothing to check it against
    for k in ("slots", "constraints"):
        body[k] = {n: v for n, v in (body.get(k) or {}).items()
                   if not (isinstance(v, dict) and isinstance(v.get("source"), dict) and "state" in v["source"])}
    gen = oc.generate(model, "You check a derived document for faithfulness to its source. Reply with JSON only.",
                      VERIFY.format(contract=yaml.safe_dump(body, sort_keys=False, allow_unicode=True, width=120),
                                    page=page[:60000]), key, max_tokens=3000, temperature=0)
    d = extract_json(gen.raw_text) or {}
    probs = [f"{x.get('item')}: a second reader found the quote does not support it: {x.get('why')} Quote a "
             f"passage that does say it; if the page never does, give the item `source: {{state: assumption, note: "
             f"...}}` (or unfilled / not-elicited) and say so, or drop the item"
             for x in d.get("unsupported") or [] if isinstance(x, dict)]
    return probs, gen.cost_usd or 0


def parse(raw: str) -> dict | None:
    m = re.search(r"```(?:yaml)?\s*\n(.*?)```", raw, re.S)
    text = m.group(1) if m else raw
    try:
        d = yaml.safe_load(text)
    except yaml.YAMLError:
        return None
    return d if isinstance(d, dict) else None


def draft(view: str, model: str, key: str, rounds: int, examples: tuple, readme: str, vocab: str,
          checker: str | None = None) -> dict:
    from scripts.eval import openrouter_client as oc
    path = CV.page_path(view)
    text = CV.simulator_line_lib.strip(path.read_text(encoding="utf-8"))  # a model's prediction is not a source
    cid = contract_id(view)
    role = "principle" if view.startswith("principle/") else "operation"
    prompt = PROMPT.format(readme=readme, vocab=vocab, claims=cited_claims(text), ex1=examples[0], ex2=examples[1],
                           page=text[:60000], cid=cid, view=view, role=role)
    convo, cost, errs, c = prompt, 0.0, ["no reply"], None
    for rnd in range(1, rounds + 1):
        gen = oc.generate(model, SYSTEM, convo, key, max_tokens=12000, temperature=0.2, json_mode=False)
        cost += gen.cost_usd or 0
        c = parse(gen.raw_text)
        if os.environ.get("DRAFT_RAW_DIR"):
            Path(os.environ["DRAFT_RAW_DIR"], f"{cid}.r{rnd}.txt").write_text(gen.raw_text or "", encoding="utf-8")
        if c is not None:
            for a in (c.get("actions") or {}).values():
                for ev in (a or {}).get("evidence") or []:
                    if isinstance(ev, dict) and isinstance(ev.get("marker"), str):
                        ev["marker"] = ev["marker"].strip().strip("[]").strip()   # "[+M]" is the page's spelling
        if c is None:
            errs = ["the reply was not one YAML mapping"]
        else:
            c.update({"contract": cid, "view": view, "role": c.get("role") or role,
                      "revision": CV.revision(path),
                      "review": {"status": "unreviewed", "by": None, "at": None,
                                 "note": "Drafted by a model from the page and checked mechanically against it; "
                                         "no person has read it."},
                      "drafted_by": {"model": model, "checked_by": checker, "at": datetime.date.today().isoformat(),
                                     "tool": "scripts/draft_contracts.py"}})
            try:
                errs = gate(c)
            except Exception as e:  # noqa: BLE001 — a malformed draft is an error to send back, not a crash
                errs = [f"the contract's structure is malformed ({type(e).__name__}: {e}); follow the examples' shapes"]
            if not errs and checker:
                errs, vcost = verify(c, text, checker, key)
                cost += vcost
        if not errs:
            return {"view": view, "contract": cid, "ok": True, "rounds": rnd, "cost_usd": round(cost, 4), "doc": c}
        convo = (prompt + "\n\nYOUR PREVIOUS DRAFT:\n" + (gen.raw_text[:20000]) +
                 "\n\nIt failed these checks. Return the whole corrected YAML:\n- " + "\n- ".join(errs[:40]))
    return {"view": view, "contract": cid, "ok": False, "rounds": rounds, "cost_usd": round(cost, 4), "errors": errs[:20]}


HEADER = ("# Contract view of {path} (issue #715). A read-only projection, not a source of truth: the page is\n"
          "# canonical. Drafted by a model from the page and kept only because it passed scripts/contract_view.py's\n"
          "# checks against the live page and the fixture tests, and a second model found each item faithful to\n"
          "# its quotation; no person has read it. `local: true` marks local\n"
          "# decision parameters this projection names. Briefs are invented test cases, not learners or evidence.\n")


def write(res: dict) -> None:
    c = res["doc"]
    order = ["contract", "view", "role", "revision", "review", "drafted_by", "slots", "entry", "constraints",
             "actions", "exits", "loop", "diagnoses", "gaps", "briefs"]
    doc = {k: c[k] for k in order if k in c} | {k: v for k, v in c.items() if k not in order}
    body = yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=120)
    (CV.CONTRACTS / f"{res['contract']}.yaml").write_text(
        HEADER.format(path=CV.page_path(c["view"]).relative_to(ROOT)) + body, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pages", nargs="+", help="views like pattern/spaced-learning or principle/feedback")
    g.add_argument("--all", action="store_true", help="every converted principle and pattern page")
    g.add_argument("--stale", action="store_true",
                   help="re-draft every drafted contract that no longer validates against its page (run in every "
                        "batch); one whose re-draft fails is removed, since it no longer matches its page")
    ap.add_argument("--model", default="openai/gpt-5.6-luna")
    ap.add_argument("--checker", default="google/gemini-3.7-flash",
                    help="second model that checks each item against its quote; 'none' to skip")
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--budget", type=float, default=5.0)
    ap.add_argument("--redo", action="store_true", help="draft pages that already have a contract (never a pilot)")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    have = set(CV.all_ids())
    if a.stale:
        views = []
        for cid in sorted(have - set(PILOTS)):
            c = CV.load(cid)
            try:
                stale = bool(gate(c))
            except Exception:  # noqa: BLE001
                stale = True
            if stale:
                views.append(c["view"])
        a.redo = True
    else:
        views = a.pages or converted_pages()
    todo = [v for v in views if contract_id(v) not in PILOTS and (a.redo or contract_id(v) not in have)]
    print(f"{len(views)} pages; {len(todo)} to draft")
    if a.check or not todo:
        return
    readme = (CV.CONTRACTS / "README.md").read_text(encoding="utf-8").split("## What the pilot found")[0]
    examples = tuple((CV.CONTRACTS / f"{x}.yaml").read_text(encoding="utf-8") for x in ("mastery-learning", "formative-assessment"))
    vocab, key = vocabulary(), os.environ["OPENROUTER_API_KEY"]
    spent, lock, ok = 0.0, threading.Lock(), 0
    with concurrent.futures.ThreadPoolExecutor(a.workers) as ex:
        checker = None if a.checker == "none" else a.checker
        futs = {ex.submit(draft, v, a.model, key, a.rounds, examples, readme, vocab, checker): v for v in todo}
        for f in concurrent.futures.as_completed(futs):
            try:
                res = f.result()
            except Exception as e:  # noqa: BLE001
                res = {"view": futs[f], "ok": False, "errors": [str(e)[:300]], "cost_usd": 0}
            with lock:
                spent += res.get("cost_usd") or 0
                if res["ok"]:
                    write(res)
                    ok += 1
                elif a.stale and (CV.CONTRACTS / f"{res.get('contract') or contract_id(res['view'])}.yaml").exists():
                    (CV.CONTRACTS / f"{res.get('contract') or contract_id(res['view'])}.yaml").unlink()
                    res["removed"] = "stale contract whose re-draft failed"
                rec = {k: v for k, v in res.items() if k != "doc"} | {"model": a.model, "checker": a.checker,
                                                                       "at": datetime.date.today().isoformat()}
                with LOG.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                print(f"{'ok  ' if res['ok'] else 'FAIL'} {res['view']} rounds={res.get('rounds')} ${spent:.2f}", flush=True)
                if spent > a.budget:
                    print(f"budget ${a.budget} reached")
                    ex.shutdown(cancel_futures=True)
                    break
    print(f"drafted {ok} of {len(todo)}; ${spent:.2f}")


if __name__ == "__main__":
    main()
