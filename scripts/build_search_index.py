#!/usr/bin/env python3
"""Build the site's Pagefind search index in parts, so no one Pagefind run needs the whole site in memory.

One Pagefind run over every page stopped fitting on GitHub's standard runner (16 GB) at about 125,000
pages: on 2026-12-16, at 140,681 pages, Pagefind passed 13.6 GB and was killed, and every Deploy Docs
run from 2026-12-02 to 2026-12-16 died the same way ("the hosted runner lost communication"). A run
over 12,335 pages peaked at 2.0 GB, so memory grows with the pages a run indexes.

So the pages are split into parts of at most PART_PAGES. Folders small enough are packed together;
a folder larger than a part (claims, strategies) is split by the first character of its page slugs.
Part 0 is written to `site/pagefind/` (where the search page has always loaded it from) and part k to
`site/pagefind/parts/k/`. `site/pagefind/parts.json` lists the parts, and the search page merges them
in the browser with Pagefind's `mergeIndex`, so a search still covers every page.

The split is checked, not assumed: every HTML file must fall in exactly one part, and the number of
files Pagefind reports finding for each part's glob must equal the number this script assigned to it.
A mismatch (a slug starting with a character the globs do not cover, a glob Pagefind reads differently)
fails the build rather than leaving pages out of search silently.

    python3 scripts/build_search_index.py [--site site] [--part-pages 20000] [--plan]
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

PART_PAGES = 20000
# Permalink glyphs and the collapsed metadata and evidence-code panels are not content.
EXCLUDE = ["--exclude-selectors", ".headerlink", "--exclude-selectors", "details.info"]


def plan(site: Path, limit: int):
    """[(glob, [files])] covering every HTML file under site, none twice."""
    root_files = sorted(p for p in site.glob("*.html"))
    folders = {}
    for d in sorted(p for p in site.iterdir() if p.is_dir() and p.name != "pagefind"):
        files = sorted(d.rglob("*.html"))
        if files:
            folders[d.name] = files
    parts = []  # (alternatives, files)

    # Folders larger than a part: split by the first character of the entry under the folder.
    small = []
    for name, files in folders.items():
        if len(files) <= limit:
            small.append((name, files))
            continue
        by_char = {}
        for f in files:
            first = f.relative_to(site / name).parts[0][0]
            if not re.fullmatch(r"[a-z0-9]", first):
                sys.exit(f"build_search_index: {f.relative_to(site)} starts with {first!r}; "
                         "the split covers a-z and 0-9 only")
            by_char.setdefault(first, []).append(f)
        bucket, chars = [], []
        for ch in sorted(by_char):
            if bucket and len(bucket) + len(by_char[ch]) > limit:
                parts.append(([f"{name}/[{''.join(chars)}]*/**/*.html", f"{name}/[{''.join(chars)}]*.html"], bucket))
                bucket, chars = [], []
            bucket = bucket + by_char[ch]
            chars.append(ch)
        if bucket:
            parts.append(([f"{name}/[{''.join(chars)}]*/**/*.html", f"{name}/[{''.join(chars)}]*.html"], bucket))

    # The site root and the small folders, packed greedily.
    alts, files = ["*.html"], list(root_files)
    for name, fs in small:
        if files and len(files) + len(fs) > limit:
            parts.append((alts, files))
            alts, files = [], []
        alts.append(f"{name}/**/*.html")
        files = files + fs
    if alts:
        parts.append((alts, files))
    # The part holding the site root first, so part 0 is the one the search page names directly.
    parts.sort(key=lambda p: 0 if "*.html" in p[0] else 1)

    every = [f for _, fs in parts for f in fs]
    if len(every) != len(set(every)):
        sys.exit("build_search_index: a page falls in two parts")
    total = len(list(site.rglob("*.html"))) - len(list((site / "pagefind").rglob("*.html")) if (site / "pagefind").exists() else [])
    if len(every) != total:
        sys.exit(f"build_search_index: the parts hold {len(every)} pages of {total}")
    return [("{" + ",".join(a) + "}" if len(a) > 1 else a[0], fs) for a, fs in parts]


def run(site: Path, limit: int):
    out = site / "pagefind"
    if out.exists():
        shutil.rmtree(out)
    parts = plan(site, limit)
    listing = []
    indexed_total = 0
    for k, (glob, files) in enumerate(parts):
        sub = "pagefind" if k == 0 else f"pagefind/parts/{k}"
        cmd = [sys.executable, "-m", "pagefind", "--site", str(site), "--output-subdir", sub, "--glob", glob, *EXCLUDE]
        res = subprocess.run(cmd, capture_output=True, text=True)
        log = res.stdout + res.stderr
        if res.returncode != 0:
            print(log)
            sys.exit(f"build_search_index: Pagefind failed on part {k} ({glob})")
        found = re.search(r"Found (\d+) files matching", log)
        indexed = re.search(r"Indexed (\d+) pages", log)
        if not found or int(found.group(1)) != len(files):
            print(log)
            sys.exit(f"build_search_index: part {k} ({glob}) should match {len(files)} files; Pagefind found "
                     f"{found.group(1) if found else 'none'}")
        n = int(indexed.group(1)) if indexed else 0
        indexed_total += n
        print(f"part {k}: {len(files)} files, {n} pages indexed ({glob})", flush=True)
        if k:
            listing.append(f"parts/{k}/")
    (out / "parts.json").write_text(json.dumps({"parts": listing, "pages": indexed_total}) + "\n")
    print(f"search index: {indexed_total} pages in {len(parts)} part(s)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--site", default="site")
    ap.add_argument("--part-pages", type=int, default=PART_PAGES)
    ap.add_argument("--plan", action="store_true", help="print the parts without running Pagefind")
    a = ap.parse_args()
    site = Path(a.site)
    if a.plan:
        for k, (glob, files) in enumerate(plan(site, a.part_pages)):
            print(f"part {k}: {len(files)} files  {glob}")
        return
    run(site, a.part_pages)


if __name__ == "__main__":
    main()
