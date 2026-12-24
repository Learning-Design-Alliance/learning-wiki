#!/usr/bin/env python3
"""
lint.py — Health-check the ld-wiki.

Checks:
  1. Broken cross-links (/folder/slug.md link target not found)
  2. Claims pages missing evidence strength
  3. Claims pages missing a source with DOI/URL
  4. Principles missing at least one claim link
  5. Pages with status: draft and no description (empty or <!-- TODO -->)
  6. Unfilled ## Competing Claims sections on claim pages
  7. Conflict markers (<!-- CONFLICT: ... -->) — lists open conflicts for review
  8. status: stable pages with no `verified` entry — "stable" should mean a human
     actually checked it, not just that it looks finished

Usage:
    python3 scripts/lint.py [--fix] [--type <page_type>]
    --fix   : auto-promote pages that pass all checks from draft → review
"""

import json
import re
import sys
import argparse
import unicodedata
import urllib.parse
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent))
import okf_lib as ok
import hypothesis_lib
import simulator_line_lib

WIKI_ROOT = Path(__file__).parent.parent

# The checker had its own copy of the folder list too, and it was missing
# learner-variables — so for as long as that folder has existed, no page in
# it has been checked for a broken link, and the count printed at the top of
# every run was quietly 12 short. It said OK because it never looked.
# `sources` is appended because it holds pages but is not a content kind.
PAGE_TYPES = [*ok.CONTENT_FOLDERS, "sources"]

# OKF cross-links are plain relative markdown links: [Label](slug.md) or
# [Label](../folder/slug.md). Excludes parens-containing targets (e.g. a slug like
# "project-based_learning_(pbl).md") — a handful of known-good links with literal
# parentheses in the filename aren't matched; a narrower regex isn't worth the risk
# of merging adjacent links on the same line.
LINK_RE   = re.compile(r"\]\(([^)\s]+\.md)\)")
STATUS_RE = re.compile(r"^status:\s*(.+)$", re.MULTILINE)
DESC_RE   = re.compile(r"## Description\s*\n(.+?)(?=\n##|\Z)", re.DOTALL)


def all_pages() -> dict[str, Path]:
    """Return {slug_or_path: Path} for every .md page in the wiki."""
    pages = {}
    for page_type in PAGE_TYPES:
        folder = WIKI_ROOT / page_type
        for p in folder.glob("*.md"):
            pages[p.stem] = p
            pages[f"{page_type}/{p.stem}"] = p
    # Also root-level pages
    for p in WIKI_ROOT.glob("*.md"):
        pages[p.stem] = p
    return pages


DOC_FILES = {"CLAUDE.md", "README.md"}  # contain illustrative example paths, not real links


def each_page(pages: dict[str, Path]):
    """(slug, path) once per page FILE. all_pages() keys every page twice, by bare slug and by
    folder/slug, and the checks used to skip the folder-qualified keys to avoid seeing a page
    twice. But a bare slug shared by two folders keeps only the last folder's page, so the other
    pages with that slug, and every folder's index.md but one, were never checked: a link to a
    page that does not exist, written on principles/productive-failure.md (a slug strategies/
    also has), passed (2026-10-13)."""
    seen = set()
    for slug, path in pages.items():
        if path in seen:
            continue
        seen.add(path)
        yield path.stem, path


def check_broken_links(pages: dict[str, Path]) -> list[dict]:
    issues = []
    for slug, path in each_page(pages):
        if path.name in DOC_FILES:
            continue
        text = path.read_text(encoding="utf-8")
        # ok.iter_markdown_links matches the destination by paren BALANCE, so
        # a link to a page whose filename contains parentheses is seen. LINK_RE
        # could not see those at all (it stops at the first ')'), and this
        # check openly skipped them — while mkdocs could not resolve them
        # either, so they rendered as dead literal text. 58 such links were
        # live when this was changed, every one pointing at a real file.
        for _, _, target, is_angle in ok.iter_markdown_links(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            # A destination containing parens only parses inside <...>. It may
            # resolve on disk and still be broken in the rendered page, so flag
            # it separately rather than calling it fine.
            if ok.link_needs_angle_brackets(target) and not is_angle:
                issues.append({
                    "file": str(path.relative_to(WIKI_ROOT)),
                    "type": "link_needs_angle_brackets",
                    "detail": f"{target} contains parentheses and must be written as "
                              f"<{target}> to parse — run scripts/fix_links.py --apply",
                })
                continue
            # Percent-decode before hitting the filesystem. A markdown link to
            # a page whose filename contains an apostrophe, a question mark, a
            # comma or a quote MUST encode those characters to be a valid link
            # target, and mkdocs resolves the encoded form correctly — but this
            # check compared the still-encoded string against real filenames and
            # reported every one of them broken. Nine of this wiki's twenty
            # "broken" links were this false positive (the '%27what%27s_my_
            # emotion%3F%27_game_check-in.md' family), all of them links that
            # build fine under `mkdocs build --strict`.
            # The fragment is check_dead_anchors' job; only the file is tested here.
            file_part = target.split("#", 1)[0]
            target_path = (path.parent / urllib.parse.unquote(file_part)).resolve()
            if not target_path.exists():
                issues.append({
                    "file": str(path.relative_to(WIKI_ROOT)),
                    "type": "broken_link",
                    "detail": f"{target} (from {path.relative_to(WIKI_ROOT)}) not found",
                })
    return issues


# python-markdown's toc extension turns each heading into an anchor with this
# transform, and mkdocs.yml enables `toc` with no custom slugify — so this is
# the id an `### Author Year` heading actually gets in the built site. Kept as
# a local copy rather than importing markdown, because lint.py runs in CI
# *before* the docs dependencies are installed.
def _heading_anchor(heading: str, separator: str = "-") -> str:
    v = unicodedata.normalize("NFKD", heading).encode("ascii", "ignore").decode("ascii")
    v = re.sub(r"[^\w\s-]", "", v).strip().lower()
    return re.sub(r"[%s\s]+" % separator, separator, v)


HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.M)


# attr_list (enabled in mkdocs.yml) lets a heading name its own id:
#     #### A {: #letter-a }
# which overrides the slugified one. build_indexes.py uses this for the A-Z
# jump bars on large section indexes, so a check that ignored it would call
# every one of those jump links dead.
ATTR_ID_RE = re.compile(r"\{:?\s*#([^\s}]+)[^}]*\}\s*$")


def page_anchors(text: str) -> set[str]:
    """Every anchor the built page will expose: explicit attr_list ids, plus
    slugified headings with toc's duplicate suffixes (`foo`, `foo_1`, ...)."""
    anchors, counts = set(), defaultdict(int)
    for h in HEADING_RE.findall(text):
        explicit = ATTR_ID_RE.search(h)
        if explicit:
            anchors.add(explicit.group(1))
            continue
        base = _heading_anchor(h)
        if not base:
            continue
        n = counts[base]
        counts[base] += 1
        anchors.add(base if n == 0 else f"{base}_{n}")
    return anchors


def check_dead_anchors(pages: dict[str, Path]) -> list[dict]:
    """A link's fragment is as capable of being dead as its path, and nothing
    was looking at it. check_broken_links splits the destination at '#' and
    tests only the file; `mkdocs build --strict` downgrades a missing anchor to
    INFO and so does not fail on it either. That is the same blind spot that
    let 118 dead parenthesis links render as literal text for weeks.

    It matters most for claim pages, whose whole subclaim convention is
    `[-> Author Year](#author-year)` pointing at an `### Author Year` heading in
    the same page's ## Evidence section. A subclaim whose anchor does not
    resolve silently stops being traceable to its study."""
    issues, anchor_cache = [], {}

    def anchors_for(path: Path) -> set[str]:
        key = str(path)
        if key not in anchor_cache:
            try:
                anchor_cache[key] = page_anchors(path.read_text(encoding="utf-8"))
            except OSError:
                anchor_cache[key] = set()
        return anchor_cache[key]

    for slug, path in each_page(pages):
        if path.name in DOC_FILES:
            continue
        text = path.read_text(encoding="utf-8")
        anchor_cache[str(path)] = page_anchors(text)
        for _, _, target, _ in ok.iter_markdown_links(text):
            if target.startswith(("http://", "https://", "mailto:")) or "#" not in target:
                continue
            file_part, _, frag = target.partition("#")
            if not frag:
                continue
            frag = urllib.parse.unquote(frag)
            if file_part:
                target_path = (path.parent / urllib.parse.unquote(file_part)).resolve()
                if not target_path.exists():
                    continue          # already reported as a broken_link
            else:
                target_path = path
            if frag not in anchors_for(target_path):
                issues.append({
                    "file": str(path.relative_to(WIKI_ROOT)),
                    "type": "dead_anchor",
                    "detail": f"#{frag} -> no such heading in "
                              f"{target_path.name if file_part else 'this page'}",
                })
    return issues


# A conflicted merge leaves these at the start of a line. Anchored to line
# start so a page that legitimately discusses the markers in prose or inside
# a fenced code block (this wiki documents git workflow in places) is not
# flagged for mentioning them mid-sentence.
MERGE_MARKER_RE = re.compile(r"^(<{7}|={7}|>{7})(\s|$)", re.M)


def check_merge_markers(pages: dict[str, Path]) -> list[dict]:
    """Unresolved VCS conflict markers left in a page.

    Nothing was looking for these, and the gap is not theoretical: a
    `git stash pop` on the droplet conflicted in one claim page, and this
    script then reported "Total issues: 0" with `<<<<<<<` sitting in the file.
    A page in that state renders the markers as literal text on the site and
    silently carries both versions of whatever was in conflict.

    The `[Conflicts]` check next door is about competing claims between pages,
    not merge conflicts, which makes its OK line actively misleading here."""
    issues = []
    for slug, path in each_page(pages):
        text = path.read_text(encoding="utf-8")
        hits = MERGE_MARKER_RE.findall(text)
        if hits:
            first = MERGE_MARKER_RE.search(text)
            line_no = text[:first.start()].count("\n") + 1
            issues.append({
                "file": str(path.relative_to(WIKI_ROOT)),
                "type": "merge_conflict_markers",
                "detail": f"{len(hits)} unresolved conflict marker(s), first at line {line_no} "
                          f"— resolve the merge before committing",
            })
    return issues


_CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
_RISKY_FM_RE = re.compile(r"^ *-? *[A-Za-z_]+: +(?![\"'])(?:[^\n]*(?::\s| #)|[\[\]{}&*!|>%@`])", re.M)


def check_page_text(pages: dict[str, Path]) -> list[dict]:
    """Frontmatter that YAML cannot parse, and control characters anywhere on a page.

    Both pass every other check while hiding the page from the tools: on 2026-10-20 six claims
    read as having no evidence because a hand-edited title carried an unquoted ': ' or a
    citation carried a \\x15 left over from PDF extraction, so their `sources` never loaded."""
    import yaml
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    issues = []
    for slug, path in each_page(pages):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(WIKI_ROOT))
        m = _CONTROL_RE.search(text)
        if m:
            line = text.count("\n", 0, m.start()) + 1
            issues.append({"file": rel, "type": "control_character",
                           "detail": f"line {line}: control character {m.group(0)!r}"})
        if text.startswith("---\n"):
            end = text.find("\n---", 4)
            # Full YAML parsing of every page costs a minute without libyaml, so parse only the
            # frontmatter carrying an unquoted value of the kinds that break it: one containing
            # ': ' or ' #', or opening with a YAML indicator character.
            if not _RISKY_FM_RE.search(text[4:end]):
                continue
            try:
                yaml.load(text[4:end], Loader=loader)
            except Exception as e:
                issues.append({"file": rel, "type": "frontmatter_unparseable",
                               "detail": str(e).splitlines()[0][:160]})
    return issues


def check_draft_no_description(pages: dict[str, Path]) -> list[dict]:
    issues = []
    for slug, path in each_page(pages):
        text = path.read_text(encoding="utf-8")
        status_m = STATUS_RE.search(text)
        if not status_m or status_m.group(1).strip() != "draft":
            continue
        desc_m = DESC_RE.search(text)
        if not desc_m:
            continue
        desc_body = desc_m.group(1).strip()
        if not desc_body or "<!-- TODO" in desc_body:
            issues.append({
                "file": str(path.relative_to(WIKI_ROOT)),
                "type": "draft_no_description",
                "detail": "status: draft but description is empty or TODO",
            })
    return issues


def check_claims_missing_evidence(pages: dict[str, Path]) -> list[dict]:
    issues = []
    claims_folder = WIKI_ROOT / "claims"
    if not claims_folder.exists():
        return issues
    for path in claims_folder.glob("*.md"):
        if path.stem == "index":
            continue
        text = path.read_text(encoding="utf-8")
        # Check evidence strength in frontmatter
        if not re.search(r"evidence_strength:\s*\S+", text):
            issues.append({
                "file": str(path.relative_to(WIKI_ROOT)),
                "type": "claim_no_evidence_strength",
                "detail": "evidence_strength missing from frontmatter",
            })
        # Check for at least one DOI or URL in evidence table.
        #
        # Skipped for status: draft, which CLAUDE.md defines as "skeleton or
        # stub; content not reviewed" — a draft claim having no evidence yet
        # is the expected state, not a defect, and the status field exists to
        # say so. This mirrors the rest of this module:
        # check_draft_no_description only fires on drafts and
        # check_stable_unverified only on stable. The unenriched backlog stays
        # visible — wiki_health_check.py counts every draft and TODO page for
        # the health dashboard — it just doesn't fail CI for pages that are
        # honestly labelled unfinished. A claim promoted to review or stable
        # is held to the full standard again.
        status_m = STATUS_RE.search(text)
        if status_m and status_m.group(1).strip() == "draft":
            continue
        # A claim kept without a locator because principles, patterns or design pages lean on
        # it says so in its `> **Evidence quality** ·` line (CLAUDE.md, the 2026-10-15 quality
        # rule): the gap is stated on the page, not hidden, so it is not a lint failure.
        if "\n> **Evidence quality** ·" in text:
            continue
        evidence_section = ok.get_section(text, "Evidence")
        if evidence_section is not None:
            if not re.search(r"https?://|doi\.org|10\.\d{4}", evidence_section):
                issues.append({
                    "file": str(path.relative_to(WIKI_ROOT)),
                    "type": "claim_no_doi",
                    "detail": "Evidence section has no DOI or URL",
                })
            elif not re.search(r"10\.\d{4,9}/", evidence_section) and report_state(path.stem) != "pass":
                # A URL alone (an ERIC record, PubMed, Google Scholar) is not a DOI, and CLAUDE.md's claim
                # rule asks for one or for a report that shows sound research (scripts/report_quality.py).
                # Reported as a warning, not counted (maintainer, 2026-11-22).
                issues.append({
                    "file": str(path.relative_to(WIKI_ROOT)),
                    "type": "claim_url_only",
                    "detail": "Evidence cites a URL but no DOI, and its report " + (
                        "failed the quality check" if report_state(path.stem) == "fail" else "has not been judged"),
                    "warning": True,
                })
    return issues




_REPORTS = None


def report_state(slug):
    """'pass', 'fail' or None for the reports behind a claim with no DOI (scripts/report_quality.py)."""
    global _REPORTS
    if _REPORTS is None:
        import report_quality as rq
        have = rq.load()
        _REPORTS = {s: rq.standing_of(ids, have) for s, ids in rq.no_doi_claims().items()} if have else {}
    return _REPORTS.get(slug)


def check_principles_missing_claims(pages: dict[str, Path]) -> list[dict]:
    """A hypothesis principle (hypothesis_lib) rests on a simulation, not on claims, so it is
    not expected to link any."""
    issues = []
    principles_folder = WIKI_ROOT / "principles"
    if not principles_folder.exists():
        return issues
    for path in principles_folder.glob("*.md"):
        if path.stem == "index":
            continue
        text = path.read_text(encoding="utf-8")
        if hypothesis_lib.is_hypothesis(text):
            continue
        if "### Claims" not in text and "## Claims" not in text:
            continue
        # Find the claims section content
        claims_section = re.search(
            r"#{2,3} Claims\s*\n(.+?)(?=\n#{2,3}|\Z)", text, re.DOTALL
        )
        if not claims_section:
            continue
        body = claims_section.group(1).strip()
        has_real_link = bool(re.search(r"\]\((?:\.\./)?claims/", body))
        has_todo = "<!-- TODO" in body
        if not has_real_link and (has_todo or not body):
            issues.append({
                "file": str(path.relative_to(WIKI_ROOT)),
                "type": "principle_no_claim_link",
                "detail": "Principle has no linked claim pages",
            })
    return issues


def check_unfilled_competing_claims(pages: dict[str, Path]) -> list[dict]:
    issues = []
    claims_folder = WIKI_ROOT / "claims"
    if not claims_folder.exists():
        return issues
    for path in claims_folder.glob("*.md"):
        if path.stem == "index":
            continue
        text = path.read_text(encoding="utf-8")
        section = ok.get_section(text, "Competing Claims")
        if section is None:
            continue
        section = section.strip()
        if not section or "<!-- TODO" in section or section == "-":
            issues.append({
                "file": str(path.relative_to(WIKI_ROOT)),
                "type": "competing_claims_unfilled",
                "detail": "## Competing Claims is empty — check literature for contradicting findings",
            })
    return issues


def check_open_conflicts(pages: dict[str, Path]) -> list[dict]:
    """Find <!-- CONFLICT: ... --> markers anywhere in the wiki."""
    conflicts = []
    conflict_re = re.compile(r"<!--\s*CONFLICT:\s*(.+?)-->", re.DOTALL)
    for slug, path in each_page(pages):
        text = path.read_text(encoding="utf-8")
        for m in conflict_re.finditer(text):
            conflicts.append({
                "file": str(path.relative_to(WIKI_ROOT)),
                "type": "open_conflict",
                "detail": m.group(1).strip(),
            })
    return conflicts


def check_hypotheses(pages: dict[str, Path]) -> list[dict]:
    """A principle flagged as a simulator hypothesis must say so completely: flag, status,
    the simulator release behind it, the proposed study, and the banner line. An incomplete
    flag is how a model's prediction would come to read as research-based guidance
    (hypothesis_lib, maintainer 2026-11-27)."""
    issues = []
    for slug, path in each_page(pages):
        text = path.read_text(encoding="utf-8")
        if "hypothesis" not in text[:4000]:
            continue
        folder = path.relative_to(WIKI_ROOT).parts[0]
        for problem in hypothesis_lib.problems(text, folder):
            issues.append({"file": str(path.relative_to(WIKI_ROOT)), "type": "hypothesis",
                           "detail": problem})
    return issues


def check_questions(pages: dict[str, Path]) -> list[dict]:
    """The plain-language question pages (questions/*.md) keep their form, their plain words and their links."""
    import check_questions as cq
    return [{"file": p.split(": ", 1)[0], "type": "question", "detail": p.split(": ", 1)[1]} for p in cq.problems()]


def check_simulator_lines(pages: dict[str, Path]) -> list[dict]:
    """The one labelled line in which a page may say what LearnerSim predicts must be in its exact
    form, on its own, outside every section that holds evidence, and at most one a page; no other
    mention of the simulator is allowed on a page of design guidance (simulator_line_lib, maintainer
    2026-12-23)."""
    issues = []
    for slug, path in each_page(pages):
        folder, *rest = path.relative_to(WIKI_ROOT).parts
        if not rest:
            continue    # CLAUDE.md and the other root documents describe the line; they are not pages
        text = path.read_text(encoding="utf-8")
        if not simulator_line_lib.MENTION_RE.search(text):
            continue
        for problem in simulator_line_lib.problems(text, folder):
            issues.append({"file": str(path.relative_to(WIKI_ROOT)), "type": "simulator_line",
                           "detail": problem})
    return issues


def check_stable_unverified(pages: dict[str, Path]) -> list[dict]:
    """Flag status: stable pages with no `verified` entry in frontmatter. `evidence_strength`
    is a separate axis (strength of the underlying research) from `verified` (whether a human
    has actually checked THIS page) — a page can be evidence_strength: strong and still be
    entirely unverified."""
    issues = []
    for slug, path in each_page(pages):
        text = path.read_text(encoding="utf-8")
        status_m = STATUS_RE.search(text)
        if not status_m or status_m.group(1).strip() != "stable":
            continue
        if not re.search(r"^verified:\s*$", text, re.MULTILINE):
            issues.append({
                "file": str(path.relative_to(WIKI_ROOT)),
                "type": "stable_unverified",
                "detail": "status: stable but no verified entry — add one via "
                          "log_revision.py --verify once a human has actually checked it",
            })
    return issues


BANNER_LINE_RE = re.compile(r"^>\s*\*\*([^*]+)\*\*\s*·\s*\[[^\]]*\]\(index\.md\)\s*$")

# folder -> (banner label, frontmatter `type` value). Kept in step with
# scripts/add_type_banner.py's TYPE_LABELS, which is what writes them.
BANNER_TYPES = {
    "principles": ("Principle", "principle"),
    "elements": ("Element", "element"),
    "patterns": ("Pattern", "pattern"),
    "strategies": ("Strategy", "strategy"),
    "theories": ("Theory", "theory"),
    "processes": ("Design Process", "process"),
    "methods": ("Design Method", "method"),
    "designs": ("Design", "design"),
    "products": ("Product or Programme", "product"),
    "research-methods": ("Research Method", "research-method"),
    "learner-variables": ("Learner Variable", "learner-variable"),
    "claims": ("Claim", "claim"),
}


def check_type_banner(pages: dict[str, Path]) -> list[dict]:
    """Every content page carries a visible page-type banner under its H1
    (see scripts/add_type_banner.py for why: 73 slugs exist in more than
    one type folder, and mkdocs strips frontmatter out of the rendered
    page, so `type:` alone can't tell a reader which section they're in).

    Because that banner duplicates the frontmatter `type` into the body,
    the two can drift — so check all three agree: the banner exists, its
    label matches the folder the page actually lives in, and frontmatter
    `type` matches that folder too. Run
    `python3 scripts/add_type_banner.py --apply` to fix a missing or
    stale banner; a frontmatter/folder mismatch needs a human to decide
    which one is wrong (is this page misfiled, or mislabelled?)."""
    issues = []
    seen = set()
    for slug, path in pages.items():
        if "/" not in slug:
            continue
        folder = slug.split("/", 1)[0]
        if folder not in BANNER_TYPES or path.stem == "index" or path in seen:
            continue
        seen.add(path)
        label, expected_type = BANNER_TYPES[folder]
        rel = str(path.relative_to(WIKI_ROOT))
        text = path.read_text(encoding="utf-8")
        fm_lines, body = ok.split_frontmatter(text)
        declared = (ok.parse_frontmatter_scalars(fm_lines).get("type") or "").strip()

        if declared and declared != expected_type:
            issues.append({"type": "type_folder_mismatch", "file": rel,
                            "detail": f"frontmatter says type: {declared}, but the page is in "
                                      f"{folder}/ — expected {expected_type}"})

        lines = body.split("\n")
        h1_idx = next((i for i, l in enumerate(lines) if l.startswith("# ")), None)
        if h1_idx is None:
            issues.append({"type": "no_h1", "file": rel,
                            "detail": "page has no H1 heading, so it carries no type banner either"})
            continue
        scan = h1_idx + 1
        while scan < len(lines) and not lines[scan].strip():
            scan += 1
        m = BANNER_LINE_RE.match(lines[scan].strip()) if scan < len(lines) else None
        if not m:
            issues.append({"type": "missing_type_banner", "file": rel,
                            "detail": "no page-type banner under the H1 — run "
                                      "scripts/add_type_banner.py --apply"})
        elif m.group(1).strip() != label:
            issues.append({"type": "wrong_type_banner", "file": rel,
                            "detail": f"banner says '{m.group(1).strip()}' but the page is in "
                                      f"{folder}/ — expected '{label}'"})
    return issues


def check_manifest_integrity(pages: dict[str, Path]) -> list[dict]:
    """Validate sources/manifest.ndjson — every line must parse as JSON with the
    required fields for its status, per CLAUDE.md's Source Manifest schema."""
    issues = []
    manifest_path = WIKI_ROOT / "sources" / "manifest.ndjson"
    if not manifest_path.exists():
        return issues
    rel = str(manifest_path.relative_to(WIKI_ROOT))
    for lineno, line in enumerate(manifest_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as e:
            issues.append({"file": rel, "type": "manifest_invalid_json", "detail": f"line {lineno}: {e}"})
            continue
        missing = [k for k in ("id", "title", "status", "reviewed_at") if k not in entry]
        if missing:
            issues.append({"file": rel, "type": "manifest_missing_field",
                            "detail": f"line {lineno} ({entry.get('id', '?')}): missing {missing}"})
        if entry.get("status") not in ("ingested", "rejected"):
            issues.append({"file": rel, "type": "manifest_bad_status",
                            "detail": f"line {lineno} ({entry.get('id', '?')}): status={entry.get('status')!r}"})
        elif entry["status"] == "ingested" and not entry.get("pages") and not entry.get("candidates"):
            issues.append({"file": rel, "type": "manifest_ingested_no_pages",
                            "detail": f"line {lineno} ({entry.get('id', '?')}): status=ingested but no pages"})
        elif entry["status"] == "rejected" and not entry.get("reason"):
            issues.append({"file": rel, "type": "manifest_rejected_no_reason",
                            "detail": f"line {lineno} ({entry.get('id', '?')}): status=rejected but no reason"})
        # reason_code is absent on entries written before it existed, and the
        # manifest is append-only, so absence is legal. A code that IS present
        # must be one of the closed set, or it counts as nothing and discovery
        # cannot tell whether the source may be retried.
        if "reason_code" in entry and entry["reason_code"] not in ok.REJECTION_CODES:
            issues.append({"file": rel, "type": "manifest_bad_reason_code",
                            "detail": f"line {lineno} ({entry.get('id', '?')}): "
                                      f"reason_code={entry['reason_code']!r} is not one of "
                                      f"{sorted(ok.REJECTION_CODES)}"})
    return issues


def auto_promote(pages: dict[str, Path], all_issues: list[dict], dry_run: bool = False) -> int:
    """Promote draft pages with no issues to status: review."""
    issue_files = {i["file"] for i in all_issues}
    promoted = 0
    for slug, path in each_page(pages):
        rel = str(path.relative_to(WIKI_ROOT))
        if rel in issue_files:
            continue
        text = path.read_text(encoding="utf-8")
        if "status: draft" not in text:
            continue
        new_text = text.replace("status: draft", "status: review", 1)
        if not dry_run:
            path.write_text(new_text, encoding="utf-8")
        promoted += 1
    return promoted


def check_authority_conflicts(pages: dict[str, Path]) -> list[dict]:
    """Citations that contradict a verdict a human recorded in
    sources/authorities.ndjson.

    This is the ratchet. Repairing the pages alone does not survive the next
    enrichment batch — the model that invented a DOI for a book once will
    invent one again, and nothing in the corpus remembers that a person
    already established there is none. An authority is that memory, and this
    check is what gives it teeth: once ambrose-2010 is recorded, a
    reintroduced DOI fails CI rather than sitting on the page looking
    verified."""
    issues = []
    try:
        import authorities as au
        import check_citations as cc
    except Exception:
        return issues
    try:
        auth = au.load_authorities()
    except ValueError as e:
        return [{"type": "malformed_authority", "file": "sources/authorities.ndjson",
                 "detail": str(e)}]
    if not auth:
        return issues
    by_key = cc.load_all_citations()
    for key, entry in auth.items():
        for c in by_key.get(key, []):
            for why in au.contradictions(entry, c):
                issues.append({"type": "contradicts_authority", "file": c["source"],
                               "detail": why})
    return issues


# The keys a frontmatter `sources:` entry may carry. `q`, `i` and `n` are the
# evidence codes mirrored out of the body by sync_evidence_codes.py — see
# evidence-scales.json for what they mean.
SOURCE_ENTRY_KEYS = {"id", "resource", "title", "author", "q", "i", "n", "kind", "rigour"}
_SOURCE_KEY_RE = re.compile(r"^\s{4}([A-Za-z][\w-]*):")
_SOURCE_ITEM_RE = re.compile(r"^\s{2}- (?:id|[A-Za-z][\w-]*):")


def check_source_entry_keys(pages: dict[str, Path]) -> list[dict]:
    """Unexpected keys inside a frontmatter `sources:` entry.

    The narrow signal for a class of damage nothing else sees. A rewrite that
    lands on the wrong line can overwrite a YAML *key* — one pass replaced
    `resource: "https://doi.org/10.1016/j.learninstruc.2006.03.001"` with a
    paper's title, leaving an entry keyed `DeFT` and no resource field. That
    is still valid YAML and still a valid page, so the parser, mkdocs and
    every other check pass it; only the fact that `DeFT` is not one of the
    four keys this schema uses gives it away.

    Deliberately not a check for a *missing* `resource`: ten entries in the
    wiki legitimately have none, and flagging those would bury the signal in
    known-good noise."""
    issues = []
    for slug, path in pages.items():
        if "/" not in slug:
            continue
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        fm = text.split("\n---", 1)[0]
        m = re.search(r"^sources:\s*$(.*?)(?=^\S|\Z)", fm, re.M | re.S)
        if not m:
            continue
        for line in m.group(1).splitlines():
            km = _SOURCE_KEY_RE.match(line)
            if km and km.group(1) not in SOURCE_ENTRY_KEYS:
                issues.append({"type": "unknown_source_key", "file": slug,
                               "detail": f"sources entry has key {km.group(1)!r}; "
                                         f"expected one of "
                                         f"{', '.join(sorted(SOURCE_ENTRY_KEYS))} — a "
                                         f"rewrite may have overwritten the key itself"})
    return issues


def check_nav_coverage(pages: dict[str, Path]) -> list[dict]:
    """Every content folder appears in the mkdocs nav AND on the root hub.

    These are two hand-and-machine-maintained lists of the same set — the nav
    in mkdocs.yml, written by hand, and build_indexes.py's ROOT_INDEX_TYPES,
    which generates the hub's Knowledge Types section — and they drifted.
    `learner-variables` was in the nav and in neither PAGE_TYPES nor
    ROOT_INDEX_TYPES, so the sidebar offered a section the front page did not
    list, and, worse, that folder's own index.md was never regenerated: a
    folder absent from PAGE_TYPES is simply not iterated, so it kept whatever
    it was last written with. It said "1 entries" while twelve pages sat
    beside it, for weeks, with every check passing.

    Nothing could have caught that, because every check here reads pages and
    the defect was in which pages a generator visited. This reads the three
    lists and compares them."""
    import re
    issues = []
    folders = [f for f in ok.CONTENT_FOLDERS if (WIKI_ROOT / f).is_dir()]

    nav = (WIKI_ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    in_nav = set(re.findall(r"^\s+-\s+[^:]+:\s*([\w-]+)/index\.md\s*$", nav, re.M))

    hub = (WIKI_ROOT / "index.md").read_text(encoding="utf-8")
    in_hub = set(re.findall(r"^###\s+\[[^\]]+\]\(([\w-]+)/index\.md\)", hub, re.M))

    for folder in folders:
        missing = [name for name, seen in (("mkdocs.yml nav", folder in in_nav),
                                           ("index.md hub", folder in in_hub))
                   if not seen]
        if missing:
            issues.append({
                "type": "content_folder_not_listed",
                "file": f"{folder}/",
                "detail": (f"{len(list((WIKI_ROOT / folder).glob('*.md'))) - 1} pages, "
                           f"but the folder is missing from {' and '.join(missing)}"),
            })

    # The lists the two above cannot see: a folder missing from any of these
    # fails silently and differently. Adding `processes` and `methods` turned up
    # a *fourteenth* copy of the folder list — lint.py's own PAGE_TYPES, which
    # had never contained learner-variables, so no page in that folder had ever
    # been checked for a broken link and the count at the top of every run was
    # twelve short. It reported OK because it never looked. The copies that
    # simply mean "every content folder" now derive from okf_lib; these are the
    # ones that carry per-kind data and so must stay hand-written.
    sys.path.insert(0, str(Path(__file__).parent))
    import build_indexes, build_wiki_index, add_type_banner
    tables = [
        ("build_indexes.PAGE_TYPES", build_indexes.PAGE_TYPES,
         "its index is never regenerated from disk"),
        ("build_wiki_index.KINDS", build_wiki_index.KINDS,
         "its pages are absent from wiki-index.json, so the design-spec side "
         "cannot resolve a slug in this kind at all"),
        ("add_type_banner.TYPE_LABELS", add_type_banner.TYPE_LABELS,
         "its pages get no page-type banner"),
        ("lint.BANNER_TYPES", BANNER_TYPES,
         "check_type_banner skips the folder entirely"),
    ]
    for folder in folders:
        for name, table, consequence in tables:
            if folder not in table:
                issues.append({
                    "type": "content_folder_not_in_table",
                    "file": f"{folder}/",
                    "detail": f"folder is absent from {name}, so {consequence}",
                })
    return issues


def check_page_identity(pages: dict[str, Path]) -> list[dict]:
    """`id:` present, equal to the filename, and unique across ids AND aliases.

    The learning-design-spec pipeline resolves design documents against this
    wiki by slug — a pattern names `element: <slug>`, a design section cites
    `research:<claim-slug>`. Its contract opens with "every page's id is stable
    and unique within its kind", because a rename breaks a course that has
    already shipped.

    Ids and aliases share one namespace per kind on purpose. A document saying
    `element: foo` cannot tell whether foo is a current slug or a retired one,
    so two pages answering to it is ambiguous however that came about — which
    is the case this catches that a filename-uniqueness check never could,
    filenames being unique by construction."""
    issues = []
    try:
        import page_identity as pid
    except Exception:
        return issues
    for kind, rows in pid.scan().items():
        for path, slug, page_id, _aliases in rows:
            rel = f"{kind}/{path.name}"
            if not page_id:
                issues.append({"type": "missing_id", "file": rel,
                               "detail": f"no id: — run scripts/page_identity.py --apply"})
            elif page_id != slug:
                issues.append({"type": "id_not_slug", "file": rel,
                               "detail": f"id is {page_id!r} but the file is {slug!r}; a design "
                                         f"document resolving by slug would miss this page"})
        for name, files in pid.collisions(rows):
            issues.append({"type": "ambiguous_slug", "file": f"{kind}/{files[0]}",
                           "detail": f"{name!r} is claimed (as id or alias) by "
                                     f"{', '.join(files)} — a reference to it is ambiguous"})
    return issues


# The single list of checks. --type's choices are derived from it rather than
# repeated: the hand-written copy had already fallen behind, missing
# `competing`, so `--type competing` was rejected for a check that runs in
# every full pass. Two lists of the same set is the defect this file now has
# a check for; keeping one here is the same discipline applied to itself.
def check_observations(pages: dict[str, Path]) -> list[dict]:
    """Structured research observations parse, validate, and still join up.

    `observations/<study-key>.yaml` records what a study actually did — to
    whom, against what, measured how, at what time, with what result and what
    was not reported. See scripts/observation_lib.py for why it lives beside
    the claims rather than inside their frontmatter.

    Two things make this worth a lint check rather than a standalone script.
    It starts and stays GREEN — it validates only the files that exist, and an
    empty store is valid — so the "a count of zero means the work is done"
    property CLAUDE.md leans on survives. And it ratchets the JOIN: every
    record names the claim page and the `### Author Year` evidence heading it
    belongs to, so renaming either fails here instead of silently orphaning
    the record, which is the failure mode a sidecar store otherwise invites."""
    obs_dir = WIKI_ROOT / "observations"
    files = sorted(obs_dir.glob("*.yaml")) if obs_dir.is_dir() else []
    if not files:
        return []
    sys.path.insert(0, str(Path(__file__).parent))
    try:
        import observation_lib as ol
    except ModuleNotFoundError as e:
        # Loud, not silent. CLAUDE.md's own worked example of an undetectable
        # bug is a check that "reported OK because it never looked"; a store
        # with files in it and no parser is exactly that, so it is an issue.
        return [{"type": "observations_unreadable", "file": "observations/",
                 "detail": f"{len(files)} observation file(s) present but they cannot be "
                           f"read ({e}). Install PyYAML: pip install -r requirements-docs.txt"}]
    return [{"type": "observation_schema", "file": "observations/", "detail": issue}
            for issue in ol.validate_all()]


def check_research(pages: dict[str, Path]) -> list[dict]:
    """The research layer parses, validates, and still joins up.

    `research/protocols|releases|reviews|issues` record where knowledge came
    from: the governance a study was run under, the versioned release that
    produced it, and the structured contributions that interrogate either. See
    scripts/research_lib.py for why they sit beside the wiki's pages rather
    than among them.

    Here for the same two reasons check_observations is. It starts and stays
    GREEN — an empty layer is valid — so the "a count of zero means the work is
    done" property survives. And it ratchets every JOIN in the layer: a release
    whose protocol was deleted, a review pointing at a version that never
    existed, an evidence ref written from one side only, or a dataset published
    more identifiably than its protocol permits all fail here rather than
    sitting in the record looking like links."""
    root = WIKI_ROOT / "research"
    files = sorted(root.rglob("*.yaml")) if root.is_dir() else []
    if not files:
        return []
    sys.path.insert(0, str(Path(__file__).parent))
    try:
        import research_lib as rl
    except ModuleNotFoundError as e:
        # Loud, not silent — the same call check_observations makes. A layer
        # with files in it and no parser is a check that reports OK because it
        # never looked.
        return [{"type": "research_unreadable", "file": "research/",
                 "detail": f"{len(files)} research file(s) present but they cannot be "
                           f"read ({e}). Install PyYAML: pip install -r requirements-docs.txt"}]
    return [{"type": "research_schema", "file": "research/", "detail": issue}
            for issue in rl.validate_all()]


def check_embargo(pages: dict[str, Path]) -> list[dict]:
    """Any tracked file carrying the embargo marker (see check_embargo.py).

    The backstop, not the guard: this repo is public, so by the time CI runs
    on a push the push is already visible. The guard runs before the push, as
    a Claude Code PreToolUse hook and an opt-in git pre-push hook. This check
    exists so a leak that got past both still fails loudly instead of sitting
    in the tree."""
    import check_embargo as ce
    return [{"type": "embargo_marker", "file": rel,
             "detail": "carries the embargo marker; embargoed research belongs in the private "
                       "Learning-engineering-research repo until the embargo lifts"}
            for rel in ce.scan_tracked()]


def check_evidence_dimensions(pages: dict[str, Path]) -> list[dict]:
    """evidence-dimensions.json is well formed and still covers the authoring guide.

    It is the one definition of the dimensions three works used to name separately
    (the evidence-axes coder, the impact comparison record, the principle-pattern
    affordances). A value defined twice, an alias or crosswalk pointing at a value that
    does not exist, or an affordance in principle-pattern-authoring.md that no
    dimension maps, is how they would start to drift apart again."""
    import re as _re
    import evidence_dimensions as ed
    issues, f = [], "evidence-dimensions.json"
    try:
        data = ed.load()
    except Exception as e:  # noqa: BLE001 — a malformed file is the finding
        return [{"type": "evidence_dimensions", "file": f, "detail": str(e)}]
    for d in data["dimensions"]:
        for key in ("id", "question", "names", "fields"):
            if not d.get(key):
                issues.append({"type": "evidence_dimensions", "file": f, "detail": f"{d.get('id', '?')}: missing {key}"})
        for field, alias in (d.get("aliases") or {}).items():
            for a, canon in alias.items():
                if canon not in (d["fields"].get(field) or {}):
                    issues.append({"type": "evidence_dimensions", "file": f,
                                   "detail": f"{d['id']}: alias {a!r} points at {canon!r}, not a value of {field}"})
        for pair, mapping in (d.get("crosswalk") or {}).items():
            src, dst = pair.split("->")
            for k, v in mapping.items():
                for t in (v if isinstance(v, list) else [v]):
                    if k not in d["fields"].get(src, {}) or t not in d["fields"].get(dst, {}):
                        issues.append({"type": "evidence_dimensions", "file": f,
                                       "detail": f"{d['id']}: crosswalk {pair} {k!r} -> {t!r} names a value that does not exist"})
    guide = WIKI_ROOT / "principle-pattern-authoring.md"
    if guide.exists():
        named = {_re.sub(r"[^a-z]+", "_", m.lower()).strip("_")
                 for m in _re.findall(r"^\| ([A-Z][a-z]+(?: [a-z]+)?) \|", guide.read_text(encoding="utf-8"), _re.M)}
        named.discard("affordance")
        mapped = {d["names"].get("affordance") for d in data["dimensions"]}
        for a in sorted(named - mapped):
            issues.append({"type": "evidence_dimensions", "file": f,
                           "detail": f"the authoring guide's affordance {a!r} is mapped by no dimension"})
    return issues


# A review's set of included studies filed as a product ("corpus of 36 studies"), and design-based
# research filed as a research method. Both were written by batches against the maintainer's rules
# (products and research-methods, 2026-10-10; DBR is a process, 2026-10-20); settle_candidates now
# refuses them, and this keeps a batch from bringing them back.
_NUM = r"(?:\d[\d,]*|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
REVIEW_CORPUS_RE = re.compile(
    rf"\b{_NUM}\s+(?:[\w'-]+\s+){{0,6}}?(?:studies|articles|papers|reports|documents)\b"
    r"|\bPRISMA(?!-LLM)|review corpus|evidence corpus|meta-analytic (?:corpus|dataset|evidence base)", re.I)
DBR_RE = re.compile(r"design[- ]based research", re.I)


def check_misfiled_kind(pages: dict[str, Path]) -> list[dict]:
    issues = []
    for slug, path in each_page(pages):
        folder = path.parent.name
        if folder not in ("products", "research-methods"):
            continue
        m = re.search(r'^title:\s*"?(.+?)"?\s*$', path.read_text(encoding="utf-8"), re.MULTILINE)
        title = m.group(1) if m else ""
        if folder == "products" and any("student" not in m.group(0).lower() for m in REVIEW_CORPUS_RE.finditer(title)):
            detail = "a review's set of included studies is not a product: remove it (its findings are claims)"
        elif folder == "research-methods" and DBR_RE.search(title):
            detail = "design-based research is a design process: fold into processes/design-based-research"
        else:
            continue
        issues.append({"file": str(path.relative_to(WIKI_ROOT)), "type": "misfiled_kind", "detail": detail})
    return issues


def check_retracted_citations(pages: dict[str, Path]) -> list[dict]:
    """A content page citing a DOI recorded as retracted, withdrawn or removed
    (eval/source-validity/retracted.ndjson, written by check_source_validity.py
    --retractions from Crossref's notices). The ratchet for retractions: once one is
    recorded, a page reintroducing the DOI fails CI. A page that cites a retracted
    study in order to discuss its retraction says so with "retracted" within a few
    lines of the link and passes."""
    path = WIKI_ROOT / "eval" / "source-validity" / "retracted.ndjson"
    if not path.exists():
        return []
    dois = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        dois[r["doi"].lower()] = r
    if not dois:
        return []
    issues = []
    for slug, p in each_page(pages):
        text = p.read_text(encoding="utf-8", errors="replace")
        low = text.lower()
        for d, r in dois.items():
            if d not in low:
                continue
            # the DOI's own end: a retracted DOI can be the prefix of another one
            for m in re.finditer(re.escape(d) + r"(?![a-z0-9_\-/:;<>(]|\.[a-z0-9])", low):
                if "retract" not in low[max(0, m.start() - 600):m.start() + 600]:
                    issues.append({"file": str(p.relative_to(WIKI_ROOT)), "type": "retracted_citation",
                                   "detail": f"cites {d}, which has a {r.get('type')} notice ({r.get('notice')})"})
                    break
    return issues


CHECKS = {
    "broken_links":  check_broken_links,
    "retracted":     check_retracted_citations,
    "embargo":       check_embargo,
    "dead_anchors":  check_dead_anchors,
    "merge_markers": check_merge_markers,
    "page_text":     check_page_text,
    "drafts":        check_draft_no_description,
    "claims":        check_claims_missing_evidence,
    "principles":    check_principles_missing_claims,
    "competing":     check_unfilled_competing_claims,
    "conflicts":     check_open_conflicts,
    "trust":         check_stable_unverified,
    "manifest":      check_manifest_integrity,
    "type_banner":   check_type_banner,
    "authorities":   check_authority_conflicts,
    "source_keys":   check_source_entry_keys,
    "identity":      check_page_identity,
    "nav_coverage":  check_nav_coverage,
    "observations":  check_observations,
    "research":      check_research,
    "dimensions":    check_evidence_dimensions,
    "misfiled_kind": check_misfiled_kind,
    "hypotheses":    check_hypotheses,
    "simulator_lines": check_simulator_lines,
    "questions":     check_questions,
}


def main():
    parser = argparse.ArgumentParser(description="Lint the ld-wiki")
    parser.add_argument("--fix", action="store_true", help="Auto-promote clean draft pages to review")
    parser.add_argument("--type", choices=[*CHECKS, "all"],
                        default="all", help="Which checks to run")
    args = parser.parse_args()

    print(f"Scanning {WIKI_ROOT} ...\n")
    pages = all_pages()
    print(f"  {len([s for s in pages if '/' not in s])} pages indexed\n")

    all_issues = []
    all_warnings = []
    checks = CHECKS

    selected = list(checks.keys()) if args.type == "all" else [args.type]

    for check_name, fn in checks.items():
        if check_name not in selected and args.type != "all":
            continue
        found = fn(pages)
        issues = [i for i in found if not i.get("warning")]
        warnings = [i for i in found if i.get("warning")]
        all_issues.extend(issues)
        all_warnings.extend(warnings)
        label = check_name.replace("_", " ").title()
        if issues:
            print(f"[{label}] {len(issues)} issues:")
            by_type = defaultdict(list)
            for i in issues:
                by_type[i["type"]].append(i)
            for itype, group in by_type.items():
                print(f"  {itype}: {len(group)}")
                for item in group[:5]:
                    print(f"    {item['file']}: {item['detail']}")
                if len(group) > 5:
                    print(f"    ... and {len(group) - 5} more")
        else:
            print(f"[{label}] OK")
        if warnings:
            by_type = defaultdict(list)
            for w in warnings:
                by_type[w["type"]].append(w)
            for itype, group in by_type.items():
                print(f"  warning, not counted: {itype}: {len(group)}")
                for item in group[:3]:
                    print(f"    {item['file']}: {item['detail']}")
        print()

    if all_warnings:
        print(f"Warnings (not counted): {len(all_warnings)}")
    print(f"Total issues: {len(all_issues)}")

    if args.fix and all_issues:
        promoted = auto_promote(pages, all_issues)
        print(f"\nAuto-promoted {promoted} clean draft pages → review")
    elif args.fix:
        promoted = auto_promote(pages, all_issues)
        print(f"\nAuto-promoted {promoted} pages → review (all pages were clean!)")

    sys.exit(0 if not all_issues else 1)


if __name__ == "__main__":
    main()
