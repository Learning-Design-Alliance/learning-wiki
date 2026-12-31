#!/usr/bin/env python3
"""
link_pages.py — connect theories, principles, patterns, elements and strategies
that nothing links to.

`link_claims.py` joined the claims to each other. It left 718 pages with no link
in or out (2026-09-27), none of them claims: 220 strategies, 186 theories, 154
elements, 81 principles and 67 patterns, almost all written by a batch. An
extraction writes a pattern, a strategy and a claim from one article and links
none of them to the others, or to the pages the wiki already had on the topic.

For each page outside the main connected component, this takes the pages written
from the same source (`sources/manifest.ndjson`) and the most similar pages of
any kind (search_index.py, BM25), and asks a model which of them the page bears
on and how. Each answer is written where the page template already puts that
kind of link, and nowhere else:

    related     same kind, a neighbouring idea  -> both pages' `## Related <Kind>`
    applies     the page puts the other into practice (a strategy using an
                element, a pattern applying a principle, anything drawing on a
                theory) -> the other page's `## Examples`
    applied_by  the reverse -> this page's `## Examples`
    evidence    the other is a claim bearing on this page -> `### Claims` with
                the model's [±~][SMW] marker, on the kinds whose template has a
                Claims section (theory, principle, pattern, process, learner
                variable, element); on a pattern, `#### Supporting` or
                `#### Contradicting` by polarity; on a strategy, a `## Claims`
                section of its own, added before its Related tail

`applies` is refused unless the other page is the more abstract kind (a theory
does not apply a strategy). A strategy's template weaves claims into prose sections
(Target Learners, Target Learning Goals) a script should not edit, so a claim was
never written onto one; since 2026-10-13 it goes in a separate `## Claims` section,
which edits no prose: about a thousand findings about a strategy had no other place. A marker is the model's reading of how this page uses the claim, as the
extractor's markers are; the decision record keeps it, so it can be audited.

    python3 scripts/link_pages.py --unlinked --out eval/runs/page-links/unlinked.ndjson
    python3 scripts/link_pages.py --new --apply
    python3 scripts/link_pages.py --apply --from eval/runs/page-links/unlinked.ndjson
"""
import argparse
import collections
import concurrent.futures
import json
import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

WIKI_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(WIKI_ROOT))
import okf_lib  # noqa: E402
import search_index  # noqa: E402
import hypothesis_lib  # noqa: E402

KIND = {"principles": "principle", "elements": "element", "patterns": "pattern", "designs": "design",
        "products": "product or programme", "research-methods": "research method",
        "strategies": "strategy", "processes": "process", "methods": "method",
        "theories": "theory", "learner-variables": "learner variable", "claims": "claim"}
RELATED_HEAD = {"principles": "Related Principles", "elements": "Related Elements",
                "patterns": "Related Patterns", "designs": "Related Designs", "strategies": "Related Strategies",
                "products": "Related Products and Programmes", "research-methods": "Related Research Methods",
                "processes": "Related Processes", "methods": "Related Methods",
                "theories": "Related Theories", "learner-variables": "Related Learner Variables",
                "claims": "Related Claims"}
# How abstract a kind is. `applies` needs the other page strictly more abstract,
# except that a strategy or method may use an element.
RANK = {"theories": 4, "learner-variables": 4, "principles": 3, "patterns": 2, "processes": 2,
        "designs": 1, "products": 1, "research-methods": 1, "elements": 1, "strategies": 1, "methods": 1,
        "claims": 0}
CLAIMS_ON = {"theories", "principles", "patterns", "processes", "learner-variables", "elements", "designs",
             "products", "research-methods", "strategies", "methods"}
MARKER_RE = re.compile(r"^[+~-][SMW]$")
LINK_RE = re.compile(r"\]\(<?([^)>\s#]+\.md)")
HEAD_RE = re.compile(r"^(#{2,4}) +(.+?)\s*$")
SYSTEM = "You organise a learning-design wiki. Reply with one JSON object and nothing else."


def all_pages() -> dict:
    """Every content page the linker may read or write. Simulator hypotheses (hypothesis_lib)
    are left out on both ends: a model's prediction must not collect claims as evidence or be
    offered to other pages as an established principle. Works named and not summarised
    (okf_lib.is_named_only) are left out too: nothing is taken from them."""
    return {f"{f}/{p.stem}": p for f in okf_lib.CONTENT_FOLDERS
            for p in (WIKI_ROOT / f).glob("*.md")
            if p.stem != "index" and not (f == hypothesis_lib.FOLDER and
                                          hypothesis_lib.is_hypothesis(p.read_text(encoding="utf-8")))
            and not (f == "theories" and okf_lib.is_named_only(p.read_text(encoding="utf-8")))}


def link_graph(pages: dict) -> dict:
    """Undirected adjacency over content pages, from every markdown link on them."""
    adj = collections.defaultdict(set)
    root = WIKI_ROOT.resolve()
    for key, path in pages.items():
        for m in LINK_RE.finditer(path.read_text(encoding="utf-8")):
            try:
                rel = (path.parent / unquote(m.group(1))).resolve().relative_to(root)
            except ValueError:
                continue
            other = str(rel.with_suffix(""))
            if other in pages and other != key:
                adj[key].add(other)
                adj[other].add(key)
    return adj


def outside_main(pages: dict, adj: dict) -> list:
    """Pages not in the largest connected component, isolated pages first."""
    seen, comps = set(), []
    for k in pages:
        if k in seen:
            continue
        comp, stack = [], [k]
        seen.add(k)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        comps.append(comp)
    comps.sort(key=len, reverse=True)
    rest = [k for c in comps[1:] for k in c]
    return sorted(rest, key=lambda k: (len(adj[k]) > 0, k))


def siblings() -> dict:
    """page key -> the other pages its source contributed, from the manifest."""
    out = collections.defaultdict(set)
    path = WIKI_ROOT / "sources" / "manifest.ndjson"
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        keys = [p[:-3] for p in rec.get("pages") or [] if p.endswith(".md")]
        for k in keys:
            out[k].update(x for x in keys if x != k)
    return out


def record(key: str, path: Path) -> dict:
    fm_lines, body = okf_lib.split_frontmatter(path.read_text(encoding="utf-8"))
    fm = okf_lib.parse_frontmatter_scalars(fm_lines)
    evidence = re.search(r"^> \*\*Evidence\*\* · (.+)$", body, re.M)
    return {"key": key, "folder": key.split("/")[0], "title": str(fm.get("title") or key.split("/")[1]),
            "description": str(fm.get("description") or "")[:300],
            "evidence": evidence.group(1)[:160] if evidence else ""}


def new_pages() -> list:
    out = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", *okf_lib.CONTENT_FOLDERS],
                         cwd=WIKI_ROOT, capture_output=True, text=True).stdout.split()
    out += subprocess.run(["git", "diff", "--name-only", "--diff-filter=A", "HEAD", "--",
                           *okf_lib.CONTENT_FOLDERS], cwd=WIKI_ROOT, capture_output=True, text=True).stdout.split()
    return sorted({p[:-3] for p in out if p.endswith(".md") and not p.endswith("index.md")
                   and p.split("/")[0] != "claims"})


def candidates(db, rec: dict, sibs: set, k: int = 10, folder: str = None) -> list:
    """The page's own source's other pages first, then its BM25 neighbours. With
    `folder`, only pages of that folder: `--claims-for` asks for claims alone, so a
    page citing no evidence is shown twelve claims rather than ten mixed pages."""
    rows = search_index.query(db, rec["title"] + " " + rec["description"], folder=folder, limit=k + 1, mode="OR")
    if folder:
        sibs = {s for s in sibs if s.startswith(folder + "/")}
    found = [f"{r[1]}/{r[2]}" for r in rows]
    out = sorted(sibs)[:6]                     # the pages its own source wrote, first
    out += [x for x in found if x != rec["key"] and x not in out][:k]
    return out


def allowed(src: str, dst: str, rel: str) -> bool:
    a, b = src.split("/")[0], dst.split("/")[0]
    if rel == "related":
        return a == b
    if rel == "evidence":
        return b == "claims" and a in CLAIMS_ON
    if rel == "applies":
        return b != "claims" and a != "claims" and (RANK[b] > RANK[a] or (b == "elements" and a in ("strategies", "methods")))
    if rel == "applied_by":
        return allowed(dst, src, "applies")
    return False


def strength_cap(evidence: str) -> str:
    """The strongest marker a claim's recorded evidence allows: S needs two or more
    studies with one coded q3 or above, M one study coded q2 or above; anything else,
    including no coded evidence, is W. A cap only lowers the model's marker, never
    sets one: the direction and the reading stay the model's, and the decision
    record keeps what it said."""
    import re as _re
    studies = _re.search(r"(\d+) stud", evidence)
    qs = [int(q) for q in _re.findall(r"`q(\d)", evidence)]
    n, q = (int(studies.group(1)) if studies else 0), (max(qs) if qs else 0)
    return "S" if n >= 2 and q >= 3 else "M" if n >= 1 and q >= 2 else "W"


def classify(rec: dict, cands: list, key: str, model: str) -> dict:
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    listing = "\n".join(
        f"{i + 1}. [{KIND[c['folder']]}] {c['title']} — {c['description'][:200]}"
        + (f" [evidence: {c['evidence'] or 'none recorded'}]" if c["folder"] == "claims" else "")
        for i, c in enumerate(cands))
    prompt = f"""PAGE [{KIND[rec['folder']]}]: {rec['title']}
{rec['description']}

OTHER PAGES:
{listing}

For each OTHER page that PAGE genuinely bears on, give its number and relation:
- "related": the same kind of page about a neighbouring idea a reader of PAGE would want next.
- "applies": PAGE puts the other page into practice: a strategy or pattern using an element,
  applying a principle or drawing on a theory; a principle resting on a theory.
- "applied_by": the other page puts PAGE into practice (the reverse of "applies").
- "evidence": the other page is a claim that bears on PAGE. Also give "marker": its direction
  (+ supports PAGE, ~ depends on conditions, - counts against it) and strength from the claim's
  evidence line in brackets, not from its title (S strong: several studies, experiments or
  meta-analysis; M moderate; W weak: one small or non-experimental study, or an argument), e.g. "+W".
Leave out pages that only share words with PAGE. An empty list is a good answer when nothing fits.
Reply: {{"links": [{{"n": <number>, "relation": "<relation>", "marker": "<only for evidence>"}}]}}"""
    gen = oc.generate(model, SYSTEM, prompt, key, max_tokens=6000,
                      reasoning_effort="low" if "glm" in model else None)
    data = extract_json(gen.raw_text)
    links = []
    for item in (data.get("links") or []) if isinstance(data, dict) else []:
        n, rel = item.get("n"), item.get("relation")
        if not (isinstance(n, int) and 1 <= n <= len(cands)):
            continue
        dst = cands[n - 1]["key"]
        marker = item.get("marker") if rel == "evidence" else None
        if rel == "evidence" and not (isinstance(marker, str) and MARKER_RE.match(marker)):
            continue
        extra = {}
        if marker:
            cap = strength_cap(cands[n - 1]["evidence"])
            if "WMS".index(marker[1]) > "WMS".index(cap):
                extra = {"marker": marker[0] + cap, "model_marker": marker}
            else:
                extra = {"marker": marker}
        if allowed(rec["key"], dst, rel):
            links.append({"target": dst, "relation": rel, **extra})
    return {"page": rec["key"], "candidates": [c["key"] for c in cands], "links": links,
            "model": model, "cost_usd": gen.cost_usd, "provider": gen.provider}


# Concept pages a claim can be cited from: every principle, pattern and process, and the
# elements and theories marked canonical (the batch-written ones are mostly one paper's terms).
# Strategies and learner variables were added after the first pass (2026-10-13): a classifier
# put most of the claims it left unlinked under one of those two kinds, which it never offered.
ORPHAN_TARGETS = ("principles", "patterns", "processes", "elements", "theories", "strategies", "learner-variables")


def concept_targets(pages: dict, kinds: tuple = ORPHAN_TARGETS) -> set:
    out = set()
    for k, p in pages.items():
        f = k.split("/")[0]
        if f not in kinds:
            continue
        if f in ("principles", "patterns", "processes", "strategies", "learner-variables",
                 "products", "research-methods", "methods"):
            out.add(k)
            continue
        head = p.read_text(encoding="utf-8")[:3000]
        if re.search(r"^canonical:\s*true\s*$", head, re.M):
            out.add(k)
    return out


def orphan_claims() -> list:
    """Claims no page outside claims/ cites, from the committed reverse index: evidence
    no principle, pattern or element uses, so a designer reading those pages never meets it."""
    rev = json.loads((WIKI_ROOT / "reverse-index.json").read_text(encoding="utf-8"))
    cited = {slug for slug, by in rev["edges"].get("claims", {}).items() if any(f != "claims" for f in by)}
    return sorted(f"claims/{p.stem}" for p in (WIKI_ROOT / "claims").glob("*.md")
                  if p.stem != "index" and p.stem not in cited)


ORPHAN_PROMPT = """CLAIM: {title}
{description}
[evidence: {evidence}]

CONCEPT PAGES:
{listing}

Which concept pages is this claim evidence about? A claim is evidence about a page only if it
tests, qualifies or counts against what that page says or recommends, for comparable learners
and goals. Sharing a topic word is not enough; a claim about one programme's outcomes is not
evidence for a general principle unless it isolates that principle. At most three pages, and an
empty list is a good answer when none fits.
For each, give its number and a marker for how the claim bears on THAT page: direction (+ supports
it, ~ depends on conditions, - counts against it) and strength from the evidence line above, not
the title (S strong: several studies, experiments or meta-analysis; M moderate; W weak: one small
or non-experimental study, or an argument), e.g. "+W".
Reply: {{"pages": [{{"n": <number>, "marker": "<marker>"}}]}}"""


def classify_claim(rec: dict, cands: list, key: str, model: str) -> dict:
    """The reverse of classify(): one claim, shown the concept pages most like it, names
    those it is evidence about. Written as an `evidence` link from each such page."""
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    listing = "\n".join(f"{i + 1}. [{KIND[c['folder']]}] {c['title']} — {c['description'][:200]}"
                        for i, c in enumerate(cands))
    prompt = ORPHAN_PROMPT.format(title=rec["title"], description=rec["description"],
                                  evidence=rec["evidence"] or "none recorded", listing=listing)
    gen = oc.generate(model, SYSTEM, prompt, key, max_tokens=6000,
                      reasoning_effort="low" if "glm" in model else None)
    data = extract_json(gen.raw_text)
    links = []
    cap = strength_cap(rec["evidence"])
    for item in ((data.get("pages") or []) if isinstance(data, dict) else [])[:3]:
        n, marker = item.get("n"), item.get("marker")
        if not (isinstance(n, int) and 1 <= n <= len(cands) and isinstance(marker, str) and MARKER_RE.match(marker)):
            continue
        page = cands[n - 1]["key"]
        if not allowed(page, rec["key"], "evidence"):
            continue
        extra = ({"marker": marker[0] + cap, "model_marker": marker}
                 if "WMS".index(marker[1]) > "WMS".index(cap) else {"marker": marker})
        links.append({"page": page, "target": rec["key"], "relation": "evidence", **extra})
    return {"claim": rec["key"], "candidates": [c["key"] for c in cands], "links": links,
            "model": model, "cost_usd": gen.cost_usd}


def run_orphans(keys: list, out: Path, model: str, concurrency: int, kinds: tuple = ORPHAN_TARGETS,
                given: dict = None) -> list:
    """Ask, for each orphan claim, which concept pages it is evidence about. Returns the
    decisions regrouped by concept page, the shape verify() and apply() take."""
    api_key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
    pages = all_pages()
    targets_kinds = kinds
    targets = concept_targets(pages, kinds)
    search_index.ensure().close()
    cache = {}

    def rec(k):
        if k not in cache:
            cache[k] = record(k, pages[k])
        return cache[k]

    def worker(k):
        local = sqlite3.connect(search_index.DB_PATH)
        try:
            r = rec(k)
            # Retrieved per kind: searched across the whole wiki, the top rows were nearly all other
            # claims, and 3,607 claims reached the model with no candidate at all.
            cands = [c for c in given[k] if c in pages] if given else []
            for f in targets_kinds if not given else ():
                rows = search_index.query(local, r["title"] + " " + r["description"], folder=f,
                                          limit=40, mode="OR")
                cands += [c for c in dict.fromkeys(f"{x[1]}/{x[2]}" for x in rows) if c in targets][:3]
            cands = [rec(c) for c in cands][:15]
            return classify_claim(r, cands, api_key, model) if cands else {"claim": k, "candidates": [], "links": []}
        except Exception as e:
            return {"claim": k, "error": f"{type(e).__name__}: {e}"[:300]}
        finally:
            local.close()

    decisions = []
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(concurrency) as ex:
        for res in ex.map(worker, keys):
            fh.write(json.dumps(res) + "\n")
            fh.flush()
            decisions.append(res)
    print(f"asked {len(decisions)}, errors {sum(1 for d in decisions if d.get('error'))}, "
          f"cost ${sum(d.get('cost_usd') or 0 for d in decisions):.4f}")
    return regroup(decisions)


def regroup(decisions: list) -> list:
    by_page = collections.defaultdict(list)
    for d in decisions:
        for l in d.get("links") or []:
            by_page[l["page"]].append({k: l[k] for k in ("target", "relation", "marker")})
    return [{"page": p, "links": ls} for p, ls in by_page.items()]


def run(keys: list, out: Path, model: str, concurrency: int, folder: str = None) -> list:
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise SystemExit("OPENROUTER_API_KEY is not set")
    pages = all_pages()
    sibs = siblings()
    search_index.ensure().close()
    cache = {}

    def rec(k):
        if k not in cache:
            cache[k] = record(k, pages[k])
        return cache[k]

    results = []
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(concurrency) as ex:
        def worker(k):
            local = sqlite3.connect(search_index.DB_PATH)
            try:
                r = rec(k)
                cands = [rec(c) for c in candidates(local, r, {s for s in sibs.get(k, ()) if s in pages},
                                                    k=12 if folder else 10, folder=folder)
                         if c in pages]
                return classify(r, cands, api_key, model) if cands else {"page": k, "candidates": [], "links": []}
            except Exception as e:
                return {"page": k, "error": f"{type(e).__name__}: {e}"[:300]}
            finally:
                local.close()
        for res in ex.map(worker, keys):
            fh.write(json.dumps(res) + "\n")
            fh.flush()
            results.append(res)
    return results


def href(src: str, dst: str) -> str:
    a, b = src.split("/")[0], dst.split("/")
    return f"{b[1]}.md" if a == b[0] else f"../{b[0]}/{b[1]}.md"


def insert(path: Path, heads: list, bullet: str, fallback: str) -> None:
    """Append `bullet` to the first of `heads` present on the page (any level),
    replacing an empty template placeholder; else add `## fallback` before the
    page's Related/Examples/Key Sources tail, or at the end when it has none."""
    lines = path.read_text(encoding="utf-8").split("\n")
    # A heading inside an HTML comment is not a section: a converted page keeps its old body in a
    # <!-- deprecated --> block with its own `### Claims`, and 334 links written there in one pass
    # counted for nothing (2026-10-13).
    live, depth = [], 0
    for l in lines:
        live.append(depth == 0)
        depth += l.count("<!--") - l.count("-->")
        depth = max(depth, 0)
    at = None
    for want in heads:
        at = next((i for i, l in enumerate(lines) if live[i] and (m := HEAD_RE.match(l)) and m.group(2) == want),
                  None)
        if at is not None:
            break
    if at is None:
        tail = next((i for i, l in enumerate(lines) if live[i] and (m := HEAD_RE.match(l)) and len(m.group(1)) == 2
                     and (m.group(2).startswith("Related ") or m.group(2) in ("Examples", "Key Sources"))), None)
        if tail is None:
            while lines and not lines[-1].strip():
                lines.pop()
            lines += ["", f"## {fallback}", "", bullet, ""]
        else:
            lines[tail:tail] = [f"## {fallback}", "", bullet, ""]
    else:
        # The section also ends where a comment opens and runs on (a deprecated block), so the
        # bullet is not appended inside it; a one-line template hint does not end it.
        end = next((i for i in range(at + 1, len(lines))
                    if HEAD_RE.match(lines[i]) or lines[i].count("<!--") > lines[i].count("-->")), len(lines))
        body = [l for l in lines[at + 1:end] if l.strip() not in ("-",)]
        while body and not body[-1].strip():
            body.pop()
        while body and not body[0].strip():
            body.pop(0)
        lead = [] if body and body[0].lstrip().startswith("<!--") else [""]
        lines[at + 1:end] = lead + body + [bullet, ""]
    path.write_text("\n".join(lines), encoding="utf-8")


_CLAIM_LINK = re.compile(r"\]\(\.\./claims/[^)#\s]+\.md")


def cites_claim(path: Path) -> bool:
    return bool(_CLAIM_LINK.search(path.read_text(encoding="utf-8")))


def links_to(path: Path, dst: str) -> bool:
    """Whether the page links `dst` outside an HTML comment: a link kept in a deprecated
    block counts for nothing, so it must not stop a live one being written."""
    root = WIKI_ROOT.resolve()
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    for m in LINK_RE.finditer(text):
        try:
            if str((path.parent / unquote(m.group(1))).resolve().relative_to(root).with_suffix("")) == dst:
                return True
        except ValueError:
            pass
    return False


def write(src: str, dst: str, rel: str, marker: str, pages: dict, titles: dict) -> bool:
    """One link, on the page the relation says it belongs to. False if already there."""
    if rel == "applies":
        src, dst, rel = dst, src, "applied_by"
    path = pages[src]
    if links_to(path, dst):
        return False
    title = titles[dst].replace("[", "(").replace("]", ")")
    folder = src.split("/")[0]
    if rel == "related":
        insert(path, [RELATED_HEAD[folder]], f"- [{title}]({href(src, dst)})", RELATED_HEAD[folder])
    elif rel == "applied_by":
        insert(path, ["Examples"], f"- [{title}]({href(src, dst)})", "Examples")
    elif rel == "evidence":
        heads = (["Supporting"] if marker[0] == "+" else ["Contradicting"]) if folder == "patterns" else []
        insert(path, heads + ["Claims"], f"- [{title}]({href(src, dst)}) [{marker}]", "Claims")
    return True


VERIFY_PROMPT = """A learning-design wiki links design pages to claims as their evidence. A second
model proposed this link; decide whether it should be written.

DESIGN PAGE [{kind}]: {ptitle}
{pdesc}

CLAIM: {ctitle}
{cevidence}
{csub}

PROPOSED: marker "{marker}" ({direction}).

Keep it only if the claim is DIRECTLY about this page's practice, component or idea, so that a designer
citing it for this page would be justified, and the direction is right. Reject a claim that merely shares
a topic, a population or a word with the page, or that would need an extra inferential step.
Reply: {{"keep": true/false, "direction_ok": true/false, "why": "one clause"}}"""


def _desc_section(path: Path) -> str:
    body = path.read_text(encoding="utf-8").split("\n---\n", 1)[-1]
    m = re.search(r"^## Description\s*\n(.+?)(?=^## |\Z)", body, re.M | re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip()[:700] if m else ""


def verify(results: list, model: str, concurrency: int, out: Path) -> list:
    """A second model's read of every proposed evidence link (see VERIFY_PROMPT). GLM
    proposed links at about 30% tenuous on a 14-link spot check (a Flynn-effect claim
    for gifted education, wait time for culturally responsive norms), too loose to write
    unread; only links the verifier keeps, with the direction confirmed, survive."""
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
    pages = all_pages()
    recs = {}

    def rec(k):
        if k not in recs:
            recs[k] = record(k, pages[k])
        return recs[k]

    def one(page, link):
        p, c = rec(page), rec(link["target"])
        sub = next((l for l in pages[link["target"]].read_text(encoding="utf-8").split("\n")
                    if re.match(r"^`q[\d?]", l)), "")
        prompt = VERIFY_PROMPT.format(kind=KIND[p["folder"]], ptitle=p["title"],
                                      pdesc=(p["description"] + " " + _desc_section(pages[page]))[:900],
                                      ctitle=c["title"], cevidence="Evidence: " + (c["evidence"] or "none recorded"),
                                      csub=("Subclaim: " + sub[:300]) if sub else "", marker=link["marker"],
                                      direction={"+": "supports the page", "~": "depends on conditions",
                                                 "-": "counts against the page"}[link["marker"][0]])
        gen = oc.generate(model, SYSTEM, prompt, key, max_tokens=800)
        d = extract_json(gen.raw_text)
        return {"page": page, **link, "keep": bool(d.get("keep")) and bool(d.get("direction_ok")),
                "why": d.get("why"), "cost_usd": gen.cost_usd}

    todo = [(r["page"], l) for r in results for l in r.get("links") or [] if l["relation"] == "evidence"]
    kept, cost = collections.defaultdict(list), 0.0
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(concurrency) as ex:
        for f in concurrent.futures.as_completed([ex.submit(one, p, l) for p, l in todo]):
            try:
                v = f.result()
            except Exception as e:
                print("  verify error:", str(e)[:120])
                continue
            fh.write(json.dumps(v) + "\n")
            cost += v.get("cost_usd") or 0
            if v["keep"]:
                kept[v["page"]].append({k: v[k] for k in ("target", "relation", "marker")})
    print(f"verified {len(todo)} proposed evidence links: kept {sum(len(v) for v in kept.values())}, "
          f"cost ${cost:.4f}; decisions -> {out}")
    # Links of the other relations are not the verifier's to judge: they pass through. They
    # used to be dropped here, so a verified --unlinked run wrote only evidence links and left
    # an isolated strategy, which carries no claims, as isolated as before.
    for r in results:
        for l in r.get("links") or []:
            if l["relation"] != "evidence":
                kept[r["page"]].append(l)
    return [{"page": p, "links": ls} for p, ls in kept.items()]


def apply(results: list) -> dict:
    pages = all_pages()
    titles = {}
    stats = collections.Counter()
    changed = set()
    for res in results:
        for link in res.get("links") or []:
            src, dst, rel = res["page"], link["target"], link["relation"]
            if src not in pages or dst not in pages:
                continue
            for k in (src, dst):
                if k not in titles:
                    titles[k] = record(k, pages[k])["title"]
            wrote = write(src, dst, rel, link.get("marker"), pages, titles)
            if rel == "related":
                wrote = write(dst, src, rel, None, pages, titles) or wrote
            if wrote:
                stats[rel] += 1
                changed.update((src, dst))
    stats["pages_changed"] = len(changed)
    return dict(stats)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--unlinked", action="store_true", help="every page outside the main connected component")
    src.add_argument("--new", action="store_true", help="non-claim pages added in the working tree")
    src.add_argument("--pages", nargs="+", help="these <folder>/<slug> keys")
    src.add_argument("--from", dest="from_file", help="apply a previous run's decisions without re-asking")
    src.add_argument("--claims-for", nargs="+", metavar="FOLDER",
                     help="pages in these folders that cite no claim, shown claims only (evidence links)")
    src.add_argument("--orphan-claims", action="store_true",
                     help="claims no concept page cites, each shown the concept pages most like it, a few per kind")
    src.add_argument("--from-orphans", metavar="FILE",
                     help="apply an earlier --orphan-claims run's decisions without re-asking")
    ap.add_argument("--claims-only", action="store_true",
                    help="with --pages: offer only claims (evidence links), for pages whose evidence is thin")
    ap.add_argument("--targets", nargs="+", metavar="KIND",
                    help="with --orphan-claims: the kinds to offer (default: the concept kinds). A component "
                         "claim, such as knowledge-tracing accuracy, belongs on its product, research-method "
                         "or element page; a context claim on a learner variable or a design method.")
    ap.add_argument("--only", metavar="FILE", help="with --orphan-claims or --unlinked: only these page keys, one per line")
    ap.add_argument("--candidates", metavar="FILE", help="with --orphan-claims: ask only about the claims in this JSON "
                    "file, each against the pages it lists (graph_links.py writes one)")
    ap.add_argument("--out", default=None)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--verify", action="store_true",
                    help="have a second model confirm each evidence link before --apply writes it")
    ap.add_argument("--verify-model", default="openai/gpt-5.6-luna")
    ap.add_argument("--model", default="z-ai/glm-5.3-flash")
    ap.add_argument("--concurrency", type=int, default=16)
    args = ap.parse_args()

    if args.from_file:
        results = [json.loads(l) for l in Path(args.from_file).read_text(encoding="utf-8").splitlines() if l.strip()]
    elif args.from_orphans:
        results = regroup([json.loads(l) for l in Path(args.from_orphans).read_text(encoding="utf-8").splitlines()
                           if l.strip()])
    elif args.orphan_claims:
        keys = orphan_claims()
        if args.only:
            only = {l.strip() for l in Path(args.only).read_text(encoding="utf-8").splitlines() if l.strip()}
            keys = [k for k in keys if k in only]
        given = json.loads(Path(args.candidates).read_text(encoding="utf-8")) if args.candidates else None
        if given:
            keys = [k for k in keys if k in given]
        out = Path(args.out) if args.out else WIKI_ROOT / "eval" / "runs" / "page-links" / "orphan-claims.ndjson"
        print(f"{len(keys)} claim(s) no concept page cites; asking {args.model}; decisions -> {out}", flush=True)
        results = run_orphans(keys, out, args.model, args.concurrency,
                              tuple(args.targets) if args.targets else ORPHAN_TARGETS, given)
    else:
        folder = None
        if args.claims_for:
            pages = all_pages()
            keys = [k for k in pages if k.split("/")[0] in args.claims_for and not cites_claim(pages[k])]
            folder = "claims"
        elif args.unlinked:
            pages = all_pages()
            keys = outside_main(pages, link_graph(pages))
            if args.only:   # a batch's own new pages, not every isolated page again
                only = {l.strip() for l in Path(args.only).read_text(encoding="utf-8").splitlines() if l.strip()}
                keys = [k for k in keys if k in only]
        else:
            keys = new_pages() if args.new else args.pages
            if args.claims_only:
                folder = "claims"   # thin pages: offer claims only, as --claims-for does
        if not keys:
            print("no pages to link")
            return
        mode = "claims-for" if args.claims_for else "unlinked" if args.unlinked else "new" if args.new else "pages"
        out = Path(args.out) if args.out else WIKI_ROOT / "eval" / "runs" / "page-links" / f"{mode}.ndjson"
        print(f"linking {len(keys)} page(s) with {args.model}; decisions -> {out}", flush=True)
        results = run(keys, out, args.model, args.concurrency, folder=folder)
        print(f"asked {len(results)}, errors {sum(1 for r in results if r.get('error'))}, "
              f"cost ${sum(r.get('cost_usd') or 0 for r in results):.4f}")
    rels = collections.Counter(l["relation"] for r in results for l in r.get("links") or [])
    print("proposed:", dict(rels) or "nothing")
    if args.verify:
        # One file per mode: two modes run at once used to share verified.ndjson, and each
        # truncated the other's records (2026-10-13).
        mode = ("orphan-claims" if args.orphan_claims else "claims-for" if args.claims_for else
                "unlinked" if args.unlinked else "new" if args.new else "pages")
        vout = WIKI_ROOT / "eval" / "runs" / "page-links" / f"{mode}-verified.ndjson"
        results = verify(results, args.verify_model, args.concurrency, vout)
    if args.apply:
        print("applied:", apply(results))


if __name__ == "__main__":
    main()
