#!/usr/bin/env python3
"""
build_indexes.py — Generate per-folder index pages and update the root index hub,
in Open Knowledge Format (OKF) v0.2 style.

index.md is a reserved OKF filename: no frontmatter except the bundle-root's
`okf_version`, plain markdown links (not wikilinks), and a bulleted
`* [Title](relative-url) - description` listing per section.

Produces:
  principles/index.md
  elements/index.md
  patterns/index.md
  strategies/index.md
  theories/index.md
  claims/index.md
  sources/index.md
  index.md  (hub pointing to folder indexes + summary counts, carries okf_version)

Usage:
    python3 scripts/build_indexes.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import okf_lib as ok

WIKI_ROOT = ok.WIKI_ROOT

PAGE_TYPES = {
    "principles": {
        "label": "Principles",
        "description": "Research-backed design commitments: what to do and why.",
        "status_field": True,
    },
    "elements": {
        "label": "Elements",
        "description": "Instructional building blocks — the components you compose into patterns.",
        "status_field": True,
    },
    "patterns": {
        "label": "Patterns",
        "description": "Reusable instructional designs at the lesson or unit level.",
        "status_field": True,
    },
    "strategies": {
        "label": "Strategies",
        "description": "Concrete teaching activity recipes — specific, implementable approaches.",
        "status_field": True,
        "list_drafts_in_index": False,
    },
    "processes": {
        "label": "Design Processes",
        "description": "How a course gets designed — whole-process models a designer works through, "
                       "rather than anything a learner meets.",
        "status_field": True,
    },
    "designs": {
        "label": "Designs",
        "description": "Designs for a particular setting, course, population or product: what a design uses "
                       "the general patterns for. A pattern is general across contexts; a design is not.",
        "status_field": True,
    },
    "products": {
        "label": "Products & Programmes",
        "description": "Named products and programmes others adopt: software and platforms, curricula, "
                       "assessments and instruments, datasets, and branded programmes and initiatives, "
                       "each with its own frameworks and the evidence about it. A design is one setting's.",
        "status_field": True,
    },
    "research-methods": {
        "label": "Research Methods",
        "description": "Methods for studying learning and evaluating education that are specific to it or "
                       "especially useful in it. General social-science methods are not listed.",
        "status_field": True,
    },
    "methods": {
        "label": "Design Methods",
        "description": "The practices a design process is made of — analysis, elicitation, mapping "
                       "and evaluation work done on the design, not in the classroom.",
        "status_field": True,
    },
    "theories": {
        "label": "Theories",
        "description": "Explanatory frameworks that ground principles and claims.",
        "status_field": True,
    },
    # Added late: the folder existed and had pages for weeks before this entry
    # did, and because a folder absent from PAGE_TYPES is simply not iterated,
    # learner-variables/index.md kept whatever it was last written with — one
    # entry, while twelve pages sat beside it — and the root hub listed no such
    # knowledge type at all. Nothing failed; the loop just never visited.
    "learner-variables": {
        "label": "Learner Variables",
        "description": "Canonical learner characteristics claims report findings about — "
                       "one page per variable, so the same concept does not fragment "
                       "across differently-worded tags.",
        "status_field": True,
    },
    "claims": {
        "label": "Claims",
        "description": "Empirical claims with evidence ratings, sources, and competing views.",
        "status_field": True,
    },
    "sources": {
        "label": "Sources",
        "description": "Bibliographic source pages with DOI links and claim summaries.",
        "status_field": False,
    },
}

ROOT_INDEX_TYPES = ["principles", "elements", "patterns", "designs", "products", "strategies",
                    "processes", "methods", "research-methods",
                    "theories", "learner-variables", "claims"]


def get_page_meta(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines, body = ok.split_frontmatter(text)
    fm = ok.parse_frontmatter_scalars(lines)
    return {
        "title": ok.get_title(body, fm, path.stem),
        "description": fm.get("description", ""),
        "status": fm.get("status", "draft"),
        "slug": path.stem,
    }


def bullet(page_type: str, p: dict) -> str:
    dest = f"{p['slug']}.md"
    if ok.link_needs_angle_brackets(dest):
        dest = f"<{dest}>"   # a bare destination closes at the first ')' (CLAUDE.md, settled items)
    line = f"* [{p['title']}]({dest})"
    if p["description"]:
        line += f" - {p['description']}"
    return line


LETTER_GROUP_THRESHOLD = 60  # sections larger than this get an A-Z jump bar instead of one long list


def render_entries(page_type: str, entries: list[dict]) -> list[str]:
    """Render a list of page bullets, breaking into an A-Z jump bar + lettered
    subsections once a section gets too long to scan (Wikipedia-style "List of..." pages)."""
    if len(entries) <= LETTER_GROUP_THRESHOLD:
        return [bullet(page_type, p) for p in entries]

    groups: dict[str, list[dict]] = {}
    for p in entries:
        first = p["title"][:1].upper()
        key = first if first.isalpha() else "#"
        groups.setdefault(key, []).append(p)

    letters = sorted(groups, key=lambda k: (k == "#", k))  # letters A-Z, then "#" last
    anchor = lambda k: "letter-num" if k == "#" else f"letter-{k.lower()}"

    lines = ["Jump to: " + " · ".join(f"[{k}](#{anchor(k)})" for k in letters), ""]
    for k in letters:
        heading = "0-9 & Other" if k == "#" else k
        lines.append(f"#### {heading} {{: #{anchor(k)} }}")
        lines.append("")
        for p in groups[k]:
            lines.append(bullet(page_type, p))
        lines.append("")
    return lines


def build_folder_index(page_type: str, config: dict) -> str:
    folder = WIKI_ROOT / page_type
    pages = [get_page_meta(p) for p in sorted(folder.glob("*.md")) if p.stem != "index"]
    pages.sort(key=lambda x: x["title"].lower())

    # `deprecated` gets its own bucket rather than falling through to draft.
    # The two mean opposite things — draft is "nobody has reviewed this yet",
    # deprecated is "this was reviewed and superseded" — and folding one into
    # the other both miscounts the header and, where drafts are omitted from
    # the listing, makes a superseded page invisible rather than marked.
    by_status = {"stable": [], "review": [], "draft": [], "deprecated": []}
    for p in pages:
        status = p["status"] if p["status"] in by_status else "draft"
        by_status[status].append(p)

    lines = [
        f"# {config['label']}",
        "",
        config["description"],
        "",
        f"**{len(pages)} entries** · "
        f"{len(by_status['stable'])} stable · "
        f"{len(by_status['review'])} in review · "
        f"{len(by_status['draft'])} drafts"
        + (f" · {len(by_status['deprecated'])} deprecated"
           if by_status["deprecated"] else ""),
        "",
        "---",
        "",
    ]

    if not pages:
        empty_guidance = {
            "theories": (
                "## How to add a theory\n\n"
                "Create a file in `theories/` using the Theory template in [CLAUDE.md](../CLAUDE.md).\n\n"
                "Examples of theories to add: Cognitive Load Theory, Self-Regulated Learning, "
                "Constructivism, Information Processing Theory, Situated Cognition, "
                "Dual Coding Theory, Worked Example Effect."
            ),
            "claims": (
                "## How to add a claim\n\n"
                "Create a file in `claims/` using the Claim template in [CLAUDE.md](../CLAUDE.md).\n\n"
                "Claims are empirical statements with evidence ratings. "
                "Each claim page needs: an ID (e.g. `CL-0001`), evidence strength, "
                "at least one source with a DOI, and links to any competing claims.\n\n"
                "Start by extracting claims from principle pages that have raw citations in their `### Claims` sections."
            ),
            "sources": (
                "## How to add a source\n\n"
                "Create a file in `sources/` using the Source template in [CLAUDE.md](../CLAUDE.md).\n\n"
                "Source pages are created when a claim or principle cites a specific paper or book. "
                "Each source page needs: full citation, DOI/URL, a 2–4 sentence summary, "
                "and links to claim pages the source supports."
            ),
        }
        guidance = empty_guidance.get(
            page_type, "## No entries yet\n\nUse the template in [CLAUDE.md](../CLAUDE.md) to add pages."
        )
        lines.append(guidance)
        lines.append("")
    elif config["status_field"]:
        # Deprecated entries are always listed, never elided the way drafts are:
        # there are few of them, and the whole point of keeping a superseded
        # page is that someone following an old reference can still find it.
        for status_key, status_label in [("stable", "Stable"), ("review", "In Review"),
                                         ("draft", "Draft"), ("deprecated", "Deprecated")]:
            if not by_status[status_key]:
                continue
            if status_key == "draft" and config.get("list_drafts_in_index") is False:
                lines.append(f"## {status_label}")
                lines.append("")
                lines.append(
                    f"{len(by_status['draft'])} draft entries are currently omitted from this section page "
                    f"to keep the index navigable. Browse the folder directly or promote pages to `review` "
                    f"as they are curated."
                )
                lines.append("")
                continue
            lines.append(f"## {status_label}")
            lines.append("")
            lines.extend(render_entries(page_type, by_status[status_key]))
            lines.append("")
    else:
        lines.append("## All Entries")
        lines.append("")
        lines.extend(render_entries(page_type, pages))
        lines.append("")

    return "\n".join(lines)


def build_root_index(counts: dict) -> str:
    lines = [
        "---",
        'okf_version: "0.2"',
        "---",
        "",
        "# Learning Design Wiki",
        "",
        "A persistent, LLM-maintained knowledge base for learning design. "
        "Read [CLAUDE.md](CLAUDE.md) for the schema, page templates, and agent operating instructions.",
        "",
        "**New here?** [Common questions](https://wiki.learningdesignalliance.org/questions/) answers what teachers, trainers "
        "and parents ask most, in plain words, with the research behind each answer. "
        "[Where studies disagree](disagreements.md) lists the questions research has not settled.",
        "",
        "## Read this first",
        "",
        "- **Models wrote this wiki, and no person has yet checked any page.** Every page's "
        "*Page metadata* panel shows its trust tier; today all of them read *unverified*. "
        "Treat a page as a well-sourced lead, and check the cited study before relying on a detail.",
        "- **Most claims rest on one study.** A claim page reports what one or a few studies found, "
        "in the conditions they ran. Where several studies bear on one question, a table on the claim "
        "page lists them one row each; nothing is averaged into a verdict.",
        "- **Every study carries codes.** `q1`–`q4` is the design tier (q4: a pre-registered trial "
        "or well-powered meta-analysis; q1: a case study or argument). `i1`–`i3` is the size of a "
        "printed effect (small, medium, large); `i?` means the source printed none, which is not "
        "the same as no effect. `causal · r2` names the kind of evidence and how well it was done "
        "for its kind (r1–r3). The [evidence report](evidence.md) shows the state of it all.",
        "- **Markers on design pages** say how a claim bears on the page: `+` supports, `~` depends "
        "on conditions, `-` counts against, and `S`/`M`/`W` how strong, capped by the claim's "
        "recorded evidence.",
        "- **Principle and pattern pages say what is tested and what is not.** A design marked "
        "*Default design, while the relationship is untested* is a labelled proposal, not a finding.",
        "- **Found an error?** Open an issue on "
        "[GitHub](https://github.com/Learning-Design-Alliance/learning-wiki/issues) with the page "
        "and the source.",
        "",
        "---",
        "",
        "## Knowledge Types",
        "",
    ]

    for page_type in ROOT_INDEX_TYPES:
        config = PAGE_TYPES.get(page_type, {})
        label = config.get("label", page_type.title())
        desc = config.get("description", "")
        count = counts.get(page_type, {}).get("total", 0)
        stable = counts.get(page_type, {}).get("stable", 0)
        lines.append(f"### [{label}]({page_type}/index.md) ({count})")
        lines.append(f"{desc}")
        if stable:
            lines.append(f"*{stable} stable*")
        lines.append("")

    lines += [
        "---",
        "",
        "## Quick navigation",
        "",
        "* [Ingest & edit log](https://github.com/Learning-Design-Alliance/learning-wiki/blob/main/log.md) (current month; earlier months in `log/`)",
        "* [Schema & agent guide](CLAUDE.md)",
        "",
        "## How to use this wiki",
        "",
        "**As an agent**: read `CLAUDE.md` first. Use `index.md` as your entry point, "
        "follow the markdown links in each page to traverse the graph, and use `grep` for targeted search.",
        "",
        "**As a human**: browse the folder indexes above, or search from the box at the top of every page "
        "(on GitHub, read the wiki at [wiki.learningdesignalliance.org](https://wiki.learningdesignalliance.org/)). "
        "Evidence tags (**[+S]**, **[+M]**, **[~M]**, **[-W]**) indicate claim support strength. "
        "Pages marked `status: draft` are stubs or unreviewed; `review` pages have content that needs an expert's check.",
        "",
    ]

    return "\n".join(lines)


README_START = "<!-- page-counts:start (generated by scripts/build_indexes.py; do not edit) -->"
README_END = "<!-- page-counts:end -->"


def readme_counts(counts: dict) -> str:
    """The README's page-count table, from the same counts as the root hub. It was
    hand-written, so it listed no designs/ and carried September's numbers in October."""
    rows = ["| Type | Pages | Description |", "|------|-------|-------------|"]
    for page_type in ROOT_INDEX_TYPES:
        config = PAGE_TYPES.get(page_type, {})
        rows.append(f"| [{config.get('label', page_type.title())}]({page_type}/) | "
                    f"{counts.get(page_type, {}).get('total', 0):,} | {config.get('description', '')} |")
    return "\n".join([README_START, "", *rows, "", README_END])


def update_readme(counts: dict, check: bool = False) -> bool:
    """Rewrite the block between the README markers. Returns True when it was current."""
    path = WIKI_ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    start, end = text.find(README_START), text.find(README_END)
    if start == -1 or end == -1:
        print("  [README.md] no page-count markers; left unchanged")
        return True
    new = text[:start] + readme_counts(counts) + text[end + len(README_END):]
    if new == text:
        return True
    if not check:
        path.write_text(new, encoding="utf-8")
        print("  [README.md] page counts updated")
    return False


def check_readme() -> int:
    """--check: exit 1 when the README's page counts are stale. Counts files only, so it
    is cheap enough for CI."""
    counts = {t: {"total": len([p for p in (WIKI_ROOT / t).glob("*.md") if p.stem != "index"])}
              for t in ROOT_INDEX_TYPES if (WIKI_ROOT / t).exists()}
    if update_readme(counts, check=True):
        print("README.md page counts are current.")
        return 0
    print("README.md page counts are stale — run scripts/build_indexes.py")
    return 1


def main():
    if "--check" in sys.argv:
        sys.exit(check_readme())
    print(f"Building folder indexes from {WIKI_ROOT} ...\n")

    counts = {}

    for page_type, config in PAGE_TYPES.items():
        folder = WIKI_ROOT / page_type
        if not folder.exists():
            folder.mkdir(parents=True)

        pages = [p for p in folder.glob("*.md") if p.stem != "index"]
        total = len(pages)

        # Same four buckets as build_folder_index, so the console line agrees
        # with the file it just wrote — a summary that contradicts its own
        # output is how a miscount survives being looked at.
        by_status = {"stable": 0, "review": 0, "draft": 0, "deprecated": 0}
        for p in pages:
            meta = get_page_meta(p)
            s = meta["status"] if meta["status"] in by_status else "draft"
            by_status[s] += 1

        counts[page_type] = {"total": total, **by_status}

        content = build_folder_index(page_type, config)
        index_path = folder / "index.md"
        index_path.write_text(content, encoding="utf-8")
        summary = (f"{by_status['stable']} stable / {by_status['review']} review "
                   f"/ {by_status['draft']} draft")
        if by_status["deprecated"]:
            summary += f" / {by_status['deprecated']} deprecated"
        print(f"  [{page_type}/index.md] {total} entries ({summary})")

    root_content = build_root_index(counts)
    (WIKI_ROOT / "index.md").write_text(root_content, encoding="utf-8")
    print(f"\n  [index.md] root hub updated")
    update_readme(counts)

    total_pages = sum(c["total"] for c in counts.values())
    # The reverse index is regenerated here rather than by its own step, so the
    # committed copy tracks the same disk state the indexes do. Anything that
    # adds or relinks a page already runs this script; a separate step is a
    # step somebody forgets, and a stale reverse index is worse than none —
    # the design-spec side reads it as fact and has no wiki checkout to
    # check it against.
    #
    # wiki-index.json rides along for the same reason, one repo further out: it
    # is what learning-design-spec resolves `realizes:`/`element:`/`research:`
    # against, and that repo has no wiki checkout either. Regenerating it here
    # means a page added or renamed is resolvable on the spec side in the same
    # commit that adds or renames it.
    import subprocess, sys as _sys
    print()
    # evidence.md is the third: its tables count the claims and their citations.
    # situation-index.json is the fourth: every page's situation-table rows, keyed by
    # the evidence-dimensions tags, for the MCP `situations` tool and the site's
    # "Design for a situation" pages.
    # checks.md is the fifth: how claims are checked and how far each check has reached.
    # pooled-estimates.md: published meta-analyses' own pooled effects, side by side.
    # disagreements.md: the questions on which the studies in the study tables point different ways.
    # claim-index/ is the sixth: each claim's coded scope and printed effect sizes, per finding.
    # None reads another's output, so they run together, three at a time (each holds up to ~2 GB).
    # check=True: a generator that crashes must stop the run, not leave last
    # run's file in place looking current (build_reverse_index, 2026-10-09).
    from concurrent.futures import ThreadPoolExecutor

    def generate(script):
        return subprocess.run([_sys.executable, str(Path(__file__).parent / script)],
                              cwd=str(WIKI_ROOT), check=True, stdout=subprocess.PIPE, text=True).stdout

    with ThreadPoolExecutor(3) as pool:
        for out in pool.map(generate, ("build_claim_index.py", "build_reverse_index.py", "build_evidence_report.py",
                                       "build_wiki_index.py", "build_check_report.py", "build_situation_index.py",
                                       "build_pooled_estimates.py", "build_disagreements.py")):
            print(out, end="")

    print(f"\nDone. {total_pages} content pages across {len(PAGE_TYPES)} types.")


if __name__ == "__main__":
    main()
