#!/usr/bin/env python3
"""
merge_batches.py — merge batch branches made side by side in git worktrees, one after another.

merge_main.py stops at a real content conflict, which is right for one pull request. Parallel
batches each touch a thousand older pages (a new claim linked in, a label following a retitled
claim), so three of them met 1,480 such conflicts on 2026-12-23, almost all of one kind: both
sides changed neighbouring lines. This settles them by rule, and says which pages it did it on:

- generated files: the current side, rebuilt afterwards by the caller;
- append-only logs and the stored judgements under eval/: every line of both sides, once;
- a page removed on either side stays removed;
- lines only one side added are kept (merge_main.merge_additions);
- where both sides rewrote a line, THE CURRENT BRANCH'S WORDING STAYS, and list items the
  batch added there are kept unless they link a page the current side already lists.

So put the corrected text on the current branch before merging. Each branch becomes one merge
commit. A non-page file both sides changed stops the run: that needs a reader.

    python3 scripts/merge_batches.py refresh-c refresh-d refresh-e [--report FILE]

Afterwards, in this order: clear links to pages the other side removed (lint --type broken_links),
sync_evidence_codes.py, the header scripts, build_indexes.py, find_title_duplicates.py and
judge_claim_merges.py --judge --titles for claims two batches both wrote, then lint and the tests.
"""
import argparse
import collections
import re
import subprocess
import sys
import time

import merge_main as mm

ROOT = mm.ROOT
FLAGS = ("--no-commit", "--no-ff", "-Xno-renames")   # a removed claim and a new one are not a rename


def git(*args, ok=(0,)):
    """Run git, waiting out another process's index.lock."""
    for _ in range(30):
        r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
        if "index.lock" not in r.stderr:
            break
        time.sleep(2)
    if ok is not None and r.returncode not in ok:
        sys.exit(f"git {' '.join(args[:3])}: {r.stderr.strip()[-500:]}")
    return r


class Blobs:
    """The three stages of every conflicted path, read through one `git cat-file`."""

    def __init__(self):
        self.sha = {}
        self.proc = subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def load(self):
        self.sha.clear()
        for line in git("ls-files", "-u", "-z").stdout.split("\0"):
            if line:
                meta, path = line.split("\t", 1)
                _, sha, n = meta.split()
                self.sha[path, int(n)] = sha
        return sorted({p for p, _ in self.sha})

    def stage(self, path, n):
        sha = self.sha.get((path, n))
        if not sha:
            return ""
        self.proc.stdin.write(f"{sha}\n".encode())
        self.proc.stdin.flush()
        size = int(self.proc.stdout.readline().split()[2])
        text = self.proc.stdout.read(size)
        self.proc.stdout.read(1)
        return text.decode("utf-8")


def targets(line):
    return tuple(re.findall(r"\]\(<?([^)#>]+)", line))


def keep_both(ours, base, theirs):
    """(merged text, list items kept from theirs): ours wherever both rewrote a line."""
    files = [ROOT / f".merge_batches.{k}" for k in ("ours", "base", "theirs")]
    try:
        for f, text in zip(files, (ours, base, theirs)):
            f.write_text(text, encoding="utf-8")
        merged = subprocess.run(["git", "merge-file", "-p", "--diff3", *map(str, files)],
                                capture_output=True, text=True).stdout
    finally:
        for f in files:
            f.unlink(missing_ok=True)
    out, side, kept = [], None, 0
    for line in merged.splitlines(keepends=True):
        if side is None and line.startswith("<<<<<<< "):
            side, hunk = "ours", {"ours": [], "base": [], "theirs": []}
        elif side == "ours" and line.startswith("||||||| "):
            side = "base"
        elif side == "base" and line.rstrip("\n") == "=======":
            side = "theirs"
        elif side == "theirs" and line.startswith(">>>>>>> "):
            old = hunk["ours"] + hunk["base"]
            have = {targets(x) for x in old} | set(old)
            added = [x for x in hunk["theirs"] if re.match(r"\s*[-*] .*\]\(", x)
                     and x not in have and targets(x) not in have]
            out += hunk["ours"]
            if added:
                blanks = []
                while out and not out[-1].strip():
                    blanks.append(out.pop())
                if out and not out[-1].endswith("\n"):
                    out[-1] += "\n"
                out += added + blanks
                kept += len(added)
            side = None
        elif side:
            hunk[side].append(line)
        else:
            out.append(line)
    return "".join(out), kept


def merge(ref, blobs, report):
    if git("status", "--porcelain").stdout.strip():
        sys.exit("working tree is not clean; refusing to merge over uncommitted work")
    git("merge", *FLAGS, ref, ok=(0, 1))
    count, kept, add, drop, stuck = collections.Counter(), 0, [], [], []
    mm.stage = blobs.stage
    real_git = mm.git
    mm.git = lambda *a, **k: add.append(a[2]) if a[:2] == ("add", "--") else real_git(*a, **k)
    try:
        for path in blobs.load():
            page = path.endswith(".md") and "/" in path
            ours, theirs = (path, 2) in blobs.sha, (path, 3) in blobs.sha
            if mm.matches(path, mm.GENERATED):
                (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
                (ROOT / path).write_text(blobs.stage(path, 2 if ours else 3), encoding="utf-8")
                add.append(path)
                how = "generated"
            elif not (ours and theirs):
                if not page:
                    stuck.append(path)
                    continue
                drop.append(path)
                how = "removed"
            elif mm.matches(path, mm.APPEND_ONLY) or (path.startswith("eval/") and path.endswith((".ndjson", ".tsv"))):
                mm.union(path)
                lines = (ROOT / path).read_text(encoding="utf-8").split("\n")
                (ROOT / path).write_text("\n".join(dict.fromkeys(lines[:-1])) + "\n", encoding="utf-8")
                how = "both sides' lines"
            elif path == "README.md" and mm.merge_readme():
                how = "readme"
            elif mm.merge_headers(path):
                how = "header lines"
            elif mm.merge_additions(path):
                how = "additions"
            elif page:
                text, n = keep_both(*(blobs.stage(path, k) for k in (2, 1, 3)))
                (ROOT / path).write_text(text, encoding="utf-8")
                add.append(path)
                kept += n
                how = "current wording"
            else:
                stuck.append(path)
                continue
            count[how] += 1
            if report and how in ("removed", "current wording"):
                report.write(f"{ref}\t{how}\t{path}\n")
    finally:
        mm.git = real_git
    print(f"{ref}: {dict(count)}; {kept} list item(s) kept from the batch")
    if stuck:
        git("merge", "--abort")
        sys.exit("needs a reader, merge aborted:\n  " + "\n  ".join(stuck))
    for cmd, paths in ((("add", "--"), add), (("rm", "-q", "-f", "--ignore-unmatch", "--"), drop)):
        for i in range(0, len(paths), 400):
            git(*cmd, *paths[i:i + 400])
    git("commit", "-q", "-m", f"Merge {ref} (batch branch) with scripts/merge_batches.py")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("refs", nargs="+")
    ap.add_argument("--report", help="write the pages settled by rule here, tab-separated")
    a = ap.parse_args()
    blobs = Blobs()
    report = open(a.report, "w", encoding="utf-8") if a.report else None
    for ref in a.refs:
        merge(ref, blobs, report)


if __name__ == "__main__":
    main()
