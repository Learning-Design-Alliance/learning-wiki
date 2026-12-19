#!/usr/bin/env python3
"""
contract_view.py — a read-only contract view of a principle, pattern or operation page (issue #715).

A contract is a hand-written, reviewed PROJECTION of one wiki page for agent reasoning, kept in
eval/contracts/<id>.yaml. It is not a second source of truth: the page stays canonical, nothing here is
written into frontmatter, and every filled slot points at a heading and an exact quotation on the page
(or says it is unfilled, an assumption or not yet elicited). The interface follows the issue:

- slots: the parts of a partial design brief, each named by a dimension and field of
  evidence-dimensions.json (a page's six affordances), with a finite domain of values. A value a page
  does not name is marked `local: true`, an invented local decision parameter, never a wiki value.
- actions: candidate activities, each with an entry guard (a predicate over slots), a status
  (`evidence-supported` or `untested`, as the page labels it), evidence references (a claim the page
  cites in the named section, with its marker and a scope predicate) and the next observation.
- exits: workflow outcomes. Only `met_local_criterion` may assert the criterion; a limit, decline,
  alternate route or unknown exit never does. A loop states its stop rule or says it may not stop.
- entry: the predicate a step's input must satisfy, for composition.
- diagnoses: rival explanations of one observation and the observation that discriminates them, or
  none, in which case the view reports non-identification rather than a diagnosis.

A brief fills some slots, possibly with a set of values. A guard is evaluated over every admissible
completion of the brief: true if it holds for all, false if for none, unknown if for some, and
inconsistent if there is no admissible completion (a value outside the domain, or assumptions that
exclude every value). Unknown is never replaced with a typical value.

    python3 scripts/contract_view.py --check                    # validate every fixture against the pages
    python3 scripts/contract_view.py --decide worked-examples full-brief
    python3 scripts/contract_view.py --compose worked-examples:met_local_criterion mastery-learning

Eligibility does not establish benefit, an in-scope evidence reference does not establish that a policy
is optimal, and passing a local criterion does not establish mastery; the decision record keeps the three
apart. Tests: scripts/test_contract_view.py.
"""
import argparse
import itertools
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

WIKI_ROOT = Path(__file__).resolve().parent.parent
CONTRACTS = WIKI_ROOT / "eval" / "contracts"
FOLDER = {"principle": "principles", "pattern": "patterns", "element": "elements", "strategy": "strategies",
          "design": "designs", "product": "products", "theory": "theories", "claim": "claims"}
ROLES = {"theory", "principle", "operation", "design", "programme"}
STATUSES = {"evidence-supported", "untested"}
EXIT_KINDS = {"continue", "met_local_criterion", "alternate_route", "time_or_attempt_limit", "decline", "unknown"}
SOURCE_STATES = {"unfilled", "assumption", "not-elicited"}
CAUSAL_KINDS = {"causal", "quant-synthesis"}
MARKER = re.compile(r"^[+~\-][SMW]$")


# ---------------------------------------------------------------- pages and quotes

def norm(text: str) -> str:
    """Compare quotations on what a reader sees: link targets, emphasis and spacing removed."""
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"[\[\]*`_]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def page_path(view: str, root: Path = WIKI_ROOT) -> Path:
    kind, slug = view.split("/", 1)
    if kind not in FOLDER:
        raise ValueError(f"{view}: unknown kind {kind!r}")
    return root / FOLDER[kind] / f"{slug}.md"


def sections(text: str) -> dict:
    """{heading text: section body} for every ## and ### heading, comments removed (a link inside an
    HTML comment counts for nothing)."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    out, cur, buf = {}, None, []
    for line in text.split("\n"):
        m = re.match(r"^#{2,3} (.+?)\s*$", line)
        if m:
            if cur is not None:
                out.setdefault(cur, "\n".join(buf))
            cur, buf = m.group(1), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out.setdefault(cur, "\n".join(buf))
    return out


def revision(path: Path) -> str:
    return subprocess.run(["git", "hash-object", str(path)], capture_output=True, text=True,
                          cwd=WIKI_ROOT).stdout.strip()


# ---------------------------------------------------------------- typed source references

def parse_ref(ref: str) -> dict:
    """'pattern/worked-examples#Sequence and conditional policy' -> {kind, slug, anchor}."""
    m = re.match(r"^([a-z-]+)/([^#\s]+)(?:#(.+))?$", ref)
    if not m or m.group(1) not in FOLDER:
        raise ValueError(f"not a typed source reference: {ref!r}")
    return {"kind": m.group(1), "slug": m.group(2), "anchor": m.group(3)}


def format_ref(ref: dict) -> str:
    return f"{ref['kind']}/{ref['slug']}" + (f"#{ref['anchor']}" if ref.get("anchor") else "")


# ---------------------------------------------------------------- three-valued guards

def pred_slots(pred) -> set:
    if not pred:
        return set()
    if "slot" in pred:
        return {pred["slot"]}
    if "not" in pred:
        return pred_slots(pred["not"])
    return set().union(*(pred_slots(p) for p in pred.get("all", []) + pred.get("any", [])))


def holds(pred, values: dict) -> bool:
    if not pred:
        return True
    if "slot" in pred:
        return values[pred["slot"]] in pred["in"]
    if "not" in pred:
        return not holds(pred["not"], values)
    if "all" in pred:
        return all(holds(p, values) for p in pred["all"])
    return any(holds(p, values) for p in pred["any"])


def admissible(contract: dict, brief: dict, slot: str) -> set:
    """The values a slot may take under the brief and its assumptions."""
    domain = set(contract["slots"][slot]["domain"])
    given = brief.get("values", {}).get(slot)
    allowed = domain if given is None else set(given if isinstance(given, list) else [given])
    if allowed - domain:
        return set()                         # a value outside the domain: no admissible completion
    assumed = brief.get("assumptions", {}).get(slot)
    if assumed is not None:
        allowed &= set(assumed if isinstance(assumed, list) else [assumed])
    return allowed


def evaluate(contract: dict, pred, brief: dict) -> tuple:
    """(verdict, unresolved slots): verdict is true, false, unknown or inconsistent."""
    slots = sorted(pred_slots(pred))
    sets = {s: admissible(contract, brief, s) for s in slots}
    if any(not v for v in sets.values()):
        return "inconsistent", [s for s, v in sets.items() if not v]
    results = {holds(pred, dict(zip(slots, combo))) for combo in itertools.product(*(sorted(sets[s]) for s in slots))}
    if results == {True}:
        return "true", []
    if results == {False}:
        return "false", []
    return "unknown", [s for s in slots if len(sets[s]) > 1]


# ---------------------------------------------------------------- decisions

def decide(contract: dict, brief: dict) -> dict:
    """A decision record: per action, the guard verdict, what is missing, the evidence in and out of scope,
    and one category: refuse, excluded, elicit, untested-default, extrapolated, evidence-supported-in-scope."""
    record = {"contract": contract["contract"], "brief": brief.get("id"), "actions": {}, "constraints": {}}
    refused = False
    for cid, c in (contract.get("constraints") or {}).items():
        verdict, missing = evaluate(contract, c["require"], brief)
        record["constraints"][cid] = {"verdict": verdict, "missing": missing, "kind": c.get("kind", "normative")}
        if verdict in ("false", "inconsistent"):
            refused = True
    for aid, a in contract["actions"].items():
        verdict, missing = evaluate(contract, a.get("guard"), brief)
        row = {"guard": verdict, "missing": missing, "status": a["status"], "in_scope": [], "out_of_scope": [],
               "next_observation": a.get("next_observation")}
        for ev in a.get("evidence", []):
            sv, sm = evaluate(contract, ev.get("scope"), brief)
            ref = {"claim": ev["claim"], "marker": ev["marker"], "contrast": ev.get("contrast"), "scope": sv,
                   "missing": sm}
            (row["in_scope"] if sv == "true" else row["out_of_scope"]).append(ref)
        if refused or verdict == "inconsistent":
            row["category"] = "refuse"
        elif verdict == "false":
            row["category"] = "excluded"
        elif verdict == "unknown":
            row["category"] = "elicit"
        elif a["status"] == "untested":
            row["category"] = "untested-default"     # evidence never promotes a branch the page labels untested
        elif row["in_scope"]:
            row["category"] = "evidence-supported-in-scope"
        else:
            row["category"] = "extrapolated"
        record["actions"][aid] = row
    record["elicit"] = sorted({s for r in record["actions"].values() if r["category"] == "elicit" for s in r["missing"]}
                              | {s for c in record["constraints"].values() if c["verdict"] == "unknown" for s in c["missing"]})
    record["diagnoses"] = [{"observation": d["observation"],
                            "result": "discriminable" if d.get("discriminating") else "non-identified",
                            "rivals": d["rivals"], "discriminating": d.get("discriminating")}
                           for d in contract.get("diagnoses", [])]
    record["note"] = ("Eligibility is not benefit, an in-scope reference is not policy optimality, and a met local "
                      "criterion is not mastery.")
    return record


# ---------------------------------------------------------------- composition

def compose(a: dict, exit_id: str, b: dict) -> dict:
    """Necessary interface check for 'A then B' on one exit of A: every record A's exit can produce must
    satisfy B's entry predicate. Each modelled record is evaluated as a brief over B's slots."""
    ex = a["exits"][exit_id]
    if not ex.get("records"):
        return {"verdict": "unknown", "reason": f"{a['contract']}:{exit_id} models no output records"}
    verdicts = []
    for rec in ex["records"]:
        v, missing = evaluate(b, b.get("entry"), {"values": rec})
        verdicts.append((v, missing, rec))
    vs = {v for v, _, _ in verdicts}
    verdict = ("true" if vs == {"true"} else "false" if "false" in vs else "inconsistent" if "inconsistent" in vs
               else "unknown")
    return {"verdict": verdict, "asserts_criterion": ex.get("asserts_criterion", False),
            "counterexamples": [{"record": r, "verdict": v, "missing": m} for v, m, r in verdicts if v != "true"]}


# ---------------------------------------------------------------- instantiation

def instantiate(contract: dict, design: dict, root: Path = WIKI_ROOT) -> list:
    """Problems with a design instance D = P(x, theta): it must realize this contract's view, serve a principle
    the view itself links, bind every slot its chosen action's guard reads to one value, and choose an action
    that is eligible under those bindings. Departures are recorded, not silently allowed. [] means bounded."""
    problems = []
    if design.get("realizes") != contract["view"]:
        problems.append(f"realizes {design.get('realizes')!r}, not {contract['view']!r}")
    serves = design.get("serves")
    if serves:
        kind, slug = parse_ref(serves)["kind"], parse_ref(serves)["slug"]
        text = page_path(contract["view"], root).read_text(encoding="utf-8")
        if f"](../{FOLDER[kind]}/{slug}.md)" not in text:
            problems.append(f"serves {serves}, which {contract['view']} does not link")
    else:
        problems.append("names no principle it serves")
    action = contract["actions"].get(design.get("action"))
    if action is None:
        return problems + [f"no action {design.get('action')!r} in {contract['contract']}"]
    bindings = design.get("bindings", {})
    unbound = sorted(s for s in pred_slots(action.get("guard")) if s not in bindings)
    if unbound:
        problems.append(f"leaves {unbound} unbound")
    plural = sorted(s for s, v in bindings.items() if isinstance(v, list))
    if plural:
        problems.append(f"binds {plural} to more than one value; an instance fixes its parameters")
    if not unbound and not plural:
        verdict, _ = evaluate(contract, action.get("guard"), {"values": bindings})
        if verdict != "true":
            problems.append(f"its action {design['action']} is {verdict} under its own bindings")
    for d in design.get("departures", []):
        if not d.get("reason"):
            problems.append(f"departure {d.get('what')!r} gives no reason")
    return problems


# ---------------------------------------------------------------- validation

def claim_kinds(slug: str, root: Path) -> set:
    p = root / "claims" / f"{slug}.md"
    text = p.read_text(encoding="utf-8")
    return set(re.findall(r"^\s+kind:\s*([a-z-]+)", text.split("\n---", 1)[0], re.M))


def check_source(src, secs: dict, where: str, check_text: bool) -> list:
    if not isinstance(src, dict):
        return [f"{where}: needs a source (anchor and quote) or a state"]
    if "state" in src:
        return [] if src["state"] in SOURCE_STATES else [f"{where}: state must be one of {sorted(SOURCE_STATES)}"]
    if not src.get("anchor") or not src.get("quote"):
        return [f"{where}: a source needs both anchor and quote"]
    if not check_text:
        return []
    if src["anchor"] not in secs:
        return [f"{where}: no heading {src['anchor']!r} on the page"]
    if norm(src["quote"]) not in norm(secs[src["anchor"]]):
        return [f"{where}: quote not found under {src['anchor']!r}: {src['quote'][:70]!r}"]
    return []


def validate(contract: dict, root: Path = WIKI_ROOT, check_text: bool = True) -> tuple:
    """(errors, warnings). Errors make the projection unfaithful or unsafe; warnings say it may be stale."""
    sys.path.insert(0, str(root / "scripts"))
    dims = {d["id"]: d for d in json.loads((root / "evidence-dimensions.json").read_text(encoding="utf-8"))["dimensions"]}
    errs, warns = [], []
    cid = contract.get("contract", "?")
    view = contract.get("view", "")
    try:
        path = page_path(view, root)
    except ValueError as e:
        return [f"{cid}: {e}"], []
    if not path.exists():
        return [f"{cid}: no page for {view}"], []
    if contract.get("role") not in ROLES:
        errs.append(f"{cid}: role must be one of {sorted(ROLES)}")
    text = path.read_text(encoding="utf-8")
    secs = sections(text)
    if check_text and contract.get("revision") and contract["revision"] != revision(path):
        warns.append(f"{cid}: {view} has changed since revision {contract['revision'][:10]}; re-read and re-review")
    if (contract.get("review") or {}).get("status") not in ("unreviewed", "reviewed"):
        errs.append(f"{cid}: review.status must be unreviewed or reviewed")
    slots = contract.get("slots") or {}
    for name, s in slots.items():
        dim = dims.get(s.get("dimension"))
        if not dim:
            errs.append(f"{cid}.slots.{name}: dimension {s.get('dimension')!r} is not in evidence-dimensions.json")
        else:
            field = (dim.get("fields") or {}).get(s.get("field")) if s.get("field") else None
            if s.get("field") and s["field"] not in (dim.get("fields") or {}):
                errs.append(f"{cid}.slots.{name}: field {s['field']!r} is not a field of {dim['id']}")
            if isinstance(field, dict) and not s.get("local"):
                bad = [v for v in s.get("domain", []) if v not in field]
                if bad:
                    errs.append(f"{cid}.slots.{name}: values {bad} are not {dim['id']}.{s['field']} values; "
                                f"mark the slot local: true if they are local decision parameters")
            if not isinstance(field, dict) and not s.get("local"):
                errs.append(f"{cid}.slots.{name}: {dim['id']}.{s.get('field')} has no controlled values, so its "
                            f"domain is local and must say local: true")
        if not s.get("domain"):
            errs.append(f"{cid}.slots.{name}: needs a nonempty domain")
        errs += check_source(s.get("source"), secs, f"{cid}.slots.{name}", check_text)
    known = set(slots)

    def slot_refs(pred, where):
        return [f"{where}: unknown slot {x!r}" for x in pred_slots(pred) if x not in known]

    for aid, a in (contract.get("actions") or {}).items():
        where = f"{cid}.actions.{aid}"
        if a.get("status") not in STATUSES:
            errs.append(f"{where}: status must be one of {sorted(STATUSES)}")
        errs += slot_refs(a.get("guard"), where)
        errs += check_source(a.get("source"), secs, where, check_text)
        guard_slots = pred_slots(a.get("guard"))
        # decision 0006: every guard shows failure as well as success
        if guard_slots:
            sets = [sorted(slots[s]["domain"]) for s in sorted(guard_slots) if s in slots]
            if len(sets) == len(guard_slots):
                outcomes = {holds(a["guard"], dict(zip(sorted(guard_slots), c))) for c in itertools.product(*sets)}
                if outcomes != {True, False}:
                    errs.append(f"{where}: guard is {'always' if outcomes == {True} else 'never'} true over the domain")
        for ev in a.get("evidence", []):
            ew = f"{where}.evidence.{ev.get('claim')}"
            if not MARKER.match(str(ev.get("marker", ""))):
                errs.append(f"{ew}: marker must look like +M")
                continue
            if ev["marker"][0] in "~-" and not a.get("guard"):
                errs.append(f"{ew}: mixed or negative evidence cannot support an unconditional action; give it a guard")
            errs += slot_refs(ev.get("scope"), ew)
            if not (root / "claims" / f"{ev['claim']}.md").exists():
                errs.append(f"{ew}: no claim page")
                continue
            sec = secs.get(ev.get("anchor"))
            if sec is None:
                errs.append(f"{ew}: no heading {ev.get('anchor')!r} on {view}")
            elif not re.search(r"\(\.\./claims/" + re.escape(ev["claim"]) + r"\.md\)\s*\[" + re.escape(ev["marker"]) + r"\]", sec):
                errs.append(f"{ew}: {view} does not cite this claim with {ev['marker']} under {ev['anchor']!r} "
                            f"(a citation on another page, or of a same-named page, does not transfer)")
            if ev.get("contrast") == "causal" and not (claim_kinds(ev["claim"], root) & CAUSAL_KINDS):
                errs.append(f"{ew}: declared causal, but the claim's evidence is {sorted(claim_kinds(ev['claim'], root)) or 'uncoded'}")
            if ev.get("contrast") not in ("causal", "descriptive"):
                errs.append(f"{ew}: contrast must be causal or descriptive")
    for xid, x in (contract.get("exits") or {}).items():
        where = f"{cid}.exits.{xid}"
        if x.get("kind") not in EXIT_KINDS:
            errs.append(f"{where}: kind must be one of {sorted(EXIT_KINDS)}")
        if x.get("asserts_criterion") and x.get("kind") != "met_local_criterion":
            errs.append(f"{where}: a {x.get('kind')} exit cannot assert that the criterion was met")
    loop = contract.get("loop")
    if loop is not None and not loop.get("budget_slot") and not loop.get("nontermination_possible"):
        errs.append(f"{cid}.loop: a loop needs a budget slot or must say nontermination_possible: true")
    if loop and loop.get("budget_slot") and loop["budget_slot"] not in known:
        errs.append(f"{cid}.loop: unknown budget slot {loop['budget_slot']!r}")
    errs += slot_refs(contract.get("entry"), f"{cid}.entry")
    for cname, c in (contract.get("constraints") or {}).items():
        errs += slot_refs(c.get("require"), f"{cid}.constraints.{cname}")
        errs += check_source(c.get("source"), secs, f"{cid}.constraints.{cname}", check_text)
    for i, d in enumerate(contract.get("diagnoses") or []):
        if len(d.get("rivals") or []) < 2:
            errs.append(f"{cid}.diagnoses[{i}]: a diagnosis separates at least two rival explanations")
        errs += check_source(d.get("source"), secs, f"{cid}.diagnoses[{i}]", check_text)
    for b in contract.get("briefs") or []:
        for s in list(b.get("values", {})) + list(b.get("assumptions", {})):
            if s not in known:
                errs.append(f"{cid}.briefs.{b.get('id')}: unknown slot {s!r}")
        if not b.get("label"):
            errs.append(f"{cid}.briefs.{b.get('id')}: a brief is an invented test case and must say so in label")
    return errs, warns


def load(cid: str) -> dict:
    return yaml.safe_load((CONTRACTS / f"{cid}.yaml").read_text(encoding="utf-8"))


def all_ids() -> list:
    return sorted(p.stem for p in CONTRACTS.glob("*.yaml"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true", help="validate every fixture against the live pages")
    g.add_argument("--decide", nargs=2, metavar=("CONTRACT", "BRIEF"))
    g.add_argument("--compose", nargs=2, metavar=("A:EXIT", "B"))
    a = ap.parse_args()
    if a.check:
        bad = 0
        for cid in all_ids():
            errs, warns = validate(load(cid))
            for w in warns:
                print(f"warning  {w}")
            for e in errs:
                print(f"error    {e}")
            bad += len(errs)
            if not errs:
                c = load(cid)
                for b in c.get("briefs") or []:
                    got = {k: v["category"] for k, v in decide(c, b)["actions"].items()}
                    for k, want in (b.get("expect") or {}).items():
                        if got.get(k) != want:
                            print(f"error    {cid}.{b['id']}: {k} is {got.get(k)}, the fixture expects {want}")
                            bad += 1
        print(f"{len(all_ids())} contract(s), {bad} error(s)")
        sys.exit(1 if bad else 0)
    if a.decide:
        c = load(a.decide[0])
        brief = next((b for b in c.get("briefs") or [] if b["id"] == a.decide[1]), None)
        if brief is None:
            sys.exit(f"no brief {a.decide[1]!r} in {a.decide[0]}")
        print(json.dumps(decide(c, brief), indent=2, ensure_ascii=False))
        return
    aid, xid = a.compose[0].split(":", 1)
    print(json.dumps(compose(load(aid), xid, load(a.compose[1])), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
