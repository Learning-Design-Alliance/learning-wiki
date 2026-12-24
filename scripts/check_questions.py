#!/usr/bin/env python3
"""
check_questions.py — the plain-language question pages (questions/*.md) keep their form and their links.

    python3 scripts/check_questions.py          # report; exit 1 on any problem (also lint.py --type questions)
    python3 scripts/check_questions.py --fix    # re-point links to renamed or merged pages

A question page answers one question a teacher, trainer or parent would type, for a reader who is not a researcher. So:

- the sections are fixed: **The short answer**, **What to do**, **When this may not hold**, **What this rests on**;
- it is short (at most 420 words) and free of the codes and terms the rest of the wiki needs (`q3`, `[+M]`, "d = 0.4",
  "meta-analysis", "RCT", "moderator"), because a reader who has to learn them first has not been answered;
- every paragraph and bullet of the first three sections but one that only introduces a list links the page it rests on,
  and every link resolves;
- it links at least one principle or pattern and at least two claims, so there is somewhere to go next.

They are a way in, not evidence: nothing in the content folders may link one.
"""
import argparse
import json
import re
import sys
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parent.parent
GROUPS = ["Studying and remembering", "Teaching and explaining", "Feedback, tests and grades",
          "Working together", "Reading, writing and maths", "Motivation and behaviour",
          "Online learning, video and AI", "Training at work and for teachers"]
SECTIONS = ["The short answer", "What to do", "When this may not hold", "What this rests on"]
MAX_WORDS = 420
JARGON = re.compile(r"`?\b[qir][1-4?]\b`?|\[[+~\-][SMW]\]|\b[dgr] ?= ?-?[\d.]+|\bmeta-analy|\bRCTs?\b|\brandomi[sz]ed controlled|"
                    r"\bmoderat(?:or|es|ed by)\b|\beffect sizes?\b|\bstatistically\b|\bquasi-experiment|\bheterogene|"
                    r"\bcognitive load\b|\bmetacognit|\bscaffold|\bschemas?\b|\bself-regulat|\bpedagog|\bconstructiv|\bdeclarative\b", re.I)
LINK = re.compile(r"\]\(<?\.\./([a-z-]+)/([^)>\s]+)\.md(?:#[^)>]*)?>?\)")


def parse(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = dict(re.findall(r"^(\w+): *\"?(.*?)\"?$", m.group(1), re.M)) if m else {}
    return {"slug": path.stem, "text": text, "body": text[m.end():] if m else text,
            "title": fm.get("title", ""), "group": fm.get("group", ""), "fm": fm}


def load(root: Path = WIKI_ROOT) -> list:
    return [parse(p) for p in sorted((root / "questions").glob("*.md"))]


def words(body: str) -> int:
    return len(re.sub(r"\]\([^)]*\)", "]", body).split())


def problems(root: Path = WIKI_ROOT) -> list:
    out = []
    for p in load(root):
        w, body = f"questions/{p['slug']}.md", p["body"]
        if not p["title"].endswith("?"):
            out.append(f"{w}: the title must be a question")
        if f"# {p['title']}\n" not in body:
            out.append(f"{w}: the heading and the title differ")
        if p["group"] not in GROUPS:
            out.append(f"{w}: group must be one of check_questions.GROUPS, not {p['group']!r}")
        if re.findall(r"^## (.+)$", body, re.M) != SECTIONS:
            out.append(f"{w}: sections must be exactly: {', '.join(SECTIONS)}")
            continue
        if words(body) > MAX_WORDS:
            out.append(f"{w}: {words(body)} words, over {MAX_WORDS}")
        # A link's text may be a page's own title, which is allowed its terms; the prose is not.
        prose = re.sub(r"\[([^\]]*)\]\([^)]*\)", lambda m: "", body.split("## What this rests on")[0])
        for j in sorted({m.group(0) for m in JARGON.finditer(prose)}):
            out.append(f"{w}: say {j!r} in plain words")
        links = LINK.findall(body)
        for kind, slug in links:
            if not (root / kind / f"{slug}.md").exists():
                out.append(f"{w}: links a page that does not exist: {kind}/{slug}")
        if len({s for k, s in links if k == "claims"}) < 2 or not any(k in ("principles", "patterns") for k, _ in links):
            out.append(f"{w}: link at least two claims and one principle or pattern")
        for sec in SECTIONS[:3]:
            part = re.search(rf"^## {sec}\n(.*?)(?=^## |\Z)", body, re.S | re.M).group(1)
            for block in re.split(r"\n\s*\n|\n(?=[-*\d])", part):
                if block.strip() and not LINK.search(block) and not block.rstrip().endswith(":"):
                    out.append(f"{w}: nothing linked behind: {block.strip()[:70]}")
    for kind in ("principles", "patterns"):
        for f in (root / kind).glob("*.md"):
            if "](../questions/" in f.read_text(encoding="utf-8"):
                out.append(f"{kind}/{f.name}: a question page is not evidence; link what it rests on")
    return out


def fix(root: Path = WIKI_ROOT) -> int:
    index = json.loads((root / "wiki-index.json").read_text(encoding="utf-8"))
    n = 0
    for p in load(root):
        def new(m):
            nonlocal n
            kind, slug = m.group(1), m.group(2)
            if (root / kind / f"{slug}.md").exists():
                return m.group(0)
            for k in (kind[:-3] + "y" if kind.endswith("ies") else kind.removesuffix("s"), "process"):
                to = index["resolve"].get(k, {}).get(slug)
                to = to.split("/")[-1] if isinstance(to, str) else None
                if to and (root / kind / f"{to}.md").exists():
                    n += 1
                    return m.group(0).replace(f"/{slug}.md", f"/{to}.md")
            return m.group(0)
        text = LINK.sub(new, p["text"])
        if text != p["text"]:
            (root / "questions" / f"{p['slug']}.md").write_text(text, encoding="utf-8")
    return n


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fix", action="store_true")
    if ap.parse_args().fix:
        print(f"{fix()} link(s) re-pointed")
    found = problems()
    print("\n".join(found) or f"{len(load())} question pages, 0 problems")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
