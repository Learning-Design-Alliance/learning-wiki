#!/usr/bin/env python3
"""ingest_simulator_hypothesis.py — write a simulator discovery as a hypothesis principle.

The learning-graph simulator finds patterns in its ensembles of model worlds. Its
simulation index, configurations and ensemble results stay in the simulator
repository; the study that would test a discovery is filed there as an `experiment`
issue, which the simulator generates. The wiki receives only the statement, written
as a principle page flagged as a hypothesis (hypothesis_lib.py, maintainer
2026-11-27), with pointers to the simulator release and the issue.

Input is one discovery record (YAML), in the format the simulator's card owner agreed
on 2026-11-28 (Learning-engineering-research,
studies/simulation/whole-model/out/audit/wiki-discovery-record-format-response-2026-11-28.md):

    record_version: 1
    discovery_id: DISC-0001          # assigned once in learning-simulator model/discoveries.yaml; never reused
    slug: lower-hyphen-slug          # the principle's id
    title: One-sentence principle statement
    statement: >                     # the principle, with its qualifiers
      ...
    simulator:
      repo: learning-simulator
      version: 1.1.0                 # a tagged release (git tag v1.1.0): what anyone checks out
      release: learning-model-2026   # the research release that publishes it
      release_version: 1.1.0
    learners:                        # who it holds for: learner-variables slugs, each with a range
      - {variable: prior-knowledge, range: "below the 30th percentile of the cohort"}
    conditions: [novice, online-self-paced]      # evidence-dimensions.json tags
    configuration:                   # what was varied, as wiki ids
      - {id: pattern/worked-example-fading, role: "faded after two problems"}
    mechanisms: [cognitive-load]     # simulator mechanism ids (named on the page, not linked)
    rivals: []                       # simulator rival ids, when the discovery concerns a rival form
    outcome: "delayed post-test score"
    robustness:
      configurations: {held: 8, of: 8}
      worlds: {held: 174, of: 200}
      effect: {measure: g, median: 0.21, interval: [0.08, 0.35], interval_kind: "80% of worlds"}
      text: "holds in 174 of 200 ensemble worlds; median effect 0.21 SD (80% of worlds 0.08 to 0.35)"
    boundaries: []                   # optional: where it stops or reverses
    situations: []                   # optional: {if, change} rows for the situation table
    would_test: []                   # optional: existing claims the proposed study bears on
    proposed_study: https://github.com/<org>/learning-simulator/issues/<n>   # or `pending`
    status: {hypothesis_status: open}

A record whose `discovery_id` already has a page is an UPDATE, and needs only
`record_version`, `discovery_id`, `simulator` and, optionally, `status` and
`proposed_study`:

  * a later simulator version that re-finds the pattern moves `simulated_by` to that
    version and adds it to the page's history;
  * `status: {hypothesis_status: open, note: "not reproduced in <version>"}` records the
    note and leaves the status alone: whether that changes anything is a person's call;
  * `status: {hypothesis_status: supported | refuted | under-test, decided_by: human:<id>,
    evidence: <URL>}` changes the status and the banner. `decided_by` must be a person;
    the simulator never sets supported or refuted on its own, and neither does this script.

`simulated_by` is `<repo>@<version>`, the tag anyone can check out. Every wiki id is
resolved against wiki-index.json and every condition against evidence-dimensions.json,
the robustness block is checked for consistency, and the page is checked with
hypothesis_lib before it is written; anything unresolved stops the run. A new record
never overwrites a page. Nothing is written without --apply.

    python3 scripts/ingest_simulator_hypothesis.py discovery.yaml            # show the page
    python3 scripts/ingest_simulator_hypothesis.py discovery.yaml --apply    # write it
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

import yaml

WIKI_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import hypothesis_lib  # noqa: E402
import build_situation_index as bsi  # noqa: E402

RECORD_VERSIONS = (1,)
REQUIRED = ("record_version", "discovery_id", "slug", "title", "statement", "simulator", "learners",
            "conditions", "configuration", "outcome", "robustness", "proposed_study")
UPDATE_REQUIRED = ("record_version", "discovery_id", "simulator")
SIMULATOR_KEYS = ("repo", "version", "release", "release_version")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HUMAN_RE = re.compile(r"^human:[A-Za-z0-9._-]+$")
KIND_FOLDER = {"principle": "principles", "element": "elements", "pattern": "patterns",
               "design": "designs", "strategy": "strategies", "theory": "theories",
               "process": "processes", "method": "methods", "claim": "claims",
               "learner-variable": "learner-variables", "product": "products",
               "research-method": "research-methods"}
HISTORY = "## Simulator history"


def load_resolve() -> dict:
    return json.loads((WIKI_ROOT / "wiki-index.json").read_text(encoding="utf-8"))["resolve"]


def resolve(resolve_map: dict, ref: str) -> tuple[str, str] | None:
    """'pattern/foo' or 'patterns/foo' -> (folder, current slug), following aliases."""
    kind, _, slug = ref.partition("/")
    kind = {v: k for k, v in KIND_FOLDER.items()}.get(kind, kind)
    target = (resolve_map.get(kind) or {}).get(slug)
    return (KIND_FOLDER[kind], target) if target else None


def simulated_by(sim: dict) -> str:
    return f"{sim['repo']}@{sim['version']}"


def release_text(sim: dict) -> str:
    return f"`{simulated_by(sim)}`, published in research release `{sim['release']}` {sim['release_version']}"


def existing_page(discovery_id: str) -> Path | None:
    """The principle page already written for this discovery, found by its frontmatter id."""
    pat = re.compile(rf"^discovery_id:\s*{re.escape(str(discovery_id))}\s*$", re.M)
    for p in sorted((WIKI_ROOT / "principles").glob("*.md")):
        head = p.read_text(encoding="utf-8")[:3000]
        if pat.search(hypothesis_lib.frontmatter_text(head)):
            return p
    return None


def check_common(d: dict) -> list[str]:
    errs = []
    if d.get("record_version") not in RECORD_VERSIONS:
        errs.append(f"record_version must be one of {RECORD_VERSIONS}")
    sim = d.get("simulator")
    if not (isinstance(sim, dict) and all(sim.get(k) for k in SIMULATOR_KEYS)):
        errs.append("simulator must be {" + ", ".join(SIMULATOR_KEYS) + "}")
    status = d.get("status")
    if status is not None:
        if not isinstance(status, dict) or status.get("hypothesis_status") not in hypothesis_lib.STATUSES:
            errs.append(f"status.hypothesis_status must be one of {', '.join(hypothesis_lib.STATUSES)}")
        elif status["hypothesis_status"] != "open":
            if not HUMAN_RE.match(str(status.get("decided_by", ""))):
                errs.append("a status other than open needs decided_by: human:<id>; "
                            "the simulator never settles a discovery on its own")
            if not str(status.get("evidence", "")).startswith("https://"):
                errs.append("a status other than open needs evidence: <issue or release URL>")
    if "proposed_study" in d:
        study = str(d["proposed_study"])
        if study != "pending" and not study.startswith("https://"):
            errs.append("proposed_study must be the issue URL or `pending`")
    return errs


def check_robustness(rb) -> list[str]:
    if not isinstance(rb, dict):
        return ["robustness must be the structured block {configurations, worlds, effect, text}"]
    errs = []
    for k in ("configurations", "worlds"):
        v = rb.get(k)
        if not (isinstance(v, dict) and isinstance(v.get("held"), int) and isinstance(v.get("of"), int)):
            errs.append(f"robustness.{k} must be {{held, of}} as integers")
        elif not 0 <= v["held"] <= v["of"] or v["of"] == 0:
            errs.append(f"robustness.{k}: held must be between 0 and of, and of above 0")
    eff = rb.get("effect")
    if not (isinstance(eff, dict) and eff.get("measure") and eff.get("interval_kind")):
        errs.append("robustness.effect must name measure, median, interval and interval_kind")
    else:
        iv, med = eff.get("interval"), eff.get("median")
        if not (isinstance(iv, list) and len(iv) == 2 and all(isinstance(x, (int, float)) for x in iv)
                and isinstance(med, (int, float))):
            errs.append("robustness.effect needs a numeric median and a two-number interval")
        elif not iv[0] <= med <= iv[1]:
            errs.append("robustness.effect: the median lies outside its interval")
    if not str(rb.get("text", "")).strip():
        errs.append("robustness.text is what the page prints, and is required")
    return errs


def check(d: dict) -> list[str]:
    errs = [f"missing `{k}`" for k in REQUIRED if not d.get(k)]
    if errs:
        return errs
    errs = check_common(d)
    if not SLUG_RE.match(str(d["slug"])):
        errs.append("slug must be lowercase-hyphenated ASCII")
    if (WIKI_ROOT / "principles" / f"{d['slug']}.md").exists():
        errs.append(f"principles/{d['slug']}.md already exists; a discovery never overwrites a page")
    errs += check_robustness(d["robustness"])
    rmap = load_resolve()
    for lv in d["learners"]:
        if not resolve(rmap, f"learner-variable/{lv.get('variable')}"):
            errs.append(f"learner variable {lv.get('variable')!r} is not a learner-variables/ page")
        if not lv.get("range"):
            errs.append(f"learner variable {lv.get('variable')!r} has no range")
    vocab = bsi.tag_vocabulary()
    for tag in d["conditions"]:
        if tag not in vocab:
            errs.append(f"condition {tag!r} is not an evidence-dimensions.json tag")
    for c in d["configuration"]:
        if not resolve(rmap, str(c.get("id", ""))):
            errs.append(f"configuration id {c.get('id')!r} does not resolve in wiki-index.json")
    for ref in d.get("would_test") or []:
        if not resolve(rmap, ref if "/" in ref else f"claim/{ref}"):
            errs.append(f"would_test {ref!r} is not a claim page")
    status = d.get("status") or {}
    if status.get("hypothesis_status", "open") != "open":
        errs.append("a new discovery starts open; a settled status arrives as a later record")
    return errs


def render(d: dict) -> str:
    rmap = load_resolve()
    sim = simulated_by(d["simulator"])
    today = datetime.date.today().isoformat()
    title = str(d["title"]).strip()
    desc = re.sub(r"\s+", " ", str(d["statement"])).strip()
    desc = desc if len(desc) <= 240 else desc[:237].rsplit(" ", 1)[0] + "..."
    rb = d["robustness"]

    def link(ref: str) -> str:
        folder, slug = resolve(rmap, ref)
        return f"[{slug}](../{folder}/{slug}.md)"

    lines = [
        "---", "type: principle", f"id: {d['slug']}", f"title: {json.dumps(title)}",
        f"description: {json.dumps('Simulator hypothesis, not tested in learners: ' + desc)}",
        "status: review", f"hypothesis: {hypothesis_lib.FLAG_VALUE}", "hypothesis_status: open",
        f"simulated_by: {sim}", f"proposed_study: {d['proposed_study']}",
        f"discovery_id: {d['discovery_id']}",
        "generated:", "  by: process:simulator-intake", f"  at: {today}", "---", "",
        f"# {title}", "",
        "> **Principle** · [All principles](index.md)",
        hypothesis_lib.banner_line("open"), "",
        "## Description", "",
        re.sub(r"\s+", " ", str(d["statement"])).strip(), "",
        "This is a prediction of the learning-graph simulator "
        f"({release_text(d['simulator'])}; discovery `{d['discovery_id']}`), not a finding from learners. "
        "Do not cite it as evidence. The study that would test it is "
        + (f"[proposed in the simulator repository]({d['proposed_study']})."
           if d["proposed_study"] != "pending" else "being proposed in the simulator repository."), "",
        "## Where the model predicts it holds", "",
        "### Target Learners",
    ]
    lines += [f"- {link('learner-variable/' + lv['variable'])}: {lv['range']}" for lv in d["learners"]]
    lines += ["", "### Conditions"]
    lines += [f"- `{t}`" for t in d["conditions"]]
    lines += ["", "### Configuration simulated"]
    lines += [f"- {link(c['id'])}" + (f": {c['role']}" if c.get("role") else "") for c in d["configuration"]]
    if d.get("mechanisms"):
        lines += [f"- Simulator mechanisms: {', '.join('`' + m + '`' for m in d['mechanisms'])}"]
    if d.get("rivals"):
        lines += [f"- Simulator rival forms: {', '.join('`' + r + '`' for r in d['rivals'])}"]
    lines += ["", "### Outcome", f"- {d['outcome']}", "",
              "### Robustness across the ensemble", f"- {str(rb['text']).strip()}",
              f"- Configurations agreeing: {rb['configurations']['held']} of {rb['configurations']['of']}; "
              f"worlds: {rb['worlds']['held']} of {rb['worlds']['of']}"]
    if d.get("boundaries"):
        lines += ["", "### Boundaries"] + [f"- {b}" for b in d["boundaries"]]
    if d.get("situations"):
        lines += ["", "## Fitting the design to a situation", "",
                  "| If the brief says | Change | Basis |", "|---|---|---|"]
        lines += [f"| {r['if']} | {r['change']} | Simulated: `{sim}` |" for r in d["situations"]]
    if d.get("would_test"):
        lines += ["", "## Claims it would test", ""]
        lines += [f"- {link(r if '/' in r else 'claim/' + r)}" for r in d["would_test"]]
    lines += ["", HISTORY, "", f"- {today}: found in {release_text(d['simulator'])}."]
    lines += ["", "## Key Sources", "",
              f"- Learning-graph simulator, {release_text(d['simulator'])}, discovery `{d['discovery_id']}`.", ""]
    return "\n".join(lines)


def set_field(text: str, name: str, value: str) -> str:
    """Replace one flat frontmatter scalar, or add it before the closing fence."""
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
    fm = m.group(1)
    if re.search(rf"^{name}:.*$", fm, re.M):
        fm = re.sub(rf"^{name}:.*$", f"{name}: {value}", fm, count=1, flags=re.M)
    else:
        fm += f"\n{name}: {value}"
    return f"---\n{fm}\n---\n" + text[m.end():]


def add_history(text: str, entry: str) -> str:
    if HISTORY in text:
        head, _, tail = text.partition(HISTORY + "\n")
        body, sep, rest = tail.partition("\n## ")
        return head + HISTORY + "\n" + body.rstrip("\n") + f"\n- {entry}\n" + (sep + rest if sep else "")
    head, sep, rest = text.partition("\n## Key Sources")
    return head.rstrip("\n") + f"\n\n{HISTORY}\n\n- {entry}\n" + sep + rest


def update(page: Path, d: dict) -> str:
    """Apply a later record (same discovery_id) to the page already written for it."""
    text = page.read_text(encoding="utf-8")
    fm = hypothesis_lib.frontmatter_text(text)
    today = datetime.date.today().isoformat()
    new_sim = simulated_by(d["simulator"])
    if hypothesis_lib.field(fm, "simulated_by") != new_sim:
        text = set_field(text, "simulated_by", new_sim)
        text = add_history(text, f"{today}: found again in {release_text(d['simulator'])}.")
    if d.get("proposed_study") and d["proposed_study"] != hypothesis_lib.field(fm, "proposed_study"):
        text = set_field(text, "proposed_study", str(d["proposed_study"]))
    status = d.get("status") or {}
    new = status.get("hypothesis_status")
    old = hypothesis_lib.field(fm, "hypothesis_status")
    if status.get("note"):
        text = add_history(text, f"{today}: {status['note']} (status left {old}; a person decides "
                                 "whether this changes it).")
    if new and new != "open" and new != old:
        text = set_field(text, "hypothesis_status", new)
        text = re.sub(r"^>\s*\*\*Hypothesis\*\*\s*·.*$", hypothesis_lib.banner_line(new), text,
                      count=1, flags=re.M)
        text = add_history(text, f"{today}: status {old} -> {new}, decided by {status['decided_by']} "
                                 f"([evidence]({status['evidence']})).")
    return text


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("discovery", type=Path)
    ap.add_argument("--apply", action="store_true", help="write the page (default: show it)")
    a = ap.parse_args()
    d = yaml.safe_load(a.discovery.read_text(encoding="utf-8")) or {}
    page_path = existing_page(d["discovery_id"]) if d.get("discovery_id") else None
    if page_path:
        errs = [f"missing `{k}`" for k in UPDATE_REQUIRED if not d.get(k)] or check_common(d)
        if errs:
            sys.exit("refused:\n  " + "\n  ".join(errs))
        page = update(page_path, d)
        out = page_path
    else:
        errs = check(d)
        if errs:
            sys.exit("refused:\n  " + "\n  ".join(errs))
        page = render(d)
        out = WIKI_ROOT / "principles" / f"{d['slug']}.md"
    problems = hypothesis_lib.problems(page, "principles")
    if problems:
        sys.exit("the rendered page fails hypothesis_lib:\n  " + "\n  ".join(problems))
    if not a.apply:
        print(page)
        return
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out.relative_to(WIKI_ROOT)}; now run build_indexes.py and add_type_banner.py --check")


if __name__ == "__main__":
    main()
