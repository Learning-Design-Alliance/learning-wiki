#!/usr/bin/env python3
"""
build_claim_index.py — the scope of every claim's evidence, as data (claim-index/<xx>.ndjson).

A claim argues something; its evidence cells (eval/runs/evidence-axes/cells/, coded by code_evidence_axes.py)
already say, per result, what was varied against what, for whom, where, on which outcome, when, in which
direction and under which design. Until now those cells were read only by the evidence maps. This writes them
out per claim, so a search, an agent or a contract view can ask whether a claim's evidence covers a brief
(learners, setting, outcome, horizon) rather than only whether its title matches. It is CLAUDE.md proposal 1
(expose the cells per claim) and issue #715's evidence scope.

Each record is {"id": <claim slug>, "f": [<finding row>, ...]}; a row is one cell of one evidence entry,
its values in the order claim-index/SCHEMA.json gives (ROW below). Rows rather than objects keep the index near
a tenth of the cells' size; read it through `expand()`, which returns named findings and the claim's scope.
The treatment and comparison texts stay in the cells (eval/runs/evidence-axes/cells/), reached by claim and entry.

- Every value is the cell's own, with "?" kept where the study's text does not say. Nothing is defaulted.
- `population_band` is not coded in the cells. It is DERIVED here (`population_basis: "rule"`): a child or
  adolescent age is pre-k-12; otherwise words in the evidence entry's own text that name one education system
  (school grades, university students, employees) decide it, two bands make it "mixed", and none leaves it
  "unknown" (the vocabulary's spelling for this field). Its agreement with a model reading the same entry is
  in eval/claim-index/AGREEMENT.md (scripts/check_population_band.py).
- `effects` parses the effect sizes the cell's effect text prints, as printed: {metric, value, ci, in_page}.
  No conversion between metrics, no pooling. `in_page` says whether the number is in the claim page's own
  evidence entry; a number only the coder wrote is kept but marked.
- A cell record counts for an entry when its key matches the entry's current text, or (`current()`) when it
  was read from the study's full article under the same anchor, or from the abstract of the DOI the entry
  still cites. Most edits since coding touched the citation, not the study.
- `scope` is the union over findings of each field's stated values, for filtering.

The cells are a model's labels (the coder and its prompt are code_evidence_axes.py; the model was not recorded
per cell before 2026-12-19). Use them to find and filter evidence, never as a citation: the claim page and its
source are the evidence.

    python3 scripts/build_claim_index.py           # write claim-index/
    python3 scripts/build_claim_index.py --check   # exit 1 when the committed copy is stale
    python3 scripts/build_claim_index.py --coverage  # how much of each field is stated, and the effect sizes
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import evidence_cells  # noqa: E402
import okf_lib  # noqa: E402
import check_load_bearing as clb  # noqa: E402
import code_kind_rigour as ckr  # noqa: E402

OUT = WIKI_ROOT / "claim-index"
ROW = ("entry", "variable", "outcome", "timing", "direction", "design", "setting", "duration", "age", "expertise",
       "knowledge_type", "population_band", "quote_ok", "basis", "effects")
EFFECT_ROW = ("metric", "value", "ci", "in_page")
FIELDS = ("variable", "outcome", "timing", "direction", "design", "setting", "duration", "age", "expertise",
          "knowledge_type", "population_band")

# ---------------------------------------------------------------- population band, derived

BAND_WORDS = {
    "pre-k-12": r"\b(pre-?k|pre-?school(ers?)?|kindergart(en|ners?)|k-12|grades? k|primary school|elementary|"
                r"middle school|high school|secondary (school|level)|(primary|elementary|middle|high|secondary|"
                r"charter|public) schools|school-?aged?|grade [1-9]|grades [1-9]|[1-9](st|nd|rd|th)[- ]grade|"
                r"grade 1[0-2]|(first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|"
                r"twelfth|[1-9]th) graders|pupils|schoolchildren|youth)\b",
    "postsecondary": r"\b(undergraduates?|university students?|college students?|graduate students?|postgraduates?|"
                     r"medical students?|nursing students?|dental students?|pharmacy students?|PA students|"
                     r"residents|medical school|(university|college)[- ]level|tertiary|higher education|postsecondary|"
                     r"community college|MOOC|(pre-?service|student|prospective) teachers|teacher education|"
                     r"(introductory|upper-division|upper-level|first-year|second-year|graduate) (\w+ )?"
                     r"(course|class|program|programme|students)|(nursing|veterinary|chiropractic|MBBS|preclinical|"
                     r"medical sciences?|engineering|pharmacy|law|business|psychology) (education|students?)|"
                     r"college (\w+ )?(learners|freshmen|sophomores)|freshmen|sophomores)\b",
    "adult-workplace": r"\b(employees|workers|workplace|in-service|practising|practicing|clinicians|nurses|physicians|"
                       r"professionals|staff|military|soldiers|managers|on-the-job|adult learners|adult education)\b",
}
BAND_RE = {k: re.compile(v, re.I) for k, v in BAND_WORDS.items()}


def population_band(age: str, setting: str, text: str) -> str:
    if age in ("child", "adolescent"):
        return "pre-k-12"
    hits = {band for band, rx in BAND_RE.items() if rx.search(text or "")}
    if setting == "workplace-clinical" and not hits - {"adult-workplace", "postsecondary"}:
        hits = hits or {"adult-workplace"}
    if age == "adult":
        hits.discard("pre-k-12")
    if len(hits) == 1:
        return hits.pop()
    if len(hits) > 1:
        return "mixed"
    return "unknown"  # the vocabulary's own spelling for "not stated" on this field


# ---------------------------------------------------------------- effect sizes, as printed

NUM = r"[-−–]?\s?\d*\.?\d+"
METRICS = [   # (name, pattern for the label before "=")
    ("partial_eta2", r"(?:partial\s+(?:η|eta)\s*(?:²|2|\^2|squared)|η\s*p\s*²|η²\s*p|ηp2|η_p\^?2)"),
    ("eta2", r"(?:η\s*(?:²|2|\^2)|eta[- ]squared|eta2)"),
    ("omega2", r"(?:ω\s*(?:²|2)|omega[- ]squared)"),
    ("normalized_gain", r"(?:normali[sz]ed\s+gain|<g>|Hake'?s\s+g)"),
    ("g", r"(?:Hedges'?\s*g|\bg)"),
    ("d", r"(?:Cohen'?s\s*d|\bd)"),
    ("SMD", r"\bSMD"),
    ("OR", r"(?:\bOR\b|odds\s+ratio)"),
    ("RR", r"(?:\bRR\b|risk\s+ratio|relative\s+risk)"),
    ("R2", r"\bR\s*(?:²|2)"),
    ("r", r"(?:\br|\bρ)"),
    ("beta", r"(?:β|\bbeta)"),
    ("delta", r"(?:Glass'?s?\s*Δ|\bΔ)"),
    ("ES", r"(?:\bES\b|effect\s+size)"),
]
EFFECT_RE = [(name, re.compile(label + r"\s*(?:\(\s*\d+\s*\))?\s*(?:=|≈|of|:" + (r"|(?=[−-]?\d*\.\d)" if name == "SMD" else "") + r")\s*(" + NUM + r")", re.I if name not in ("g", "d", "r", "OR", "RR", "R2", "SMD", "ES") else 0))
             for name, label in METRICS]
CI_RE = re.compile(r"(?:9[05]\s*%\s*)?(?:Cr?I|(?:confidence|credible)\s+interval)\s*(?:[:=,]|of|from)?\s*[\[(]?\s*(" + NUM
                   + r")\s*(?:,|;|–|—|to|-|∼|~)\s*(" + NUM + r")\s*[\])]?")
# What may stand between an effect and its own interval: its p, z, t, k, n, SE, Q or I², and the "95%" itself.
CI_GAP = re.compile(r"(?:\b(?:p|P|z|Z|k|K|n|N|SE|se|Q|I2|I²|I\^2)\s*[=<>≤]\s*[−-]?\d*[.,]?\d+\s*%?|\b9[059]\s*%)")
BARE = re.compile(r"^\s*(" + NUM + r")\s*$")


def _f(s: str):
    try:
        return float(s.replace("−", "-").replace("–", "-").replace(" ", ""))
    except ValueError:
        return None


def parse_effects(text: str) -> list:
    """Effect sizes a text prints: [{metric, value, ci, as_printed}], in order, each labelled as printed."""
    if not text:
        return []
    out, taken = [], []
    for name, rx in EFFECT_RE:
        for m in rx.finditer(text):
            if any(a <= m.start() < b for a, b in taken):
                continue                    # inside a match already taken (a d in "Cohen's d", a g in "Hedges' g")
            v = _f(m.group(1))
            if v is None:
                continue
            ci = None
            c = CI_RE.search(text, m.end(), m.end() + 60)
            # Another number in between means the interval is that number's: "TBL SMD = 2.77; SBL (2.64, 95% CI
            # 1.28-4.00)" gave 2.77 the interval of 2.64 (2026-12-23).
            if c and not re.search(r"\d", CI_GAP.sub("", text[m.end():c.start()])):
                lo, hi = _f(c.group(1)), _f(c.group(2))
                if lo is not None and hi is not None:
                    ci = [lo, hi]
            taken.append((m.start(), m.end()))
            out.append({"metric": name, "value": v, "ci": ci, "as_printed": m.group(0).strip(), "pos": m.start()})
    if not out:
        b = BARE.match(text)
        if b and _f(b.group(1)) is not None:
            out.append({"metric": "unnamed", "value": _f(b.group(1)), "ci": None, "as_printed": text.strip(), "pos": 0})
    out.sort(key=lambda e: e.pop("pos"))
    return out


def number_in(value: float, text: str) -> bool:
    """Is this number printed in the text (allowing a missing leading zero, "0.29" against ".29")?"""
    s = f"{value:g}".lstrip("-")
    forms = {s, s.lstrip("0") if s.startswith("0.") else s}
    norm = text.replace("−", "-").replace("–", "-")
    return any(re.search(r"(?<![\d.])" + re.escape(f) + r"(?!\d)", norm) for f in forms if f)


# ---------------------------------------------------------------- the index

def current_entries() -> dict:
    """{claim: {anchor: (entry text, cell key, cited DOI)}} for every claim page's evidence entries, keyed
    as code_evidence_axes.py keys them. Read from the pages alone: the article cache is not committed,
    so nothing here may depend on what it holds (CI has none)."""
    out = {}
    for slug, path in clb.claim_pages().items():
        _, units = clb.units(path)
        entries = {}
        for anchor, block, _ in units:
            m = clb.DOI_RE.search(block)
            doi = ("doi:" + m.group(0).rstrip(".,;")) if m else ""
            entries.setdefault(anchor, (block, ckr.key(slug, anchor, block), doi))
        out[slug] = entries
    return out


def current(rec: dict, entry) -> bool:
    """Does this cell record describe the entry as it stands?

    The key changes with any edit to the entry's text, and most edits since coding were to its
    citation (a DOI added, a year corrected, an i code recoded), not to the study. So:
    a record read from the full article still describes the entry under the same anchor;
    one read from the abstract does while the entry cites the same DOI;
    one read from the entry's own words does not survive a rewrite of them.
    """
    if entry is None:
        return False
    _, key, doi = entry
    if rec.get("key") == key:
        return True
    if rec.get("basis") == "full text":
        return True
    return rec.get("basis") == "abstract" and bool(doi) and rec.get("source") == doi


def finding(cell: dict, rec: dict, block: str) -> dict:
    L, G, C, D, O, R = (cell.get(k) or {} for k in ("L", "G", "C", "D", "O", "result"))
    age, setting = L.get("age", "?"), C.get("setting", "?")
    band = population_band(age, setting, block + " " + str(D.get("treatment") or ""))
    effects = []
    seen = set()
    for src in (str(R.get("effect") or ""),):
        for e in parse_effects(src):
            key = (e["metric"], e["value"])
            if key in seen:
                continue
            seen.add(key)
            e["in_page"] = number_in(e["value"], block)
            effects.append(e)
    trim = lambda s: (str(s)[:160] if s not in (None, "") else "?")
    return {"entry": rec.get("entry"), "variable": D.get("variable", "?"), "treatment": trim(D.get("treatment")),
            "comparison": trim(D.get("comparison")), "outcome": O.get("outcome", "?"), "timing": O.get("timing", "?"),
            "direction": R.get("direction", "?"), "design": R.get("design", "?"), "setting": setting,
            "duration": C.get("duration", "?"), "age": age, "expertise": L.get("expertise", "?"),
            "knowledge_type": G.get("knowledge_type", "?"), "population_band": band,
            "population_basis": "rule", "effects": effects, "quote_ok": bool(cell.get("quote_ok")),
            "basis": rec.get("basis", "?")}


def build() -> dict:
    """{shard: [records]} for every claim page that has cells."""
    by_claim = collections.defaultdict(list)
    for rec in evidence_cells.read("cells"):
        by_claim[rec["claim"]].append(rec)
    entries = current_entries()
    shards = collections.defaultdict(list)
    for slug in sorted(by_claim):
        blocks = entries.get(slug)
        if not blocks:
            continue                        # a removed or merged claim's cells stay in the store, not here
        findings = []
        # one record per entry: the exact key if the store has it, else the latest that still applies
        chosen = {}
        for rec in by_claim[slug]:
            entry = blocks.get(rec.get("entry"))
            if not current(rec, entry):
                continue                    # renamed, removed, or rewritten from the entry's own words
            if rec["entry"] not in chosen or chosen[rec["entry"]].get("key") != entry[1]:
                chosen[rec["entry"]] = rec  # the store is appended to, so a later record is newer
        for anchor in sorted(chosen):
            rec = chosen[anchor]
            for cell in rec.get("cells") or []:
                if cell.get("invalid") and not cell.get("D"):
                    continue
                findings.append(finding(cell, rec, blocks[anchor][0]))
        if not findings:
            continue
        rows = [[x[k] if k != "effects" else [[e[j] if j != "in_page" else int(e[j]) for j in EFFECT_ROW]
                                               for e in x["effects"]] for k in ROW] for x in findings]
        for r in rows:
            r[ROW.index("quote_ok")] = int(r[ROW.index("quote_ok")])
        shards[evidence_cells.shard(slug)].append({"id": slug, "f": rows})
    return shards


def expand(record: dict) -> dict:
    """A compact record as {"id", "findings": [named fields], "scope": {field: stated values}}."""
    findings = []
    for row in record["f"]:
        x = dict(zip(ROW, row))
        x["quote_ok"] = bool(x["quote_ok"])
        x["population_basis"] = "rule"
        x["effects"] = [dict(zip(EFFECT_ROW, e)) | {"in_page": bool(e[3])} for e in x["effects"]]
        findings.append(x)
    scope = {f: sorted({x[f] for x in findings if x[f] not in ("?", "unknown", None)}) for f in FIELDS}
    scope["effect_metrics"] = sorted({e["metric"] for x in findings for e in x["effects"]})
    return {"id": record["id"], "findings": findings, "scope": scope}


def load(slug: str) -> dict | None:
    """One claim's expanded record, or None when its evidence has no cells."""
    path = OUT / f"{evidence_cells.shard(slug)}.ndjson"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith(f'{{"f": ') and f'"id": {json.dumps(slug)}' in line:
                return expand(json.loads(line))
    return None


SCHEMA = {
    "about": "One record per claim: {id, f}. Each row in f is one coded result (evidence cell) of one evidence entry. "
             "Read through scripts/build_claim_index.py expand(). '?' means the study's text available does not say.",
    "row": list(ROW),
    "effect_row": list(EFFECT_ROW),
    "population_band": "derived by rule from the coded age and the entry's own words, not coded by a model; "
                       "'unknown' where they do not say (the vocabulary's spelling)",
    "effects": "parsed as printed from the cell's effect text; no conversion; in_page 1 when the number is in the "
               "claim page's evidence entry",
    "coder": "scripts/code_evidence_axes.py; each record names its model and prompt digest under 'coder' from "
             "2026-12-19; earlier records name none (the default then was openai/gpt-5.6-luna)",
    "agreement": "eval/claim-index/AGREEMENT.md",
}


def render(shards: dict) -> dict:
    files = {f"{k}.ndjson": "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(", ", ": ")) + "\n"
                                    for r in v) for k, v in sorted(shards.items())}
    files["SCHEMA.json"] = json.dumps(SCHEMA, indent=2, ensure_ascii=False) + "\n"
    return files


def coverage() -> dict:
    """What the committed index covers: claims, findings, how often each field is stated, and effect sizes."""
    claims = sorted(p.stem for p in (WIKI_ROOT / "claims").glob("*.md") if p.stem != "index")
    recs = [json.loads(l) for p in sorted(OUT.glob("*.ndjson")) for l in p.read_text(encoding="utf-8").splitlines()]
    rows = [dict(zip(ROW, r)) for rec in recs for r in rec["f"]]
    n = len(rows) or 1
    effects = [dict(zip(EFFECT_ROW, e)) for r in rows for e in r["effects"]]
    metrics = collections.Counter(e["metric"] for e in effects)
    return {
        "claims": len(claims), "claims_indexed": len(recs), "findings": len(rows),
        "stated": {f: round(sum(1 for r in rows if r[f] not in ("?", "unknown", None)) / n, 3) for f in FIELDS},
        "basis": dict(collections.Counter(r["basis"] for r in rows)),
        "quote_checked": round(sum(1 for r in rows if r["quote_ok"]) / n, 3),
        "findings_with_effect": round(sum(1 for r in rows if r["effects"]) / n, 3),
        "effects": len(effects), "effects_in_page": sum(1 for e in effects if e["in_page"]),
        "effects_with_ci": sum(1 for e in effects if e["ci"]), "effect_metrics": dict(metrics.most_common()),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--coverage", action="store_true", help="what the committed index covers, as JSON")
    a = ap.parse_args()
    if a.coverage:
        print(json.dumps(coverage(), indent=1))
        return
    files = render(build())
    if a.check:
        have = {p.name: p.read_text(encoding="utf-8") for p in list(OUT.glob("*.ndjson")) + list(OUT.glob("SCHEMA.json"))} if OUT.exists() else {}
        if have != files:
            sys.exit("claim-index/ is stale: run python3 scripts/build_claim_index.py")
        print("claim-index/ is current.")
        return
    OUT.mkdir(exist_ok=True)
    for p in list(OUT.glob("*.ndjson")):
        if p.name not in files:
            p.unlink()
    for name, text in files.items():
        p = OUT / name
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            p.write_text(text, encoding="utf-8")
    n = sum(t.count("\n") for k, t in files.items() if k.endswith(".ndjson"))
    print(f"wrote {n} claim record(s) in {len(files)} shard(s) to {OUT.relative_to(WIKI_ROOT)}/")


if __name__ == "__main__":
    main()
