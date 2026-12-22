#!/usr/bin/env python3
"""
mcp_server.py — the wiki as a Model Context Protocol server.

`wiki-index.json` and `reverse-index.json` are committed so that other repos
can resolve against the wiki without a checkout, but a file is something an
agent has to know how to read. This serves the same data as tools, so an agent
in Claude Code, Claude Desktop, ChatGPT or anything else that speaks MCP can
query the wiki directly.

The shape is borrowed from the Renaissance AI and Education Resource Hub's
worker (github.com/jchoi92k/Learning-Engineering-Resource-Hub, worker/src/index.js):
a `search` / `fetch` pair in the form deep-research clients expect, every
result returned as both structured content and its JSON text, and an unknown
tool answered with a hint that the client's cached tool list is stale. No code
was copied: that repo has no licence yet.

Tools:

    search(query, kind?, limit?)   ranked pages; ids are "<kind>/<slug>"
    fetch(id)                      one page's full markdown, with its metadata
    resolve(slug, kind?)           a slug (current OR retired) -> the page it names
    backlinks(id)                  which pages link TO this one, with evidence markers
    why(claim)                     claim <- evidence <- release <- protocol, from research/
    situations(tags?, text?, page?) what pages say to change for given learners, goals and
                                   settings (situation-index.json); no arguments: the tags

Everything is read-only, and nothing here is newer than the checkout it runs
from. Every page result carries `status` and `trust_tier`. At the time of
writing no page has a `verified:` entry, so every tier reads `unverified`, and
the server says so rather than letting a fluent page read as a checked one.

    python3 scripts/mcp_server.py                    # stdio (Claude Code, Claude Desktop)
    python3 scripts/mcp_server.py --http 8765        # stateless HTTP on 127.0.0.1:8765/mcp
    python3 scripts/mcp_server.py --call search '{"query": "retrieval practice"}'

Claude Code:  claude mcp add learning-wiki -- python3 /path/to/learning-wiki/scripts/mcp_server.py

Standard library plus PyYAML, which the docs build already requires.
"""

import argparse
import contextlib
import inspect
import io
import datetime
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).parent))
import okf_lib

WIKI_ROOT = Path(__file__).parent.parent
SITE_URL = "https://wiki.learningdesignalliance.org/"
SERVER_INFO = {"name": "learning-wiki", "version": "1.0.0"}
PROTOCOL_VERSIONS = ["2025-06-18", "2025-03-26", "2024-11-05"]

UNVERIFIED_NOTE = (
    "This wiki is written and maintained by language models. trust_tier says whether a "
    "person has checked a page against its sources; 'unverified' means nobody has. Cite "
    "the primary sources a page names, not the page. A claim's currency says how stale it "
    "is: newest_evidence is the year of the newest study it rests on, source_checked the "
    "date an automated judge last found every entry faithful to its source (absent: not "
    "checked), and recheck_by, only on fast-ageing claims (tool accuracy, context, "
    "baselines), the year it is due a recheck. Research does not expire, so a claim past "
    "recheck_by or resting on old studies is still evidence: use it, say how old it is and "
    "whether it has been checked, do not present it as settled, and prefer a newer claim "
    "on the same question when one exists."
)


def currency(p: dict) -> dict | None:
    """The claim's currency fields from the index record, with `overdue` derived."""
    out = {k: p[k] for k in ("newest_evidence", "source_checked", "recheck_by") if p.get(k)}
    if not out:
        return None
    for k in ("newest_evidence", "recheck_by"):
        if k in out:
            try:
                out[k] = int(out[k])
            except (TypeError, ValueError):
                pass
    if isinstance(out.get("recheck_by"), int):
        out["overdue"] = datetime.date.today().year > out["recheck_by"]
    return out


# ---------------------------------------------------------------------------
# The corpus, loaded once
# ---------------------------------------------------------------------------

class Wiki:
    def __init__(self, root: Path = WIKI_ROOT):
        self.root = root
        index = json.loads((root / "wiki-index.json").read_text(encoding="utf-8"))
        reverse = json.loads((root / "reverse-index.json").read_text(encoding="utf-8"))
        # The page records are sharded under wiki-index/ (build_wiki_index.SHARD_DIR); a
        # checkout from before 2026-11-09 still has them as `pages` in wiki-index.json.
        shards = sorted((root / "wiki-index").glob("*/*.ndjson"))
        recs = ([json.loads(l) for f in shards for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
                if shards else index["pages"])
        self.pages = {f"{p['type']}/{p['id']}": p for p in recs}
        self.resolve_map = index["resolve"]            # {kind: {slug-or-alias: id}}
        self.moved = index.get("moved", {})            # {old kind: {old slug: "new kind/new slug"}}
        self.folder_of = {kind: folder for folder, kind in reverse["kinds"].items()}
        self.folder_of.setdefault("strategy", "strategies")
        self.kind_of = {folder: kind for kind, folder in self.folder_of.items()}
        self.edges = reverse["edges"]                  # {folder: {slug: {src_folder: [...]}}}
        self._text = {}
        self._claim_shards = {}

    def claim_scope(self, slug: str) -> list[dict] | None:
        """One claim's coded findings from claim-index/ (build_claim_index.py), as named fields, or
        None when its evidence has no coded cells. Read directly, so the server needs no project code."""
        shard = re.sub(r"[^a-z0-9-]", "_", (slug or "_").lower()[:2]).ljust(2, "_")
        if shard not in self._claim_shards:
            path, recs = self.root / "claim-index" / f"{shard}.ndjson", {}
            schema = self.root / "claim-index" / "SCHEMA.json"
            if path.is_file() and schema.is_file():
                sch = json.loads(schema.read_text(encoding="utf-8"))
                for line in path.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        r = json.loads(line)
                        rows = []
                        for row in r["f"]:
                            x = dict(zip(sch["row"], row))
                            x["quote_ok"] = bool(x.get("quote_ok"))
                            x["effects"] = [dict(zip(sch["effect_row"], e)) for e in x.get("effects") or []]
                            for e in x["effects"]:
                                e["in_page"] = bool(e.get("in_page"))
                            rows.append(x)
                        recs[r["id"]] = rows
            self._claim_shards[shard] = recs
        return self._claim_shards[shard].get(slug)

    @property
    def kinds(self) -> list[str]:
        return sorted(self.resolve_map)

    def text(self, pid: str) -> str:
        if pid not in self._text:
            path = self.root / self.pages[pid]["path"]
            self._text[pid] = path.read_text(encoding="utf-8") if path.is_file() else ""
        return self._text[pid]

    def url(self, pid: str) -> str:
        path = self.pages[pid]["path"][: -len(".md")]
        return SITE_URL + quote(path) + "/"

    def resolve(self, slug: str, kind: str | None = None) -> list[dict]:
        slug = slug.strip().removesuffix(".md")
        if "/" in slug and kind is None:
            head, _, rest = slug.partition("/")
            kind = self.kind_of.get(head, head)
            slug = rest
        out = []
        for k in ([kind] if kind else self.kinds):
            target = self.resolve_map.get(k, {}).get(slug)
            if target:
                out.append({"id": f"{k}/{target}", "kind": k, "slug": target,
                            "via_alias": target != slug})
            elif slug in self.moved.get(k, {}):
                # Folded into another kind: the old id still leads to the page, marked as moved.
                nk, _, ns = self.moved[k][slug].partition("/")
                out.append({"id": f"{nk}/{ns}", "kind": nk, "slug": ns, "via_alias": True,
                            "moved_from": f"{k}/{slug}"})
        return out


def frontmatter(text: str) -> dict:
    import yaml

    m = okf_lib.FRONTMATTER_RE.match(text)
    if not m:
        return {}
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return {}
    return data if isinstance(data, dict) else {}


def hypothesis(p: dict) -> dict | None:
    """A principle flagged as a simulator prediction (scripts/hypothesis_lib.py). It is not
    research-based guidance, so every result that can return it says so beside its status."""
    if not p.get("hypothesis"):
        return None
    return {"source": p.get("hypothesis"), "status": p.get("hypothesis_status"),
            "simulated_by": p.get("simulated_by"), "proposed_study": p.get("proposed_study"),
            "note": "A prediction of the learning-graph simulator, not tested in learners. "
                    "Do not cite it as evidence; say it is a model prediction."}


def trust_tier(fm: dict) -> str:
    """CLAUDE.md's three tiers, derived from `verified:`."""
    v = fm.get("verified")
    if not v:
        return "unverified"
    entries = v if isinstance(v, list) else [v]
    actors = [str((e or {}).get("by", "")) for e in entries if isinstance(e, dict)]
    return "human-reviewed" if any(a.startswith("human:") for a in actors) else "machine-confirmed"


def jsonable(value):
    """PyYAML turns `at: 2026-09-24` into a date; JSON cannot carry one."""
    return json.loads(json.dumps(value, default=str))


# ---------------------------------------------------------------------------
# Tools
# ---------------------------------------------------------------------------

class ToolError(Exception):
    """Bad arguments: reported to the client as a tool error it can act on."""


def _tokens(s: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", s.lower())


def _title_key(title: str) -> str:
    """Titles that differ only in case, punctuation, filler words, word endings or
    hyphen-vs-underscore slugs are one page written twice ("Flashcard Drill" as flashcard-drill and flashcard_drill;
    857 such pairs, CLAUDE.md), so search shows the pair once."""
    return " ".join(_stem(t) for t in _tokens(title) if t not in _FILLER)


def _stem(word: str) -> str:
    """A light suffix strip, so "Promote a Growth Mindset" and "Promoting a Growth
    Mindset" are one title; four letters must remain, so short words are left alone."""
    for suf in ("ations", "ation", "ments", "ment", "ings", "ing", "ions", "ion", "ies", "es", "ed", "s"):
        if word.endswith(suf) and len(word) - len(suf) >= 4:
            return word[:-len(suf)]
    return word[:-1] if word.endswith("e") and len(word) > 5 else word


# Words whose presence or absence does not make a title another page's ("The Effects
# of Feedback" and "Effects of feedback"); search_index's stop list, which FTS5 ignores too.
_FILLER = {"the", "a", "an", "of", "and", "or", "in", "on", "for", "to", "with", "by", "at",
           "from", "as", "is", "are", "its", "their"}


def _inbound(wiki: "Wiki", pid: str) -> int:
    """How many pages link to this one (reverse-index.json)."""
    kind, slug = pid.split("/", 1)
    return sum(len(v) for v in wiki.edges.get(wiki.folder_of.get(kind, ""), {}).get(slug, {}).values())


def _names_hub(p: dict, terms: list) -> bool:
    """True when the query names this page: every word of its title, or of one of its
    aliases, is in the query (stems compared; filler words ignored)."""
    q = {t[:5] for t in terms if t not in _FILLER}
    for name in [p.get("title") or ""] + [a.replace("-", " ").replace("_", " ") for a in p.get("aliases") or []]:
        words = [t[:5] for t in _tokens(name) if t not in _FILLER]
        if words and len(words) <= 4 and all(w in q for w in words):
            return True
    return False


def _hub_rows(wiki: "Wiki", terms: list, kind, seen: set) -> list:
    """Canonical pages the query names (_names_hub), as rows shaped like
    search_index.query's. The every-word pass needs each word somewhere on the page, so a
    hub whose body never says "long-term" was missing from "spaced practice for long-term
    retention" altogether, while four of its own fragments filled the top of the list."""
    out = []
    for pid, p in wiki.pages.items():
        if not p.get("canonical") or (kind and p["type"] != kind):
            continue
        # Named by its title, or carrying every query word in its title and description: "feedback
        # timing" names Immediate Feedback, whose description is about timing, and the page fell outside
        # the top 40 of 2,300 full-text matches (2026-10-14).
        about = " ".join(_tokens(f"{p.get('title') or ''} {p.get('description') or ''}"))
        if not (_names_hub(p, terms) or (len(terms) > 1 and all(re.search(rf"\b{re.escape(t[:5])}", about)
                                                                for t in terms))):
            continue
        k, slug = pid.split("/", 1)
        folder = wiki.folder_of.get(k)
        path = f"{folder}/{slug}.md"
        if path in seen:
            continue
        out.append((path, folder, slug, p.get("title") or slug, p.get("description") or "", p.get("status"), 0.0))
    return out



# ---------------------------------------------------------------------------
# Intent: keep the kinds a question asks for (eval/search/graph-relinked/, 2026-12-15)
# ---------------------------------------------------------------------------
# Keeping only the kinds a designer's question asks for was the largest search effect measured: on 80 fresh,
# pre-registered queries it took exemplar search from 0.07 to 0.58 nDCG@10 and recommendation from 0.49 to
# 0.58 (embedding search), and graph expansion added nothing. The study routed with a model; this server makes
# no model calls, so it routes with these rules, which put 234 of the study's 240 queries in the right family
# (written while reading those queries, so that is a tuning figure, not a held-out one). A query no rule
# matches (most short topic phrases, "prior knowledge") is not filtered, exactly as before. A calling agent
# that knows what it wants passes `intent` or `kinds` and the rules are not used.
INTENT_KINDS = {"recommend": ["pattern", "strategy", "design", "principle"], "evidence": ["claim"],
                "explain": None, "exemplar": ["design", "product"]}
INTENT_RULES = [
    ("explain", r"^what do we know about\b|^explain\b|\bwhat is (the )?(theory|principle|idea)\b|\bhow does .{3,40} theory\b"),
    ("evidence", r"\b(evidence|research|studies) (for|against|on|about)\b|\bfor (and|or) against\b|"
                 r"\bwhat (does|do) (the )?(research|evidence|studies) (say|show)\b|^(does|do|can) .{3,60}\b(work|help|improve|raise|increase|reduce)\b"),
    ("exemplar", r"\b(examples? of|exemplars?|as (a )?models?|show me|case stud(y|ies) of)\b|"
                 r"\b(real|well-evidenced|effective) (courses|programmes|programs|lessons|trainings|designs)\b|"
                 r"\bwhat (courses|programmes|programs) (have|that)\b|"
                 r"\b(courses|programmes|programs|lessons) (that|where) .{0,80}\bwith evidence\b"),
    ("recommend", r"\b(most effective|best|should i|recommend|suggest|how should i|what works)\b|"
                  r"\b(what|which)( [a-z-]+){0,3} (design|designs|pattern|patterns|strategy|strategies|approach|"
                  r"approaches|activity|activities|method|structure)\b|\bare there (course )?(designs|approaches)\b"),
]


def route_intent(query: str) -> str | None:
    """The family a designer's question belongs to, by the rules above, or None."""
    t = query.lower().strip()
    for intent, rx in INTENT_RULES:
        if re.search(rx, t):
            return intent
    return None


def _search_indexed(wiki: Wiki, query: str, terms: list, phrase: str, kind, limit: int):
    """The same search through search_index.py's FTS5 index, which answers in
    milliseconds at any wiki size where the scan below reads every page. Returns
    None when the index cannot be used (no sqlite FTS5, or a checkout the index
    cannot be written into), and the scan answers instead.

    Every word must match first. When that finds fewer than `limit` pages, pages
    matching some of the words fill the rest, ranked by how many of them the title
    carries: a course brief ("adult beginners second language vocabulary online
    self-paced") found nothing when every word was required (probe, 2026-09-27).
    Results say which mode found them."""
    try:
        if str(Path(__file__).parent) not in sys.path:
            sys.path.insert(0, str(Path(__file__).parent))
        import search_index
        db = search_index.ensure(wiki.root)
        folder = wiki.folder_of.get(kind) if kind else None
        rows = [(r, "all") for r in search_index.query(db, query, folder=folder, limit=limit * 4, mode="AND")]
        seen = {r[0][0] for r in rows}
        rows += [(r, "all") for r in search_index.query(db, query, folder=folder, limit=limit * 4, mode="AND",
                                                        title_only=True) if r[0] not in seen]
        total = db.execute("select count(*) from pages where pages match ?" + (" and folder = ?" if folder else ""),
                           [search_index.match_expr(query, mode="AND")] + ([folder] if folder else [])).fetchone()[0]
        if total < limit and len(terms) > 1:
            seen = {r[0][0] for r in rows}
            rows += [(r, "some") for r in search_index.query(db, query, folder=folder, limit=limit * 6, mode="OR")
                     if r[0] not in seen]
        rows += [(r, "all") for r in _hub_rows(wiki, terms, kind, {r[0][0] for r in rows})]
    except Exception:
        return None
    scored = []
    for (pid_path, folder_name, slug, title, desc, status, score), mode in rows:
        k = wiki.kind_of.get(folder_name)
        pid = f"{k}/{slug}"
        if pid not in wiki.pages:
            continue
        fields = set()
        for name, text in (("title", title), ("id", slug.replace("-", " ")), ("description", desc)):
            if any(re.search(rf"\b{re.escape(t)}", text.lower()) for t in terms):
                fields.add(name)
        score += 10 if phrase in " ".join(_tokens(title)) else 0
        # A title that IS the query names the page for it ("Prior Knowledge" for "prior
        # knowledge"), above longer titles that only contain the phrase.
        score += 10 if " ".join(_tokens(title)) == phrase else 0
        # How many query words the title and description carry: a page ABOUT the
        # query names its words there, a page that merely mentions them does not.
        # A page's aliases are names it answers to (spaced-learning is also spaced-practice).
        aliases = " ".join(a.replace("-", " ").replace("_", " ") for a in wiki.pages[pid].get("aliases") or [])
        title_desc = " ".join(_tokens(f"{title} {desc} {aliases}"))
        covered = sum(1 for t in terms if re.search(rf"\b{re.escape(t[:5])}", title_desc))
        if mode == "some":
            # Below every all-words match, ordered by that coverage.
            score = -100 + 3 * covered + min(score, 10) / 10
        else:
            # A page much of the wiki links to is more often the one wanted than a
            # one-source page with the same words: +6 at 20 inbound links, at most +10.
            score += 3 * covered + min(10.0, 2 * math.log1p(_inbound(wiki, pid)))
        if wiki.pages[pid].get("canonical") and covered == len(terms):
            # The hub for an idea outranks its fragments, draft or not, when the
            # query names that idea (every word in its title or description); a
            # hub that merely mentions the words in its body gets no lift.
            score += 15
        elif wiki.pages[pid].get("canonical"):
            # The query names the hub without every word: a smaller lift. A designer's question carries words
            # the hub's title does not ("spaced practice for long-term retention" against
            # Spaced Learning), and without this its own fragments outranked it (2026-10-12).
            if _names_hub(wiki.pages[pid], terms):
                score += 12
        elif status == "draft":
            score *= 0.8 if score > 0 else 1.2
        scored.append((score, pid, sorted(fields or {"body"}), mode))
    scored.sort(key=lambda x: (-x[0], x[1]))
    results, by_title = [], {}
    for score, pid, fields, mode in scored:
        p = wiki.pages[pid]
        key = (p["type"], _title_key(p.get("title") or p["id"]))
        if key in by_title:
            by_title[key].setdefault("duplicates", []).append(pid)
            continue
        if len(results) == limit:
            continue
        r = {"id": pid, "title": p.get("title") or p["id"], "url": wiki.url(pid),
             "kind": p["type"], "status": p.get("status"),
             "description": p.get("description") or "", "matched": fields,
             "matched_words": mode, "_score": score}
        if hypothesis(p):
            r["hypothesis"] = hypothesis(p)
        if p.get("canonical"):
            r["canonical"] = True
        elif p.get("canonical_page"):
            r["canonical_page"] = p["canonical_page"]
        if currency(p):
            r["currency"] = currency(p)
        by_title[key] = r
        results.append(r)
    return {"query": query, "total_matches": total, "results": results, "engine": "fts5"}


# Scope: which learners, settings, outcomes and designs a claim's evidence covers (claim-index/, 2026-12-19).
# Model-coded per study result and not checked by a person; eval/claim-index/AGREEMENT.md says how far two
# models agree on each field. "?" (and "unknown" for population_band) means the study text does not say.
SCOPE_FIELDS = ("variable", "outcome", "timing", "direction", "design", "setting", "duration", "age",
                "expertise", "knowledge_type", "population_band")
SCOPE_NOTE = ("Scope is coded by a model from each study's abstract or text, per result, and has not been "
              "checked by a person; '?' or 'unknown' means the study text does not say. "
              "Agreement between two models per field: eval/claim-index/AGREEMENT.md.")


def _scope_filter(scope) -> dict:
    if not isinstance(scope, dict) or not scope:
        raise ToolError(f"scope must be an object of field: value(s); fields are {list(SCOPE_FIELDS)}")
    out = {}
    for f, v in scope.items():
        if f not in SCOPE_FIELDS:
            raise ToolError(f"unknown scope field {f!r}; fields are {list(SCOPE_FIELDS)}")
        vals = [v] if isinstance(v, str) else list(v or [])
        if not vals or not all(isinstance(x, str) for x in vals):
            raise ToolError(f"scope field {f!r} takes a value or a list of values")
        out[f] = set(vals)
    return out


def scope_summary(rows: list[dict]) -> dict:
    """What a claim's coded findings cover: stated values per field with their counts, and the effect
    sizes as printed. Never a verdict and never a pooled effect."""
    summary = {"findings": len(rows), "entries": len({r.get("entry") for r in rows})}
    for f in SCOPE_FIELDS:
        counts = {}
        for r in rows:
            counts[r.get(f, "?")] = counts.get(r.get(f, "?"), 0) + 1
        summary[f] = dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))
    summary["effects"] = [dict(e, entry=r.get("entry")) for r in rows for e in r.get("effects") or []][:40]
    summary["note"] = SCOPE_NOTE
    return summary


def tool_search(wiki: Wiki, query: str, kind: str | None = None, limit: int = 10,
                intent: str = "auto", kinds: list | None = None, scope: dict | None = None) -> dict:
    """Keyword search, scored title > id > description > body, kept to the kinds the question asks for.
    `kind` or `kinds` restricts the kinds directly; otherwise `intent` (recommend, evidence, explain,
    exemplar, any) names them, and `auto` (the default) routes the question by INTENT_RULES. The result
    says which intent was used and how it was chosen, so a caller can override it."""
    if not isinstance(query, str) or not query.strip():
        raise ToolError("query must be a non-empty string")
    if scope is not None:
        return _search_scoped(wiki, query, _scope_filter(scope), limit)
    if kind and kind not in wiki.resolve_map:
        raise ToolError(f"unknown kind {kind!r}; kinds are {wiki.kinds}")
    if kinds:
        bad = [k for k in kinds if k not in wiki.resolve_map]
        if bad:
            raise ToolError(f"unknown kind(s) {bad}; kinds are {wiki.kinds}")
    if intent not in (*INTENT_KINDS, "any", "auto", None):
        raise ToolError(f"unknown intent {intent!r}; intents are {sorted(INTENT_KINDS)}, 'any' and 'auto'")
    routed_by, chosen = None, None
    if kind:
        keep = None
    elif kinds:
        keep, routed_by = list(dict.fromkeys(kinds)), "caller"
    elif intent in INTENT_KINDS:
        chosen, routed_by = intent, "caller"
        keep = INTENT_KINDS[intent]
    elif intent in ("auto", None):
        chosen = route_intent(query)
        routed_by = "rules" if chosen else None
        keep = INTENT_KINDS.get(chosen) if chosen else None
    else:
        keep = None
    if keep and len(keep) == 1:
        kind, keep = keep[0], None
    if keep:
        out = {"query": query, "total_matches": 0, "results": []}
        for k in keep:
            r = tool_search(wiki, query, kind=k, limit=limit, intent="any")
            out["total_matches"] += r.get("total_matches") or 0
            out["results"] += r["results"]
            out.setdefault("engine", r.get("engine"))
        out["results"].sort(key=lambda x: -(x.get("_score") or 0))
        out["results"] = out["results"][:max(1, min(int(limit or 10), 50))]
        for x in out["results"]:
            x.pop("_score", None)
        out.update({"intent": chosen, "routed_by": routed_by, "kinds": keep})
        return out
    res = _tool_search_one(wiki, query, kind, limit)
    for x in res["results"]:
        x.pop("_score", None)
    res.update({"intent": chosen, "routed_by": routed_by, "kinds": [kind] if kind else None})
    return res


def _search_scoped(wiki: Wiki, query: str, want: dict, limit: int) -> dict:
    """Claims matching the words whose evidence has at least one coded result in the scope asked for,
    every field holding in the same result. Claims with no coded scope are counted, never guessed."""
    limit = max(1, min(int(limit or 10), 50))
    res = _tool_search_one(wiki, query, "claim", 500, cap=500)
    kept, unscoped, outside = [], 0, 0
    for x in res["results"]:
        rows = wiki.claim_scope(x["id"].partition("/")[2])
        if rows is None:
            unscoped += 1
            continue
        hits = [r for r in rows if all(r.get(f) in vals for f, vals in want.items())]
        if not hits:
            outside += 1
            continue
        x.pop("_score", None)
        x["scope_match"] = {"findings": len(hits), "of": len(rows),
                            "entries": sorted({r.get("entry") for r in hits})}
        kept.append(x)
    return {"query": query, "scope": {f: sorted(v) for f, v in want.items()}, "kinds": ["claim"],
            "total_matches": len(kept), "results": kept[:limit],
            "word_matches_read": len(res["results"]), "without_coded_scope": unscoped,
            "outside_scope": outside, "note": SCOPE_NOTE}


def _tool_search_one(wiki: Wiki, query: str, kind: str | None, limit: int, cap: int = 50) -> dict:
    limit = max(1, min(int(limit or 10), cap))
    terms = [t for t in _tokens(query) if len(t) > 1]
    if not terms:
        raise ToolError("query has no searchable words")
    phrase = " ".join(terms)
    indexed = _search_indexed(wiki, query, terms, phrase, kind, limit)
    if indexed is not None:
        return indexed
    scored = []
    for pid, p in wiki.pages.items():
        if kind and p["type"] != kind:
            continue
        title = " ".join(_tokens(p.get("title") or ""))
        slug = " ".join(_tokens(p["id"]))
        desc = " ".join(_tokens(p.get("description") or ""))
        score, fields = 0.0, set()
        for t in terms:
            for name, text, weight in (("title", title, 6), ("id", slug, 4), ("description", desc, 2)):
                if re.search(rf"\b{re.escape(t)}", text):
                    score += weight
                    fields.add(name)
        if phrase in title:
            score += 10
        if score == 0 and len(terms) > 0:
            body = wiki.text(pid).lower()
            hits = sum(1 for t in terms if t in body)
            if hits == len(terms):
                score, fields = 1.0, {"body"}
        if score:
            # A stub ranks below a written page on the same words.
            if p.get("status") == "draft":
                score *= 0.8
            scored.append((score, pid, sorted(fields)))
    scored.sort(key=lambda x: (-x[0], x[1]))
    results = []
    for score, pid, fields in scored[:limit]:
        p = wiki.pages[pid]
        results.append({"id": pid, "title": p.get("title") or p["id"], "url": wiki.url(pid),
                        "kind": p["type"], "status": p.get("status"),
                        "description": p.get("description") or "", "matched": fields, "_score": score})
        if currency(p):
            results[-1]["currency"] = currency(p)
        if hypothesis(p):
            results[-1]["hypothesis"] = hypothesis(p)
    return {"query": query, "total_matches": len(scored), "results": results}


def tool_fetch(wiki: Wiki, id: str) -> dict:
    matches = wiki.resolve(id)
    if not matches:
        raise ToolError(f"no page {id!r}; ids look like 'claim/<slug>' — take them from search")
    if len(matches) > 1:
        raise ToolError(f"{id!r} names a page in {len(matches)} kinds: "
                        f"{[m['id'] for m in matches]}; ask for one of those ids")
    pid = matches[0]["id"]
    p = wiki.pages[pid]
    text = wiki.text(pid)
    fm = frontmatter(text)
    return {
        "id": pid,
        "title": p.get("title") or p["id"],
        "url": wiki.url(pid),
        "text": text,
        "metadata": {
            "kind": p["type"],
            "path": p["path"],
            "status": p.get("status"),
            "trust_tier": trust_tier(fm),
            "hypothesis": hypothesis(p),
            "currency": currency(p),
            "aliases": p.get("aliases") or [],
            "generated": jsonable(fm.get("generated")),
            "resolved_from": id if matches[0]["via_alias"] else None,
            "scope": (scope_summary(wiki.claim_scope(p["id"])) if p["type"] == "claim"
                      and wiki.claim_scope(p["id"]) is not None else None),
            "note": UNVERIFIED_NOTE,
        },
    }


def tool_resolve(wiki: Wiki, slug: str, kind: str | None = None) -> dict:
    if kind and kind not in wiki.resolve_map:
        raise ToolError(f"unknown kind {kind!r}; kinds are {wiki.kinds}")
    matches = wiki.resolve(slug, kind)
    for m in matches:
        p = wiki.pages[m["id"]]
        m.update(title=p.get("title"), status=p.get("status"), path=p["path"], url=wiki.url(m["id"]))
        if hypothesis(p):
            m["hypothesis"] = hypothesis(p)
    return {"slug": slug, "kind": kind, "resolved": bool(matches), "matches": matches}


def tool_backlinks(wiki: Wiki, id: str) -> dict:
    matches = wiki.resolve(id)
    if len(matches) != 1:
        raise ToolError(f"{id!r} resolves to {[m['id'] for m in matches] or 'nothing'}; "
                        "pass one id like 'principle/<slug>'")
    pid = matches[0]["id"]
    kind, slug = pid.split("/", 1)
    by_folder = wiki.edges.get(wiki.folder_of.get(kind, ""), {}).get(slug, {})
    links = []
    for folder, items in sorted(by_folder.items()):
        for it in items:
            src = f"{wiki.kind_of.get(folder, folder)}/{it['slug']}"
            row = {"id": src, "title": (wiki.pages.get(src) or {}).get("title")}
            if "polarity" in it:
                row["marker"] = f"[{it['polarity']}{it.get('strength', '')}]"
            links.append(row)
    return {"id": pid, "count": len(links), "backlinks": links,
            "note": "A marker is how the linking page tags its use of this claim: + supports, "
                    "~ mixed or contextual, - contradicts; S/M/W strong/moderate/weak."
                    if kind == "claim" else None}


def tool_why(wiki: Wiki, claim: str) -> dict:
    """check_research.why() is the acceptance test for the research layer, and
    it prints. Its output is captured rather than re-implemented, so the tool
    and the command can never disagree."""
    matches = wiki.resolve(claim, "claim")
    if not matches:
        raise ToolError(f"no claim {claim!r}")
    slug = matches[0]["slug"]
    import check_research

    buf, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
        code = check_research.why(slug)
    return {"claim": f"claim/{slug}", "exit_code": code, "traversal": buf.getvalue(),
            "stderr": err.getvalue() or None}


def _situation_index(wiki: Wiki) -> dict:
    if not hasattr(wiki, "_situations"):
        path = wiki.root / "situation-index.json"
        wiki._situations = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
    if wiki._situations is None:
        raise ToolError("situation-index.json is missing; run scripts/build_situation_index.py")
    return wiki._situations


def tool_situations(wiki: Wiki, tags: list | None = None, text: str | None = None,
                    page: str | None = None, tested_only: bool = False, limit: int = 10) -> dict:
    """What the principle and pattern pages say to change for given learners, goals and
    settings: the rows of their "Fitting the design to a situation" tables
    (situation-index.json), grouped by page. Pages covering more of the requested tags
    come first. With no arguments, the tag vocabulary."""
    idx = _situation_index(wiki)
    vocab = idx["tags"]
    tags = [t.strip().strip("`").lower() for t in (tags or []) if str(t).strip()]
    if not tags and not text and not page:
        groups = {}
        for tag, t in vocab.items():
            groups.setdefault(t["group"], []).append({"tag": tag, "field": t["field"], "meaning": t["meaning"],
                                                      "rows": t["rows"], "pages": t["pages"]})
        return {"vocabulary": groups, "pages_with_tables": len(idx["pages"]), "rows": len(idx["rows"]),
                "note": "Pass tags (e.g. ['novice', 'online-self-paced', 'procedure']) for the rows that "
                        "speak to them, text for words in a row's situation cell (e.g. 'second language'), "
                        "or page for one page's whole table."}
    unknown = [t for t in tags if t not in vocab]
    if unknown:
        raise ToolError(f"unknown tag(s) {unknown}; tags are {sorted(vocab)}")
    page_key = None
    if page:
        matches = [m for m in wiki.resolve(page) if m["kind"] in ("principle", "pattern", "element", "design")]
        if not matches:
            raise ToolError(f"no principle, pattern, element or design {page!r}")
        page_key = f"{wiki.folder_of[matches[0]['kind']]}/{matches[0]['slug']}"
    words = [w for w in _tokens(text or "") if len(w) > 1]
    limit = max(1, min(int(limit or 10), 50))
    grouped = {}
    for r in idx["rows"]:
        if page_key and r["page"] != page_key:
            continue
        if tested_only and r["basis_kind"] != "claim":
            continue
        carried = set(r["tags"]) | set(r["inferred_tags"])
        hit = [t for t in tags if t in carried]
        if tags and not hit:
            continue
        if words and not all(re.search(rf"\b{re.escape(w)}", r["if"].lower()) for w in words):
            continue
        grouped.setdefault(r["page"], []).append((hit, r))
    out = []
    for key, rows in grouped.items():
        folder, slug = key.split("/", 1)
        pid = f"{wiki.kind_of.get(folder, folder)}/{slug}"
        covers = sorted({t for hit, _ in rows for t in hit}, key=tags.index)
        meta = idx["pages"].get(key, {})
        out.append({
            "id": pid, "title": meta.get("title") or slug,
            "url": wiki.url(pid) if pid in wiki.pages else None,
            "covers": covers,
            "facts": meta.get("facts", []),
            "rows": [{"if": r["if"], "change": r["change"], "basis": r["basis"], "basis_kind": r["basis_kind"],
                      "claims": [f"claim/{c['id']}" + (f" [{c['marker']}]" if c.get("marker") else "")
                                 for c in r["claims"]],
                      "tags": r["tags"], "inferred_tags": r["inferred_tags"]} for _, r in rows],
        })
    out.sort(key=lambda p: (-len(p["covers"]), -sum(x["basis_kind"] == "claim" for x in p["rows"]), p["id"]))
    return {"tags": tags, "text": text, "page": page, "pages_matched": len(out), "pages": out[:limit],
            "note": "Each row's basis is a claim link with its marker, or 'untested'; a claim carried to "
                    "learners or settings it did not test says so in the basis. inferred_tags were read "
                    "from the row's wording, not written as tags. " + UNVERIFIED_NOTE}


def _schema(props: dict, required: list[str]) -> dict:
    return {"type": "object", "properties": props, "required": required, "additionalProperties": False}


def tool_definitions(wiki: Wiki) -> list[dict]:
    kinds = {"type": "string", "enum": wiki.kinds, "description": "Restrict to one kind of page."}
    ro = {"readOnlyHint": True, "openWorldHint": False}
    return [
        {"name": "search", "annotations": ro,
         "description": "Search the Learning Design Wiki (principles, elements, patterns, designs, strategies, "
                        "processes, methods, theories, learner variables and empirical claims). Returns "
                        "ids of the form '<kind>/<slug>' for fetch. " + UNVERIFIED_NOTE,
         "inputSchema": _schema({"query": {"type": "string"}, "kind": kinds,
                                 "kinds": {"type": "array", "items": {"type": "string", "enum": wiki.kinds},
                                           "description": "Keep only these kinds of page."},
                                 "intent": {"type": "string", "default": "auto",
                                            "enum": ["auto", "recommend", "evidence", "explain", "exemplar", "any"],
                                            "description": "What the question asks for. recommend keeps patterns, "
                                                           "strategies, designs and principles; evidence keeps "
                                                           "claims; exemplar keeps designs and products; explain "
                                                           "and any keep every kind. auto (default) decides from "
                                                           "the wording and says so in the result; pass it when "
                                                           "you know."},
                                 "scope": {"type": "object",
                                           "description": "Keep only claims with a coded study result in this "
                                                          "scope, every field holding in the same result, e.g. "
                                                          "{\"population_band\": \"postsecondary\", \"timing\": "
                                                          "[\"delayed\", \"transfer\"]}. Fields: "
                                                          + ", ".join(SCOPE_FIELDS) + "; values from "
                                                          "evidence-dimensions.json. Model-coded, not checked "
                                                          "by a person.",
                                           "propertyNames": {"enum": list(SCOPE_FIELDS)}},
                                 "limit": {"type": "integer", "minimum": 1, "maximum": 50, "default": 10}},
                                ["query"])},
        {"name": "fetch", "annotations": ro,
         "description": "The full markdown of one wiki page, by an id from search ('claim/<slug>'). "
                        "Retired slugs still resolve. Metadata carries status and trust_tier, and for a "
                        "claim its coded scope: learners, settings, outcomes, timing, designs and the "
                        "effect sizes as printed, per study result.",
         "inputSchema": _schema({"id": {"type": "string"}}, ["id"])},
        {"name": "resolve", "annotations": ro,
         "description": "Resolve a slug to the page it names, including slugs retired by a rename "
                        "(aliases). Without kind, returns every kind the slug exists in — the same slug "
                        "can be, say, both a process and a strategy.",
         "inputSchema": _schema({"slug": {"type": "string"}, "kind": kinds}, ["slug"])},
        {"name": "backlinks", "annotations": ro,
         "description": "Which pages link to this one. For a claim, each backlink carries the evidence "
                        "marker the linking page gave it, e.g. [+S] or [~M].",
         "inputSchema": _schema({"id": {"type": "string"}}, ["id"])},
        {"name": "why", "annotations": ro,
         "description": "Why the wiki believes a claim: its structured evidence records, the research "
                        "release and protocol behind each, and what is contested. Records that are not "
                        "published findings (simulations, telemetry) are labelled loudly. Most claims "
                        "have no structured record yet, and the result says so.",
         "inputSchema": _schema({"claim": {"type": "string"}}, ["claim"])},
        {"name": "situations", "annotations": ro,
         "description": "For a learner and context analysis: what the converted principle and pattern pages "
                        "say to change for given learners, goals and settings, with the basis for each "
                        "change (a claim with its evidence marker, or 'untested'). Tags come from "
                        "evidence-dimensions.json: learners (novice, advanced, child, adolescent, adult, "
                        "adult-workplace...), goal (procedure, concept, principle, verbal-association, "
                        "complex-skill, attitude-motivation) and context (classroom, online-self-paced, "
                        "online-instructor-led, workplace-clinical, single-session...). Call with no "
                        "arguments for the vocabulary. Pages covering more of the tags come first.",
         "inputSchema": _schema({"tags": {"type": "array", "items": {"type": "string"}},
                                 "text": {"type": "string",
                                          "description": "Words that must appear in a row's situation cell, "
                                                         "e.g. 'second language' or 'stakes'."},
                                 "page": {"type": "string", "description": "One page's whole table, "
                                                                           "e.g. 'principle/feedback-loops'."},
                                 "tested_only": {"type": "boolean", "default": False,
                                                 "description": "Only rows whose basis cites a claim."},
                                 "limit": {"type": "integer", "minimum": 1, "maximum": 50, "default": 10}},
                                [])},
    ]


TOOLS = {"search": tool_search, "fetch": tool_fetch, "resolve": tool_resolve,
         "backlinks": tool_backlinks, "why": tool_why, "situations": tool_situations}


# ---------------------------------------------------------------------------
# JSON-RPC
# ---------------------------------------------------------------------------

def call_tool(wiki: Wiki, name: str, args: dict) -> dict:
    fn = TOOLS.get(name)
    if fn is None:
        return {"isError": True, "content": [{"type": "text", "text":
                f"Unknown tool: {name}. Available tools: {', '.join(TOOLS)}. If your client still "
                f"lists this tool, its tool list is stale — reconnect to refresh it."}]}
    try:
        # Checked against the signature before the call, so a TypeError raised
        # INSIDE a tool is a bug that surfaces, not "bad arguments".
        inspect.signature(fn).bind(wiki, **(args or {}))
    except TypeError as exc:
        return {"isError": True, "content": [{"type": "text", "text":
                f"Tool '{name}' got bad arguments ({exc}). Check them against its input schema."}]}
    try:
        result = fn(wiki, **(args or {}))
    except ToolError as exc:
        return {"isError": True, "content": [{"type": "text", "text": f"Tool '{name}': {exc}"}]}
    # Structured content for clients that read it, and the same object as text
    # for those that do not — the spec says a tool returning structured content
    # SHOULD also return it serialised.
    return {"structuredContent": result,
            "content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False, indent=1)}]}


def handle(wiki: Wiki, msg: dict) -> dict | None:
    """One JSON-RPC message in, one response out (None for a notification)."""
    mid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}

    def ok(result):
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    def err(code, message):
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}

    if mid is None:  # notifications (initialized, cancelled) need no answer
        return None
    if method == "initialize":
        asked = params.get("protocolVersion")
        version = asked if asked in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0]
        return ok({"protocolVersion": version, "capabilities": {"tools": {}},
                   "serverInfo": SERVER_INFO,
                   "instructions": "Read-only access to the Learning Design Wiki. Start with search, "
                                   "then fetch. " + UNVERIFIED_NOTE})
    if method == "ping":
        return ok({})
    if method == "tools/list":
        return ok({"tools": tool_definitions(wiki)})
    if method == "tools/call":
        if not params.get("name"):
            return err(-32602, "tools/call requires params.name")
        return ok(call_tool(wiki, params["name"], params.get("arguments") or {}))
    return err(-32601, f"method not found: {method}")


def serve_stdio(wiki: Wiki) -> None:
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as exc:
            out = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"parse error: {exc}"}}
        else:
            out = handle(wiki, msg) if isinstance(msg, dict) else {
                "jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "batches are not supported"}}
        if out is not None:
            sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
            sys.stdout.flush()


def serve_http(wiki: Wiki, port: int, host: str) -> None:
    """Stateless Streamable HTTP: POST /mcp with one JSON-RPC message, answered
    with one JSON response. No sessions and no server-initiated messages, which
    is all a read-only tools server needs."""
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    class Handler(BaseHTTPRequestHandler):
        def _send(self, status, body=None):
            data = b"" if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            if body is not None:
                self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self):
            if self.path.rstrip("/") != "/mcp":
                return self._send(404, {"error": "POST to /mcp"})
            try:
                msg = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)))
            except (ValueError, json.JSONDecodeError):
                return self._send(400, {"jsonrpc": "2.0", "id": None,
                                        "error": {"code": -32700, "message": "parse error"}})
            out = handle(wiki, msg) if isinstance(msg, dict) else None
            return self._send(202) if out is None else self._send(200, out)

        def do_GET(self):
            if self.path.rstrip("/") == "/mcp":
                # No server-to-client stream; the spec's answer for that is 405.
                return self._send(405, {"error": "this server does not open an SSE stream"})
            return self._send(200, {**SERVER_INFO, "tools": list(TOOLS), "endpoint": "/mcp"})

        def log_message(self, *a):
            pass

    print(f"learning-wiki MCP server on http://{host}:{port}/mcp", file=sys.stderr)
    ThreadingHTTPServer((host, port), Handler).serve_forever()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--http", type=int, metavar="PORT", help="serve stateless HTTP instead of stdio")
    ap.add_argument("--host", default="127.0.0.1", help="HTTP bind address (default 127.0.0.1)")
    ap.add_argument("--call", nargs=2, metavar=("TOOL", "JSON_ARGS"), help="run one tool and print it")
    args = ap.parse_args()
    wiki = Wiki()
    if args.call:
        result = call_tool(wiki, args.call[0], json.loads(args.call[1]))
        print(result["content"][0]["text"])
        return 1 if result.get("isError") else 0
    if args.http:
        serve_http(wiki, args.http, args.host)
    else:
        serve_stdio(wiki)
    return 0


if __name__ == "__main__":
    sys.exit(main())
